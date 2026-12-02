<!-- Generated file — do not edit; regenerated with the SDK. -->

# HyperliquidSpot — operations

Accessor: `client.hyperliquid_spot` · Source: `xarchive0/apis/hyperliquid_spot.py` · 12 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.hyperliquid_spot.get_hyperliquid_spot_freshness

- **Route**: `GET /v1/hyperliquid/spot/freshness/{symbol}`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hyperliquid_spot_freshness(symbol: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path
- **Returns (parsed)**: `ApiResponseSpotFreshness`
- **Returns (raw)**: `ApiResult[ApiResponseSpotFreshness, GetHyperliquidSpotFreshnessErrorBody]`
- **Error**: `GetHyperliquidSpotFreshnessErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApiResponseSpotFreshness` | `xarchive0/models/api_response_spot_freshness.py` |
| `GetHyperliquidSpotFreshnessErrorBody` | `xarchive0/errors/get_hyperliquid_spot_freshness_error.py` |
| `Error` | `xarchive0/models/error.py` |

### client.hyperliquid_spot.get_hyperliquid_spot_l4_diffs

- **Route**: `GET /v1/hyperliquid/spot/orderbook/{symbol}/l4/diffs`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hyperliquid_spot_l4_diffs(symbol: str, *, start: int | None = None, end: int | None = None, cursor: str | None = None, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `start` — query · `end` — query · `cursor` — query · `limit` — query
- **Returns (parsed)**: `V1HyperliquidSpotOrderbookL4DiffsResponse`
- **Returns (raw)**: `ApiResult[V1HyperliquidSpotOrderbookL4DiffsResponse, GetHyperliquidSpotL4DiffsErrorBody]`
- **Error**: `GetHyperliquidSpotL4DiffsErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1HyperliquidSpotOrderbookL4DiffsResponse` | `xarchive0/models/v1_hyperliquid_spot_orderbook_l4_diffs_response.py` |
| `GetHyperliquidSpotL4DiffsErrorBody` | `xarchive0/errors/get_hyperliquid_spot_l4_diffs_error.py` |
| `Error` | `xarchive0/models/error.py` |

### client.hyperliquid_spot.get_hyperliquid_spot_l4_history

- **Route**: `GET /v1/hyperliquid/spot/orderbook/{symbol}/l4/history`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hyperliquid_spot_l4_history(symbol: str, *, start: int | None = None, end: int | None = None, cursor: int | None = None, limit: int | None = 10, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `start` — query · `end` — query · `cursor` — query · `limit` — query
- **Returns (parsed)**: `ApiResponseL4OrderBookArray`
- **Returns (raw)**: `ApiResult[ApiResponseL4OrderBookArray, GetHyperliquidSpotL4HistoryErrorBody]`
- **Error**: `GetHyperliquidSpotL4HistoryErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApiResponseL4OrderBookArray` | `xarchive0/models/api_response_l4_order_book_array.py` |
| `GetHyperliquidSpotL4HistoryErrorBody` | `xarchive0/errors/get_hyperliquid_spot_l4_history_error.py` |
| `Error` | `xarchive0/models/error.py` |

### client.hyperliquid_spot.get_hyperliquid_spot_l4_orderbook

- **Route**: `GET /v1/hyperliquid/spot/orderbook/{symbol}/l4`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hyperliquid_spot_l4_orderbook(symbol: str, *, timestamp: int | None = None, depth: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `timestamp` — query · `depth` — query
- **Returns (parsed)**: `ApiResponseL4OrderBook`
- **Returns (raw)**: `ApiResult[ApiResponseL4OrderBook, GetHyperliquidSpotL4OrderbookErrorBody]`
- **Error**: `GetHyperliquidSpotL4OrderbookErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApiResponseL4OrderBook` | `xarchive0/models/api_response_l4_order_book.py` |
| `GetHyperliquidSpotL4OrderbookErrorBody` | `xarchive0/errors/get_hyperliquid_spot_l4_orderbook_error.py` |
| `Error` | `xarchive0/models/error.py` |

### client.hyperliquid_spot.get_hyperliquid_spot_order_history

- **Route**: `GET /v1/hyperliquid/spot/orders/{symbol}/history`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hyperliquid_spot_order_history(symbol: str, *, start: int | None = None, end: int | None = None, cursor: str | None = None, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `start` — query · `end` — query · `cursor` — query · `limit` — query
- **Returns (parsed)**: `V1HyperliquidSpotOrdersHistoryResponse`
- **Returns (raw)**: `ApiResult[V1HyperliquidSpotOrdersHistoryResponse, GetHyperliquidSpotOrderHistoryErrorBody]`
- **Error**: `GetHyperliquidSpotOrderHistoryErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1HyperliquidSpotOrdersHistoryResponse` | `xarchive0/models/v1_hyperliquid_spot_orders_history_response.py` |
| `GetHyperliquidSpotOrderHistoryErrorBody` | `xarchive0/errors/get_hyperliquid_spot_order_history_error.py` |
| `Error` | `xarchive0/models/error.py` |

### client.hyperliquid_spot.get_hyperliquid_spot_orderbook

- **Route**: `GET /v1/hyperliquid/spot/orderbook/{symbol}`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hyperliquid_spot_orderbook(symbol: str, *, timestamp: TimestampModel | TimestampModelDict | None = None, depth: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `timestamp` — query · `depth` — query
- **Returns (parsed)**: `ApiResponseOrderBook`
- **Returns (raw)**: `ApiResult[ApiResponseOrderBook, GetHyperliquidSpotOrderbookErrorBody]`
- **Error**: `GetHyperliquidSpotOrderbookErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimestampModel` | `xarchive0/models/unions/timestamp_model.py` |
| `TimestampModelDict` | `xarchive0/models/unions/timestamp_model.py` |
| `ApiResponseOrderBook` | `xarchive0/models/api_response_order_book.py` |
| `GetHyperliquidSpotOrderbookErrorBody` | `xarchive0/errors/get_hyperliquid_spot_orderbook_error.py` |
| `Error` | `xarchive0/models/error.py` |

### client.hyperliquid_spot.get_hyperliquid_spot_pair

- **Route**: `GET /v1/hyperliquid/spot/pairs/{symbol}`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hyperliquid_spot_pair(symbol: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path
- **Returns (parsed)**: `ApiResponseSpotPair`
- **Returns (raw)**: `ApiResult[ApiResponseSpotPair, GetHyperliquidSpotPairErrorBody]`
- **Error**: `GetHyperliquidSpotPairErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApiResponseSpotPair` | `xarchive0/models/api_response_spot_pair.py` |
| `GetHyperliquidSpotPairErrorBody` | `xarchive0/errors/get_hyperliquid_spot_pair_error.py` |
| `Error` | `xarchive0/models/error.py` |

### client.hyperliquid_spot.get_hyperliquid_spot_pairs

- **Route**: `GET /v1/hyperliquid/spot/pairs`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hyperliquid_spot_pairs(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `ApiResponseSpotPairArray`
- **Returns (raw)**: `ApiResult[ApiResponseSpotPairArray, GetHyperliquidSpotPairsErrorBody]`
- **Error**: `GetHyperliquidSpotPairsErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApiResponseSpotPairArray` | `xarchive0/models/api_response_spot_pair_array.py` |
| `GetHyperliquidSpotPairsErrorBody` | `xarchive0/errors/get_hyperliquid_spot_pairs_error.py` |
| `Error` | `xarchive0/models/error.py` |

### client.hyperliquid_spot.get_hyperliquid_spot_trades

- **Route**: `GET /v1/hyperliquid/spot/trades/{symbol}`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hyperliquid_spot_trades(symbol: str, *, start: Start | StartDict | None = None, end: End | EndDict | None = None, cursor: str | None = None, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `start` — query · `end` — query · `cursor` — query · `limit` — query
- **Returns (parsed)**: `ApiResponseTradeArray`
- **Returns (raw)**: `ApiResult[ApiResponseTradeArray, GetHyperliquidSpotTradesErrorBody]`
- **Error**: `GetHyperliquidSpotTradesErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Start` | `xarchive0/models/unions/start.py` |
| `StartDict` | `xarchive0/models/unions/start.py` |
| `End` | `xarchive0/models/unions/end.py` |
| `EndDict` | `xarchive0/models/unions/end.py` |
| `ApiResponseTradeArray` | `xarchive0/models/api_response_trade_array.py` |
| `GetHyperliquidSpotTradesErrorBody` | `xarchive0/errors/get_hyperliquid_spot_trades_error.py` |
| `Error` | `xarchive0/models/error.py` |

### client.hyperliquid_spot.get_hyperliquid_spot_twap

- **Route**: `GET /v1/hyperliquid/spot/twap/{symbol}`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hyperliquid_spot_twap(symbol: str, *, start: Start | StartDict | None = None, end: End | EndDict | None = None, cursor: str | None = None, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `start` — query · `end` — query · `cursor` — query · `limit` — query
- **Returns (parsed)**: `ApiResponseSpotTwapArray`
- **Returns (raw)**: `ApiResult[ApiResponseSpotTwapArray, GetHyperliquidSpotTwapErrorBody]`
- **Error**: `GetHyperliquidSpotTwapErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Start` | `xarchive0/models/unions/start.py` |
| `StartDict` | `xarchive0/models/unions/start.py` |
| `End` | `xarchive0/models/unions/end.py` |
| `EndDict` | `xarchive0/models/unions/end.py` |
| `ApiResponseSpotTwapArray` | `xarchive0/models/api_response_spot_twap_array.py` |
| `GetHyperliquidSpotTwapErrorBody` | `xarchive0/errors/get_hyperliquid_spot_twap_error.py` |
| `Error` | `xarchive0/models/error.py` |

### client.hyperliquid_spot.get_hyperliquid_spot_user_twap

- **Route**: `GET /v1/hyperliquid/spot/twap/user/{user}`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hyperliquid_spot_user_twap(user: str, *, start: Start | StartDict | None = None, end: End | EndDict | None = None, cursor: str | None = None, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `user`
- **Params**: `user` — path · `start` — query · `end` — query · `cursor` — query · `limit` — query
- **Returns (parsed)**: `ApiResponseSpotTwapArray`
- **Returns (raw)**: `ApiResult[ApiResponseSpotTwapArray, GetHyperliquidSpotUserTwapErrorBody]`
- **Error**: `GetHyperliquidSpotUserTwapErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Start` | `xarchive0/models/unions/start.py` |
| `StartDict` | `xarchive0/models/unions/start.py` |
| `End` | `xarchive0/models/unions/end.py` |
| `EndDict` | `xarchive0/models/unions/end.py` |
| `ApiResponseSpotTwapArray` | `xarchive0/models/api_response_spot_twap_array.py` |
| `GetHyperliquidSpotUserTwapErrorBody` | `xarchive0/errors/get_hyperliquid_spot_user_twap_error.py` |
| `Error` | `xarchive0/models/error.py` |

### client.hyperliquid_spot.get_spot_trades_recent

- **Route**: `GET /v1/hyperliquid/spot/trades/{symbol}/recent`
- **Auth**: `api_key_auth`
- **Signature**: `def get_spot_trades_recent(symbol: str, *, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `limit` — query
- **Returns (parsed)**: `ApiResponseTradeArray`
- **Returns (raw)**: `ApiResult[ApiResponseTradeArray, GetSpotTradesRecentErrorBody]`
- **Error**: `GetSpotTradesRecentErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApiResponseTradeArray` | `xarchive0/models/api_response_trade_array.py` |
| `GetSpotTradesRecentErrorBody` | `xarchive0/errors/get_spot_trades_recent_error.py` |
| `Error` | `xarchive0/models/error.py` |

