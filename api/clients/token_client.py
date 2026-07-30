import requests

from api.headers import json_headers
from api.urls import GENERATE_ACCESS_TOKEN
from config.settings import API_BASE_URL, API_REQUEST_TIMEOUT


class TokenClient:

    def __init__(self, session=None):
        self.session = session or requests.Session()

    def verify_authorization_code(self, payload):
        response = self.session.post(
            url=f"{API_BASE_URL}{GENERATE_ACCESS_TOKEN}",
            headers=json_headers(),
            json=payload,
            timeout=API_REQUEST_TIMEOUT,
        )

        return response