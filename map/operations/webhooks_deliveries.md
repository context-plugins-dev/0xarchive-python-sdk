<!-- Generated file — do not edit; regenerated with the SDK. -->

# WebhooksDeliveries — operations

Accessor: `client.webhooks_deliveries` · Source: `xarchive0/apis/webhooks_deliveries.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.webhooks_deliveries.list_webhook_deliveries

- **Route**: `GET /v1/webhooks/endpoints/{id}/deliveries`
- **Auth**: `api_key_auth`
- **Signature**: `def list_webhook_deliveries(id_: UUID, *, limit: int | None = 50, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `limit` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseWebhookDeliveryArray`
- **Returns (raw)**: `ApiResult[ApiResponseWebhookDeliveryArray, ListWebhookDeliveriesErrorBody]`
- **Error**: `ListWebhookDeliveriesErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseWebhookDeliveryArray` | `xarchive0/models/api_response_webhook_delivery_array.py` |
| `ListWebhookDeliveriesErrorBody` | `xarchive0/errors/list_webhook_deliveries_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.webhooks_deliveries.redeliver_webhook_delivery

- **Route**: `POST /v1/webhooks/deliveries/{id}/redeliver`
- **Auth**: `api_key_auth`
- **Signature**: `def redeliver_webhook_delivery(id_: UUID, *, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseWebhookRedelivery`
- **Returns (raw)**: `ApiResult[ApiResponseWebhookRedelivery, RedeliverWebhookDeliveryErrorBody]`
- **Error**: `RedeliverWebhookDeliveryErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 404, 409, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseWebhookRedelivery` | `xarchive0/models/api_response_webhook_redelivery.py` |
| `RedeliverWebhookDeliveryErrorBody` | `xarchive0/errors/redeliver_webhook_delivery_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

