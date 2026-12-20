import responses

from rest_client_micro import RESTClient
from rest_client_micro.base_rest_api import BaseRESTAPI
from rest_client_micro.rest_object import RESTObject as ro


class TestRESTAPI(BaseRESTAPI):
    pass


def test_cache_client(responses: responses.RequestsMock, client: RESTClient):
    """
    Tests a valid GET request against a simple endpoint
    """
    CACHE_DIR = ".test_cache/"
    _ = responses.add(method=responses.GET, url="https://localhost:3786/")

    testapi = TestRESTAPI(
        app_name="pytest",
        root_endpoint="https://localhost:3786/",
        cache_dir=".pytest_cache/",
        sleep_ms=0,
        use_cache=True,
    )

    rest_client = testapi
    rest_client.clear_cache()
    rest_object = ro()
    rest_object.endpoint = "https://localhost:3786/"
    rest_object.params = {}
    result = rest_client.run_call(
        endpoint_path="/", params={}, operation="get", cache_key="123"
    )
    assert result.status == 200
    assert result.cached_response is False

    result = rest_client.run_call(
        endpoint_path="/", params={}, operation="get", cache_key="123"
    )
    assert result.status == 200
    assert result.cached_response is True

    result = rest_client.run_call(
        endpoint_path="/", params={}, operation="get", cache_key="456"
    )
    assert result.status == 200
    assert result.cached_response is True
