<!-- Generated file — do not edit; regenerated with the SDK. -->

# WebhooksPreviews — operations

Accessor: `client.webhooks_previews` · Source: `xarchive0/apis/webhooks_previews.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.webhooks_previews.dry_run_webhook_subscription

- **Route**: `POST /v1/webhooks/subscriptions/dry-run`
- **Auth**: `api_key_auth`
- **Signature**: `def dry_run_webhook_subscription(body: WebhookDryRunRequest | WebhookDryRunRequestDict, *, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `x_archive_version0` — header `0xArchive-Version` · `body` — JSON body
- **Returns (parsed)**: `ApiResponseWebhookDryRun`
- **Returns (raw)**: `ApiResult[ApiResponseWebhookDryRun, DryRunWebhookSubscriptionErrorBody]`
- **Error**: `DryRunWebhookSubscriptionErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 429, 503, 504] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WebhookDryRunRequest` | `xarchive0/models/webhook_dry_run_request.py` |
| `WebhookDryRunRequestDict` | `xarchive0/models/webhook_dry_run_request.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseWebhookDryRun` | `xarchive0/models/api_response_webhook_dry_run.py` |
| `DryRunWebhookSubscriptionErrorBody` | `xarchive0/errors/dry_run_webhook_subscription_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.webhooks_previews.estimate_webhook_subscription

- **Route**: `POST /v1/webhooks/subscriptions/estimate`
- **Auth**: `api_key_auth`
- **Signature**: `def estimate_webhook_subscription(body: WebhookEstimateRequest | WebhookEstimateRequestDict, *, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `x_archive_version0` — header `0xArchive-Version` · `body` — JSON body
- **Returns (parsed)**: `ApiResponseWebhookEstimate`
- **Returns (raw)**: `ApiResult[ApiResponseWebhookEstimate, EstimateWebhookSubscriptionErrorBody]`
- **Error**: `EstimateWebhookSubscriptionErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 429, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `WebhookEstimateRequest` | `xarchive0/models/webhook_estimate_request.py` |
| `WebhookEstimateRequestDict` | `xarchive0/models/webhook_estimate_request.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseWebhookEstimate` | `xarchive0/models/api_response_webhook_estimate.py` |
| `EstimateWebhookSubscriptionErrorBody` | `xarchive0/errors/estimate_webhook_subscription_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

