from config.settings import API_CLIENT_ID, API_VERIFY_ENCRYPTION_KEY, API_VERIFY_VALUE


def verify_auth_payload(encrypted_auth_code):
    if not encrypted_auth_code:
        raise ValueError("encrypted_auth_code must not be empty")
    if not API_CLIENT_ID:
        raise ValueError("Missing required API setting: API_CLIENT_ID")
    if not API_VERIFY_VALUE:
        raise ValueError("Missing required API setting: API_VERIFY_VALUE")
    if not API_VERIFY_ENCRYPTION_KEY:
        raise ValueError("Missing required API setting: API_VERIFY_ENCRYPTION_KEY")

    return {
        "application": {
            "clientId": API_CLIENT_ID
        },
        "authenticateList": [
            {
                "mode": 24,
                "action": "VERIFY",
                "authorizationCode": encrypted_auth_code,
                "value": API_VERIFY_VALUE
            }
        ],
        "purpose": 2,
        "scope": "SESSION",
        "secure": {
            "encryptionKey": API_VERIFY_ENCRYPTION_KEY
        }
    }