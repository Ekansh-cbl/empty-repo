from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.data import create_dashboard_store
from app.routes.pages import router as pages_router
from app.routes.registration import router as registration_router

BASE_DIR = Path(__file__).resolve().parent


def create_app() -> FastAPI:
    app = FastAPI(title="DualCam Ops")
    app.state.store = create_dashboard_store()
    app.mount("/static", StaticFiles(directory=str(BASE_DIR / "static")), name="static")
    app.include_router(pages_router)
    app.include_router(registration_router)
    return app


app = create_app()
