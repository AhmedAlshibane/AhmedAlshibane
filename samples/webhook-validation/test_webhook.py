import hashlib
import hmac
import unittest
from webhook import parse_event


class WebhookTests(unittest.TestCase):
    secret = b'synthetic-test-only'

    def sign(self, body):
        return hmac.new(self.secret, body, hashlib.sha256).hexdigest()

    def test_valid(self):
        body = b'{"id":"demo-1","type":"message"}'
        self.assertEqual(parse_event(body, self.sign(body), self.secret)['id'], 'demo-1')

    def test_tampered(self):
        with self.assertRaises(ValueError):
            parse_event(b'{}', self.sign(b'original'), self.secret)

    def test_missing_field(self):
        body = b'{"id":"demo"}'
        with self.assertRaises(ValueError):
            parse_event(body, self.sign(body), self.secret)

    def test_non_object(self):
        body = b'[]'
        with self.assertRaises(ValueError):
            parse_event(body, self.sign(body), self.secret)

    def test_empty_secret(self):
        with self.assertRaises(ValueError):
            parse_event(b'{}', '', b'')

    def test_invalid_json(self):
        body = b'not json'
        with self.assertRaises(ValueError):
            parse_event(body, self.sign(body), self.secret)


if __name__ == '__main__':
    unittest.main()
