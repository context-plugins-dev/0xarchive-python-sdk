<!-- Generated file — do not edit; regenerated with the SDK. -->

# Hip4OutcomesOutcomes — operations

Accessor: `client.hip4_outcomes_outcomes` · Source: `xarchive0/apis/hip4_outcomes_outcomes.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.hip4_outcomes_outcomes.get_hip4_outcome

- **Route**: `GET /v1/hyperliquid/hip4/outcomes/{outcome_id}`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hip4_outcome(outcome_id: int, *, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `outcome_id`
- **Params**: `outcome_id` — path · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseHip4OutcomeAggregate`
- **Returns (raw)**: `ApiResult[ApiResponseHip4OutcomeAggregate, GetHip4OutcomeErrorBody]`
- **Error**: `GetHip4OutcomeErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseHip4OutcomeAggregate` | `xarchive0/models/api_response_hip4_outcome_aggregate.py` |
| `GetHip4OutcomeErrorBody` | `xarchive0/errors/get_hip4_outcome_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.hip4_outcomes_outcomes.get_hip4_outcome_by_slug

- **Route**: `GET /v1/hyperliquid/hip4/outcomes/by-slug/{slug}`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hip4_outcome_by_slug(slug: str, *, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `slug`
- **Params**: `slug` — path · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseHip4OutcomeAggregate`
- **Returns (raw)**: `ApiResult[ApiResponseHip4OutcomeAggregate, GetHip4OutcomeBySlugErrorBody]`
- **Error**: `GetHip4OutcomeBySlugErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseHip4OutcomeAggregate` | `xarchive0/models/api_response_hip4_outcome_aggregate.py` |
| `GetHip4OutcomeBySlugErrorBody` | `xarchive0/errors/get_hip4_outcome_by_slug_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.hip4_outcomes_outcomes.list_hip4_outcomes

- **Route**: `GET /v1/hyperliquid/hip4/outcomes`
- **Auth**: `api_key_auth`
- **Signature**: `def list_hip4_outcomes(*, is_settled: bool | None = None, slug: str | None = None, cursor: str | None = None, limit: int | None = 100, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `is_settled` — query · `slug` — query · `cursor` — query · `limit` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseHip4OutcomeAggregateArray`
- **Returns (raw)**: `ApiResult[ApiResponseHip4OutcomeAggregateArray, ListHip4OutcomesErrorBody]`
- **Error**: `ListHip4OutcomesErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseHip4OutcomeAggregateArray` | `xarchive0/models/api_response_hip4_outcome_aggregate_array.py` |
| `ListHip4OutcomesErrorBody` | `xarchive0/errors/list_hip4_outcomes_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

