import pathlib
import traceback
from typing import Optional

import pytest
from webmate_sdk.exceptions import WebmateApiError

from .support.device_requesting import DeviceRequestError, request_device_by_requirements


RESOURCE_DIR = pathlib.Path(__file__).parent / "resources" / "examples"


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
@pytest.mark.appium_sample
def test_appium_with_uploaded_apk(webmate_session, credentials):
    appium = pytest.importorskip("appium")
    from appium import webdriver as appium_webdriver
    from appium.webdriver.common.appiumby import AppiumBy

    apk_data = (RESOURCE_DIR / "sample.apk").read_bytes()
    package = webmate_session.packages.upload_and_create_package(
        apk_data,
        name="Test Appium Sample APK",
        extension="apk",
        content_type="application/vnd.android.package-archive",
    )
    package_id = package["id"]

    try:
        device = request_device_by_requirements(
            webmate_session,
            "Apium Test Device",
            {
                "machine.platform": "Android_13",
                "automation.available": True,
            },
        )
    except DeviceRequestError as exc:
        webmate_session.packages.delete_package(package_id)
        pytest.xfail(str(exc))
    device_id = device["id"]

    try:
        try:
            webmate_session.device.install_app(device_id, package_id)
        except WebmateApiError as exc:
            pytest.xfail(
                "Install app failed.\n"
                f"status={exc.status_code}\n"
                f"device_id={device_id}\n"
                f"package_id={package_id}\n"
                f"response={exc.payload}\n"
                f"traceback:\n{traceback.format_exc().rstrip()}"
            )
        slot_id = _extract_slot_id(device)
        if not slot_id:
            pytest.xfail(f"No slot id in device payload: {device}")

        options = appium_webdriver.options.android.UiAutomator2Options()
        options.set_capability("platformName", "Android")
        options.set_capability("browserName", "Appium")
        options.set_capability("wm:slot", slot_id)
        options.set_capability("wm:apikey", credentials.api_token)
        options.set_capability("wm:project", credentials.project_id)
        options.set_capability("appium:appPackage", "com.afollestad.materialdialogssample")
        options.set_capability("appium:appActivity", "com.afollestad.materialdialogssample.MainActivity")

        driver = appium_webdriver.Remote(command_executor=credentials.selenium_url, options=options)
        try:
            driver.find_element(AppiumBy.ID, "com.afollestad.materialdialogssample:id/basic_buttons").click()
        finally:
            driver.quit()
    finally:
        webmate_session.device.release_device(device_id)
        webmate_session.packages.delete_package(package_id)
