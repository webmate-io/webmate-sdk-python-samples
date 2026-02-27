import pytest

from .support.page_objects import ExamplePageFormInteraction
from .support.selenium_runner import make_remote_driver


@pytest.mark.live_api
@pytest.mark.selenium_sample
def test_selenium_test_with_action_rule_alternative(credentials, webmate_session):
    capabilities = {
        "browserName": credentials.selenium_browser,
        "platformName": credentials.selenium_platform,
        "wm:apikey": credentials.api_token,
        "wm:project": credentials.project_id,
        "wm:autoScreenshots": True,
        "wm:name": "SeleniumTestWithActionRuleAlternative (python)",
    }

    driver = make_remote_driver(credentials.selenium_url, capabilities)
    try:
        browser_session = webmate_session.browser_session.get_browser_session_for_selenium_session(driver.session_id)
        page = ExamplePageFormInteraction(driver)
        page.open()

        browser_session.with_action("Click link", lambda _span: page.click_link())
        browser_session.with_action("Click button", lambda _span: page.click_button())

        # Demonstrates alternative explicit failure call; behavior mirrors Java sample intent.
        browser_session.start_action("Click checkbox")
        page.click_checkbox()
        browser_session.finish_action_as_failure("Not really a failure")

        browser_session.with_action("Click radio", lambda _span: page.click_radio_button())
        page.fill_text_fields()
    finally:
        driver.quit()
