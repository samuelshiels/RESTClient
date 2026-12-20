"""Module providing RESTObject class"""

import json

from .basic_auth import BasicAuth


class RESTObject(object):
    """
    Generic REST config class, provides standardised properties
    for generating a requests call
    """

    operation: str
    endpoint: str
    params: dict[str, str]
    headers: dict[str, str]
    payload: str
    basic_auth: BasicAuth | None
    error_status: list[int]

    def __init__(
        self,
        operation: str = "get",
        endpoint: str = "",
        params: dict[str, str] | None = None,
        headers: dict[str, str] | None = None,
        payload: dict[str, object] | None = None,
        basic_auth: BasicAuth | None = None,
        **kwargs: object,
    ) -> None:
        self.operation = operation
        self.endpoint = endpoint
        if params is None:
            self.params = {}
        else:
            self.params = params
        if payload is None:
            self.payload = ""
        else:
            self.payload = json.dumps(payload)
        if headers is None:
            self.headers = {}
        else:
            self.headers = headers
        self.basic_auth = basic_auth
        self.error_status = [
            403,
            404,
        ]
        self.__dict__.update(kwargs)
