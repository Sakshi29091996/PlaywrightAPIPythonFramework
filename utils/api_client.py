from playwright.sync_api import sync_playwright
from config.Settings import BASE_URL, DEFAULT_HEADERS

class APIClient:
    def __init__(self):
        self.playwright = sync_playwright().start()
        self.context = self.playwright.request.new_context(
            base_url=BASE_URL,
            extra_http_headers=DEFAULT_HEADERS
        )

    def get(self, endpoint):
        return self.context.get(endpoint)

    def post(self, endpoint, payload):
        return self.context.post(endpoint, json=payload)

    def put(self, endpoint, payload):
        return self.context.put(endpoint, json=payload)

    def patch(self, endpoint, payload):
        return self.context.patch(endpoint, json=payload)

    def delete(self, endpoint):
        return self.context.delete(endpoint)

    def close(self):
        self.context.dispose()
        self.playwright.stop()