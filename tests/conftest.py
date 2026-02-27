import os

import pytest

from .support.credentials import load_credentials, make_webmate_session


LIVE_FLAG = "WEBMATE_RUN_LIVE_SAMPLES"
SELENIUM_FLAG = "WEBMATE_RUN_SELENIUM_SAMPLES"
APPIUM_FLAG = "WEBMATE_RUN_APPIUM_SAMPLES"
EXPERIMENTAL_FLAG = "WEBMATE_RUN_EXPERIMENTAL_SPECS"



def _is_enabled(name: str) -> bool:
    return os.getenv(name, "").strip() == "1"



def pytest_runtest_setup(item):
    if "live_api" in item.keywords and not _is_enabled(LIVE_FLAG):
        pytest.skip(f"Set {LIVE_FLAG}=1 to run live API samples")

    if "selenium_sample" in item.keywords and not _is_enabled(SELENIUM_FLAG):
        pytest.skip(f"Set {SELENIUM_FLAG}=1 to run Selenium samples")

    if "appium_sample" in item.keywords and not _is_enabled(APPIUM_FLAG):
        pytest.skip(f"Set {APPIUM_FLAG}=1 to run Appium samples")

    if "experimental_spec" in item.keywords and not _is_enabled(EXPERIMENTAL_FLAG):
        pytest.skip(
            f"Set {EXPERIMENTAL_FLAG}=1 to run sample specs that may need tenant-specific payloads"
        )


@pytest.fixture(scope="session")
def credentials():
    return load_credentials()


@pytest.fixture(scope="session")
def webmate_session():
    return make_webmate_session()
