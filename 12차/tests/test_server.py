import json
import threading
import unittest
from urllib.request import urlopen, Request
from urllib.error import HTTPError
from server import make_server


class ServerTests(unittest.TestCase):
    def setUp(self):
        self.server=make_server(0)
        self.thread=threading.Thread(target=self.server.serve_forever,daemon=True)
        self.thread.start()
        self.base=f'http://127.0.0.1:{self.server.server_port}'

    def tearDown(self):
        self.server.shutdown()
        self.server.server_close()
        self.thread.join()

    def test_status_is_revision12(self):
        with urlopen(self.base+'/api/status') as response:
            body=json.load(response)
        self.assertEqual(body['revision'],12)
        self.assertIn('service_stale',body)

    def test_no_mutations(self):
        with self.assertRaises(HTTPError) as e:
            urlopen(Request(self.base+'/api/orders',data=b'{}',method='POST'))
        self.assertEqual(e.exception.code,501)

    def test_private_files_unreachable(self):
        for path in ('/../server.py','/%2e%2e/server.py','/work/runtime12/account.json','/.git/config'):
            with self.assertRaises(HTTPError) as e:
                urlopen(self.base+path)
            self.assertEqual(e.exception.code,404)
