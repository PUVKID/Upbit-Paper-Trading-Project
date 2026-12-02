"""Same-address dashboard overlay; does not start or rewrite research workers."""
import argparse
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import math
import mimetypes
import os
from pathlib import Path
import statistics
import threading
import time
from urllib.parse import unquote,urlsplit

from controls import Controller, ControlError, read

HERE=Path(__file__).resolve().parent


class Estimate:
    def __init__(self):
        self.samples=[]
        self.key=None
    def observe(self,key,done,total,now,state):
        result=dict(eta_seconds=None,eta_low_seconds=None,eta_high_seconds=None,estimated_end=None,rate=None)
        valid=all(isinstance(v,(int,float)) and not isinstance(v,bool) and math.isfinite(v) for v in (done,total))
        if key!=self.key:
            self.samples=[]; self.key=key
        if state not in ('training','collecting') or not valid or total<=0 or not 0<=done<total:
            self.samples=[]
            return result
        if self.samples and done < self.samples[-1][1]: self.samples=[]
        if not self.samples or done>self.samples[-1][1]: self.samples.append((now,done))
        self.samples=self.samples[-8:]
        if len(self.samples)<3: return result
        rates=[(b[1]-a[1])/(b[0]-a[0]) for a,b in zip(self.samples,self.samples[1:]) if b[0]>a[0]]
        if len(rates)<2 or min(rates)<=0: return result
        rate=statistics.median(rates)
        remaining=total-done
        anchor=self.samples[-1][0]
        end=anchor+remaining/rate
        if end<=now: return result
        result.update(eta_seconds=end-now,eta_low_seconds=max(0,anchor+remaining/max(rates)-now),
                      eta_high_seconds=max(0,anchor+remaining/min(rates)-now),
                      rate=rate,estimated_end=datetime.fromtimestamp(end,timezone.utc).isoformat())
        return result


def trusted(headers,port,mutation=False):
    hosts=headers.get_all('Host',[]); origins=headers.get_all('Origin',[])
    allowed={f'127.0.0.1:{port}',f'localhost:{port}'}
    if len(hosts)!=1 or hosts[0] not in allowed: return False
    if mutation: return origins==['http://'+hosts[0]]
    return not origins or origins==['http://'+hosts[0]]


def make_server(port=8765,source=None,state_path=None):
    source=Path(source or HERE.parent/'12차').resolve()
    work=source/'work'/'runtime12'
    web=(source/'web').resolve()
    controller=Controller(source,state_path or HERE/'work'/'control.json')
    estimates={'training':Estimate(),'collection':Estimate()}
    observation_lock=threading.Lock()

    def operations():
        with observation_lock:
            now=time.time()
            control=controller.status()
            progress={}
            for key in estimates:
                item=read(work/f'{key}.json',{})
                state=item.get('state','not_started')
                if control['state'] in ('paused','stopping','stopped','changed','unavailable'):
                    state=control['state']
                done=item.get('step') if key=='training' else item.get('goal_rows',item.get('rows'))
                total=item.get('total_steps') if key=='training' else item.get('target_rows')
                stamp=item.get('updated_at')
                age=now-datetime.fromisoformat(stamp).timestamp() if stamp else None
                estimate_state=state if age is not None and 0<=age<30 else 'stale'
                eta=estimates[key].observe(item.get('run','initial'),done,total,now,estimate_state)
                reason=item.get('reason')
                if state=='waiting_new_data': reason='새 평가 자료 대기 · 이전 시험 구간은 학습에 재사용하지 않습니다.'
                if key=='collection' and item.get('state')=='ready': reason='초기 목표 달성 후에도 최신 자료는 계속 누적합니다. 전체 수집 종료 시점은 정하지 않았습니다.'
                progress[key]=dict(state=state,done=done,total=total,unit='후보' if key=='training' else '행',
                                   accumulated_rows=item.get('rows') if key=='collection' else None,
                                   reason=reason,observed_at=stamp,**eta)
            size=sum(path.stat().st_size for path in (work/'data').glob('KRW-*.json'))
            return dict(control=control,progress=progress,data_bytes=size,gateway=dict(pid=os.getpid()),
                        checkpoint=dict(state='staged',new_fits=None,reused_fits=None,
                                        note='별도 시험용 복구 도구 · 현재 12차 학습에는 미적용'),
                        observed_at=datetime.now(timezone.utc).isoformat())

    class Handler(BaseHTTPRequestHandler):
        def respond(self,code,value,mime='application/json'):
            raw=value if isinstance(value,bytes) else json.dumps(value,ensure_ascii=False,allow_nan=False).encode('utf-8')
            self.send_response(code)
            self.send_header('Content-Type',mime+('; charset=utf-8' if mime.startswith(('text/','application/json')) else ''))
            self.send_header('Content-Length',str(len(raw)))
            self.send_header('Cache-Control','no-store')
            self.send_header('X-Content-Type-Options','nosniff')
            self.send_header('Content-Security-Policy',"default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; connect-src 'self'; font-src 'self'; object-src 'none'; frame-ancestors 'none'")
            self.end_headers(); self.wfile.write(raw)
        def do_GET(self):
            if not trusted(self.headers,self.server.server_port): return self.respond(403,{'error':'Untrusted origin'})
            url=urlsplit(self.path)
            if url.query or url.fragment: return self.respond(400,{'error':'Query not accepted'})
            try:
                if url.path=='/api/operations': return self.respond(200,operations())
                if url.path=='/api/status':
                    value=read(work/'status.json',dict(revision=12,updated_at=None,markets=[],errors=['서비스 상태 없음']))
                    for key in ('training','collection'):
                        value[key]=read(work/f'{key}.json',{})
                    stamp=value.get('updated_at')
                    age=time.time()-datetime.fromisoformat(stamp).timestamp() if stamp else None
                    value.update(service_age_seconds=age,service_stale=age is None or age>30,dashboard_revision=13)
                    controlled=controller.status()['state']
                    if controlled in ('paused','stopping','stopped'):
                        for key in ('paper','training','collection'):
                            value.setdefault(key,{})['state']=controlled
                    return self.respond(200,value)
                path=unquote(url.path)
                if '\\' in path or '\x00' in path or any(x in ('.','..') or x.startswith('.') for x in path.split('/') if x):
                    return self.respond(404,{'error':'Not found'})
                if path in ('/operations.js','/operations.css'):
                    target=HERE/'web'/path.lstrip('/')
                else:
                    target=(web/('index.html' if path=='/' else path.lstrip('/'))).resolve()
                    if not target.is_relative_to(web): return self.respond(404,{'error':'Not found'})
                if target.suffix not in ('.html','.js','.css','.ttf','.woff','.woff2','.png','.jpg','.svg','.txt') or not target.is_file():
                    return self.respond(404,{'error':'Not found'})
                raw=target.read_bytes()
                if path=='/':
                    raw=raw.replace(b'</head>',b'<link rel="stylesheet" href="/operations.css"><script src="/operations.js" defer></script></head>')
                return self.respond(200,raw,mimetypes.guess_type(target.name)[0] or 'application/octet-stream')
            except Exception as error:
                return self.respond(503,{'error':str(error)})
        def do_POST(self):
            if self.path!='/api/control': return self.respond(404,{'error':'Not found'})
            if not trusted(self.headers,self.server.server_port,True): return self.respond(403,{'error':'Same-origin command required'})
            if self.headers.get('Content-Type')!='application/json' or self.headers.get('Transfer-Encoding'):
                return self.respond(400,{'error':'JSON body required'})
            try:
                lengths=self.headers.get_all('Content-Length',[])
                if len(lengths)!=1 or not 0<int(lengths[0])<=4096: raise ValueError('Invalid body size')
                self.connection.settimeout(3)
                value=json.loads(self.rfile.read(int(lengths[0])))
                if not isinstance(value,dict) or set(value)-{'action','instance','token','request_id','confirm'}:
                    raise ValueError('Invalid command fields')
                result=controller.command(**value)
                return self.respond(200,dict(ok=True,control=result))
            except ControlError as error: return self.respond(409,{'error':str(error)})
            except (ValueError,TypeError) as error: return self.respond(400,{'error':str(error)})
            except Exception as error: return self.respond(500,{'error':str(error)})
        def log_message(self,*_): pass
    server=ThreadingHTTPServer(('127.0.0.1',port),Handler)
    server.controller=controller
    return server


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--port',type=int,default=8765)
    parser.add_argument('--source',type=Path,default=HERE.parent/'12차')
    args=parser.parse_args()
    with make_server(args.port,args.source) as server:
        print(f'Operations dashboard http://127.0.0.1:{server.server_port}/',flush=True)
        server.serve_forever()
