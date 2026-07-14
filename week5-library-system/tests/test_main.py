import subprocess
import sys
from pathlib import Path


def test_main_can_run_as_script():
    repo_root = Path(__file__).resolve().parents[1]
    completed = subprocess.run(
        [sys.executable, str(repo_root / "library_system" / "main.py")],
        input="0\n",
        text=True,
        capture_output=True,
        cwd=repo_root,
        timeout=10,
    )

    assert completed.returncode == 0, completed.stderr + completed.stdout
