import ast
from tools.filesystem import read_file


def check_errors(path: str) -> str:
    """Check Python syntax without executing the file."""
    if not path.lower().endswith('.py'):
        return 'Only Python syntax checking is supported.'
    try:
        ast.parse(read_file(path), filename=path)
        return f'No Python syntax errors: {path}'
    except SyntaxError as exc:
        return f'Syntax error at line {exc.lineno}: {exc.msg}'
