"""Replace only our old read-only HTTP server, never the paper worker."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import time
from urllib.request import urlopen
import psutil

from controls import atomic,read

HERE=Path(__file__).resolve().parent
SOURCE=HERE.parent/'12차'


def inspect_reader(port):
    listeners=[c for c in psutil.net_connections(kind='tcp') if c.status=='LISTEN' and c.laddr.port==port]
    if len(listeners)!=1 or listeners[0].laddr.ip!='127.0.0.1':
        raise RuntimeError('Expected one owned loopback listener')
    reader=psutil.Process(listeners[0].pid)
    if Path(reader.cwd()).resolve()!=SOURCE.resolve() or reader.cmdline()[-3:]!=['server.py','--port',str(port)]:
        raise RuntimeError('Not the original read-only dashboard; no process was changed')
    return reader


def fingerprints():
    return {str(p.relative_to(SOURCE)):hashlib.sha256(p.read_bytes()).hexdigest()
            for p in [SOURCE/'server.py',*(SOURCE/'runtime').glob('*.py')]}


def listener(process,script,cwd,port=8765):
    if not process.is_running() or Path(process.cwd()).resolve()!=Path(cwd).resolve() or process.cmdline()[-3:]!=[script,'--port',str(port)]:
        raise RuntimeError('New server root identity mismatch')
    group={p.pid for p in [process,*process.children(recursive=True)]}
    entries=[c for c in psutil.net_connections(kind='tcp') if c.status=='LISTEN' and c.laddr.port==port]
    if len(entries)!=1 or entries[0].laddr.ip!='127.0.0.1' or entries[0].pid not in group:
        raise RuntimeError('Readiness listener is not owned by the new server')
    owner=psutil.Process(entries[0].pid)
    if Path(owner.cwd()).resolve()!=Path(cwd).resolve() or owner.cmdline()[-3:]!=[script,'--port',str(port)] or owner.create_time()<process.create_time():
        raise RuntimeError('Listener process instance mismatch')
    return dict(pid=owner.pid,created=owner.create_time())


def ready(process,script,cwd,path):
    deadline=time.time()+10
    last=None
    while time.time()<deadline:
        try:
            before=listener(process,script,cwd)
            with urlopen('http://127.0.0.1:8765'+path,timeout=1) as response: value=json.load(response)
            after=listener(process,script,cwd)
            if before!=after: raise RuntimeError('Listener changed during readiness request')
            if script=='gateway.py' and value.get('gateway',{}).get('pid')!=after['pid']:
                raise RuntimeError('HTTP gateway identity does not match its listener')
            return value,after
        except Exception as error:
            last=error; time.sleep(.1)
    raise RuntimeError(f'Owned server readiness failed: {last}')


def launch_gateway():
    with (HERE/'work/gateway-live.stdout.log').open('ab') as out:
        with (HERE/'work/gateway-live.stderr.log').open('ab') as error:
            return subprocess.Popen([sys.executable,'-B','-X','utf8','gateway.py','--port','8765'],cwd=HERE,
                                    stdout=out,stderr=error,creationflags=getattr(subprocess,'CREATE_NO_WINDOW',0))


def restore_reader(original,reader):
    if reader.is_running():
        ready(reader,'server.py',SOURCE,'/api/status')
        return
    existing=[c for c in psutil.net_connections(kind='tcp') if c.status=='LISTEN' and c.laddr.port==8765]
    if existing: raise RuntimeError('Foreign listener blocks rollback; no process was terminated')
    restored=subprocess.Popen(original,cwd=SOURCE,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,
                              creationflags=getattr(subprocess,'CREATE_NO_WINDOW',0))
    ready(psutil.Process(restored.pid),'server.py',SOURCE,'/api/status')


def apply_switch(reader,worker,before):
    original=reader.cmdline()
    new=None; new_created=None
    try:
        reader.terminate(); reader.wait(timeout=8)
        new=launch_gateway()
        root=psutil.Process(new.pid); new_created=root.create_time()
        result,owner=ready(root,'gateway.py',HERE,'/api/operations')
        if worker.create_time()!=before['worker_created'] or not worker.is_running() or fingerprints()!=before['source_sha256']:
            raise RuntimeError('Research identity/source changed during dashboard replacement')
        if listener(root,'gateway.py',HERE)!=owner: raise RuntimeError('Final listener ownership changed')
        report=dict(before,gateway_pid=owner['pid'],gateway_created=owner['created'],
                    worker_unchanged=True,source_unchanged=True,control_state=result['control']['state'])
        atomic(HERE/'work/dashboard_switch_after.json',report)
        return report
    except Exception as cause:
        errors=[]
        if new is not None:
            try:
                root=psutil.Process(new.pid)
                if new_created is not None and root.create_time()==new_created:
                    for process in [*reversed(root.children(recursive=True)),root]:
                        if Path(process.cwd()).resolve()!=HERE.resolve() or process.cmdline()[-3:]!=['gateway.py','--port','8765']:
                            raise RuntimeError('Unrecognized new-server descendant; cleanup refused')
                        process.terminate(); process.wait(timeout=5)
            except psutil.NoSuchProcess: pass
            except Exception as error: errors.append(str(error))
        try: restore_reader(original,reader)
        except Exception as error: errors.append('rollback: '+str(error))
        raise RuntimeError(f'Dashboard switch failed: {cause}; '+('; '.join(errors) or 'original reader readiness verified')) from cause


if __name__=='__main__':
    parser=argparse.ArgumentParser(); parser.add_argument('--apply',action='store_true'); args=parser.parse_args()
    reader=inspect_reader(8765)
    worker_pid=read(SOURCE/'work/runtime12/service.json')['pid']
    worker=psutil.Process(worker_pid)
    before=dict(reader_pid=reader.pid,reader_created=reader.create_time(),worker_pid=worker_pid,
                worker_created=worker.create_time(),source_sha256=fingerprints())
    if not args.apply:
        print(json.dumps(before,ensure_ascii=False)); raise SystemExit(0)
    atomic(HERE/'work/dashboard_switch_before.json',before)
    report=apply_switch(reader,worker,before)
    print(json.dumps({k:report[k] for k in ('gateway_pid','worker_pid','worker_unchanged','source_unchanged')}))
