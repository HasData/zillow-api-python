import requests

from .default_headers import default_headers

ZILLOW_LISTING_API = 'https://api.hasdata.com/scrape/zillow/listing'
ZILLOW_PROPERTY_API = 'https://api.hasdata.com/scrape/zillow/property'


def toQueryValue(value):
    # The API accepts only lowercase true/false
    if isinstance(value, bool):
        return 'true' if value else 'false'

    return value


def buildQuery(params):
    query = []

    for name, value in params.items():
        if isinstance(value, (list, tuple, set)):
            # Without [] the API rejects a list that has one item
            key = name if name.endswith('[]') else f'{name}[]'
            query.extend((key, toQueryValue(item)) for item in value)
        else:
            query.append((name, toQueryValue(value)))

    query.append(('source', 'python_sdk'))

    return query


class ZillowAPI:
    def __init__(self, apiKey=None, timeout=300):
        if apiKey is None:
            raise ValueError('API Key is not provided')

        self.apiKey = apiKey
        self.timeout = timeout

    def handleErrors(self, result, statusCode):
        if result.get('status') == 'error' and 'message' in result:
            raise ValueError(result['message'])

        if statusCode == 403:
            raise ValueError("You don't have enough API credits to perform this request")

        if statusCode == 401:
            raise ValueError('Invalid API Key')

        if statusCode == 429:
            raise ValueError('You reached concurrency limit')

        if 'errors' in result and len(result['errors']) > 0:
            details = '; '.join(f"{e.get('field')}: {e.get('message')}" for e in result['errors'])
            error = ValueError(f'Validation error: {details}')
            error.validation_errors = result['errors']
            raise error

        if 'requestMetadata' not in result or result['requestMetadata'].get('status') == 'error':
            raise ValueError(result.get('errorMessage') or f'Invalid response (HTTP {statusCode})')

    def request(self, url, params):
        headers = {**default_headers, 'x-api-key': self.apiKey}

        response = requests.get(url, headers=headers, params=buildQuery(params), timeout=self.timeout)

        try:
            result = response.json()
        except ValueError:
            raise ValueError(f'Invalid response (HTTP {response.status_code})') from None

        self.handleErrors(result, response.status_code)

        return result

    def search(self, params):
        return self.request(ZILLOW_LISTING_API, params)

    def property(self, params):
        return self.request(ZILLOW_PROPERTY_API, params)
