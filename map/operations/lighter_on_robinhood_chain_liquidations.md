<!-- Generated file — do not edit; regenerated with the SDK. -->

# LighterOnRobinhoodChainLiquidations — operations

Accessor: `client.lighter_on_robinhood_chain_liquidations` · Source: `xarchive0/apis/lighter_on_robinhood_chain_liquidations.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.lighter_on_robinhood_chain_liquidations.get_rh_lighter_liquidation_volume

- **Route**: `GET /v1/rh-lighter/liquidations/{symbol}/volume`
- **Auth**: `api_key_auth`
- **Signature**: `def get_rh_lighter_liquidation_volume(symbol: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, cursor: str | None = None, limit: int | None = 100, interval: Interval0XArchiveHyperliquidBreadthApiOrStr | None = Interval0XArchiveHyperliquidBreadthApi._1H, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `start` — query · `end` — query · `cursor` — query · `limit` — query · `interval` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseLighterLiquidationVolumeArray`
- **Returns (raw)**: `ApiResult[ApiResponseLighterLiquidationVolumeArray, GetRhLighterLiquidationVolumeErrorBody]`
- **Error**: `GetRhLighterLiquidationVolumeErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeInput` | `xarchive0/models/unions/time_input.py` |
| `TimeInputDict` | `xarchive0/models/unions/time_input.py` |
| `Interval0XArchiveHyperliquidBreadthApiOrStr` | `xarchive0/models/enums/interval0_x_archive_hyperliquid_breadth_api.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseLighterLiquidationVolumeArray` | `xarchive0/models/api_response_lighter_liquidation_volume_array.py` |
| `GetRhLighterLiquidationVolumeErrorBody` | `xarchive0/errors/get_rh_lighter_liquidation_volume_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.lighter_on_robinhood_chain_liquidations.get_rh_lighter_liquidations

- **Route**: `GET /v1/rh-lighter/liquidations/{symbol}`
- **Auth**: `api_key_auth`
- **Signature**: `def get_rh_lighter_liquidations(symbol: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, cursor: str | None = None, limit: int | None = 100, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `start` — query · `end` — query · `cursor` — query · `limit` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseLighterLiquidationArray0XArchiveLighterOnRobinhoodChainLiquidationsApi`
- **Returns (raw)**: `ApiResult[ApiResponseLighterLiquidationArray0XArchiveLighterOnRobinhoodChainLiquidationsApi, GetRhLighterLiquidationsErrorBody]`
- **Error**: `GetRhLighterLiquidationsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeInput` | `xarchive0/models/unions/time_input.py` |
| `TimeInputDict` | `xarchive0/models/unions/time_input.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseLighterLiquidationArray0XArchiveLighterOnRobinhoodChainLiquidationsApi` | `xarchive0/models/api_response_lighter_liquidation_array0_x_archive_lighter_on_robinhood_chain_liquidations_api.py` |
| `GetRhLighterLiquidationsErrorBody` | `xarchive0/errors/get_rh_lighter_liquidations_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

