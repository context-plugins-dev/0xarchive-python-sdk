<!-- Generated file — do not edit; regenerated with the SDK. -->

# Hip3BuilderPerpsConvenience — operations

Accessor: `client.hip3_builder_perps_convenience` · Source: `xarchive0/apis/hip3_builder_perps_convenience.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.hip3_builder_perps_convenience.get_hip3_cvd

- **Route**: `GET /v1/hyperliquid/hip3/cvd/{symbol}`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hip3_cvd(symbol: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, interval: IntervalGetHip3CvdOrStr | None = IntervalGetHip3Cvd._1H, cursor: str | None = None, limit: int | None = 500, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `start` — query · `end` — query · `interval` — query · `cursor` — query · `limit` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseCvdBucketArray`
- **Returns (raw)**: `ApiResult[ApiResponseCvdBucketArray, GetHip3CvdErrorBody]`
- **Error**: `GetHip3CvdErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeInput` | `xarchive0/models/unions/time_input.py` |
| `TimeInputDict` | `xarchive0/models/unions/time_input.py` |
| `IntervalGetHip3CvdOrStr` | `xarchive0/models/enums/interval_get_hip3_cvd.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseCvdBucketArray` | `xarchive0/models/api_response_cvd_bucket_array.py` |
| `GetHip3CvdErrorBody` | `xarchive0/errors/get_hip3_cvd_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.hip3_builder_perps_convenience.get_hip3_freshness

- **Route**: `GET /v1/hyperliquid/hip3/freshness/{symbol}`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hip3_freshness(symbol: str, *, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseCoinFreshness`
- **Returns (raw)**: `ApiResult[ApiResponseCoinFreshness, GetHip3FreshnessErrorBody]`
- **Error**: `GetHip3FreshnessErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseCoinFreshness` | `xarchive0/models/api_response_coin_freshness.py` |
| `GetHip3FreshnessErrorBody` | `xarchive0/errors/get_hip3_freshness_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.hip3_builder_perps_convenience.get_hip3_price_history

- **Route**: `GET /v1/hyperliquid/hip3/prices/{symbol}`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hip3_price_history(symbol: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, interval: IntervalOrStr | None = None, limit: int | None = 100, cursor: str | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `start` — query · `end` — query · `interval` — query · `limit` — query · `cursor` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponsePriceSnapshotArray`
- **Returns (raw)**: `ApiResult[ApiResponsePriceSnapshotArray, GetHip3PriceHistoryErrorBody]`
- **Error**: `GetHip3PriceHistoryErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeInput` | `xarchive0/models/unions/time_input.py` |
| `TimeInputDict` | `xarchive0/models/unions/time_input.py` |
| `IntervalOrStr` | `xarchive0/models/enums/interval.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponsePriceSnapshotArray` | `xarchive0/models/api_response_price_snapshot_array.py` |
| `GetHip3PriceHistoryErrorBody` | `xarchive0/errors/get_hip3_price_history_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.hip3_builder_perps_convenience.get_hip3_summary

- **Route**: `GET /v1/hyperliquid/hip3/summary/{symbol}`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hip3_summary(symbol: str, *, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseCoinSummary`
- **Returns (raw)**: `ApiResult[ApiResponseCoinSummary, GetHip3SummaryErrorBody]`
- **Error**: `GetHip3SummaryErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseCoinSummary` | `xarchive0/models/api_response_coin_summary.py` |
| `GetHip3SummaryErrorBody` | `xarchive0/errors/get_hip3_summary_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

