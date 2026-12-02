<!-- Generated file — do not edit; regenerated with the SDK. -->

# LighterOnRobinhoodChainTrades — operations

Accessor: `client.lighter_on_robinhood_chain_trades` · Source: `xarchive0/apis/lighter_on_robinhood_chain_trades.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.lighter_on_robinhood_chain_trades.get_rh_lighter_recent_trades

- **Route**: `GET /v1/rh-lighter/trades/{symbol}/recent`
- **Auth**: `api_key_auth`
- **Signature**: `def get_rh_lighter_recent_trades(symbol: str, *, limit: int | None = 100, side: Side10XArchiveLighterOnRobinhoodChainTradesApiOrStr | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `limit` — query · `side` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseLighterTradeArray`
- **Returns (raw)**: `ApiResult[ApiResponseLighterTradeArray, GetRhLighterRecentTradesErrorBody]`
- **Error**: `GetRhLighterRecentTradesErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Side10XArchiveLighterOnRobinhoodChainTradesApiOrStr` | `xarchive0/models/enums/side10_x_archive_lighter_on_robinhood_chain_trades_api.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseLighterTradeArray` | `xarchive0/models/api_response_lighter_trade_array.py` |
| `GetRhLighterRecentTradesErrorBody` | `xarchive0/errors/get_rh_lighter_recent_trades_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.lighter_on_robinhood_chain_trades.get_rh_lighter_trades

- **Route**: `GET /v1/rh-lighter/trades/{symbol}`
- **Auth**: `api_key_auth`
- **Signature**: `def get_rh_lighter_trades(symbol: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, side: Side10XArchiveLighterOnRobinhoodChainTradesApiOrStr | None = None, cursor: str | None = None, limit: int | None = 100, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `start` — query · `end` — query · `side` — query · `cursor` — query · `limit` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseLighterTradeArray`
- **Returns (raw)**: `ApiResult[ApiResponseLighterTradeArray, GetRhLighterTradesErrorBody]`
- **Error**: `GetRhLighterTradesErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeInput` | `xarchive0/models/unions/time_input.py` |
| `TimeInputDict` | `xarchive0/models/unions/time_input.py` |
| `Side10XArchiveLighterOnRobinhoodChainTradesApiOrStr` | `xarchive0/models/enums/side10_x_archive_lighter_on_robinhood_chain_trades_api.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseLighterTradeArray` | `xarchive0/models/api_response_lighter_trade_array.py` |
| `GetRhLighterTradesErrorBody` | `xarchive0/errors/get_rh_lighter_trades_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

