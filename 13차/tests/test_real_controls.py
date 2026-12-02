from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time
import unittest
import uuid

from controls import Controller


class RealProcessTests(unittest.TestCase):
    def test_kernel_lock_releases_on_owner_process_exit(self):
        with tempfile.TemporaryDirectory() as directory:
            code=("import os,sys; from pathlib import Path; from controls import Controller; "
                  "c=Controller(Path(sys.argv[1]),Path(sys.argv[1])/'control.json'); "
                  "guard=c.command_lock(); guard.__enter__(); os._exit(9)")
            child=subprocess.run([sys.executable,'-B','-X','utf8','-c',code,directory],cwd=Path(__file__).parents[1],timeout=8)
            self.assertEqual(child.returncode,9)
            control=Controller(Path(directory),Path(directory)/'control.json')
            with control.command_lock():
                self.assertTrue(control.path.with_suffix('.command.lock').exists())

    def test_separate_counter_pause_resume_stop_and_no_auto_resume(self):
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory)
            (root/'runtime').mkdir()
            (root/'runtime/__init__.py').write_text('')
            shutil.copyfile(Path(__file__).with_name('fixture_service.py'),root/'runtime/service.py')
            worker=subprocess.Popen([sys.executable,'-m','runtime.service','run'],cwd=root,
                                    stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
            try:
                work=root/'work/runtime12'
                deadline=time.time()+8
                while not (work/'counter.txt').exists() and time.time()<deadline: time.sleep(.05)
                self.assertTrue((work/'counter.txt').exists())
                control=Controller(root,root/'controller.json')
                def command(action):
                    state=control.status()
                    return control.command(action,instance=state['instance'],token=state['token'],
                                           request_id=uuid.uuid4().hex,confirm=True)
                command('pause')
                first=(work/'counter.txt').read_text(); time.sleep(.35)
                self.assertEqual(first,(work/'counter.txt').read_text())
                reloaded=Controller(root,root/'controller.json')
                self.assertEqual(reloaded.status()['state'],'paused')
                command('resume'); time.sleep(.35)
                self.assertGreater(int((work/'counter.txt').read_text()),int(first))
                command('stop'); self.assertEqual(worker.wait(timeout=8),0)
                self.assertEqual(control.status()['state'],'stopped')
                self.assertTrue((work/'STOP').exists())
            finally:
                if worker.poll() is None:
                    import psutil
                    owned=psutil.Process(worker.pid)
                    if Path(owned.cwd()).resolve()==root.resolve():
                        owned.resume(); worker.terminate(); worker.wait(timeout=5)
