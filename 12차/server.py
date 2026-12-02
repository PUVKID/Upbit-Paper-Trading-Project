"""Loopback-only revision12 dashboard; no order or mutation endpoints."""
import argparse
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import mimetypes
from urllib.parse import unquote, urlsplit
from runtime.service import ROOT, WORK
from runtime.storage import read


def trusted_request(headers, port):
    hosts = headers.get_all('Host',[])
    origins = headers.get_all('Origin',[])
    allowed = {f'127.0.0.1:{port}',f'localhost:{port}'}
    return len(hosts) == 1 and hosts[0] in allowed and (
        not origins or len(origins) == 1 and origins[0] == 'http://'+hosts[0])


def make_server(port=8765):
    web = (ROOT/'web').resolve()
    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            if not trusted_request(self.headers,self.server.server_port):
                return self.respond(403,b'Untrusted local origin','text/plain')
            url = urlsplit(self.path)
            if url.query or url.fragment:
                return self.respond(400,b'Query not accepted','text/plain')
            if url.path == '/api/status':
                try:
                    status = read(WORK/'status.json', None)
                    if status is None:
                        status = dict(revision=12, updated_at=None, markets=[],
                                      errors=['12차 서비스가 아직 시작되지 않았습니다.'],
                                      collection={'state':'not_started'},training={'state':'not_started'},
                                      paper={'state':'not_started'})
                    stamp = status.get('updated_at')
                    age = (datetime.now(timezone.utc)-datetime.fromisoformat(stamp)).total_seconds() if stamp else None
                    status['service_age_seconds'] = age
                    status['service_stale'] = age is None or age > 30
                    for key in ('training','collection'):
                        value = read(WORK/f'{key}.json',None)
                        if value is not None:
                            status[key] = value
                    return self.respond(200,json.dumps(status,ensure_ascii=False,allow_nan=False).encode('utf-8'),'application/json')
                except (ValueError,OSError) as error:
                    return self.respond(503,json.dumps({'error':str(error)}).encode(),'application/json')
            path = unquote(url.path)
            if '\\' in path or '\x00' in path or any(s in ('.','..') or s.startswith('.') for s in path.split('/') if s):
                return self.respond(404,b'Not found','text/plain')
            target = (web/('index.html' if path == '/' else path.lstrip('/'))).resolve()
            if not target.is_relative_to(web) or not target.is_file() or target.suffix not in (
                    '.html','.js','.css','.ttf','.woff','.woff2','.png','.jpg','.svg','.txt'):
                return self.respond(404,b'Not found','text/plain')
            try:
                return self.respond(200,target.read_bytes(),mimetypes.guess_type(target.name)[0] or 'application/octet-stream')
            except OSError:
                return self.respond(503,b'Unavailable','text/plain')

        def respond(self, code, raw, mime):
            self.send_response(code)
            self.send_header('Content-Type',mime+('; charset=utf-8' if mime.startswith(('text/','application/json')) else ''))
            self.send_header('Content-Length',str(len(raw)))
            self.send_header('Cache-Control','no-store')
            self.send_header('X-Content-Type-Options','nosniff')
            self.send_header('Content-Security-Policy',"default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; connect-src 'self'; font-src 'self'; object-src 'none'; frame-ancestors 'none'")
            self.end_headers()
            self.wfile.write(raw)
        def log_message(self, *_):
            pass
    return ThreadingHTTPServer(('127.0.0.1',port),Handler)


if __name__ == '__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--port',type=int,default=8765)
    args=parser.parse_args()
    server=make_server(args.port)
    print(f'Revision12 dashboard http://127.0.0.1:{server.server_port}/',flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
