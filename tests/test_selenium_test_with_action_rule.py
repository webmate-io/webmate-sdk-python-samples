import pytest

from .support.helpers import wait_for_css
from .support.selenium_runner import make_remote_driver


@pytest.mark.live_api
@pytest.mark.selenium_sample
def test_selenium_test_with_action_rule(credentials, webmate_session):
    capabilities = {
        "browserName": credentials.selenium_browser,
        "platformName": credentials.selenium_platform,
        "wm:apikey": credentials.api_token,
        "wm:project": credentials.project_id,
        "wm:autoScreenshots": True,
        "wm:name": "SeleniumTestWithActionRule (python)",
    }

    driver = make_remote_driver(credentials.selenium_url, capabilities)
    try:
        browser_session = webmate_session.browser_session.get_browser_session_for_selenium_session(driver.session_id)
        driver.get("http://www.examplepage.org/form_interaction")

        browser_session.with_action("Click on link", lambda _span: wait_for_css(driver, "#lk").click())
        assert wait_for_css(driver, ".success").text == "Link Clicked!"

        browser_session.with_action("Click on button", lambda _span: wait_for_css(driver, "#bn").click())
        browser_session.with_action("Click on checkbox", lambda _span: wait_for_css(driver, "#ck").click())

        def click_radio(_span):
            wait_for_css(driver, "#rd").click()
            browser_session.create_state("after radio button")

        browser_session.with_action("Click on radiobutton", click_radio)
    finally:
        driver.quit()
