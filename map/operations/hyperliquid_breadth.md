<!-- Generated file — do not edit; regenerated with the SDK. -->

# HyperliquidBreadth — operations

Accessor: `client.hyperliquid_breadth` · Source: `xarchive0/apis/hyperliquid_breadth.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.hyperliquid_breadth.get_breadth_above_vwap

- **Route**: `GET /v1/hyperliquid/breadth/above-vwap`
- **Auth**: `api_key_auth`
- **Signature**: `def get_breadth_above_vwap(*, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, cursor: str | None = None, limit: int | None = 100, interval: Interval0XArchiveHyperliquidBreadthApiOrStr | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `start` — query · `end` — query · `cursor` — query · `limit` — query · `interval` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseBreadthSnapshotArray0XArchiveHyperliquidBreadthApi`
- **Returns (raw)**: `ApiResult[ApiResponseBreadthSnapshotArray0XArchiveHyperliquidBreadthApi, GetBreadthAboveVwapErrorBody]`
- **Error**: `GetBreadthAboveVwapErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeInput` | `xarchive0/models/unions/time_input.py` |
| `TimeInputDict` | `xarchive0/models/unions/time_input.py` |
| `Interval0XArchiveHyperliquidBreadthApiOrStr` | `xarchive0/models/enums/interval0_x_archive_hyperliquid_breadth_api.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseBreadthSnapshotArray0XArchiveHyperliquidBreadthApi` | `xarchive0/models/api_response_breadth_snapshot_array0_x_archive_hyperliquid_breadth_api.py` |
| `GetBreadthAboveVwapErrorBody` | `xarchive0/errors/get_breadth_above_vwap_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.hyperliquid_breadth.get_breadth_above_vwap_current

- **Route**: `GET /v1/hyperliquid/breadth/above-vwap/current`
- **Auth**: `api_key_auth`
- **Signature**: `def get_breadth_above_vwap_current(*, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseBreadthSnapshot0XArchiveHyperliquidBreadthApi`
- **Returns (raw)**: `ApiResult[ApiResponseBreadthSnapshot0XArchiveHyperliquidBreadthApi, GetBreadthAboveVwapCurrentErrorBody]`
- **Error**: `GetBreadthAboveVwapCurrentErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseBreadthSnapshot0XArchiveHyperliquidBreadthApi` | `xarchive0/models/api_response_breadth_snapshot0_x_archive_hyperliquid_breadth_api.py` |
| `GetBreadthAboveVwapCurrentErrorBody` | `xarchive0/errors/get_breadth_above_vwap_current_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

