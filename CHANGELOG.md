# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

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

[0.1.0]: https://github.com/alixaprodev/xeroconnect/releases/tag/v0.1.0
