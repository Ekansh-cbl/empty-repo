from fastapi import APIRouter, File, Form, Request, UploadFile
from fastapi.responses import RedirectResponse

from app.web import render_page

router = APIRouter()


@router.get("/registration", name="registration")
def registration(request: Request):
    store = request.app.state.store
    return render_page(
        request,
        "pages/registration.html",
        page_title="Registration",
        page_description="5 image capture workflow",
        active_page="registration",
        context={"dashboard": store},
    )


@router.post("/registration")
async def submit_registration(
    request: Request,
    subject_name: str = Form(...),
    access_level: str = Form(...),
    group_name: str = Form(...),
    consent_token: str = Form(...),
    notes: str = Form(""),
    capture_1: UploadFile = File(...),
    capture_2: UploadFile = File(...),
    capture_3: UploadFile = File(...),
    capture_4: UploadFile = File(...),
    capture_5: UploadFile = File(...),
):
    store = request.app.state.store
    store.add_registration_submission(
        subject_name=subject_name,
        access_level=access_level,
        group_name=group_name,
        consent_token=consent_token,
        notes=notes,
        capture_filenames=[
            capture_1.filename or "capture_1.jpg",
            capture_2.filename or "capture_2.jpg",
            capture_3.filename or "capture_3.jpg",
            capture_4.filename or "capture_4.jpg",
            capture_5.filename or "capture_5.jpg",
        ],
    )
    return RedirectResponse(url="/registration", status_code=303)
