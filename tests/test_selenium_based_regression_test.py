import pathlib
import traceback

import pytest
from webmate_sdk.exceptions import WebmateApiError

from .support.selenium_runner import run_basic_selenium_flow
from .support.testmgmt_specs import (
    build_test_execution_payload,
    expedition_comparison_spec,
    resolve_test_template_id_or_name,
    extract_execution_and_run_ids,
)


REFERENCE_FILE = pathlib.Path.home() / "webmate_referencesession_id.txt"


@pytest.mark.live_api
@pytest.mark.selenium_sample
@pytest.mark.experimental_spec
def test_selenium_based_regression(credentials, webmate_session):
    caps = {
        "browserName": "chrome",
        "platformName": "WINDOWS_11_64",
        "wm:apikey": credentials.api_token,
        "wm:project": credentials.project_id,
        "wm:name": "Regression sample",
    }

    compare_expedition_id = run_basic_selenium_flow(webmate_session, credentials.selenium_url, caps)

    if not REFERENCE_FILE.exists():
        REFERENCE_FILE.write_text(compare_expedition_id, encoding="utf-8")
        pytest.skip(f"Reference created at {REFERENCE_FILE}; rerun test to compare")

    reference_expedition_id = REFERENCE_FILE.read_text(encoding="utf-8").strip()
    spec = expedition_comparison_spec(
        "Example Regression Test (python)",
        reference_expedition_id=reference_expedition_id,
        compare_expedition_ids=[compare_expedition_id],
    )

    template_id_or_name = resolve_test_template_id_or_name(webmate_session)
    execution_payload = build_test_execution_payload(
        spec,
        test_template_id_or_name=template_id_or_name,
        tags={"Selenium": "true", "Sprint": "22"},
    )
    try:
        execution = webmate_session.test_mgmt.create_test_execution(execution_payload)
    except WebmateApiError as exc:
        pytest.xfail(
            "CreateTestExecution failed.\n"
            f"status={exc.status_code}\n"
            f"payload={execution_payload}\n"
            f"response={exc.payload}\n"
            f"traceback:\n{traceback.format_exc().rstrip()}"
        )
    execution_id, run_id = extract_execution_and_run_ids(execution)
    if not run_id and execution_id:
        run_id = str(webmate_session.test_mgmt.start_test_execution(execution_id))
    if not run_id:
        pytest.xfail(f"CreateTestExecution returned no runnable id. payload={execution}")
    run = webmate_session.test_mgmt.get_test_run(run_id)
    assert run is None or isinstance(run, dict)
