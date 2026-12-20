# RestClientMicro

A wrapper for `requests` for simple use cases where you just need to run a REST call, useful for internal testing and development.

## Usage

### Thin Rest Client

The library uses a very explicit setup of a client `RESTClient` where you pass in a config object that provides all the details for a call, you only need to set the properties you need otherwise it provides basic empty defaults.

```python
from rest_client_micro import RESTClient as rc
from rest_client_micro import RESTObject as ro

rest_object = ro()
rest_object.endpoint = 'https://api.scryfall.com/cards/named'
rest_object.params = {'exact':'Overgrown Tomb'}
rest_client = rc()
result = rest_client.execute(rest_object)
print(result)
```

e.g

runs a Magic the Gathering card search against the exact name 'Overgrown Tomb'.

Returns the content of the response

```python
{
    'error': False,
    'response':"{\"object\":\"card\",\"id\":\"eff1f52c-5c43-4260-aaa0-6920846a191c\",\"oracle_id\":\"975ec9a3-6f20-4177-8211-82526e092538\",\"multiverse_ids\":[453003],\"mtgo_id\":69919,\"arena_id\":68734,\"tcgplayer_id\":175196,\"cardmarket_id\":363554,\"name\":\"Overgrown Tomb\",.....ll\"}}"
}
```

Or an object describing an error

```python
{
    "error":True,
    "description":"Resource not found"
    }
or
{
    "error":True,
    "description":"Unterminated string starting at: line 1 column 14 (char 13)"
}
```

### Full REST API Client

Inherit BaseRESTAPI and write a function calling `run_call` with the necessary parameters, this class provides more features, such as caching.

```python
from rest_client_micro import BaseRESTAPI

class YourAPIClient(BaseRESTAPI):
    ...
    def your_function(self, value):
        endpoint = "new-issue"
        params = {"key":value}
        operation = "get"
        return self.run_call(endpoint, params, operation, payload="")

client = YourAPIClient(app_name="My App v1.0", root_endpoint="http://example.com")
response = client.your_function("ID01234")
if not response.error:
    print(response.response)
else:
    print(response.error_text)
```

### Auth

```python
from rest_client_micro import RESTClient as rc, RESTObject as ro, BasicAuth as ba

rest_object = ro()
rest_object.endpoint = 'http://localhost:3876/auth'
rest_object.params = ''
rest_object.basic_auth = ba('user', 'secretpass')
rest_client = rc()
result = rest_client.execute(config=rest_object)
```

## Tests

```bash
uv run pytest
```

## Build

```bash
uv build --no-sources
python -m twine upload dist/*
```
