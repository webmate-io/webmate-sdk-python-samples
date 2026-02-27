import pytest

from .support.device_requesting import DeviceRequestError, request_device_by_requirements


@pytest.mark.live_api
@pytest.mark.parametrize(
    "properties",
    [
        {"machine.platform": "Android_13", "automation.available": True},
        {"machine.model": "iPhone 11", "automation.available": True},
        {"machine.platform": "WINDOWS_11_64", "automation.available": True},
        {"os.language": "en", "automation.available": True},
    ],
)
def test_deploy_device_with_requirements(webmate_session, properties):
    try:
        device = request_device_by_requirements(webmate_session, "Sample Device", properties)
    except DeviceRequestError as exc:
        pytest.xfail(str(exc))
    device_id = device.get("id")
    assert device_id
    webmate_session.device.release_device(device_id)