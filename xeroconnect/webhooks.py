"""Webhook helpers for Xero event notifications."""

from __future__ import annotations

import base64
import hashlib
import hmac


def verify_signature(
    payload: bytes,
    signature_header: str,
    webhook_key: str,
) -> bool:
    """Verify the Xero webhook HMAC-SHA256 signature.

    Compares the ``x-xero-signature`` header against the raw request body
    using the webhook signing key from your Xero app settings.
    """
    digest = hmac.new(
        webhook_key.encode(),
        payload,
        hashlib.sha256,
    ).digest()
    expected = base64.b64encode(digest).decode()
    return hmac.compare_digest(expected, signature_header)
