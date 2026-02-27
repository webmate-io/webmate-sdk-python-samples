import pytest

from .support.selenium_runner import run_basic_selenium_flow


@pytest.mark.live_api
@pytest.mark.selenium_sample
def test_selenium_test(credentials, webmate_session):
    capabilities = {
        "browserName": credentials.selenium_browser,
        # Leave version unspecified to let tenant capacity resolve a compatible browser.
        "platformName": credentials.selenium_platform,
        "wm:apikey": credentials.api_token,
        "wm:project": credentials.project_id,
        "wm:name": "A sample selenium test (python)",
        "wm:tags": "Sprint=34, Hello World",
    }

    browser_session_id = run_basic_selenium_flow(webmate_session, credentials.selenium_url, capabilities)
    assert browser_session_id
