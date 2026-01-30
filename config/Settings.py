
import os
BASE_URL = "https://api.sandbox.paymentgateway.com"

import os

DEFAULT_HEADERS = {
    "Content-Type": "application/json",
    "Authorization": f"Bearer {os.getenv('AUTH_TOKEN')}"
}