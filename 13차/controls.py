"""Instance-bound, local-only controls for the existing paper service."""
from datetime import datetime, timezone
from contextlib import contextmanager
import hashlib
import json
import os
from pathlib import Path
import secrets
import tempfile
import threading
import time


def atomic(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True,exist_ok=True)
    fd,name = tempfile.mkstemp(dir=path.parent,prefix='.control-')
    try:
        with os.fdopen(fd,'w',encoding='utf-8') as stream:
            json.dump(value,stream,ensure_ascii=False,allow_nan=False)
            stream.flush()
            os.fsync(stream.fileno())
        for attempt in range(5):
            try:
                os.replace(name,path)
                break
            except PermissionError:
                if attempt == 4: raise
                time.sleep(.04*(attempt+1))
    finally:
        if os.path.exists(name): os.unlink(name)


def read(path, default=None):
    for attempt in range(5):
        try:
            return json.loads(Path(path).read_text(encoding='utf-8'))
        except FileNotFoundError:
            return default
        except PermissionError:
            if attempt == 4: raise
            time.sleep(.04*(attempt+1))


class ControlError(ValueError):
    pass


class Controller:
    def __init__(self,root,path,process_factory=None):
        if process_factory is None:
            import psutil
            process_factory = psutil.Process
        self.root = Path(root).resolve()
        self.work = self.root/'work'/'runtime12'
        self.path = Path(path)
        self.path.parent.mkdir(parents=True,exist_ok=True)
        self.process = process_factory
        self.token = secrets.token_urlsafe(32)
        self.lock = threading.RLock()
        self.intent = read(self.path,{})
        self.requests = set()
        self.bound = None

    def owned(self,process,command):
        args = process.cmdline()
        return process.is_running() and Path(process.cwd()).resolve() == self.root and (
            len(args) >= 4 and args[-3:] == ['-m','runtime.service',command])

    def target(self):
        record = read(self.work/'service.json',{})
        if record.get('state') == 'stopped': raise ControlError('Service is stopped')
        pid = int(record['pid'])
        if int((self.work/'service.lock').read_text()) != pid:
            raise ControlError('Writer identity does not match')
        process = self.process(pid)
        if not self.owned(process,'run'):
            raise ControlError('Not the owned paper service')
        instance = hashlib.sha256(f'{self.root}|{pid}|{process.create_time()}'.encode()).hexdigest()
        if self.bound is None:
            self.bound = instance
        if self.bound != instance:
            raise ControlError('Process instance changed; controller rebind required')
        return process,instance

    def status(self):
        with self.lock:
            self.intent=read(self.path,self.intent)
            instance = None
            try:
                process,instance = self.target()
                if self.intent.get('instance') not in (None,instance):
                    state = 'changed'
                else:
                    state = self.intent.get('state','running')
                    if state in ('pausing','resuming'):
                        state='error'
                    if state=='running' and self.paused(process): state='error'
                    if state=='paused' and (not self.paused(process) or any(not self.paused(p) for p in self.saved_children(process))): state='error'
                    if (self.work/'STOP').exists() and state!='error': state='stopping'
            except Exception:
                state = 'stopped' if self.intent.get('user_intent') == 'stop' else 'unavailable'
            paused = self.intent.get('paused_seconds',0.)
            if self.intent.get('paused_at') is not None:
                paused += max(0,time.time()-self.intent.get('paused_at',time.time()))
            recoverable=instance is not None and self.intent.get('instance')==instance
            wants_stop=self.intent.get('user_intent')=='stop'
            return dict(state=state,instance=instance,token=self.token,scope='whole_service',
                        paused_seconds=None if state=='error' or self.intent.get('paused_time_uncertain') else paused,can_pause=state=='running' and not wants_stop,
                        can_resume=(state=='paused' or state=='error' and recoverable) and not wants_stop,
                        can_stop=state in ('running','paused') or recoverable and state in ('error','stopping'),
                        error=self.intent.get('error') or ('이전 제어가 완료 전에 중단되었습니다. 재개 또는 중지를 직접 선택하세요.' if state=='error' else None))

    @staticmethod
    def paused(process):
        return process.status()=='stopped'

    def persist(self,value):
        atomic(self.path,value)
        self.intent=value

    def failed(self,intent,cause,errors=()):
        message=f'{type(cause).__name__}: {cause}'
        if errors: message+='; recovery: '+'; '.join(errors)
        try: self.persist(dict(intent,state='error',error=message,paused_time_uncertain=True))
        except Exception as error: message+=f'; journal: {error}'
        raise ControlError(message) from cause

    def descendants(self,process):
        children=process.children(recursive=True)
        if any(not self.owned(child,'train-once') for child in children):
            raise ControlError('Unrecognized descendant; control refused')
        return children

    def saved_children(self,process):
        descendants={p.pid for p in process.children(recursive=True)}
        result=[]
        for saved in self.intent.get('children',[]):
            try: child=self.process(saved['pid'])
            except Exception as error:
                if isinstance(error,(KeyError,ProcessLookupError)) or type(error).__name__=='NoSuchProcess': continue
                raise
            if not child.is_running(): continue
            if child.create_time()!=saved['created'] or child.pid not in descendants or not self.owned(child,'train-once'):
                raise ControlError('Paused child instance changed')
            result.append(child)
        return result

    @contextmanager
    def command_lock(self):
        path=self.path.with_suffix('.command.lock')
        stream=path.open('a+b',buffering=0)
        locked=False
        try:
            if path.stat().st_size==0: stream.write(b'0')
            stream.seek(0)
            try:
                if os.name=='nt':
                    import msvcrt
                    msvcrt.locking(stream.fileno(),msvcrt.LK_NBLCK,1)
                else:
                    import fcntl
                    fcntl.flock(stream.fileno(),fcntl.LOCK_EX|fcntl.LOCK_NB)
                locked=True
            except OSError:
                raise ControlError('Another control action owns the kernel command lock')
            yield
        finally:
            try:
                if locked:
                    stream.seek(0)
                    if os.name=='nt': msvcrt.locking(stream.fileno(),msvcrt.LK_UNLCK,1)
                    else: fcntl.flock(stream.fileno(),fcntl.LOCK_UN)
            finally: stream.close()

    def command(self,action,**arguments):
        with self.lock,self.command_lock():
            return self._command(action,**arguments)

    def _command(self,action,*,instance,token,request_id,confirm=False):
        with self.lock:
            if not isinstance(token,str) or not secrets.compare_digest(token,self.token):
                raise ControlError('Invalid command token')
            if not isinstance(request_id,str) or not 8 <= len(request_id) <= 100:
                raise ControlError('Invalid request identifier')
            if request_id in self.requests: raise ControlError('Duplicate command')
            status = self.status()
            if instance != status['instance'] or instance is None:
                raise ControlError('Wrong process instance')
            if action not in ('pause','resume','stop') or not status['can_'+action]:
                raise ControlError('Action not available for current state')
            if action == 'stop' and confirm is not True:
                raise ControlError('Explicit stop confirmation required')
            process,identity = self.target()
            self.requests.add(request_id)
            if len(self.requests)>10000:
                raise ControlError('Command limit reached; controller restart required')
            if action == 'pause':
                children=self.descendants(process)
                if any(self.paused(p) for p in [process,*children]):
                    raise ControlError('A target was already suspended outside this action')
                intent=dict(state='pausing',instance=identity,user_intent='pause',paused_at=time.time(),
                            paused_seconds=self.intent.get('paused_seconds',0.),
                            children=[{'pid':p.pid,'created':p.create_time()} for p in children])
                self.persist(intent)
                suspended = []
                try:
                    process.suspend()
                    suspended.append(process)
                    children=self.descendants(process)
                    intent['children']=[{'pid':p.pid,'created':p.create_time()} for p in children]
                    self.persist(intent)
                    for child in children:
                        if self.paused(child): raise ControlError('Child was suspended externally')
                        child.suspend()
                        suspended.append(child)
                    self.persist(dict(intent,state='paused'))
                except Exception as cause:
                    errors=[]
                    for item in reversed(suspended):
                        try:
                            if self.paused(item): item.resume()
                        except Exception as error: errors.append(f'{item.pid}: {error}')
                    self.failed(intent,cause,errors)
            else:
                children=self.saved_children(process)
                intent=dict(self.intent,state='resuming' if action=='resume' else 'stopping',
                            instance=identity,user_intent='run' if action=='resume' else 'stop',error=None)
                self.persist(intent)
                if action == 'stop':
                    try:
                        if not (self.work/'STOP').exists():
                            with (self.work/'STOP').open('x',encoding='utf-8') as stream:
                                stream.write(json.dumps(dict(instance=identity,requested_at=time.time())))
                                stream.flush(); os.fsync(stream.fileno())
                    except Exception as error: self.failed(intent,error)
                    errors=[]
                    for target in [*reversed(children),process]:
                        try:
                            if self.paused(target): target.resume()
                        except Exception as error: errors.append(f'{target.pid}: {error}')
                    if errors: self.failed(intent,ControlError('Stop wake-up incomplete'),errors)
                else:
                    resumed=[]
                    try:
                        for target in [*reversed(children),process]:
                            if self.paused(target):
                                target.resume(); resumed.append(target)
                        self.persist(dict(intent,state='running',paused_seconds=status['paused_seconds'] if isinstance(status['paused_seconds'],(int,float)) else self.intent.get('paused_seconds',0.),paused_at=None))
                    except Exception as cause:
                        errors=[]
                        for target in reversed(resumed):
                            try: target.suspend()
                            except Exception as error: errors.append(f'{target.pid}: {error}')
                        self.failed(intent,cause,errors)
            return self.status()
