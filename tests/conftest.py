from collections.abc import Generator

import pytest

# tests/conftest.py
import responses as responses_lib
from responses import RequestsMock

from rest_client_micro import RESTClient, RESTObject


@pytest.fixture
def responses() -> Generator[RequestsMock]:
    with responses_lib.RequestsMock() as rsps:
        yield rsps


@pytest.fixture
def client():
    rc = RESTClient()
    rc.sleep_ms = 0
    return rc


@pytest.fixture
def base_config():
    return RESTObject(operation="get", endpoint="https://localhost:3786/")
