import http.client
import json
from pathlib import Path
import tempfile
import threading
import unittest
from gateway import make_server, Estimate


class GatewayTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.source = Path(self.tmp.name)/'source'
        (self.source/'work/runtime12').mkdir(parents=True)
        (self.source/'web').mkdir()
        (self.source/'web/index.html').write_text('<html><head></head><body>test</body></html>')
        self.server = make_server(0,self.source,Path(self.tmp.name)/'control.json')
        self.thread = threading.Thread(target=self.server.serve_forever,daemon=True)
        self.thread.start()
    def tearDown(self):
        self.server.shutdown(); self.server.server_close(); self.thread.join(); self.tmp.cleanup()
    def request(self, method, path, body=None, origin=None, host=None):
        con=http.client.HTTPConnection('127.0.0.1',self.server.server_port,timeout=3)
        headers={'Host':host or f'127.0.0.1:{self.server.server_port}'}
        if origin: headers['Origin']=origin
        if body is not None: headers['Content-Type']='application/json'
        con.request(method,path,body=json.dumps(body) if body is not None else None,headers=headers)
        response=con.getresponse(); result=(response.status,response.read()); con.close(); return result
    def test_same_address_serves_overlay(self):
        status,raw=self.request('GET','/')
        self.assertEqual(status,200)
        self.assertIn(b'operations.js',raw)
    def test_control_rejects_origin_token_and_wrong_instance(self):
        self.assertEqual(self.request('POST','/api/control',{},origin='https://evil.test')[0],403)
        self.assertEqual(self.request('POST','/api/control',{})[0],403)
        origin=f'http://127.0.0.1:{self.server.server_port}'
        body={'action':'pause','instance':'foreign','token':'bad','request_id':'12345678'}
        self.assertEqual(self.request('POST','/api/control',body,origin=origin)[0],409)
    def test_host_and_private_paths_rejected(self):
        self.assertEqual(self.request('GET','/',host='evil.test')[0],403)
        self.assertEqual(self.request('GET','/../controls.py')[0],404)
        self.assertEqual(self.request('GET','/work/control.json')[0],404)


class EstimateTests(unittest.TestCase):
    def test_requires_advancing_observations_and_discards_paused_eta(self):
        estimate=Estimate()
        self.assertIsNone(estimate.observe('run',0,4,100,'training')['eta_seconds'])
        self.assertIsNone(estimate.observe('run',1,4,110,'training')['eta_seconds'])
        got=estimate.observe('run',2,4,120,'training')
        self.assertAlmostEqual(got['eta_seconds'],20)
        self.assertIsNone(estimate.observe('run',2,4,500,'paused')['eta_seconds'])
        self.assertIsNone(estimate.observe('run',3,4,510,'training')['eta_seconds'])
    def test_infinite_or_waiting_never_gets_eta(self):
        estimate=Estimate()
        for state in ['waiting_new_data','stopped','error','ready']:
            self.assertIsNone(estimate.observe('run',1,4,100,state)['estimated_end'])

    def test_eta_counts_down_and_overdue_is_unknown_not_zero(self):
        estimate=Estimate()
        for now,done in [(100,0),(110,1),(120,2)]: estimate.observe('run',done,4,now,'training')
        self.assertAlmostEqual(estimate.observe('run',2,4,130,'training')['eta_seconds'],10)
        self.assertIsNone(estimate.observe('run',2,4,150,'training')['estimated_end'])
