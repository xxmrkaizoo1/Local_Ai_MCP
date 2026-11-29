import subprocess
import sys
import os
from tools.filesystem import WORKSPACE

COMMANDS = {
    'python_version': [sys.executable, '--version'],
    'git_status': ['git', 'status', '--short'],
    'run_tests': [sys.executable, '-m', 'unittest', 'discover', '-v'],
}


def run_command(command: str) -> str:
    if command not in COMMANDS:
        return 'Command not allowed.'
    try:
        result = subprocess.run(COMMANDS[command], cwd=WORKSPACE,
                                capture_output=True, text=True,
                                env={k: v for k, v in os.environ.items() if k.upper() in {"PATH", "SYSTEMROOT", "WINDIR", "TEMP", "TMP", "COMSPEC", "PATHEXT", "LANG"}},
                                errors='replace', shell=False, timeout=30)
        return f'Exit code: {result.returncode}\n{result.stdout}\n{result.stderr}'[:16000]
    except (OSError, subprocess.TimeoutExpired) as exc:
        return f'Execution failed: {exc}'
