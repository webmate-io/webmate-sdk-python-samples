import pathlib

import pytest

from .support.device_requesting import DeviceRequestError, request_device_by_requirements


RESOURCE_DIR = pathlib.Path(__file__).parent / "resources" / "examples"


@pytest.mark.live_api
def test_deploy_android_device(webmate_session):
    try:
        device = request_device_by_requirements(
            webmate_session,
            "Sample Device",
            {"machine.platform": "Android_13"},
        )
    except DeviceRequestError as exc:
        pytest.xfail(str(exc))
    device_id = device.get("id")
    assert device_id
    webmate_session.device.release_device(device_id)


@pytest.mark.live_api
def test_upload_image_for_camera_simulation_sample(webmate_session):
    image_id = webmate_session.device.upload_image(
        None,
        (RESOURCE_DIR / "qrcode.png").read_bytes(),
        name="MyQRCode",
        content_type="image/png",
    )
    assert str(image_id)
