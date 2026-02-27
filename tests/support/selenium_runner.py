from selenium import webdriver
import traceback
import pytest
from selenium.common.exceptions import SessionNotCreatedException

from .helpers import run_example_form_flow, wait_for_css



def make_remote_driver(selenium_url: str, capabilities: dict):
    browser_name = str(capabilities.get("browserName", "chrome")).lower()
    if browser_name == "firefox":
        options = webdriver.FirefoxOptions()
    else:
        options = webdriver.ChromeOptions()

    for key, value in capabilities.items():
        options.set_capability(key, value)

    try:
        return webdriver.Remote(command_executor=selenium_url, options=options)
    except SessionNotCreatedException as exc:
        message = str(exc)
        if "E005001G" in message:
            tb = traceback.format_exc()
            pytest.xfail(
                "No matching Selenium capacity in project: "
                f"{message}\ntraceback:\n{tb.rstrip()}"
            )
        raise



def run_basic_selenium_flow(webmate_session, selenium_url: str, capabilities: dict) -> str:
    driver = make_remote_driver(selenium_url, capabilities)
    try:
        browser_session = webmate_session.browser_session.get_browser_session_for_selenium_session(driver.session_id)

        driver.get("http://www.examplepage.org/version/future/")
        browser_session.create_state("start")

        wait_for_css(driver, "#goto-examplepage").click()
        assert driver.title == "Cross Browser Issues Example"

        run_example_form_flow(driver, browser_session)
        return str(browser_session.browser_session_id)
    finally:
        driver.quit()
