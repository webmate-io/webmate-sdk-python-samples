import pytest

from .support.selenium_runner import make_remote_driver
from .support.testmgmt_specs import (
    build_test_execution_payload,
    expedition_comparison_spec,
    extract_execution_and_run_ids,
    resolve_test_template_id_or_name,
)


REFERENCE_URLS = [
    "http://examplepage.org/index.html",
    "http://examplepage.org/version/current",
]
COMPARE_URLS = [
    "http://examplepage.org/index_alternative.html",
    "http://examplepage.org/version/future",
]



def _capture_url_list(webmate_session, selenium_url: str, capabilities: dict, urls: list[str]) -> str:
    driver = make_remote_driver(selenium_url, capabilities)
    try:
        browser_session = webmate_session.browser_session.get_browser_session_for_selenium_session(driver.session_id)
        for idx, url in enumerate(urls):
            driver.get(url)
            browser_session.create_state(f"Page {idx}")
        return str(browser_session.browser_session_id)
    finally:
        driver.quit()


@pytest.mark.live_api
@pytest.mark.selenium_sample
@pytest.mark.experimental_spec
def test_url_based_layout_comparison(credentials, webmate_session):
    test_session_id = webmate_session.test_mgmt.create_test_session("Regression Test")

    base_caps = {
        "browserName": credentials.selenium_browser,
        "platformName": credentials.selenium_platform,
        "wm:apikey": credentials.api_token,
        "wm:project": credentials.project_id,
        "wm:sessions": str(test_session_id),
        "wm:name": "Regression Test",
    }

    reference_expedition = _capture_url_list(webmate_session, credentials.selenium_url, base_caps, REFERENCE_URLS)
    compare_expedition = _capture_url_list(webmate_session, credentials.selenium_url, base_caps, COMPARE_URLS)

    spec = expedition_comparison_spec(
        "Layout comparison (python)",
        reference_expedition_id=reference_expedition,
        compare_expedition_ids=[compare_expedition],
        tags={"Selenium": "true", "Sprint": "22"},
    )

    template_id_or_name = resolve_test_template_id_or_name(webmate_session)
    execution_payload = build_test_execution_payload(
        spec,
        test_template_id_or_name=template_id_or_name,
        tags={"Selenium": "true", "Sprint": "22"},
        associated_sessions=[str(test_session_id)],
    )
    execution = webmate_session.test_mgmt.create_test_execution(execution_payload)
    execution_id, run_id = extract_execution_and_run_ids(execution)
    if not run_id and execution_id:
        run_id = str(webmate_session.test_mgmt.start_test_execution(execution_id))
    assert run_id
    run = webmate_session.test_mgmt.get_test_run(run_id)
    assert run is None or isinstance(run, dict)
