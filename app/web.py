from __future__ import annotations

from pathlib import Path

from fastapi import Request
from fastapi.templating import Jinja2Templates

TEMPLATE_DIR = Path(__file__).resolve().parent / "templates"
templates = Jinja2Templates(directory=str(TEMPLATE_DIR))

NAV_ITEMS = [
    {"label": "Overview", "href": "/", "key": "overview"},
    {"label": "Registration", "href": "/registration", "key": "registration"},
    {"label": "Cameras", "href": "/cameras", "key": "cameras"},
    {"label": "Anonymous IDs", "href": "/ids", "key": "ids"},
    {"label": "Training", "href": "/training", "key": "training"},
    {"label": "Settings", "href": "/settings", "key": "settings"},
]


def render_page(
    request: Request,
    template_name: str,
    *,
    page_title: str,
    page_description: str,
    active_page: str,
    context: dict | None = None,
):
    page_context = {
        "request": request,
        "page_title": page_title,
        "page_description": page_description,
        "nav_items": [
            {"label": item["label"], "href": item["href"], "key": item["key"], "is_active": item["key"] == active_page}
            for item in NAV_ITEMS
        ],
        "active_page": active_page,
    }
    if context:
        page_context.update(context)
    return templates.TemplateResponse(request, template_name, page_context)
