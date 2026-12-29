# City Events and Places API

This FastAPI sample serves illustrative, static listings for Chennai,
Pondicherry, and Bangalore. The events, dates, venues, ratings, and businesses
are mock data; verify current details before relying on them.

## Run locally

```powershell
cd API
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn main:app --reload
```

Open `http://127.0.0.1:8000/docs` to try the endpoints.

## Endpoints

- `GET /api/events?city=Chennai` returns events and shows for a city.
- `GET /api/places?city=Bangalore` returns restaurant and cafe sample listings.

City names are case-insensitive. `Bengaluru` is accepted as `Bangalore`, and
`Puducherry` is accepted as `Pondicherry`. Unsupported city names return HTTP
404.
