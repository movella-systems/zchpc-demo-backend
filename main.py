"""ZCHPC demo BACKEND — FastAPI only.

Deploy this on its own via ZCHPC Apps to test the backend path in isolation.
CORS is open so the separate frontend app can call it cross-origin.
"""

import datetime

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="ZCHPC Demo Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def root():
    return {
        "service": "ZCHPC demo backend",
        "status": "ok",
        "endpoints": ["/api/health", "/api/hello", "/api/time"],
    }


@app.get("/api/health")
def health():
    return {"status": "ok"}


@app.get("/api/hello")
def hello():
    return {"message": "Hello from FastAPI on ZCHPC 🎉", "framework": "FastAPI"}


@app.get("/api/time")
def server_time():
    return {"utc": datetime.datetime.utcnow().isoformat() + "Z"}
