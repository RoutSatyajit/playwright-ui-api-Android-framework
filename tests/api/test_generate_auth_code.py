# tests/api/test_generate_auth_code.py

import allure
import pytest
from jsonschema import validate

from api.schemas.auth_schema import generate_auth_response_schema


@pytest.mark.api
@pytest.mark.order(1)
@allure.feature("Authorization API")
@allure.story("Generate Authorization Code")
def test_generate_authorization_code(authorization_response):
    response = authorization_response

    assert response.status_code == 200

    response_json = response.json()

    validate(
        instance=response_json,
        schema=generate_auth_response_schema
    )

    assert response_json["status"] == "SUCCESS"

    assert response_json["authorizationCode"] is not None

    print(response_json["authorizationCode"])