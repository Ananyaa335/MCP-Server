# City Events and Places MCP Server

This FastMCP server exposes the sample FastAPI service in the `API` folder as
two MCP tools:

- `get_city_events(city)` returns sample events and shows.
- `get_city_restaurants_and_cafes(city)` returns sample restaurant and cafe
  listings.

The API's static data is illustrative and is not live-verified.

## Setup and run

In one PowerShell terminal, start the API:

```powershell
cd ..\API
.\.venv\Scripts\Activate.ps1
uvicorn main:app --reload
```

In a second terminal, set up and run the MCP server:

```powershell
cd ..\MCP-Server
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python main.py
```

The MCP server uses stdio by default, as expected by MCP clients. Keep it
running and configure the MCP client to launch `python main.py` from this
folder. The API must also be running.

If the API is listening at a different address, set `CITY_API_BASE_URL` before
launching the MCP server. For example:

```powershell
$env:CITY_API_BASE_URL = "http://127.0.0.1:8001"
python main.py
```

Pondicherry/Puducherry and Bangalore/Bengaluru aliases are handled by the API.
