from fastapi import APIRouter, Request

from app.web import render_page

router = APIRouter()


@router.get("/", name="overview")
def overview(request: Request):
    store = request.app.state.store
    return render_page(
        request,
        "pages/overview.html",
        page_title="Overview",
        page_description="Realtime system health and detections",
        active_page="overview",
        context={"dashboard": store},
    )


@router.get("/cameras", name="cameras")
def cameras(request: Request):
    store = request.app.state.store
    return render_page(
        request,
        "pages/cameras.html",
        page_title="Cameras",
        page_description="Live status and diagnostics",
        active_page="cameras",
        context={"dashboard": store},
    )


@router.get("/ids", name="ids")
def ids(request: Request):
    store = request.app.state.store
    return render_page(
        request,
        "pages/ids.html",
        page_title="Anonymous IDs",
        page_description="Persistent matches across cameras",
        active_page="ids",
        context={"dashboard": store},
    )


@router.get("/training", name="training")
def training(request: Request):
    store = request.app.state.store
    return render_page(
        request,
        "pages/training.html",
        page_title="Training",
        page_description="Model lifecycle and datasets",
        active_page="training",
        context={"dashboard": store},
    )


@router.get("/settings", name="settings")
def settings(request: Request):
    store = request.app.state.store
    return render_page(
        request,
        "pages/settings.html",
        page_title="Settings",
        page_description="Thresholds, retention, notifications",
        active_page="settings",
        context={"dashboard": store},
    )
