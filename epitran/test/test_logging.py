import subprocess
import sys
import unittest


class TestLogging(unittest.TestCase):
    def test_import_does_not_configure_root_logger(self):
        # Run in a fresh interpreter so that earlier imports cannot interfere.
        code = (
            "import logging, epitran\n"
            "root = logging.getLogger()\n"
            "assert not root.handlers, root.handlers\n"
            "assert root.level == logging.WARNING, root.level\n"
            "epitran.Epitran('fra-Latn').transliterate('mère')\n"
            "assert not root.handlers, root.handlers\n"
        )
        result = subprocess.run([sys.executable, '-c', code],
                                check=False, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_user_can_enable_debug_logging(self):
        import logging

        import epitran
        epi = epitran.Epitran('fra-Latn')
        with self.assertLogs('epitran', level=logging.DEBUG) as cm:
            epi.transliterate('mère')
        self.assertTrue(any('after norm' in line for line in cm.output))
