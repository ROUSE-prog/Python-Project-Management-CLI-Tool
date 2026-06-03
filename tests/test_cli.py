import subprocess
import sys


def test_cli_help_command():
    result = subprocess.run(
        [sys.executable, "main.py", "--help"],
        capture_output=True,
        text=True,
    )

    assert result.returncode == 0
    assert "Project Management CLI Tool" in result.stdout
