<!-- Generated file — do not edit; regenerated with the SDK. -->

# LighterLiquidations — operations

Accessor: `client.lighter_liquidations` · Source: `xarchive0/apis/lighter_liquidations.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.lighter_liquidations.get_lighter_liquidation_volume

- **Route**: `GET /v1/lighter/liquidations/{symbol}/volume`
- **Auth**: `api_key_auth`
- **Signature**: `def get_lighter_liquidation_volume(symbol: str, *, start: int | None = None, end: int | None = None, cursor: str | None = None, limit: int | None = 100, interval: IntervalOrStr | None = Interval._1H, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `start` — query · `end` — query · `cursor` — query · `limit` — query · `interval` — query
- **Returns (parsed)**: `ApiResponseLiquidationVolumeArray`
- **Returns (raw)**: `ApiResult[ApiResponseLiquidationVolumeArray, GetLighterLiquidationVolumeErrorBody]`
- **Error**: `GetLighterLiquidationVolumeErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IntervalOrStr` | `xarchive0/models/enums/interval.py` |
| `ApiResponseLiquidationVolumeArray` | `xarchive0/models/api_response_liquidation_volume_array.py` |
| `GetLighterLiquidationVolumeErrorBody` | `xarchive0/errors/get_lighter_liquidation_volume_error.py` |
| `Error` | `xarchive0/models/error.py` |

### client.lighter_liquidations.get_lighter_liquidations

- **Route**: `GET /v1/lighter/liquidations/{symbol}`
- **Auth**: `api_key_auth`
- **Signature**: `def get_lighter_liquidations(symbol: str, *, start: int | None = None, end: int | None = None, cursor: str | None = None, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `start` — query · `end` — query · `cursor` — query · `limit` — query
- **Returns (parsed)**: `ApiResponseLighterLiquidationArray`
- **Returns (raw)**: `ApiResult[ApiResponseLighterLiquidationArray, GetLighterLiquidationsErrorBody]`
- **Error**: `GetLighterLiquidationsErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApiResponseLighterLiquidationArray` | `xarchive0/models/api_response_lighter_liquidation_array.py` |
| `GetLighterLiquidationsErrorBody` | `xarchive0/errors/get_lighter_liquidations_error.py` |
| `Error` | `xarchive0/models/error.py` |

