from playwright.sync_api import sync_playwright
import  pytest

@pytest.fixture(scope="session")
def api_context():
    with sync_playwright() as p:
        requests_context = p.request.new_context(base_url="https://example.com/api")
        yield requests_context
        requests_context.dispose()