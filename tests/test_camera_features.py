def test_registration_page_includes_camera_capture_hooks(client):
    response = client.get("/registration")

    assert response.status_code == 200
    assert 'data-camera-capture="registration"' in response.text
    assert 'data-camera-device-select' in response.text
    assert 'data-camera-snapshot-button' in response.text


def test_cameras_page_includes_camera_enumeration_hooks(client):
    response = client.get("/cameras")

    assert response.status_code == 200
    assert 'data-camera-list="available"' in response.text
    assert 'No cameras detected yet' in response.text or 'Available cameras' in response.text
