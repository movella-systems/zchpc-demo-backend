# ZCHPC Demo Backend (FastAPI)

A standalone FastAPI service, for testing the **backend** side of ZCHPC Apps in
isolation.

## Deploy on ZCHPC (Apps → From Git repo)

| Field | Value |
|-------|-------|
| Repository URL | this repo's URL |
| Branch | `main` |
| Base image | `python:3.12-slim` |
| Build command | `pip install -r requirements.txt` |
| Start command | `uvicorn main:app --host 0.0.0.0 --port 8000` |
| Container port | `8000` |

## How to test it

Open the app URL. You should get JSON:

- `/` → `{"service": "ZCHPC demo backend", "status": "ok", ...}`
- `/api/health` → `{"status": "ok"}`
- `/api/hello` → a greeting
- `/api/time` → the server time

CORS is open, so the separate **frontend** demo app can call this backend's URL.
