RULES = '''CODING RULES
- Inspect existing files before making changes.
- Prefer simple, maintainable code and existing project conventions.
- Make minimal changes and preserve unrelated functionality.
- Write tests for important behavior.
- Never claim a file was changed without a successful tool result.

    TOOL EXECUTION RULES:

    - Always generate valid JSON tool arguments.
    - Escape special characters correctly.
    - Never truncate tool arguments.
    - Create one file at a time.
    - Split large projects into smaller files.
    - Separate HTML, CSS and JavaScript.
    - Verify each tool execution result.
    - Retry failed operations when appropriate.
'''
