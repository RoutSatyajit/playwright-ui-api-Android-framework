import allure
import pytest
from jsonschema import validate

from api.clients.token_client import TokenClient

from api.payloads.verify_auth_payload import verify_auth_payload
from api.schemas.token_schema import verify_auth_schema
from config.settings import API_AES_SECURITY_KEY
from utils.encryption import EncryptionUtil


@allure.feature("Authentication")
@pytest.mark.api
@pytest.mark.order(2)
def test_authentication_flow(authorization_response, api_session):
    auth_response = authorization_response

    auth_json = auth_response.json()

    assert auth_json["status"] == "SUCCESS"

    authorization_code = auth_json["authorizationCode"]

    print(f"Authorization Code : {authorization_code}")

    # STEP 2
    if not API_AES_SECURITY_KEY:
        raise ValueError("Missing required API setting: API_AES_SECURITY_KEY")

    encrypted_auth_code = EncryptionUtil.encrypt_aes(
        API_AES_SECURITY_KEY,
        authorization_code,
    )

    token_client = TokenClient(api_session)

    verify_response = token_client.verify_authorization_code(
        verify_auth_payload(encrypted_auth_code)
    )

    assert verify_response.status_code == 200

    verify_json = verify_response.json()

    validate(instance=verify_json, schema=verify_auth_schema)

    assert verify_json["status"] == "SUCCESS"

    access_token = verify_json["session"]["accessToken"]["tokenValue"]

    refresh_token = verify_json["session"]["refreshToken"]["tokenValue"]

    app_identifier_token = verify_json["session"]["appIdentifierToken"]

    print(f"Access Token : {access_token}")
    print(f"Refresh Token : {refresh_token}")
    print(f"App Identifier Token : {app_identifier_token}")

    assert access_token is not None
    assert refresh_token is not None
    assert app_identifier_token is not None