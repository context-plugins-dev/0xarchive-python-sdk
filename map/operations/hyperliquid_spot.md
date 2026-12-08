<!-- Generated file — do not edit; regenerated with the SDK. -->

# HyperliquidSpot — operations

Accessor: `client.hyperliquid_spot` · Source: `xarchive0/apis/hyperliquid_spot.py` · 12 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.hyperliquid_spot.get_hyperliquid_spot_freshness

- **Route**: `GET /v1/hyperliquid/spot/freshness/{symbol}`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hyperliquid_spot_freshness(symbol: str, *, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseSpotFreshness`
- **Returns (raw)**: `ApiResult[ApiResponseSpotFreshness, GetHyperliquidSpotFreshnessErrorBody]`
- **Error**: `GetHyperliquidSpotFreshnessErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseSpotFreshness` | `xarchive0/models/api_response_spot_freshness.py` |
| `GetHyperliquidSpotFreshnessErrorBody` | `xarchive0/errors/get_hyperliquid_spot_freshness_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.hyperliquid_spot.get_hyperliquid_spot_l4_diffs

- **Route**: `GET /v1/hyperliquid/spot/orderbook/{symbol}/l4/diffs`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hyperliquid_spot_l4_diffs(symbol: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, cursor: str | None = None, limit: int | None = 1000, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `start` — query · `end` — query · `cursor` — query · `limit` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `V1HyperliquidSpotOrderbookL4DiffsResponse`
- **Returns (raw)**: `ApiResult[V1HyperliquidSpotOrderbookL4DiffsResponse, GetHyperliquidSpotL4DiffsErrorBody]`
- **Error**: `GetHyperliquidSpotL4DiffsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeInput` | `xarchive0/models/unions/time_input.py` |
| `TimeInputDict` | `xarchive0/models/unions/time_input.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `V1HyperliquidSpotOrderbookL4DiffsResponse` | `xarchive0/models/v1_hyperliquid_spot_orderbook_l4_diffs_response.py` |
| `GetHyperliquidSpotL4DiffsErrorBody` | `xarchive0/errors/get_hyperliquid_spot_l4_diffs_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.hyperliquid_spot.get_hyperliquid_spot_l4_history

- **Route**: `GET /v1/hyperliquid/spot/orderbook/{symbol}/l4/history`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hyperliquid_spot_l4_history(symbol: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, cursor: str | None = None, limit: int | None = 10, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `start` — query · `end` — query · `cursor` — query · `limit` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseL4OrderBookArray`
- **Returns (raw)**: `ApiResult[ApiResponseL4OrderBookArray, GetHyperliquidSpotL4HistoryErrorBody]`
- **Error**: `GetHyperliquidSpotL4HistoryErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeInput` | `xarchive0/models/unions/time_input.py` |
| `TimeInputDict` | `xarchive0/models/unions/time_input.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseL4OrderBookArray` | `xarchive0/models/api_response_l4_order_book_array.py` |
| `GetHyperliquidSpotL4HistoryErrorBody` | `xarchive0/errors/get_hyperliquid_spot_l4_history_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.hyperliquid_spot.get_hyperliquid_spot_l4_orderbook

- **Route**: `GET /v1/hyperliquid/spot/orderbook/{symbol}/l4`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hyperliquid_spot_l4_orderbook(symbol: str, *, timestamp: TimeInput | TimeInputDict | None = None, depth: int | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `timestamp` — query · `depth` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseL4OrderBook`
- **Returns (raw)**: `ApiResult[ApiResponseL4OrderBook, GetHyperliquidSpotL4OrderbookErrorBody]`
- **Error**: `GetHyperliquidSpotL4OrderbookErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeInput` | `xarchive0/models/unions/time_input.py` |
| `TimeInputDict` | `xarchive0/models/unions/time_input.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseL4OrderBook` | `xarchive0/models/api_response_l4_order_book.py` |
| `GetHyperliquidSpotL4OrderbookErrorBody` | `xarchive0/errors/get_hyperliquid_spot_l4_orderbook_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.hyperliquid_spot.get_hyperliquid_spot_order_history

- **Route**: `GET /v1/hyperliquid/spot/orders/{symbol}/history`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hyperliquid_spot_order_history(symbol: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, cursor: str | None = None, limit: int | None = 100, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `start` — query · `end` — query · `cursor` — query · `limit` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `V1HyperliquidSpotOrdersHistoryResponse`
- **Returns (raw)**: `ApiResult[V1HyperliquidSpotOrdersHistoryResponse, GetHyperliquidSpotOrderHistoryErrorBody]`
- **Error**: `GetHyperliquidSpotOrderHistoryErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeInput` | `xarchive0/models/unions/time_input.py` |
| `TimeInputDict` | `xarchive0/models/unions/time_input.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `V1HyperliquidSpotOrdersHistoryResponse` | `xarchive0/models/v1_hyperliquid_spot_orders_history_response.py` |
| `GetHyperliquidSpotOrderHistoryErrorBody` | `xarchive0/errors/get_hyperliquid_spot_order_history_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.hyperliquid_spot.get_hyperliquid_spot_orderbook

- **Route**: `GET /v1/hyperliquid/spot/orderbook/{symbol}`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hyperliquid_spot_orderbook(symbol: str, *, timestamp: TimeInput | TimeInputDict | None = None, depth: int | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `timestamp` — query · `depth` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseOrderBook`
- **Returns (raw)**: `ApiResult[ApiResponseOrderBook, GetHyperliquidSpotOrderbookErrorBody]`
- **Error**: `GetHyperliquidSpotOrderbookErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeInput` | `xarchive0/models/unions/time_input.py` |
| `TimeInputDict` | `xarchive0/models/unions/time_input.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseOrderBook` | `xarchive0/models/api_response_order_book.py` |
| `GetHyperliquidSpotOrderbookErrorBody` | `xarchive0/errors/get_hyperliquid_spot_orderbook_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.hyperliquid_spot.get_hyperliquid_spot_pair

- **Route**: `GET /v1/hyperliquid/spot/pairs/{symbol}`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hyperliquid_spot_pair(symbol: str, *, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseSpotPair`
- **Returns (raw)**: `ApiResult[ApiResponseSpotPair, GetHyperliquidSpotPairErrorBody]`
- **Error**: `GetHyperliquidSpotPairErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseSpotPair` | `xarchive0/models/api_response_spot_pair.py` |
| `GetHyperliquidSpotPairErrorBody` | `xarchive0/errors/get_hyperliquid_spot_pair_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.hyperliquid_spot.get_hyperliquid_spot_pairs

- **Route**: `GET /v1/hyperliquid/spot/pairs`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hyperliquid_spot_pairs(*, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseSpotPairArray`
- **Returns (raw)**: `ApiResult[ApiResponseSpotPairArray, GetHyperliquidSpotPairsErrorBody]`
- **Error**: `GetHyperliquidSpotPairsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseSpotPairArray` | `xarchive0/models/api_response_spot_pair_array.py` |
| `GetHyperliquidSpotPairsErrorBody` | `xarchive0/errors/get_hyperliquid_spot_pairs_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.hyperliquid_spot.get_hyperliquid_spot_trades

- **Route**: `GET /v1/hyperliquid/spot/trades/{symbol}`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hyperliquid_spot_trades(symbol: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, side: SideBuyOrStr | None = None, cursor: str | None = None, limit: int | None = 100, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `start` — query · `end` — query · `side` — query · `cursor` — query · `limit` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseTradeArray`
- **Returns (raw)**: `ApiResult[ApiResponseTradeArray, GetHyperliquidSpotTradesErrorBody]`
- **Error**: `GetHyperliquidSpotTradesErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeInput` | `xarchive0/models/unions/time_input.py` |
| `TimeInputDict` | `xarchive0/models/unions/time_input.py` |
| `SideBuyOrStr` | `xarchive0/models/enums/side_buy.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseTradeArray` | `xarchive0/models/api_response_trade_array.py` |
| `GetHyperliquidSpotTradesErrorBody` | `xarchive0/errors/get_hyperliquid_spot_trades_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.hyperliquid_spot.get_hyperliquid_spot_twap

- **Route**: `GET /v1/hyperliquid/spot/twap/{symbol}`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hyperliquid_spot_twap(symbol: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, cursor: str | None = None, limit: int | None = 100, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `start` — query · `end` — query · `cursor` — query · `limit` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseSpotTwapArray`
- **Returns (raw)**: `ApiResult[ApiResponseSpotTwapArray, GetHyperliquidSpotTwapErrorBody]`
- **Error**: `GetHyperliquidSpotTwapErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeInput` | `xarchive0/models/unions/time_input.py` |
| `TimeInputDict` | `xarchive0/models/unions/time_input.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseSpotTwapArray` | `xarchive0/models/api_response_spot_twap_array.py` |
| `GetHyperliquidSpotTwapErrorBody` | `xarchive0/errors/get_hyperliquid_spot_twap_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.hyperliquid_spot.get_hyperliquid_spot_user_twap

- **Route**: `GET /v1/hyperliquid/spot/twap/user/{user}`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hyperliquid_spot_user_twap(user: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, cursor: str | None = None, limit: int | None = 100, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `user`
- **Params**: `user` — path · `start` — query · `end` — query · `cursor` — query · `limit` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseSpotTwapArray`
- **Returns (raw)**: `ApiResult[ApiResponseSpotTwapArray, GetHyperliquidSpotUserTwapErrorBody]`
- **Error**: `GetHyperliquidSpotUserTwapErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeInput` | `xarchive0/models/unions/time_input.py` |
| `TimeInputDict` | `xarchive0/models/unions/time_input.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseSpotTwapArray` | `xarchive0/models/api_response_spot_twap_array.py` |
| `GetHyperliquidSpotUserTwapErrorBody` | `xarchive0/errors/get_hyperliquid_spot_user_twap_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.hyperliquid_spot.get_spot_trades_recent

- **Route**: `GET /v1/hyperliquid/spot/trades/{symbol}/recent`
- **Auth**: `api_key_auth`
- **Signature**: `def get_spot_trades_recent(symbol: str, *, limit: int | None = 100, side: SideBuyOrStr | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `limit` — query · `side` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseTradeArray`
- **Returns (raw)**: `ApiResult[ApiResponseTradeArray, GetSpotTradesRecentErrorBody]`
- **Error**: `GetSpotTradesRecentErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SideBuyOrStr` | `xarchive0/models/enums/side_buy.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseTradeArray` | `xarchive0/models/api_response_trade_array.py` |
| `GetSpotTradesRecentErrorBody` | `xarchive0/errors/get_spot_trades_recent_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

