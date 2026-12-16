"""Module providing RESTObject class"""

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

    def __init__(self, **kwargs: object) -> None:
        self.operation = "get"
        self.endpoint = ""
        self.params = {}
        self.params = {}
        self.payload = ""
        self.headers = {}
        self.basic_auth = None
        self.error_status = [
            403,
            404,
        ]
        self.__dict__.update(kwargs)
