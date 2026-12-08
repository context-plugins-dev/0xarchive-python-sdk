<!-- Generated file — do not edit; regenerated with the SDK. -->

# Hip3BuilderPerpsBreadth — operations

Accessor: `client.hip3_builder_perps_breadth` · Source: `xarchive0/apis/hip3_builder_perps_breadth.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.hip3_builder_perps_breadth.get_hip3_breadth_above_ma

- **Route**: `GET /v1/hyperliquid/hip3/breadth/above-ma`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hip3_breadth_above_ma(n: NVariantBhuskmOrInt, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, interval: IntervalOrStr | None = Interval._1M, cursor: str | None = None, limit: int | None = 100, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `n`
- **Params**: `n` — query · `start` — query · `end` — query · `interval` — query · `cursor` — query · `limit` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseMaBreadthReadingArray`
- **Returns (raw)**: `ApiResult[ApiResponseMaBreadthReadingArray, GetHip3BreadthAboveMaErrorBody]`
- **Error**: `GetHip3BreadthAboveMaErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `NVariantBhuskmOrInt` | `xarchive0/models/enums/n_variant_bhuskm.py` |
| `TimeInput` | `xarchive0/models/unions/time_input.py` |
| `TimeInputDict` | `xarchive0/models/unions/time_input.py` |
| `IntervalOrStr` | `xarchive0/models/enums/interval.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseMaBreadthReadingArray` | `xarchive0/models/api_response_ma_breadth_reading_array.py` |
| `GetHip3BreadthAboveMaErrorBody` | `xarchive0/errors/get_hip3_breadth_above_ma_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.hip3_builder_perps_breadth.get_hip3_breadth_above_ma_current

- **Route**: `GET /v1/hyperliquid/hip3/breadth/above-ma/current`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hip3_breadth_above_ma_current(n: NVariantBhuskmOrInt, *, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `n`
- **Params**: `n` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseMaBreadthReading`
- **Returns (raw)**: `ApiResult[ApiResponseMaBreadthReading, GetHip3BreadthAboveMaCurrentErrorBody]`
- **Error**: `GetHip3BreadthAboveMaCurrentErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `NVariantBhuskmOrInt` | `xarchive0/models/enums/n_variant_bhuskm.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseMaBreadthReading` | `xarchive0/models/api_response_ma_breadth_reading.py` |
| `GetHip3BreadthAboveMaCurrentErrorBody` | `xarchive0/errors/get_hip3_breadth_above_ma_current_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.hip3_builder_perps_breadth.get_hip3_breadth_above_vwap

- **Route**: `GET /v1/hyperliquid/hip3/breadth/above-vwap`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hip3_breadth_above_vwap(*, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, cursor: str | None = None, limit: int | None = 100, interval: IntervalOrStr | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `start` — query · `end` — query · `cursor` — query · `limit` — query · `interval` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseBreadthSnapshotArray`
- **Returns (raw)**: `ApiResult[ApiResponseBreadthSnapshotArray, GetHip3BreadthAboveVwapErrorBody]`
- **Error**: `GetHip3BreadthAboveVwapErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeInput` | `xarchive0/models/unions/time_input.py` |
| `TimeInputDict` | `xarchive0/models/unions/time_input.py` |
| `IntervalOrStr` | `xarchive0/models/enums/interval.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseBreadthSnapshotArray` | `xarchive0/models/api_response_breadth_snapshot_array.py` |
| `GetHip3BreadthAboveVwapErrorBody` | `xarchive0/errors/get_hip3_breadth_above_vwap_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.hip3_builder_perps_breadth.get_hip3_breadth_above_vwap_current

- **Route**: `GET /v1/hyperliquid/hip3/breadth/above-vwap/current`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hip3_breadth_above_vwap_current(*, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseBreadthSnapshot`
- **Returns (raw)**: `ApiResult[ApiResponseBreadthSnapshot, GetHip3BreadthAboveVwapCurrentErrorBody]`
- **Error**: `GetHip3BreadthAboveVwapCurrentErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseBreadthSnapshot` | `xarchive0/models/api_response_breadth_snapshot.py` |
| `GetHip3BreadthAboveVwapCurrentErrorBody` | `xarchive0/errors/get_hip3_breadth_above_vwap_current_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

