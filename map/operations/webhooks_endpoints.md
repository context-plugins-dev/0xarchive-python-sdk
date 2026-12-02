<!-- Generated file — do not edit; regenerated with the SDK. -->

# WebhooksEndpoints — operations

Accessor: `client.webhooks_endpoints` · Source: `xarchive0/apis/webhooks_endpoints.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.webhooks_endpoints.create_webhook_endpoint

- **Route**: `POST /v1/webhooks/endpoints`
- **Auth**: `api_key_auth`
- **Signature**: `def create_webhook_endpoint(body: WebhookEndpointCreateRequest | WebhookEndpointCreateRequestDict, *, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `x_archive_version0` — header `0xArchive-Version` · `body` — JSON body
- **Returns (parsed)**: `ApiResponseWebhookEndpointCreated`
- **Returns (raw)**: `ApiResult[ApiResponseWebhookEndpointCreated, CreateWebhookEndpointErrorBody]`
- **Error**: `CreateWebhookEndpointErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WebhookEndpointCreateRequest` | `xarchive0/models/webhook_endpoint_create_request.py` |
| `WebhookEndpointCreateRequestDict` | `xarchive0/models/webhook_endpoint_create_request.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseWebhookEndpointCreated` | `xarchive0/models/api_response_webhook_endpoint_created.py` |
| `CreateWebhookEndpointErrorBody` | `xarchive0/errors/create_webhook_endpoint_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.webhooks_endpoints.delete_webhook_endpoint

- **Route**: `DELETE /v1/webhooks/endpoints/{id}`
- **Auth**: `api_key_auth`
- **Signature**: `def delete_webhook_endpoint(id_: UUID, *, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseWebhookAck`
- **Returns (raw)**: `ApiResult[ApiResponseWebhookAck, DeleteWebhookEndpointErrorBody]`
- **Error**: `DeleteWebhookEndpointErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseWebhookAck` | `xarchive0/models/api_response_webhook_ack.py` |
| `DeleteWebhookEndpointErrorBody` | `xarchive0/errors/delete_webhook_endpoint_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.webhooks_endpoints.enable_webhook_endpoint

- **Route**: `POST /v1/webhooks/endpoints/{id}/enable`
- **Auth**: `api_key_auth`
- **Signature**: `def enable_webhook_endpoint(id_: UUID, *, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseWebhookAck`
- **Returns (raw)**: `ApiResult[ApiResponseWebhookAck, EnableWebhookEndpointErrorBody]`
- **Error**: `EnableWebhookEndpointErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseWebhookAck` | `xarchive0/models/api_response_webhook_ack.py` |
| `EnableWebhookEndpointErrorBody` | `xarchive0/errors/enable_webhook_endpoint_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.webhooks_endpoints.list_webhook_endpoints

- **Route**: `GET /v1/webhooks/endpoints`
- **Auth**: `api_key_auth`
- **Signature**: `def list_webhook_endpoints(*, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseWebhookEndpointArray`
- **Returns (raw)**: `ApiResult[ApiResponseWebhookEndpointArray, ListWebhookEndpointsErrorBody]`
- **Error**: `ListWebhookEndpointsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseWebhookEndpointArray` | `xarchive0/models/api_response_webhook_endpoint_array.py` |
| `ListWebhookEndpointsErrorBody` | `xarchive0/errors/list_webhook_endpoints_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.webhooks_endpoints.rotate_webhook_endpoint_secret

- **Route**: `POST /v1/webhooks/endpoints/{id}/rotate`
- **Auth**: `api_key_auth`
- **Signature**: `def rotate_webhook_endpoint_secret(id_: UUID, *, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseWebhookEndpointSecret`
- **Returns (raw)**: `ApiResult[ApiResponseWebhookEndpointSecret, RotateWebhookEndpointSecretErrorBody]`
- **Error**: `RotateWebhookEndpointSecretErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseWebhookEndpointSecret` | `xarchive0/models/api_response_webhook_endpoint_secret.py` |
| `RotateWebhookEndpointSecretErrorBody` | `xarchive0/errors/rotate_webhook_endpoint_secret_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.webhooks_endpoints.test_webhook_endpoint

- **Route**: `POST /v1/webhooks/endpoints/{id}/test`
- **Auth**: `api_key_auth`
- **Signature**: `def test_webhook_endpoint(id_: UUID, *, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseWebhookDeliveryQueued`
- **Returns (raw)**: `ApiResult[ApiResponseWebhookDeliveryQueued, TestWebhookEndpointErrorBody]`
- **Error**: `TestWebhookEndpointErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 404, 409, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseWebhookDeliveryQueued` | `xarchive0/models/api_response_webhook_delivery_queued.py` |
| `TestWebhookEndpointErrorBody` | `xarchive0/errors/test_webhook_endpoint_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

