import os
from dataclasses import dataclass
from typing import Optional

from webmate_sdk import AuthInfo, ProjectId, WebmateEnvironment, WebmateSession


DEFAULT_SELENIUM_URL = "https://selenium.webmate.io/wd/hub"


def _env(primary: str, alias: Optional[str] = None, default: Optional[str] = None) -> Optional[str]:
    value = os.getenv(primary)
    if value:
        return value.strip()
    if alias:
        alias_value = os.getenv(alias)
        if alias_value:
            return alias_value.strip()
    return default


@dataclass(frozen=True)
class Credentials:
    api_token: str
    project_id: str
    email: Optional[str]
    base_url: str
    selenium_url: str
    selenium_browser: str
    selenium_platform: str



def load_credentials() -> Credentials:
    api_token = _env("WEBMATE_API_TOKEN", "wm_sdk_sample_apikey")
    project_id = _env("WEBMATE_PROJECT_ID", "wm_sdk_sample_projectId")
    email = _env("WEBMATE_EMAIL")
    base_url = _env("WEBMATE_API_BASE_URL", "wm_sdk_sample_api", "https://app.webmate.io/api/v1/")
    selenium_url = _env("WEBMATE_SELENIUM_URL", "wm_sdk_sample_selenium", DEFAULT_SELENIUM_URL)
    selenium_browser = _env("WEBMATE_SELENIUM_BROWSER", default="chrome")
    selenium_platform = _env("WEBMATE_SELENIUM_PLATFORM", default="WINDOWS_11_64")

    if not api_token or not project_id:
        raise RuntimeError("Missing credentials. Set WEBMATE_API_TOKEN and WEBMATE_PROJECT_ID.")

    return Credentials(
        api_token=api_token,
        project_id=project_id,
        email=email,
        base_url=base_url,
        selenium_url=selenium_url,
        selenium_browser=selenium_browser or "chrome",
        selenium_platform=selenium_platform or "WINDOWS_11_64",
    )



def make_webmate_session() -> WebmateSession:
    creds = load_credentials()
    environment = WebmateEnvironment().with_base_url(creds.base_url)
    return WebmateSession(
        auth=AuthInfo(api_token=creds.api_token, email=creds.email),
        environment=environment,
        project_id=ProjectId.parse(creds.project_id),
    )
