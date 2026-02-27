import os
from typing import Any, Dict, List, Mapping, Optional, Tuple, Union


def expedition_comparison_spec(
    name: str,
    reference_expedition_id: str,
    compare_expedition_ids: List[str],
    tags: Optional[Dict[str, str]] = None,
) -> dict:
    spec = {
        "kind": "ExpeditionComparison",
        "name": name,
        "referenceExpedition": {"offlineExpedition": {"expeditionId": reference_expedition_id}},
        "compareExpeditions": [
            {"offlineExpedition": {"expeditionId": expedition_id}} for expedition_id in compare_expedition_ids
        ],
    }
    if tags:
        spec["tags"] = tags
    return spec


def url_based_expedition_spec(urls: list[str], browser_name: str, browser_version: str, platform_name: str) -> dict:
    return {
        "urlListExpedition": {
            "urls": urls,
            "browser": {
                "browserType": browser_name,
                "version": browser_version,
                "platform": platform_name,
            },
        }
    }


def build_test_execution_payload(
    test_run_creation_spec: Dict[str, Any],
    *,
    test_template_id_or_name: Union[str, Mapping[str, str]] = "Default Cross-Browser Test",
    tags: Optional[Dict[str, str]] = None,
    associated_sessions: Optional[List[str]] = None,
    models: Optional[List[str]] = None,
) -> Dict[str, Any]:
    execution_name = str(test_run_creation_spec.get("name", "SDK Execution"))
    if isinstance(test_template_id_or_name, Mapping):
        template_id_or_name = dict(test_template_id_or_name)
    else:
        template_id_or_name = {"name": str(test_template_id_or_name)}
    reference_expedition_spec = test_run_creation_spec.get("referenceExpedition")
    comparison_expedition_specs = test_run_creation_spec.get("compareExpeditions", [])
    reference_spec_wm_type = os.getenv("WEBMATE_REFERENCE_EXPEDITION_SPEC_WM_TYPE", "ExpeditionSpec")
    comparison_specs_wm_type = os.getenv("WEBMATE_COMPARISON_EXPEDITION_SPECS_WM_TYPE", "List[ExpeditionSpec]")
    return {
        "executionName": execution_name,
        "models": models or [],
        "associatedSessions": associated_sessions or [],
        # Scala Either[TestDocumentId, String] serialized with "name" or "id".
        "testTemplateIdOrName": template_id_or_name,
        # Default Cross-Browser Test expects template parameters as assignment map:
        # referenceExpeditionSpec + comparisonExpeditionSpecs.
        "testRunCreationSpec": {
            "type": "SingleTestRunCreationSpec",
            "assignmentSpec": {
                "referenceExpeditionSpec": {
                    "type": reference_spec_wm_type,
                    "data": reference_expedition_spec,
                },
                "comparisonExpeditionSpecs": {
                    "type": comparison_specs_wm_type,
                    "data": comparison_expedition_specs,
                },
            },
        },
        "tags": [{key: value} for key, value in (tags or {}).items()],
    }


def resolve_test_template_id_or_name(
    webmate_session,
    preferred_name: Optional[str] = None,
) -> Dict[str, str]:
    template_name = preferred_name or os.getenv("WEBMATE_TEST_TEMPLATE_NAME", "Default Cross-Browser Test")
    templates = webmate_session.test_mgmt.get_test_templates()
    for template in templates:
        if not isinstance(template, dict):
            continue
        name = template.get("name")
        template_id = template.get("id")
        if isinstance(name, str) and isinstance(template_id, str) and name.strip().lower() == template_name.strip().lower():
            return {"id": template_id}
    return {"name": template_name}


def extract_execution_and_run_ids(payload: Mapping[str, Any]) -> Tuple[Optional[str], Optional[str]]:
    execution_id = payload.get("id") or payload.get("testExecutionId") or payload.get("executionId")
    run_id = payload.get("testRunId") or payload.get("runId") or payload.get("id")
    return str(execution_id) if execution_id else None, str(run_id) if run_id else None
