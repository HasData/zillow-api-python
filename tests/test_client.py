import json
import threading
import unittest
from http.server import BaseHTTPRequestHandler, HTTPServer
from unittest import mock
from urllib.parse import parse_qsl, urlsplit

from zillow_api import ZillowAPI


class ClientTest(unittest.TestCase):
    def setUp(self):
        test = self
        test.reply = (200, json.dumps({'requestMetadata': {'status': 'ok'}}))

        class Handler(BaseHTTPRequestHandler):
            def do_GET(self):
                test.query = parse_qsl(urlsplit(self.path).query)
                status, body = test.reply
                self.send_response(status)
                self.end_headers()
                self.wfile.write(body.encode())

            def log_message(self, *args):
                pass

        server = HTTPServer(('127.0.0.1', 0), Handler)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)

        url = f'http://127.0.0.1:{server.server_port}/'
        for name in ('ZILLOW_LISTING_API', 'ZILLOW_PROPERTY_API'):
            patcher = mock.patch(f'zillow_api.client.{name}', url)
            patcher.start()
            self.addCleanup(patcher.stop)

        self.client = ZillowAPI('key')

    def test_lists_and_booleans_are_sent_in_the_form_the_api_accepts(self):
        self.client.search({'homeTypes': ['house'], 'pets[]': ['allowsCats'], 'mustHaveGarage': True, 'price[min]': 5})

        self.assertEqual(self.query, [
            ('homeTypes[]', 'house'),
            ('pets[]', 'allowsCats'),
            ('mustHaveGarage', 'true'),
            ('price[min]', '5'),
            ('source', 'python_sdk'),
        ])

    def test_property_sends_false_in_lowercase(self):
        self.client.property({'url': 'https://www.zillow.com/x', 'extractAgentEmails': False})

        self.assertIn(('extractAgentEmails', 'false'), self.query)

    def test_validation_error_names_the_field(self):
        errors = [{'rule': 'required', 'field': 'keyword', 'message': 'required validation failed'}]
        self.reply = (422, json.dumps({'errors': errors}))

        with self.assertRaisesRegex(ValueError, 'keyword: required validation failed') as caught:
            self.client.search({'type': 'forSale'})

        self.assertEqual(caught.exception.validation_errors, errors)

    def test_html_error_page_raises_value_error_with_status(self):
        self.reply = (502, '<html>Bad Gateway</html>')

        with self.assertRaisesRegex(ValueError, 'HTTP 502'):
            self.client.search({'keyword': 'Austin, TX', 'type': 'forSale'})

    def test_failed_scrape_keeps_the_reason_from_the_api(self):
        self.reply = (400, json.dumps({'requestMetadata': {'status': 'error'}, 'errorMessage': 'Page not found'}))

        with self.assertRaisesRegex(ValueError, 'Page not found'):
            self.client.search({})


if __name__ == '__main__':
    unittest.main()
