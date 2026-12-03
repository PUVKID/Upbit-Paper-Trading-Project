import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from controls import Controller, ControlError


class Process:
    def __init__(self, pid, root, command, born=12):
        self.pid, self.root, self.command, self.born = pid, root, command, born
        self.paused, self.alive, self.descendants = False, True, []
    def create_time(self): return self.born
    def cmdline(self): return ['python', '-m', 'runtime.service', self.command]
    def cwd(self): return str(self.root)
    def children(self, recursive=True): return self.descendants
    def is_running(self): return self.alive
    def suspend(self): self.paused = True
    def resume(self): self.paused = False
    def status(self): return 'stopped' if self.paused else 'running'


class ControlsTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)/'revision12'
        self.work = self.root/'work'/'runtime12'
        self.work.mkdir(parents=True)
        (self.work/'service.json').write_text(json.dumps({'pid':123}))
        (self.work/'service.lock').write_text('123')
        self.process = Process(123,self.root,'run')
        self.child = Process(124,self.root,'train-once')
        self.process.descendants = [self.child]
        self.procmap = {123:self.process,124:self.child}
        self.control = Controller(self.root,Path(self.tmp.name)/'control.json',self.procmap.__getitem__)
    def tearDown(self): self.tmp.cleanup()
    def command(self, action, ident='one', **changes):
        state = self.control.status()
        args = dict(instance=state['instance'],token=state['token'],request_id=ident.ljust(8,'_'),confirm=True)
        args.update(changes)
        return self.control.command(action,**args)
    def test_pause_resume_same_instance_and_children(self):
        before = self.control.status()['instance']
        self.command('pause')
        self.assertTrue(self.process.paused and self.child.paused)
        self.assertEqual(self.control.status()['state'],'paused')
        self.command('resume','two')
        self.assertFalse(self.process.paused or self.child.paused)
        self.assertEqual(before,self.control.status()['instance'])
    def test_bad_token_duplicate_and_pid_reuse_rejected(self):
        with self.assertRaises(ControlError): self.command('pause',token='wrong')
        self.command('pause')
        with self.assertRaises(ControlError): self.command('resume')
        self.process.born += 1
        with self.assertRaises(ControlError): self.command('resume','new')
        self.assertTrue(self.process.paused)
    def test_other_child_rejected_with_rollback(self):
        self.child.command = 'unrelated'
        with self.assertRaises(ControlError): self.command('pause')
        self.assertFalse(self.process.paused or self.child.paused)
    def test_stop_requires_confirmation_and_preserves_intent(self):
        with self.assertRaises(ControlError): self.command('stop',confirm=False)
        self.command('pause','pause')
        self.command('stop','stop')
        self.assertTrue((self.work/'STOP').exists())
        self.assertFalse(self.process.paused)
        self.process.alive = False
        self.assertEqual(self.control.status()['state'],'stopped')
        with self.assertRaises(ControlError): self.command('resume','resume')
    def test_controller_restart_does_not_resume_user_pause(self):
        self.command('pause')
        other = Controller(self.root,self.control.path,self.procmap.__getitem__)
        self.assertEqual(other.status()['state'],'paused')
        self.assertTrue(self.process.paused)

    def test_two_controllers_observe_same_user_intent(self):
        other=Controller(self.root,self.control.path,self.procmap.__getitem__)
        self.command('pause')
        self.assertEqual(other.status()['state'],'paused')

    def test_interprocess_command_lock_refuses_duplicate_control(self):
        with self.control.command_lock():
            with self.assertRaises(ControlError): self.command('pause')
        self.assertFalse(self.process.paused)

    def test_resume_failure_never_claims_running(self):
        self.command('pause')
        with patch.object(self.child,'resume',side_effect=PermissionError('denied')):
            with self.assertRaises(ControlError): self.command('resume','resume-fail')
        self.assertNotEqual(self.control.status()['state'],'running')
        self.assertTrue(self.control.status()['can_resume'])
        self.assertTrue(self.process.paused)

    def test_pause_rollback_attempts_root_after_child_failure(self):
        other=Process(125,self.root,'train-once')
        self.procmap[125]=other; self.process.descendants=[self.child,other]
        with patch.object(other,'suspend',side_effect=PermissionError('suspend denied')):
            with patch.object(self.child,'resume',side_effect=PermissionError('rollback denied')):
                with self.assertRaises(ControlError): self.command('pause')
        self.assertFalse(self.process.paused)
        self.assertNotEqual(self.control.status()['state'],'running')

    def test_pause_journal_precedes_os_suspend(self):
        with patch('controls.atomic',side_effect=KeyboardInterrupt('crash')):
            with self.assertRaises(KeyboardInterrupt): self.command('pause')
        self.assertFalse(self.process.paused or self.child.paused)

    def test_stop_intent_write_failure_does_not_strand_a_stop_file(self):
        self.command('pause')
        with patch('controls.atomic',side_effect=OSError('disk failure')):
            with self.assertRaises(OSError): self.command('stop','stop-write')
        self.assertFalse((self.work/'STOP').exists())
        self.assertEqual(self.control.status()['state'],'paused')

    def test_stale_lock_file_does_not_override_kernel_ownership(self):
        self.command('pause')
        self.control.path.with_suffix('.command.lock').write_text('dead-owner')
        self.command('resume','resume-stale')
        self.assertFalse(self.process.paused)

    def test_crash_after_root_suspend_is_visible_and_explicitly_recoverable(self):
        from controls import atomic as original
        calls=[]
        def interrupted(path,value):
            calls.append(1)
            if len(calls)==2: raise KeyboardInterrupt('process interrupted')
            return original(path,value)
        with patch('controls.atomic',side_effect=interrupted):
            with self.assertRaises(KeyboardInterrupt): self.command('pause')
        other=Controller(self.root,self.control.path,self.procmap.__getitem__)
        self.assertEqual(other.status()['state'],'error')
        self.assertIsNone(other.status()['paused_seconds'])
        self.assertTrue(other.status()['can_resume'])
        self.assertTrue(self.process.paused)
        self.command('resume','explicit-recover')
        self.assertFalse(self.process.paused)
