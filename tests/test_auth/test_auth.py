import base64

import responses
from requests.auth import _basic_auth_str
from responses import matchers

from rest_client_micro import BasicAuth as ba
from rest_client_micro import RESTClient
from rest_client_micro import RESTObject as ro


def test_successful_auth(responses: responses.RequestsMock, client: RESTClient):

    _ = responses.add(
        method=responses.GET,
        url="https://localhost:3786/auth",
        match=[
            matchers.header_matcher(
                {"Authorization": _basic_auth_str("user", "secretpass2")}
            )
        ],
        status=200,
    )
    rest_object = ro()
    rest_object.endpoint = "https://localhost:3786/auth"
    rest_object.params = {}
    rest_object.basic_auth = ba("user", "secretpass2")
    result = client.execute(config=rest_object)
    assert result.status == 200
    assert result.error is False
    assert result.response.startswith("")


def test_failed_auth(responses: responses.RequestsMock, client: RESTClient):
    wrong_token = base64.b64encode(b"alice:wrong-password").decode()
    _ = responses.add(
        method=responses.GET,
        url="https://localhost:3786/auth",
        match=[matchers.header_matcher({"Authorization": f"Basic {wrong_token}"})],
        headers={"WWW-Authenticate": 'Basic realm="Restricted Area"'},
        json={"error": "Invalid credentials"},
        status=401,
    )
    rest_object = ro()
    rest_object.endpoint = "https://localhost:3786/auth"
    rest_object.basic_auth = ba("alice", "wrong-password")
    rest_client = client
    result = rest_client.execute(config=rest_object)
    # A failed auth is not an error
    assert result.status == 401
    assert result.response == '{"error": "Invalid credentials"}'
    assert result.error is False
