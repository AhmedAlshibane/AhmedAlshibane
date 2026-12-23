"""Standalone signed webhook validation demo; no network or credentials."""
import hashlib
import hmac
import json


def parse_event(body: bytes, signature: str, secret: bytes) -> dict:
    if not secret:
        raise ValueError('Secret required')
    expected = hmac.new(secret, body, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(expected, signature):
        raise ValueError('Invalid signature')
    event = json.loads(body)
    if not isinstance(event, dict):
        raise ValueError('Expected object')
    for key in ('id', 'type'):
        if not isinstance(event.get(key), str) or not event[key].strip():
            raise ValueError(f'Invalid {key}')
    return event
