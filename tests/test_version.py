import importlib.util
from pathlib import Path
import unittest

spec = importlib.util.spec_from_file_location('set_version', Path(__file__).resolve().parents[1] / 'widget-experiment/set_version.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

class VersionTests(unittest.TestCase):
    def test_version(self):
        result = module.set_version("versionInfo:\n  versionCode: '650480'\n  versionName: 6.5\n", 650481, 'slg-1')
        self.assertIn("versionCode: '650481'", result)
        self.assertIn("versionName: 'slg-1'", result)
    def test_reject_old(self):
        with self.assertRaises(ValueError):
            module.set_version('', 650480, 'ok')
    def test_reject_missing_or_duplicate(self):
        with self.assertRaises(ValueError):
            module.set_version('versionCode: 1\n', 650481, 'ok')
    def test_reject_injection(self):
        with self.assertRaises(ValueError):
            module.set_version('', 650481, "a\nkey: value")

if __name__ == '__main__':
    unittest.main()
