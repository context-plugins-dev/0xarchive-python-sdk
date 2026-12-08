<!-- Generated file — do not edit; regenerated with the SDK. -->

# Hip3BuilderPerpsLiquidations — operations

Accessor: `client.hip3_builder_perps_liquidations` · Source: `xarchive0/apis/hip3_builder_perps_liquidations.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.hip3_builder_perps_liquidations.get_hip3_liquidation_volume

- **Route**: `GET /v1/hyperliquid/hip3/liquidations/{symbol}/volume`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hip3_liquidation_volume(symbol: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, cursor: str | None = None, limit: int | None = 100, interval: IntervalOrStr | None = Interval._1H, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `start` — query · `end` — query · `cursor` — query · `limit` — query · `interval` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseLiquidationVolumeArray`
- **Returns (raw)**: `ApiResult[ApiResponseLiquidationVolumeArray, GetHip3LiquidationVolumeErrorBody]`
- **Error**: `GetHip3LiquidationVolumeErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeInput` | `xarchive0/models/unions/time_input.py` |
| `TimeInputDict` | `xarchive0/models/unions/time_input.py` |
| `IntervalOrStr` | `xarchive0/models/enums/interval.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseLiquidationVolumeArray` | `xarchive0/models/api_response_liquidation_volume_array.py` |
| `GetHip3LiquidationVolumeErrorBody` | `xarchive0/errors/get_hip3_liquidation_volume_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.hip3_builder_perps_liquidations.get_hip3_liquidations

- **Route**: `GET /v1/hyperliquid/hip3/liquidations/{symbol}`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hip3_liquidations(symbol: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, cursor: str | None = None, limit: int | None = 100, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `start` — query · `end` — query · `cursor` — query · `limit` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseLiquidationArray`
- **Returns (raw)**: `ApiResult[ApiResponseLiquidationArray, GetHip3LiquidationsErrorBody]`
- **Error**: `GetHip3LiquidationsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeInput` | `xarchive0/models/unions/time_input.py` |
| `TimeInputDict` | `xarchive0/models/unions/time_input.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseLiquidationArray` | `xarchive0/models/api_response_liquidation_array.py` |
| `GetHip3LiquidationsErrorBody` | `xarchive0/errors/get_hip3_liquidations_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

