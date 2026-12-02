import tempfile
from pathlib import Path
import unittest
from runtime.storage import atomic, read


class StorageTests(unittest.TestCase):
    def test_roundtrip(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d)/'state.json'
            atomic(p, {'cash':42})
            self.assertEqual(read(p), {'cash':42})

    def test_invalid_json_does_not_overwrite(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d)/'state.json'
            atomic(p, {'cash':42})
            with self.assertRaises(ValueError):
                atomic(p, {'cash':float('nan')})
            self.assertEqual(read(p), {'cash':42})

    def test_corrupt_state_fails_loudly(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d)/'state.json'
            p.write_text('broken')
            with self.assertRaises(ValueError):
                read(p, {})
