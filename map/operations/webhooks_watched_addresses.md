<!-- Generated file — do not edit; regenerated with the SDK. -->

# WebhooksWatchedAddresses — operations

Accessor: `client.webhooks_watched_addresses` · Source: `xarchive0/apis/webhooks_watched_addresses.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.webhooks_watched_addresses.add_webhook_watched_address

- **Route**: `POST /v1/webhooks/addresses`
- **Auth**: `api_key_auth`
- **Signature**: `def add_webhook_watched_address(body: WebhookWatchedAddressCreateRequest | WebhookWatchedAddressCreateRequestDict, *, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `x_archive_version0` — header `0xArchive-Version` · `body` — JSON body
- **Returns (parsed)**: `ApiResponseWebhookWatchedAddress`
- **Returns (raw)**: `ApiResult[ApiResponseWebhookWatchedAddress, AddWebhookWatchedAddressErrorBody]`
- **Error**: `AddWebhookWatchedAddressErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WebhookWatchedAddressCreateRequest` | `xarchive0/models/webhook_watched_address_create_request.py` |
| `WebhookWatchedAddressCreateRequestDict` | `xarchive0/models/webhook_watched_address_create_request.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseWebhookWatchedAddress` | `xarchive0/models/api_response_webhook_watched_address.py` |
| `AddWebhookWatchedAddressErrorBody` | `xarchive0/errors/add_webhook_watched_address_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.webhooks_watched_addresses.delete_webhook_watched_address

- **Route**: `DELETE /v1/webhooks/addresses/{id}`
- **Auth**: `api_key_auth`
- **Signature**: `def delete_webhook_watched_address(id_: UUID, *, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseWebhookAck`
- **Returns (raw)**: `ApiResult[ApiResponseWebhookAck, DeleteWebhookWatchedAddressErrorBody]`
- **Error**: `DeleteWebhookWatchedAddressErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseWebhookAck` | `xarchive0/models/api_response_webhook_ack.py` |
| `DeleteWebhookWatchedAddressErrorBody` | `xarchive0/errors/delete_webhook_watched_address_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.webhooks_watched_addresses.list_webhook_watched_addresses

- **Route**: `GET /v1/webhooks/addresses`
- **Auth**: `api_key_auth`
- **Signature**: `def list_webhook_watched_addresses(*, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseWebhookWatchedAddressArray`
- **Returns (raw)**: `ApiResult[ApiResponseWebhookWatchedAddressArray, ListWebhookWatchedAddressesErrorBody]`
- **Error**: `ListWebhookWatchedAddressesErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseWebhookWatchedAddressArray` | `xarchive0/models/api_response_webhook_watched_address_array.py` |
| `ListWebhookWatchedAddressesErrorBody` | `xarchive0/errors/list_webhook_watched_addresses_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

