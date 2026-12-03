import tempfile
from pathlib import Path
import unittest
from unittest.mock import Mock, patch

from runtime.service import Service
from runtime.storage import read


class RecoveryTests(unittest.TestCase):
    def test_read_retries_temporary_sharing_failure(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory)/'state.json'
            path.write_text('{}')
            with patch.object(Path, 'read_text', side_effect=[PermissionError('sharing'), '{"ok":true}']) as reader:
                with patch('runtime.storage.time.sleep'):
                    self.assertEqual(read(path), {'ok': True})
            self.assertEqual(reader.call_count, 2)

    def test_permanent_failure_is_not_replaced_with_empty_state(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory)/'state.json'
            path.write_text('{}')
            with patch.object(Path, 'read_text', side_effect=PermissionError('denied')) as reader:
                with patch('runtime.storage.time.sleep'):
                    with self.assertRaises(PermissionError):
                        read(path, {})
            self.assertEqual(reader.call_count, 5)

    def test_error_reporting_failure_does_not_kill_worker(self):
        with tempfile.TemporaryDirectory() as directory:
            with patch('runtime.service.WORK', Path(directory)):
                service = Service()
                with patch.object(service, 'publish', side_effect=PermissionError('sharing')):
                    service.error('training', PermissionError('sharing'))
                self.assertIn('training', service.errors)
                self.assertIn('status', service.errors)

    def test_successful_publish_clears_reporting_error(self):
        with tempfile.TemporaryDirectory() as directory:
            with patch('runtime.service.WORK', Path(directory)):
                service = Service()
                service.errors['status'] = 'old sharing failure'
                service.publish()
                self.assertNotIn('status', service.errors)
                self.assertEqual(read(Path(directory)/'status.json')['errors'], [])

    def test_busy_study_does_not_clear_training_error(self):
        with tempfile.TemporaryDirectory() as directory:
            with patch('runtime.service.WORK', Path(directory)):
                service = Service()
                service.collection['rows'] = 30000
                service.errors['training'] = 'previous failure'
                service.stop = Mock()
                service.stop.is_set.side_effect = [False, True]
                child = Mock(returncode=2)
                child.poll.return_value = 2
                with patch('runtime.service.subprocess.Popen', return_value=child):
                    with patch.object(service, 'publish'):
                        service.train()
                self.assertIn('training', service.errors)
