<!-- Generated file — do not edit; regenerated with the SDK. -->

# HyperliquidL4OrderBook — operations

Accessor: `client.hyperliquid_l4_order_book` · Source: `xarchive0/apis/hyperliquid_l4_order_book.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.hyperliquid_l4_order_book.get_hyperliquid_l4_diffs

- **Route**: `GET /v1/hyperliquid/orderbook/{symbol}/l4/diffs`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hyperliquid_l4_diffs(symbol: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, cursor: str | None = None, limit: int | None = 1000, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `start` — query · `end` — query · `cursor` — query · `limit` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `V1HyperliquidOrderbookL4DiffsResponse`
- **Returns (raw)**: `ApiResult[V1HyperliquidOrderbookL4DiffsResponse, GetHyperliquidL4DiffsErrorBody]`
- **Error**: `GetHyperliquidL4DiffsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeInput` | `xarchive0/models/unions/time_input.py` |
| `TimeInputDict` | `xarchive0/models/unions/time_input.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `V1HyperliquidOrderbookL4DiffsResponse` | `xarchive0/models/v1_hyperliquid_orderbook_l4_diffs_response.py` |
| `GetHyperliquidL4DiffsErrorBody` | `xarchive0/errors/get_hyperliquid_l4_diffs_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.hyperliquid_l4_order_book.get_hyperliquid_l4_history

- **Route**: `GET /v1/hyperliquid/orderbook/{symbol}/l4/history`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hyperliquid_l4_history(symbol: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, cursor: str | None = None, limit: int | None = 10, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `start` — query · `end` — query · `cursor` — query · `limit` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseL4OrderBookArray`
- **Returns (raw)**: `ApiResult[ApiResponseL4OrderBookArray, GetHyperliquidL4HistoryErrorBody]`
- **Error**: `GetHyperliquidL4HistoryErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeInput` | `xarchive0/models/unions/time_input.py` |
| `TimeInputDict` | `xarchive0/models/unions/time_input.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseL4OrderBookArray` | `xarchive0/models/api_response_l4_order_book_array.py` |
| `GetHyperliquidL4HistoryErrorBody` | `xarchive0/errors/get_hyperliquid_l4_history_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.hyperliquid_l4_order_book.get_hyperliquid_l4_orderbook

- **Route**: `GET /v1/hyperliquid/orderbook/{symbol}/l4`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hyperliquid_l4_orderbook(symbol: str, *, timestamp: TimeInput | TimeInputDict | None = None, depth: int | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `timestamp` — query · `depth` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseL4OrderBook`
- **Returns (raw)**: `ApiResult[ApiResponseL4OrderBook, GetHyperliquidL4OrderbookErrorBody]`
- **Error**: `GetHyperliquidL4OrderbookErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeInput` | `xarchive0/models/unions/time_input.py` |
| `TimeInputDict` | `xarchive0/models/unions/time_input.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseL4OrderBook` | `xarchive0/models/api_response_l4_order_book.py` |
| `GetHyperliquidL4OrderbookErrorBody` | `xarchive0/errors/get_hyperliquid_l4_orderbook_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

