# City Events and Places MCP Client

This client uses FastMCP's Python `Client` and `StdioTransport` to launch and
connect to the server in `MCP-Server`. It lists the available tools, then calls
the events tool for Chennai and the restaurants/cafes tool for Bangalore by
default.

The MCP server process is started by the client over stdio; do not start a
separate copy of `MCP-Server/main.py` for this client. The FastAPI service used
by the MCP server must be running separately (normally at
`http://127.0.0.1:8000`).

## Setup and run

The server's virtual environment must already be set up, with its requirements
installed. Set up the client environment and run:

```powershell
cd ..\MCP-Client
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python main.py
```

Choose different cities with:

```powershell
python main.py --city Pondicherry --places-city Chennai
```

If the API uses a non-default address, set `CITY_API_BASE_URL` before running
the client; the client passes that setting to its server subprocess:

```powershell
$env:CITY_API_BASE_URL = "http://127.0.0.1:8001"
python main.py
```
