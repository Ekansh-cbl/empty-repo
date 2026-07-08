import pytest


@pytest.mark.parametrize(
    ("path", "title", "headline", "active_label"),
    [
        ("/", "Overview", "Realtime system health and detections", "Overview"),
        ("/cameras", "Cameras", "Live status and diagnostics", "Cameras"),
        ("/ids", "Anonymous IDs", "Persistent matches across cameras", "Anonymous IDs"),
        ("/training", "Training", "Model lifecycle and datasets", "Training"),
        ("/settings", "Settings", "Thresholds, retention, notifications", "Settings"),
    ],
)
def test_static_pages_render_expected_copy(client, path, title, headline, active_label):
    response = client.get(path)

    assert response.status_code == 200
    assert f"<title>DualCam Ops | {title}</title>" in response.text
    assert headline in response.text
    assert 'aria-current="page"' in response.text
    assert active_label in response.text


def test_registration_page_renders_form(client):
    response = client.get("/registration")

    assert response.status_code == 200
    assert "5 image capture workflow" in response.text
    assert "Submission history" in response.text
