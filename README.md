# webmate-sdk-python-samples

Sample project for trying out `webmate-sdk` against real webmate environments.

## Requirements

- Python 3.9+
- Access to a webmate project and API token
- Internet access to webmate API / Selenium endpoints used by the samples

## Installation

From the repository root:

```bash
python -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install .
```

What this does:
- Installs dependencies from this project
- Automatically installs `webmate-sdk` from PyPI

## Environment variables

Required:

```bash
export WEBMATE_API_TOKEN="..."
export WEBMATE_PROJECT_ID="..."
```

Optional:

```bash
export WEBMATE_API_BASE_URL="https://app.webmate.io/api/v1/"
export WEBMATE_SELENIUM_URL="https://selenium.webmate.io/wd/hub"
export WEBMATE_SELENIUM_BROWSER="chrome"
export WEBMATE_SELENIUM_PLATFORM="WINDOWS_11_64"
```

Only if custom tenant mapping is required:
- `WEBMATE_EMAIL`
- `WEBMATE_TEST_TEMPLATE_NAME`
- `WEBMATE_REFERENCE_EXPEDITION_SPEC_WM_TYPE`
- `WEBMATE_COMPARISON_EXPEDITION_SPECS_WM_TYPE`

## Run flags

These flags enable test groups. A test with multiple markers requires all
corresponding flags.
- `WEBMATE_RUN_LIVE_SAMPLES=1` for live API tests
- `WEBMATE_RUN_SELENIUM_SAMPLES=1` for selenium sample tests
- `WEBMATE_RUN_APPIUM_SAMPLES=1` for appium sample tests
- `WEBMATE_RUN_EXPERIMENTAL_SPECS=1` for experimental spec tests

Without the respective flag, tests are skipped.

## Commands

Run live tests (default sample set):

```bash
WEBMATE_RUN_LIVE_SAMPLES=1 .venv/bin/pytest
```

Run the standard Selenium samples:

```bash
WEBMATE_RUN_LIVE_SAMPLES=1 WEBMATE_RUN_SELENIUM_SAMPLES=1 .venv/bin/pytest -m selenium_sample
```

Run only appium samples:

```bash
WEBMATE_RUN_LIVE_SAMPLES=1 WEBMATE_RUN_APPIUM_SAMPLES=1 .venv/bin/pytest -m appium_sample
```

Run all experimental specs, including those that use Selenium:

```bash
WEBMATE_RUN_LIVE_SAMPLES=1 WEBMATE_RUN_SELENIUM_SAMPLES=1 WEBMATE_RUN_EXPERIMENTAL_SPECS=1 .venv/bin/pytest -m experimental_spec
```

Run everything:

```bash
WEBMATE_RUN_LIVE_SAMPLES=1 WEBMATE_RUN_SELENIUM_SAMPLES=1 WEBMATE_RUN_APPIUM_SAMPLES=1 WEBMATE_RUN_EXPERIMENTAL_SPECS=1 .venv/bin/pytest
```
