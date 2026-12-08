<!-- Generated file — do not edit; regenerated with the SDK. -->

# Hip4OutcomesConvenience — operations

Accessor: `client.hip4_outcomes_convenience` · Source: `xarchive0/apis/hip4_outcomes_convenience.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.hip4_outcomes_convenience.get_hip4_freshness

- **Route**: `GET /v1/hyperliquid/hip4/freshness/{symbol}`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hip4_freshness(symbol: str, *, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseCoinFreshness`
- **Returns (raw)**: `ApiResult[ApiResponseCoinFreshness, GetHip4FreshnessErrorBody]`
- **Error**: `GetHip4FreshnessErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseCoinFreshness` | `xarchive0/models/api_response_coin_freshness.py` |
| `GetHip4FreshnessErrorBody` | `xarchive0/errors/get_hip4_freshness_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.hip4_outcomes_convenience.get_hip4_price_history

- **Route**: `GET /v1/hyperliquid/hip4/prices/{symbol}`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hip4_price_history(symbol: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, interval: IntervalOrStr | None = None, limit: int | None = 100, cursor: str | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `start` — query · `end` — query · `interval` — query · `limit` — query · `cursor` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponsePriceSnapshotArray`
- **Returns (raw)**: `ApiResult[ApiResponsePriceSnapshotArray, GetHip4PriceHistoryErrorBody]`
- **Error**: `GetHip4PriceHistoryErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeInput` | `xarchive0/models/unions/time_input.py` |
| `TimeInputDict` | `xarchive0/models/unions/time_input.py` |
| `IntervalOrStr` | `xarchive0/models/enums/interval.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponsePriceSnapshotArray` | `xarchive0/models/api_response_price_snapshot_array.py` |
| `GetHip4PriceHistoryErrorBody` | `xarchive0/errors/get_hip4_price_history_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.hip4_outcomes_convenience.get_hip4_summary

- **Route**: `GET /v1/hyperliquid/hip4/summary/{symbol}`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hip4_summary(symbol: str, *, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseCoinSummary`
- **Returns (raw)**: `ApiResult[ApiResponseCoinSummary, GetHip4SummaryErrorBody]`
- **Error**: `GetHip4SummaryErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseCoinSummary` | `xarchive0/models/api_response_coin_summary.py` |
| `GetHip4SummaryErrorBody` | `xarchive0/errors/get_hip4_summary_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

