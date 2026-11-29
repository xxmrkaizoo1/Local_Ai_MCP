from pathlib import Path

WORKSPACE = (Path(__file__).resolve().parent.parent / 'workspace').resolve()
WORKSPACE.mkdir(exist_ok=True)
ALLOWED = {'.py', '.txt', '.md', '.html', '.css', '.js', '.json', '.php', '.dart', '.sql'}


def safe_path(path: str) -> Path:
    target = (WORKSPACE / path).resolve()
    if not target.is_relative_to(WORKSPACE) or target.suffix.lower() not in ALLOWED:
        raise ValueError('Path or file type not allowed')
    if any(p.startswith('.') or p in {'vendor', 'node_modules', '__pycache__'} for p in target.relative_to(WORKSPACE).parts):
        raise ValueError('Protected path')
    return target


def list_files() -> str:
    files = []
    for p in WORKSPACE.rglob('*'):
        if p.is_file():
            try:
                safe_path(str(p.relative_to(WORKSPACE)))
            except ValueError:
                continue
            files.append(str(p.relative_to(WORKSPACE)))
            if len(files) >= 200:
                break
    return '\n'.join(files) or 'Workspace is empty.'


def read_file(path: str) -> str:
    target = safe_path(path)
    if target.stat().st_size > 100_000:
        raise ValueError('File too large')
    return target.read_text(encoding='utf-8')


def write_file(path: str, content: str) -> str:
    target = safe_path(path)
    if len(content.encode('utf-8')) > 100_000:
        raise ValueError('Content too large')
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding='utf-8')
    return f'Saved: {path}'
