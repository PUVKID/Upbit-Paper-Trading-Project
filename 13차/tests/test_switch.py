from pathlib import Path
from types import SimpleNamespace
import unittest
from unittest.mock import Mock,patch
import switch_dashboard as switch


class SwitchTests(unittest.TestCase):
    def test_launch_failure_still_restores_original_reader(self):
        reader=Mock(); reader.cmdline.return_value=['python','server.py','--port','8765']
        with patch.object(switch,'launch_gateway',side_effect=OSError('launch denied')):
            with patch.object(switch,'restore_reader') as restore:
                with self.assertRaises(RuntimeError): switch.apply_switch(reader,None,{})
                restore.assert_called_once()
    def test_foreign_listener_cannot_satisfy_readiness(self):
        root=Mock(pid=101); root.is_running.return_value=True; root.create_time.return_value=10
        root.cmdline.return_value=['python','gateway.py','--port','8765']; root.cwd.return_value=str(switch.HERE)
        root.children.return_value=[]
        connection=SimpleNamespace(status='LISTEN',laddr=SimpleNamespace(ip='127.0.0.1',port=8765),pid=202)
        with patch('switch_dashboard.psutil.net_connections',return_value=[connection]):
            with self.assertRaises(RuntimeError): switch.listener(root,'gateway.py',switch.HERE)
