from mcp.server import MCPServer
from tools.filesystem import list_files, read_file, write_file
from tools.terminal import run_command
from tools.testing import run_tests
from tools.debugging import check_errors
from rules import coding, security, planning
from rules.creativity import creativity_rules


mcp = MCPServer('LocalEngineeringMCP')

@mcp.tool()
def execution_rules() -> str:
    """Retrieve planning, coding and security instructions."""
    return '\n\n'.join([
        planning.RULES,
        coding.RULES, 
        security.RULES,
        creativity_rules()
        
        ])

@mcp.tool()
def list_project_files() -> str:
    """List supported files inside the workspace."""
    return list_files()

@mcp.tool()
def read_project_file(path: str) -> str:
    """Read a supported workspace file."""
    return read_file(path)

@mcp.tool()
def write_project_file(path: str, content: str) -> str:
    """Write a workspace file after approval from the agent controller."""
    return write_file(path, content)

@mcp.tool()
def execute_command(command: str) -> str:
    """Run an approved command: python_version, git_status or run_tests."""
    return run_command(command)

@mcp.tool()
def test_project() -> str:
    """Run Python unittest discovery after user approval."""
    return run_tests()

@mcp.tool()
def check_project_errors(path: str) -> str:
    """Check a Python file for syntax errors without executing it."""
    return check_errors(path)

if __name__ == '__main__':
    mcp.run()
