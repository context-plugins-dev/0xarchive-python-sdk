<!-- Generated file — do not edit; regenerated with the SDK. -->

# LighterOnRobinhoodChainCandles — operations

Accessor: `client.lighter_on_robinhood_chain_candles` · Source: `xarchive0/apis/lighter_on_robinhood_chain_candles.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.lighter_on_robinhood_chain_candles.get_rh_lighter_candles

- **Route**: `GET /v1/rh-lighter/candles/{symbol}`
- **Auth**: `api_key_auth`
- **Signature**: `def get_rh_lighter_candles(symbol: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, interval: Interval0XArchiveHip3BuilderPerpsCandlesApiOrStr | None = Interval0XArchiveHip3BuilderPerpsCandlesApi._1H, cursor: str | None = None, limit: int | None = 100, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `start` — query · `end` — query · `interval` — query · `cursor` — query · `limit` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseCandleArray0XArchiveLighterOnRobinhoodChainCandlesApi`
- **Returns (raw)**: `ApiResult[ApiResponseCandleArray0XArchiveLighterOnRobinhoodChainCandlesApi, GetRhLighterCandlesErrorBody]`
- **Error**: `GetRhLighterCandlesErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeInput` | `xarchive0/models/unions/time_input.py` |
| `TimeInputDict` | `xarchive0/models/unions/time_input.py` |
| `Interval0XArchiveHip3BuilderPerpsCandlesApiOrStr` | `xarchive0/models/enums/interval0_x_archive_hip3_builder_perps_candles_api.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseCandleArray0XArchiveLighterOnRobinhoodChainCandlesApi` | `xarchive0/models/api_response_candle_array0_x_archive_lighter_on_robinhood_chain_candles_api.py` |
| `GetRhLighterCandlesErrorBody` | `xarchive0/errors/get_rh_lighter_candles_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

