<!-- Generated file — do not edit; regenerated with the SDK. -->

# Hip3BuilderPerpsBreadth — operations

Accessor: `client.hip3_builder_perps_breadth` · Source: `xarchive0/apis/hip3_builder_perps_breadth.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.hip3_builder_perps_breadth.get_hip3_breadth_above_vwap

- **Route**: `GET /v1/hyperliquid/hip3/breadth/above-vwap`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hip3_breadth_above_vwap(*, start: int | None = None, end: int | None = None, cursor: str | None = None, limit: int | None = 100, interval: IntervalOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `start` — query · `end` — query · `cursor` — query · `limit` — query · `interval` — query
- **Returns (parsed)**: `ApiResponseBreadthSnapshotArray`
- **Returns (raw)**: `ApiResult[ApiResponseBreadthSnapshotArray, GetHip3BreadthAboveVwapErrorBody]`
- **Error**: `GetHip3BreadthAboveVwapErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IntervalOrStr` | `xarchive0/models/enums/interval.py` |
| `ApiResponseBreadthSnapshotArray` | `xarchive0/models/api_response_breadth_snapshot_array.py` |
| `GetHip3BreadthAboveVwapErrorBody` | `xarchive0/errors/get_hip3_breadth_above_vwap_error.py` |
| `Error` | `xarchive0/models/error.py` |

### client.hip3_builder_perps_breadth.get_hip3_breadth_above_vwap_current

- **Route**: `GET /v1/hyperliquid/hip3/breadth/above-vwap/current`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hip3_breadth_above_vwap_current(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `ApiResponseBreadthSnapshot`
- **Returns (raw)**: `ApiResult[ApiResponseBreadthSnapshot, GetHip3BreadthAboveVwapCurrentErrorBody]`
- **Error**: `GetHip3BreadthAboveVwapCurrentErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApiResponseBreadthSnapshot` | `xarchive0/models/api_response_breadth_snapshot.py` |
| `GetHip3BreadthAboveVwapCurrentErrorBody` | `xarchive0/errors/get_hip3_breadth_above_vwap_current_error.py` |
| `Error` | `xarchive0/models/error.py` |

