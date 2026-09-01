import os
import subprocess
import sys
import unittest

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


class TestMainEntrypoint(unittest.TestCase):
    def test_module_can_run_as_script(self):
        result = subprocess.run(
            [sys.executable, os.path.join(PROJECT_ROOT, "finance_tracker", "main.py")],
            cwd=PROJECT_ROOT,
            input="10\n",
            text=True,
            capture_output=True,
            timeout=10,
        )
        self.assertEqual(result.returncode, 0, msg=result.stderr)
        self.assertIn("Expense Tracker", result.stdout)


if __name__ == "__main__":
    unittest.main()
