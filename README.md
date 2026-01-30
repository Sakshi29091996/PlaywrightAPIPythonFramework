# Playwright API Python Framework

A small, lightweight API testing framework using Playwright's request API and pytest.

This repository provides helpers and example tests to exercise REST endpoints with Playwright's HTTP request context. It includes a simple data factory, validators, and an HTTP client wrapper.

## Quick start (Windows / PowerShell)

1. Create and activate a virtual environment

    ```powershell
    python -m venv .venv; .\.venv\Scripts\Activate.ps1
    ```

2. Upgrade pip and install dependencies

    ```powershell
    python -m pip install --upgrade pip
    # If you have a requirements.txt, install from it; otherwise install minimal packages
    if (Test-Path requirements.txt) { python -m pip install -r requirements.txt } else { python -m pip install pytest playwright }
    ```

3. Install Playwright browser binaries (required for Playwright's HTTP client on some platforms)

    ```powershell
    python -m playwright install --with-deps
    ```

4. Set required environment variables

    This project expects an `AUTH_TOKEN` environment variable used in `config/Settings.py`. Set it in PowerShell like this:

    ```powershell
    $env:AUTH_TOKEN = "your_api_token_here"
    ```

    (For CI, set the secret `AUTH_TOKEN` in your GitHub repository settings.)

## Running tests

Run the complete test suite with pytest:

```powershell
pytest -q
```

Run a single test file:

```powershell
pytest -q tests\test_get_endpoints.py
```

Run and produce a JUnit XML report (useful for CI):

```powershell
pytest -q --junitxml=results/junit.xml
```

## CI

A GitHub Actions workflow is provided at `.github/workflows/ci.yml`. It installs Python, dependencies, Playwright browsers, runs tests, and uploads a JUnit XML artifact.

If you need additional matrix axes (Windows/macOS or more Python versions), edit the workflow accordingly.

## Project structure

- `config/` - project settings (BASE_URL, DEFAULT_HEADERS). Set `AUTH_TOKEN` to authorize requests.
- `utils/api_client.py` - small wrapper around Playwright's request context; use `get`, `post`, `put`, `patch`, `delete`.
- `utils/data_factory.py` - helpers for generating test payloads (posts, users, card data).
- `utils/validators.py` - common response assertions (status, json keys, field values).
- `tests/` - pytest tests exercising the API endpoints.
- `.github/workflows/ci.yml` - CI pipeline for GitHub Actions.

## Notes and tips

- The tests assume the target API behaves like a JSON REST service (creates return `201` and include an `id` in the response). If your API differs, update the assertions in `tests/` accordingly.
- On CI, make sure you add the `AUTH_TOKEN` secret and any other required environment variables.
- If you prefer not to install Playwright browsers in CI, you can mock the request layer or run tests against a local mock server.

## Troubleshooting

- "playwright: The term 'playwright' is not recognized" — ensure you installed Playwright into the active virtualenv and run `python -m playwright install` instead of relying on a global `playwright` CLI.
- If tests fail with authentication errors, check that `AUTH_TOKEN` is set and valid.

## Contributing

Contributions welcome — open a PR with a clear description and tests for any changes.

---

Generated on: 2026-01-30
