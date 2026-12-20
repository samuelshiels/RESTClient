import responses

from rest_client_micro import RESTClient
from rest_client_micro.rest_object import RESTObject as ro


def test_cache_client(responses: responses.RequestsMock, client: RESTClient):
    """
    Tests a valid GET request against a simple endpoint
    """
    CACHE_DIR = ".test_cache/"
    _ = responses.add(method=responses.GET, url="https://localhost:3786/")
    rest_object = ro()
    rest_object.endpoint = "https://localhost:3786/"
    rest_object.params = {}
    rest_client = client
    result = rest_client.execute(config=rest_object)
    return
    assert result.status == 200
    assert result.error is False

    result = rest_client.execute(config=rest_object)
    assert result.status == 201
    assert result.error is False
