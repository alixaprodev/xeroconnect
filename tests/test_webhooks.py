"""Tests for webhook helpers."""

import base64
import hashlib
import hmac

from xeroconnect import verify_signature


def test_verify_signature_valid():
    payload = b'{"events":[]}'
    key = "test-webhook-key"
    digest = base64.b64encode(
        hmac.new(key.encode(), payload, hashlib.sha256).digest()
    ).decode()

    assert verify_signature(payload, digest, key) is True


def test_verify_signature_invalid():
    assert verify_signature(b"{}", "invalid", "key") is False
