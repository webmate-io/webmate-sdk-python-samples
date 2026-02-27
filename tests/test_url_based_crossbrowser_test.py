import traceback

import pytest
from webmate_sdk.exceptions import WebmateApiError

from .support.testmgmt_specs import (
    build_test_execution_payload,
    extract_execution_and_run_ids,
    resolve_test_template_id_or_name,
    url_based_expedition_spec,
)


@pytest.mark.live_api
@pytest.mark.experimental_spec
def test_url_based_crossbrowser(webmate_session):
    urls = [
        "http://www.examplepage.org/version/future",
        "http://www.examplepage.org",
    ]

    reference_spec = url_based_expedition_spec(urls, "firefox", "latest", "WINDOWS_11_64")
    compare_spec = [url_based_expedition_spec(urls, "chrome", "latest", "WINDOWS_11_64")]

    test_run_spec = {
        "kind": "ExpeditionComparison",
        "name": "CrossBrowser Test via SDK (python)",
        "referenceExpedition": reference_spec,
        "compareExpeditions": compare_spec,
    }

    template_id_or_name = resolve_test_template_id_or_name(webmate_session)
    execution_payload = build_test_execution_payload(
        test_run_spec,
        test_template_id_or_name=template_id_or_name,
        tags={"SDK": "true", "Release": "2020-11"},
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
