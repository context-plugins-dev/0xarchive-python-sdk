<!-- Generated file — do not edit; regenerated with the SDK. -->

# HyperliquidConvenience — operations

Accessor: `client.hyperliquid_convenience` · Source: `xarchive0/apis/hyperliquid_convenience.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.hyperliquid_convenience.get_hyperliquid_cvd

- **Route**: `GET /v1/hyperliquid/cvd/{symbol}`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hyperliquid_cvd(symbol: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, interval: IntervalGetHyperliquidCvdOrStr | None = IntervalGetHyperliquidCvd._1H, cursor: str | None = None, limit: int | None = 500, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `start` — query · `end` — query · `interval` — query · `cursor` — query · `limit` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseCvdBucketArray`
- **Returns (raw)**: `ApiResult[ApiResponseCvdBucketArray, GetHyperliquidCvdErrorBody]`
- **Error**: `GetHyperliquidCvdErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeInput` | `xarchive0/models/unions/time_input.py` |
| `TimeInputDict` | `xarchive0/models/unions/time_input.py` |
| `IntervalGetHyperliquidCvdOrStr` | `xarchive0/models/enums/interval_get_hyperliquid_cvd.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseCvdBucketArray` | `xarchive0/models/api_response_cvd_bucket_array.py` |
| `GetHyperliquidCvdErrorBody` | `xarchive0/errors/get_hyperliquid_cvd_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.hyperliquid_convenience.get_hyperliquid_freshness

- **Route**: `GET /v1/hyperliquid/freshness/{symbol}`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hyperliquid_freshness(symbol: str, *, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseCoinFreshness`
- **Returns (raw)**: `ApiResult[ApiResponseCoinFreshness, GetHyperliquidFreshnessErrorBody]`
- **Error**: `GetHyperliquidFreshnessErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseCoinFreshness` | `xarchive0/models/api_response_coin_freshness.py` |
| `GetHyperliquidFreshnessErrorBody` | `xarchive0/errors/get_hyperliquid_freshness_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.hyperliquid_convenience.get_hyperliquid_liquidation_volume

- **Route**: `GET /v1/hyperliquid/liquidations/{symbol}/volume`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hyperliquid_liquidation_volume(symbol: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, interval: IntervalOrStr | None = None, limit: int | None = 100, cursor: str | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `start` — query · `end` — query · `interval` — query · `limit` — query · `cursor` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseLiquidationVolumeArray`
- **Returns (raw)**: `ApiResult[ApiResponseLiquidationVolumeArray, GetHyperliquidLiquidationVolumeErrorBody]`
- **Error**: `GetHyperliquidLiquidationVolumeErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeInput` | `xarchive0/models/unions/time_input.py` |
| `TimeInputDict` | `xarchive0/models/unions/time_input.py` |
| `IntervalOrStr` | `xarchive0/models/enums/interval.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseLiquidationVolumeArray` | `xarchive0/models/api_response_liquidation_volume_array.py` |
| `GetHyperliquidLiquidationVolumeErrorBody` | `xarchive0/errors/get_hyperliquid_liquidation_volume_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.hyperliquid_convenience.get_hyperliquid_price_history

- **Route**: `GET /v1/hyperliquid/prices/{symbol}`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hyperliquid_price_history(symbol: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, interval: IntervalOrStr | None = None, limit: int | None = 100, cursor: str | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `start` — query · `end` — query · `interval` — query · `limit` — query · `cursor` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponsePriceSnapshotArray`
- **Returns (raw)**: `ApiResult[ApiResponsePriceSnapshotArray, GetHyperliquidPriceHistoryErrorBody]`
- **Error**: `GetHyperliquidPriceHistoryErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeInput` | `xarchive0/models/unions/time_input.py` |
| `TimeInputDict` | `xarchive0/models/unions/time_input.py` |
| `IntervalOrStr` | `xarchive0/models/enums/interval.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponsePriceSnapshotArray` | `xarchive0/models/api_response_price_snapshot_array.py` |
| `GetHyperliquidPriceHistoryErrorBody` | `xarchive0/errors/get_hyperliquid_price_history_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.hyperliquid_convenience.get_hyperliquid_summary

- **Route**: `GET /v1/hyperliquid/summary/{symbol}`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hyperliquid_summary(symbol: str, *, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseCoinSummary`
- **Returns (raw)**: `ApiResult[ApiResponseCoinSummary, GetHyperliquidSummaryErrorBody]`
- **Error**: `GetHyperliquidSummaryErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseCoinSummary` | `xarchive0/models/api_response_coin_summary.py` |
| `GetHyperliquidSummaryErrorBody` | `xarchive0/errors/get_hyperliquid_summary_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

