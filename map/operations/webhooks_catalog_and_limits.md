<!-- Generated file — do not edit; regenerated with the SDK. -->

# WebhooksCatalogAndLimits — operations

Accessor: `client.webhooks_catalog_and_limits` · Source: `xarchive0/apis/webhooks_catalog_and_limits.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.webhooks_catalog_and_limits.get_webhook_limits

- **Route**: `GET /v1/webhooks/limits`
- **Auth**: `api_key_auth`
- **Signature**: `def get_webhook_limits(*, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseWebhookLimits`
- **Returns (raw)**: `ApiResult[ApiResponseWebhookLimits, GetWebhookLimitsErrorBody]`
- **Error**: `GetWebhookLimitsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseWebhookLimits` | `xarchive0/models/api_response_webhook_limits.py` |
| `GetWebhookLimitsErrorBody` | `xarchive0/errors/get_webhook_limits_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.webhooks_catalog_and_limits.list_webhook_event_types

- **Route**: `GET /v1/webhooks/event-types`
- **Auth**: `api_key_auth`
- **Signature**: `def list_webhook_event_types(*, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseWebhookEventTypeArray`
- **Returns (raw)**: `ApiResult[ApiResponseWebhookEventTypeArray, ListWebhookEventTypesErrorBody]`
- **Error**: `ListWebhookEventTypesErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseWebhookEventTypeArray` | `xarchive0/models/api_response_webhook_event_type_array.py` |
| `ListWebhookEventTypesErrorBody` | `xarchive0/errors/list_webhook_event_types_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

