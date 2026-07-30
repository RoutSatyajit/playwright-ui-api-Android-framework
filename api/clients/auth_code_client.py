# api/clients/auth_code_client.py

import requests

from api.headers import json_headers
from api.urls import GENERATE_AUTH_CODE
from config.settings import API_BASE_URL, API_REQUEST_TIMEOUT


class AuthCodeClient:

    def __init__(self, session=None):
        self.session = session or requests.Session()

    def generate_authorization_code(self, payload):
        response = self.session.post(
            url=f"{API_BASE_URL}{GENERATE_AUTH_CODE}",
            headers=json_headers(),
            json=payload,
            timeout=API_REQUEST_TIMEOUT,
        )

        return response