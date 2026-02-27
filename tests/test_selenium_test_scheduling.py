import pytest
from typing import Optional

from .support.device_requesting import DeviceRequestError, request_device_by_requirements
from .support.helpers import run_example_form_flow
from .support.selenium_runner import make_remote_driver


def _extract_slot_id(device: dict) -> Optional[str]:
    slot = device.get("slot")
    if isinstance(slot, dict):
        for key in ("value", "id"):
            value = slot.get(key)
            if value:
                return str(value)
    if isinstance(slot, str) and slot:
        return slot
    for key in ("slotId", "deviceSlotId", "slotID"):
        value = device.get(key)
        if value:
            return str(value)
    return None


@pytest.mark.live_api
@pytest.mark.selenium_sample
def test_selenium_test_scheduling(credentials, webmate_session):
    try:
        device = request_device_by_requirements(
            webmate_session,
            "TestDevice",
            {
                "machine.platform": "WINDOWS_11_64",
            },
        )
    except DeviceRequestError as exc:
        pytest.xfail(str(exc))

    device_id = device.get("id")
    slot_id = _extract_slot_id(device)

    if not slot_id:
        webmate_session.device.release_device(device_id)
        pytest.fail(f"No slot id in device payload: {device}")

    capabilities = {
        "browserName": credentials.selenium_browser,
        "platformName": credentials.selenium_platform,
        "wm:apikey": credentials.api_token,
        "wm:project": credentials.project_id,
        "wm:slot": slot_id,
    }

    driver = make_remote_driver(credentials.selenium_url, capabilities)
    try:
        browser_session = webmate_session.browser_session.get_browser_session_for_selenium_session(driver.session_id)
        run_example_form_flow(driver, browser_session)
    finally:
        driver.quit()
        webmate_session.device.release_device(device_id)
