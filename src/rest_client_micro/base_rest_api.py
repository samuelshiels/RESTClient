# import logging
import os
from pathlib import Path
from typing import Any, Callable
from urllib.parse import urljoin

from diskcache import Cache

from .basic_auth import BasicAuth as BA
from .response import Response as R
from .rest_client import RESTClient as RC
from .rest_object import RESTObject as RO


class BaseRESTAPI:
    """
    Used as a skeleton for writing a full REST client class for your application, provides functions to run REST calls
    and cache results if necessary

    Defaults will keep the client doing the minimum without any caching or saving of data

    Inherit BaseRESTAPI and write a function calling `run_call` with the necessary parameters

    ```python
    class YourAPIClient(BaseRESTAPI):
        ...
        def your_function(self, value):
            endpoint = "path"
            params = {"key":value}
            operation = "get"
            return self.run_call(endpoint, params, operation, None)

    client = YourAPIClient(app_name="My App v1.0", root_endpoint="http://example.com")
    response = client.your_function()
    if not response.error:
        print(response.response)
    else:
        print(response.error_text)

    ```
    """

    app_name: str

    root_endpoint: str
    user_agent: str
    sleep_ms: int
    auth: BA | None
    headers: dict[str, str]

    cache_dir: str
    config_dir: str
    use_cache: bool
    force_cache: bool
    cache_timeout_mins: int
    cache: Cache | None
    cache_denylist: list[Callable[[Any], bool]]

    # logging.basicConfig(
    #     format='%(asctime)s | %(levelname)s | %(message)s', level=logging.DEBUG)

    def __init__(
        self,
        app_name: str,
        root_endpoint: str,
        user_agent: str | None = None,
        sleep_ms: int = 1100,
        basic_auth: BA | None = None,
        config_dir: str | None = None,
        cache_dir: str | None = None,
        cache_timeout_mins: int = 10800,
        bypass_cache: bool = False,
        use_cache: bool = False,
    ) -> None:
        """Initialise a BaseRESTAPI instance

        :app_name: Name for your application
        :param root_endpoint: Root url to run commands against,
            all calls will append a path to this
        :param user_agent: Literal string to represent `User-Agent` in header
            (default app_name)
        :param sleep_ms: milliseconds between REST calls
            (default 1100 ms)
        :param basic_auth: Auth object to use
            (default None)
        :param config_dir: Directory to store/read configuration
            (default $XDG_HOME/.config/<app_name>)
        :param cache_dir: Directory to store cached data
            (default $XDG_HOME/.cache/<app_name>)
        :param cache_refresh_mins: Duration to store cache data
            (default 10_800 minutes)
        :param bypass_cache: Bypass reading cached data event if present
            and force a rest call
            (default False)
        :param use_cache: Store and read results from cache
            (default True)
        """
        self.app_name = app_name
        self.root_endpoint = root_endpoint
        if user_agent is None:
            self.user_agent = app_name
        else:
            self.user_agent = user_agent
        self.sleep_ms = int(sleep_ms)
        self.auth = basic_auth
        self.headers = {}

        self.config_dir = config_dir or os.path.join(
            str(Path.home()), ".config/", self.app_name
        )
        self.cache_dir = cache_dir or os.path.join(
            str(Path.home()), ".cache/", self.app_name
        )
        self.cache_denylist = []
        self.use_cache = use_cache
        if use_cache:
            self.cache = Cache(self.cache_dir)
        else:
            self.cache = None
        self.force_cache = bypass_cache
        self.cache_timeout_mins = cache_timeout_mins

        self._build_headers()

    def add_cache_deny(self, func: Callable[[Any], bool]):
        self.cache_denylist.append(func)

    def _check_valid_for_cache(self, response: R) -> bool:
        return all(func(response) for func in self.cache_denylist)

    def _build_headers(self) -> None:
        headers: dict[str, str] = {}
        if self.user_agent != "":
            headers["User-Agent"] = self.user_agent
        self.headers = headers

    def add_header(self, key: str, val: str) -> None:
        self.headers[key] = val

    def _run_get(
        self, e: str, p: dict[str, str], o: str, c: str, payload: str = ""
    ) -> R:
        """DEPRECATED"""
        if self.use_cache and not self.force_cache:
            cache_result = self._get_cached_response(c)
            if cache_result is not None:
                return cache_result

        return self._run_rest(e, p, o, c, payload)

    def run_call(
        self,
        endpoint_path: str,
        params: dict[str, str],
        operation: str,
        cache_key: str | None = None,
        payload: str = "",
    ) -> R:
        """
        Runs a rest call with the current configuration and provided parameters
        """
        return self._run_rest(endpoint_path, params, operation, cache_key, payload)

    def _run_rest(
        self,
        endpoint_path: str,
        params: dict[str, str],
        operation: str,
        cache_key: str | None = None,
        payload: str = "",
    ) -> R:

        if self.use_cache and not self.force_cache and cache_key is not None:
            cache_result = self._get_cached_response(cache_key)
            if cache_result is not None:
                cache_result.cached_response = True
                return cache_result
        rc = RC()
        rc.sleep_ms = self.sleep_ms
        rest_obj = RO(
            operation=operation,
            endpoint=urljoin(self.root_endpoint, endpoint_path),
            params=params,
            headers=self.headers,
            payload=payload,
        )
        rest_obj.basic_auth = self.auth
        response = rc.execute(rest_obj)
        if self.use_cache and cache_key is not None:
            self._set_cache(cache_key, response)

        return response

    def _get_cached_response(self, key: str) -> R | None:
        if isinstance(self.cache, Cache):
            value: object = self.cache.get(key, None)
            if isinstance(value, R):
                return value
        return None

    def bypass_cache(self, val: bool = False) -> None:
        self.force_cache = val

    def clear_cache(self) -> None:
        """
        Clears all keys from the diskcache database
        """
        if isinstance(self.cache, Cache):
            _ = self.cache.clear()

    def _set_cache(self, key: str, response: R) -> None:
        if response.error is False and isinstance(self.cache, Cache):
            if self._check_valid_for_cache(response):
                _ = self.cache.set(
                    key=key, value=response, expire=self.cache_timeout_mins * 60
                )
