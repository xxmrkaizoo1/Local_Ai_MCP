from tools.terminal import run_command


def run_tests() -> str:
    """Discover and run Python unittest tests in the workspace."""
    return run_command('run_tests')
