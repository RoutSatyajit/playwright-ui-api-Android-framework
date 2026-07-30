from config.settings import (
    API_CLIENT_ID,
    API_GENERATE_ENCRYPTION_KEY,
    API_GENERATE_VALUE,
)


def _required(value, name):
    if not value:
        raise ValueError(f"Missing required API setting: {name}")
    return value

def generate_auth_payload():
    return {
        "application": {
            "clientId": _required(API_CLIENT_ID, "API_CLIENT_ID")
        },
        "authenticateList": [
            {
                "mode": 24,
                "action": "GENERATE",
                "value": _required(API_GENERATE_VALUE, "API_GENERATE_VALUE")
            }
        ],
        "purpose": 2,
        "scope": "REQUEST",
        "secure": {
            "encryptionKey": _required(
                API_GENERATE_ENCRYPTION_KEY,
                "API_GENERATE_ENCRYPTION_KEY",
            ),
            "method": "SHA-256"
        }
    }