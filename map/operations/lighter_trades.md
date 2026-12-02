<!-- Generated file — do not edit; regenerated with the SDK. -->

# LighterTrades — operations

Accessor: `client.lighter_trades` · Source: `xarchive0/apis/lighter_trades.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.lighter_trades.get_lighter_recent_trades

- **Route**: `GET /v1/lighter/trades/{symbol}/recent`
- **Auth**: `api_key_auth`
- **Signature**: `def get_lighter_recent_trades(symbol: str, *, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `limit` — query
- **Returns (parsed)**: `ApiResponseLighterTradeArray0XArchiveLighterTradesApi`
- **Returns (raw)**: `ApiResult[ApiResponseLighterTradeArray0XArchiveLighterTradesApi, GetLighterRecentTradesErrorBody]`
- **Error**: `GetLighterRecentTradesErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApiResponseLighterTradeArray0XArchiveLighterTradesApi` | `xarchive0/models/api_response_lighter_trade_array0_x_archive_lighter_trades_api.py` |
| `GetLighterRecentTradesErrorBody` | `xarchive0/errors/get_lighter_recent_trades_error.py` |
| `Error` | `xarchive0/models/error.py` |

### client.lighter_trades.get_lighter_trades

- **Route**: `GET /v1/lighter/trades/{symbol}`
- **Auth**: `api_key_auth`
- **Signature**: `def get_lighter_trades(symbol: str, *, start: int | None = None, end: int | None = None, cursor: str | None = None, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `start` — query · `end` — query · `cursor` — query · `limit` — query
- **Returns (parsed)**: `ApiResponseLighterTradeArray0XArchiveLighterTradesApi`
- **Returns (raw)**: `ApiResult[ApiResponseLighterTradeArray0XArchiveLighterTradesApi, GetLighterTradesErrorBody]`
- **Error**: `GetLighterTradesErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApiResponseLighterTradeArray0XArchiveLighterTradesApi` | `xarchive0/models/api_response_lighter_trade_array0_x_archive_lighter_trades_api.py` |
| `GetLighterTradesErrorBody` | `xarchive0/errors/get_lighter_trades_error.py` |
| `Error` | `xarchive0/models/error.py` |

