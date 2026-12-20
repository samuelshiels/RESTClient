"""Test cases for RESTClient"""

import responses

from rest_client_micro import RESTClient
from rest_client_micro.rest_object import RESTObject as ro


def test_missing_config(responses: responses.RequestsMock, client: RESTClient):
    # responses.add(method=responses.GET, url="https://localhost:3786/")
    result = client.execute()
    assert result.error is True
    assert result.error_text == "RESTObject config not provided"


def test_client(responses: responses.RequestsMock, client: RESTClient):
    """
    Tests a valid GET request against a simple endpoint
    """

    _ = responses.add(method=responses.GET, url="https://localhost:3786/")
    rest_object = ro()
    rest_object.endpoint = "https://localhost:3786/"
    rest_object.params = {}
    rest_client = client
    result = rest_client.execute(config=rest_object)
    assert result.status == 200
    assert result.error is False

    _ = responses.add(method=responses.GET, url="https://localhost:3786/", status=201)

    result = rest_client.execute(config=rest_object)
    assert result.status == 201
    assert result.error is False


def test_json_response(responses: responses.RequestsMock, client: RESTClient):
    """
    Validates the client returns the string representation of the json response
    """

    _ = responses.add(
        method=responses.GET, url="https://localhost:3786/", json={"result": "success"}
    )
    rest_object = ro()
    rest_object.endpoint = "https://localhost:3786/"
    rest_object.params = {}
    rest_client = client
    result = rest_client.execute(config=rest_object)
    assert result.status == 200
    assert result.error is False
    assert result.response == '{"result": "success"}'
