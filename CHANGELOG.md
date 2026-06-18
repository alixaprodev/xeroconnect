# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.2.0] - 2026-06-18

### Added

- `OAuthClient.get_tenant_id()` — resolve a connected organisation tenant ID
- `contacts.list()` with `where`, `order`, `page`, `page_size`, and `offset`
- `payments.get()` — fetch a single payment by ID
- `offset` pagination parameter on invoice and payment list methods
- `standard_layout` and `payments_only` parameters on `reports.profit_and_loss()`
- `invoices.update(..., wrap=True)` — auto-wrap bare invoice dicts in the Xero envelope
- `access_token_provider` on `XeroClient` — callable for fresh tokens; retries once on HTTP 401
- `verify_signature()` — webhook HMAC-SHA256 signature verification (stdlib only)
- `date_on_or_after()` — helper for Xero `where` date filters
- `XeroConnectionError` — network timeout and connection failures
- `retry_after` on `XeroRateLimitError` when Xero sends a `Retry-After` header
- `validation_errors` on `XeroValidationError` parsed from Xero `Elements` payloads

### Changed

- HTTP 401 on accounting API calls now raises `XeroAuthError` instead of `XeroAPIError`
- README expanded with migration guide, token refresh pattern, pagination notes, and scope recommendations

### Tests

- Added `test_transport.py`, `test_webhooks.py`, and `test_filters.py`
- 37 tests total, all mocked

## [0.1.0] - 2026-06-18

First public release of XeroConnect — a lightweight Python client for core Xero Accounting API workflows.

### Added

#### Authentication

- `OAuthClient` for Xero OAuth 2.0:
  - `get_authorization_url()` — build the user login redirect URL
  - `exchange_code()` — exchange an authorization code for tokens
  - `refresh_token()` — refresh an expired access token
  - `get_connections()` — resolve connected organisation tenant IDs

#### API Client

- `XeroClient` for authenticated Accounting API access with resource-based API:
  - `client.invoices` — list, get, and update invoices
  - `client.contacts` — get contact details
  - `client.payments` — list payments
  - `client.reports` — fetch Profit and Loss reports

#### Infrastructure

- Shared `httpx` transport layer with automatic request headers:
  - `Authorization: Bearer <token>`
  - `xero-tenant-id: <tenant_id>`
- Context manager support on `XeroClient` and `OAuthClient` for clean connection handling
- Optional injectable `httpx.Client` for testing and custom configuration

#### Error Handling

- Typed exception hierarchy exported from the top-level package:
  - `XeroConnectError` — base exception
  - `XeroAuthError` — OAuth and authentication failures
  - `XeroAPIError` — general API errors with status code, endpoint, and response body
  - `XeroRateLimitError` — HTTP 429 rate limit responses
  - `XeroValidationError` — HTTP 400 validation errors

#### Developer Tooling

- Test suite with mocked HTTP requests (`pytest`, `pytest-httpx`)
- GitHub Actions CI workflow for Python 3.9, 3.11, and 3.12
- `py.typed` marker for PEP 561 typing support

### Notes

- Published to [PyPI](https://pypi.org/project/xeroconnect/0.1.0/) as `xeroconnect==0.1.0`.
- Responses are returned as plain JSON dictionaries — no ORM or data models.
- Token storage, webhooks, and background sync are out of scope for this release.
- Xero uses `POST` for invoice updates; this client follows that behaviour.

[0.2.0]: https://github.com/alixaprodev/xeroconnect/releases/tag/v0.2.0
[0.1.0]: https://github.com/alixaprodev/xeroconnect/releases/tag/v0.1.0
