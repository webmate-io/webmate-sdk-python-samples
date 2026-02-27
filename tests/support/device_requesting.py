import traceback
from typing import Any, Dict

from webmate_sdk.exceptions import WebmateApiError


class DeviceRequestError(RuntimeError):
    pass


def request_device_by_requirements(webmate_session, name: str, properties: Dict[str, Any]) -> Dict[str, Any]:
    # Backend expects: {"name": "...", "deviceRequirements": {"propertyName": "value"}}
    payload = {
        "name": name,
        "deviceRequirements": properties,
    }
    try:
        return webmate_session.device.request_device(payload)
    except WebmateApiError as exc:
        tb = traceback.format_exc()
        raise DeviceRequestError(
            "Device request failed.\n"
            f"status={exc.status_code}\n"
            f"payload={payload}\n"
            f"response={exc.payload}\n"
            f"traceback:\n{tb.rstrip()}"
        ) from exc
