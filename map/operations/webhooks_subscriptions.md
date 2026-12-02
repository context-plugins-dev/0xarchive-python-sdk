<!-- Generated file — do not edit; regenerated with the SDK. -->

# WebhooksSubscriptions — operations

Accessor: `client.webhooks_subscriptions` · Source: `xarchive0/apis/webhooks_subscriptions.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.webhooks_subscriptions.create_webhook_subscription

- **Route**: `POST /v1/webhooks/subscriptions`
- **Auth**: `api_key_auth`
- **Signature**: `def create_webhook_subscription(body: WebhookSubscriptionCreateRequest | WebhookSubscriptionCreateRequestDict, *, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `x_archive_version0` — header `0xArchive-Version` · `body` — JSON body
- **Returns (parsed)**: `ApiResponseWebhookSubscription`
- **Returns (raw)**: `ApiResult[ApiResponseWebhookSubscription, CreateWebhookSubscriptionErrorBody]`
- **Error**: `CreateWebhookSubscriptionErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WebhookSubscriptionCreateRequest` | `xarchive0/models/webhook_subscription_create_request.py` |
| `WebhookSubscriptionCreateRequestDict` | `xarchive0/models/webhook_subscription_create_request.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseWebhookSubscription` | `xarchive0/models/api_response_webhook_subscription.py` |
| `CreateWebhookSubscriptionErrorBody` | `xarchive0/errors/create_webhook_subscription_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.webhooks_subscriptions.delete_webhook_subscription

- **Route**: `DELETE /v1/webhooks/subscriptions/{id}`
- **Auth**: `api_key_auth`
- **Signature**: `def delete_webhook_subscription(id_: UUID, *, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseWebhookAck`
- **Returns (raw)**: `ApiResult[ApiResponseWebhookAck, DeleteWebhookSubscriptionErrorBody]`
- **Error**: `DeleteWebhookSubscriptionErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseWebhookAck` | `xarchive0/models/api_response_webhook_ack.py` |
| `DeleteWebhookSubscriptionErrorBody` | `xarchive0/errors/delete_webhook_subscription_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.webhooks_subscriptions.list_webhook_subscriptions

- **Route**: `GET /v1/webhooks/subscriptions`
- **Auth**: `api_key_auth`
- **Signature**: `def list_webhook_subscriptions(*, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseWebhookSubscriptionArray`
- **Returns (raw)**: `ApiResult[ApiResponseWebhookSubscriptionArray, ListWebhookSubscriptionsErrorBody]`
- **Error**: `ListWebhookSubscriptionsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseWebhookSubscriptionArray` | `xarchive0/models/api_response_webhook_subscription_array.py` |
| `ListWebhookSubscriptionsErrorBody` | `xarchive0/errors/list_webhook_subscriptions_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.webhooks_subscriptions.resume_all_webhook_subscriptions

- **Route**: `POST /v1/webhooks/subscriptions/resume`
- **Auth**: `api_key_auth`
- **Signature**: `def resume_all_webhook_subscriptions(*, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseWebhookSubscriptionResumeAll`
- **Returns (raw)**: `ApiResult[ApiResponseWebhookSubscriptionResumeAll, ResumeAllWebhookSubscriptionsErrorBody]`
- **Error**: `ResumeAllWebhookSubscriptionsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 409, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseWebhookSubscriptionResumeAll` | `xarchive0/models/api_response_webhook_subscription_resume_all.py` |
| `ResumeAllWebhookSubscriptionsErrorBody` | `xarchive0/errors/resume_all_webhook_subscriptions_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.webhooks_subscriptions.resume_webhook_subscription

- **Route**: `POST /v1/webhooks/subscriptions/{id}/resume`
- **Auth**: `api_key_auth`
- **Signature**: `def resume_webhook_subscription(id_: UUID, *, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseWebhookSubscriptionResume`
- **Returns (raw)**: `ApiResult[ApiResponseWebhookSubscriptionResume, ResumeWebhookSubscriptionErrorBody]`
- **Error**: `ResumeWebhookSubscriptionErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 404, 409, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseWebhookSubscriptionResume` | `xarchive0/models/api_response_webhook_subscription_resume.py` |
| `ResumeWebhookSubscriptionErrorBody` | `xarchive0/errors/resume_webhook_subscription_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.webhooks_subscriptions.update_webhook_subscription

- **Route**: `PATCH /v1/webhooks/subscriptions/{id}`
- **Auth**: `api_key_auth`
- **Signature**: `def update_webhook_subscription(id_: UUID, body: WebhookSubscriptionUpdateRequest | WebhookSubscriptionUpdateRequestDict, *, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `body`
- **Params**: `id_` — path `id` · `x_archive_version0` — header `0xArchive-Version` · `body` — JSON body
- **Returns (parsed)**: `ApiResponseWebhookSubscription`
- **Returns (raw)**: `ApiResult[ApiResponseWebhookSubscription, UpdateWebhookSubscriptionErrorBody]`
- **Error**: `UpdateWebhookSubscriptionErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WebhookSubscriptionUpdateRequest` | `xarchive0/models/webhook_subscription_update_request.py` |
| `WebhookSubscriptionUpdateRequestDict` | `xarchive0/models/webhook_subscription_update_request.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseWebhookSubscription` | `xarchive0/models/api_response_webhook_subscription.py` |
| `UpdateWebhookSubscriptionErrorBody` | `xarchive0/errors/update_webhook_subscription_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

