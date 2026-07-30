import pytest
import requests
from jsonschema import validate

from api.clients.auth_code_client import AuthCodeClient

from api.payloads.auth_payload import generate_auth_payload
from api.schemas.auth_schema import generate_auth_response_schema


@pytest.fixture(scope="session")
def api_session():

    session = requests.Session()

    session.headers.update({
        "Content-Type": "application/json"
    })

    yield session

    session.close()


@pytest.fixture(scope="session")
def authorization_response(api_session):
    response = AuthCodeClient(api_session).generate_authorization_code(
        generate_auth_payload()
    )

    assert response.status_code == 200
    validate(
        instance=response.json(),
        schema=generate_auth_response_schema,
    )
    return response
