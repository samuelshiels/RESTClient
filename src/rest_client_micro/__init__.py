"""
Wrapper for python requests

Invoke manually via:

```python
from rest_client_micro import RESTClient as rc
from rest_client_micro import RESTObject as ro

rest_object = ro()
rest_object.endpoint = 'https://api.example.com/'
rest_object.params = {'key':'value'}
rest_client = rc()
result = rest_client.execute(rest_object)

if result.error is False:
    `print(result.response)
else:
    `print(result.description)
```

Or create an extended class

```python
    class YourAPIClient(BaseRESTAPI):
        ...
        def your_function(self):
            endpoint = "url/path"
            params = {"key":"value"}
            operation = "get"
            self._run_call(endpoint, params, operation, None)

```
"""

from .base_rest_api import BaseRESTAPI
from .basic_auth import BasicAuth
from .response import Response
from .rest_client import RESTClient
from .rest_object import RESTObject

VERSION = (0, 4, 0)

VERSION_STRING = ".".join(map(str, VERSION))

__all__ = ["BaseRESTAPI", "BasicAuth", "RESTClient", "RESTObject", "Response"]
