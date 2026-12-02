<!-- Generated file — do not edit; regenerated with the SDK. -->

# HyperliquidOrderBook — operations

Accessor: `client.hyperliquid_order_book` · Source: `xarchive0/apis/hyperliquid_order_book.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.hyperliquid_order_book.get_hyperliquid_orderbook

- **Route**: `GET /v1/hyperliquid/orderbook/{symbol}`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hyperliquid_orderbook(symbol: str, *, timestamp: int | None = None, depth: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `timestamp` — query · `depth` — query
- **Returns (parsed)**: `ApiResponseOrderBook`
- **Returns (raw)**: `ApiResult[ApiResponseOrderBook, GetHyperliquidOrderbookErrorBody]`
- **Error**: `GetHyperliquidOrderbookErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApiResponseOrderBook` | `xarchive0/models/api_response_order_book.py` |
| `GetHyperliquidOrderbookErrorBody` | `xarchive0/errors/get_hyperliquid_orderbook_error.py` |
| `Error` | `xarchive0/models/error.py` |

### client.hyperliquid_order_book.get_hyperliquid_orderbook_history

- **Route**: `GET /v1/hyperliquid/orderbook/{symbol}/history`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hyperliquid_orderbook_history(symbol: str, *, start: int | None = None, end: int | None = None, cursor: int | None = None, limit: int | None = 100, depth: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `start` — query · `end` — query · `cursor` — query · `limit` — query · `depth` — query
- **Returns (parsed)**: `ApiResponseOrderBookArray`
- **Returns (raw)**: `ApiResult[ApiResponseOrderBookArray, GetHyperliquidOrderbookHistoryErrorBody]`
- **Error**: `GetHyperliquidOrderbookHistoryErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApiResponseOrderBookArray` | `xarchive0/models/api_response_order_book_array.py` |
| `GetHyperliquidOrderbookHistoryErrorBody` | `xarchive0/errors/get_hyperliquid_orderbook_history_error.py` |
| `Error` | `xarchive0/models/error.py` |

