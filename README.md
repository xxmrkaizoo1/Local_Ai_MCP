# Local AI MCP

Windows PowerShell, from this folder:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Edit .env with your Groq key from https://console.groq.com/keys. Never commit it. Run `python -u agent.py`. If you already have the working MCP v2 environment, reuse it.

Try: Create hello.py that prints Hello World. Then create a calculator and unittest tests and run the tests. Files go inside workspace/. Approve writes and test/command runs only after reviewing the displayed arguments. Type exit to quit.

The controller discovers MCP tools, supplies schemas to Groq, runs requested tools and returns results, up to 12 rounds per task. Commands are restricted to Python version, git status and unittest. Tests execute actual Python code with your OS permissions; workspace is not a sandbox. Use a disposable workspace and never include secrets. File contents and tool results are sent to Groq when used. No Ollama required.

MCP v2 input_schema is supported, with inputSchema fallback. Syntax and local helper tests only; live MCP/Groq not verified.
