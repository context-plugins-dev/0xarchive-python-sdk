<!-- Generated file — do not edit; regenerated with the SDK. -->

# LighterOnRobinhoodChainConvenience — operations

Accessor: `client.lighter_on_robinhood_chain_convenience` · Source: `xarchive0/apis/lighter_on_robinhood_chain_convenience.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.lighter_on_robinhood_chain_convenience.get_rh_lighter_freshness

- **Route**: `GET /v1/rh-lighter/freshness/{symbol}`
- **Auth**: `api_key_auth`
- **Signature**: `def get_rh_lighter_freshness(symbol: str, *, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseCoinFreshness0XArchiveLighterOnRobinhoodChainConvenienceApi`
- **Returns (raw)**: `ApiResult[ApiResponseCoinFreshness0XArchiveLighterOnRobinhoodChainConvenienceApi, GetRhLighterFreshnessErrorBody]`
- **Error**: `GetRhLighterFreshnessErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseCoinFreshness0XArchiveLighterOnRobinhoodChainConvenienceApi` | `xarchive0/models/api_response_coin_freshness0_x_archive_lighter_on_robinhood_chain_convenience_api.py` |
| `GetRhLighterFreshnessErrorBody` | `xarchive0/errors/get_rh_lighter_freshness_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.lighter_on_robinhood_chain_convenience.get_rh_lighter_price_history

- **Route**: `GET /v1/rh-lighter/prices/{symbol}`
- **Auth**: `api_key_auth`
- **Signature**: `def get_rh_lighter_price_history(symbol: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, interval: Interval0XArchiveHyperliquidBreadthApiOrStr | None = None, limit: int | None = 100, cursor: str | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `start` — query · `end` — query · `interval` — query · `limit` — query · `cursor` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponsePriceSnapshotArray0XArchiveLighterOnRobinhoodChainConvenienceApi`
- **Returns (raw)**: `ApiResult[ApiResponsePriceSnapshotArray0XArchiveLighterOnRobinhoodChainConvenienceApi, GetRhLighterPriceHistoryErrorBody]`
- **Error**: `GetRhLighterPriceHistoryErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeInput` | `xarchive0/models/unions/time_input.py` |
| `TimeInputDict` | `xarchive0/models/unions/time_input.py` |
| `Interval0XArchiveHyperliquidBreadthApiOrStr` | `xarchive0/models/enums/interval0_x_archive_hyperliquid_breadth_api.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponsePriceSnapshotArray0XArchiveLighterOnRobinhoodChainConvenienceApi` | `xarchive0/models/api_response_price_snapshot_array0_x_archive_lighter_on_robinhood_chain_convenience_api.py` |
| `GetRhLighterPriceHistoryErrorBody` | `xarchive0/errors/get_rh_lighter_price_history_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.lighter_on_robinhood_chain_convenience.get_rh_lighter_summary

- **Route**: `GET /v1/rh-lighter/summary/{symbol}`
- **Auth**: `api_key_auth`
- **Signature**: `def get_rh_lighter_summary(symbol: str, *, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseCoinSummary0XArchiveLighterOnRobinhoodChainConvenienceApi`
- **Returns (raw)**: `ApiResult[ApiResponseCoinSummary0XArchiveLighterOnRobinhoodChainConvenienceApi, GetRhLighterSummaryErrorBody]`
- **Error**: `GetRhLighterSummaryErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseCoinSummary0XArchiveLighterOnRobinhoodChainConvenienceApi` | `xarchive0/models/api_response_coin_summary0_x_archive_lighter_on_robinhood_chain_convenience_api.py` |
| `GetRhLighterSummaryErrorBody` | `xarchive0/errors/get_rh_lighter_summary_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

