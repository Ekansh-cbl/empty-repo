from io import BytesIO


def test_registration_submission_adds_history_entry(client):
    files = {
        "capture_1": ("front.jpg", BytesIO(b"front"), "image/jpeg"),
        "capture_2": ("left.jpg", BytesIO(b"left"), "image/jpeg"),
        "capture_3": ("right.jpg", BytesIO(b"right"), "image/jpeg"),
        "capture_4": ("top.jpg", BytesIO(b"top"), "image/jpeg"),
        "capture_5": ("low.jpg", BytesIO(b"low"), "image/jpeg"),
    }
    data = {
        "subject_name": "Ari Khatri",
        "access_level": "Operator",
        "group_name": "Dock Crew",
        "consent_token": "CN-204-7781",
        "notes": "New operator onboarding",
    }

    response = client.post("/registration", data=data, files=files, follow_redirects=False)

    assert response.status_code == 303
    assert response.headers["location"] == "/registration"

    page = client.get("/registration")
    assert "Ari Khatri" in page.text
    assert "Dock Crew" in page.text
    assert "Accepted" in page.text
    assert "CN-204-7781" in page.text


def test_registration_rejects_incomplete_capture_sets(client):
    files = {
        "capture_1": ("front.jpg", BytesIO(b"front"), "image/jpeg"),
        "capture_2": ("left.jpg", BytesIO(b"left"), "image/jpeg"),
    }
    data = {
        "subject_name": "Ari Khatri",
        "access_level": "Operator",
        "group_name": "Dock Crew",
        "consent_token": "CN-204-7781",
        "notes": "New operator onboarding",
    }

    response = client.post("/registration", data=data, files=files)

    assert response.status_code == 422
