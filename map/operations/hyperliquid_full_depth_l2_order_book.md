<!-- Generated file — do not edit; regenerated with the SDK. -->

# HyperliquidFullDepthL2OrderBook — operations

Accessor: `client.hyperliquid_full_depth_l2_order_book` · Source: `xarchive0/apis/hyperliquid_full_depth_l2_order_book.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.hyperliquid_full_depth_l2_order_book.get_hyperliquid_full_depth_l2_diffs

- **Route**: `GET /v1/hyperliquid/orderbook/{symbol}/l2/diffs`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hyperliquid_full_depth_l2_diffs(symbol: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, cursor: str | None = None, limit: int | None = 100, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `start` — query · `end` — query · `cursor` — query · `limit` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseL2OrderBookDiffArray`
- **Returns (raw)**: `ApiResult[ApiResponseL2OrderBookDiffArray, GetHyperliquidFullDepthL2DiffsErrorBody]`
- **Error**: `GetHyperliquidFullDepthL2DiffsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeInput` | `xarchive0/models/unions/time_input.py` |
| `TimeInputDict` | `xarchive0/models/unions/time_input.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseL2OrderBookDiffArray` | `xarchive0/models/api_response_l2_order_book_diff_array.py` |
| `GetHyperliquidFullDepthL2DiffsErrorBody` | `xarchive0/errors/get_hyperliquid_full_depth_l2_diffs_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.hyperliquid_full_depth_l2_order_book.get_hyperliquid_full_depth_l2_history

- **Route**: `GET /v1/hyperliquid/orderbook/{symbol}/l2/history`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hyperliquid_full_depth_l2_history(symbol: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, cursor: str | None = None, limit: int | None = 100, depth: int | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `start` — query · `end` — query · `cursor` — query · `limit` — query · `depth` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseFullDepthL2OrderBookArray`
- **Returns (raw)**: `ApiResult[ApiResponseFullDepthL2OrderBookArray, GetHyperliquidFullDepthL2HistoryErrorBody]`
- **Error**: `GetHyperliquidFullDepthL2HistoryErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeInput` | `xarchive0/models/unions/time_input.py` |
| `TimeInputDict` | `xarchive0/models/unions/time_input.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseFullDepthL2OrderBookArray` | `xarchive0/models/api_response_full_depth_l2_order_book_array.py` |
| `GetHyperliquidFullDepthL2HistoryErrorBody` | `xarchive0/errors/get_hyperliquid_full_depth_l2_history_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.hyperliquid_full_depth_l2_order_book.get_hyperliquid_full_depth_l2_orderbook

- **Route**: `GET /v1/hyperliquid/orderbook/{symbol}/l2`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hyperliquid_full_depth_l2_orderbook(symbol: str, *, timestamp: TimeInput | TimeInputDict | None = None, depth: int | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `timestamp` — query · `depth` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseFullDepthL2OrderBook`
- **Returns (raw)**: `ApiResult[ApiResponseFullDepthL2OrderBook, GetHyperliquidFullDepthL2OrderbookErrorBody]`
- **Error**: `GetHyperliquidFullDepthL2OrderbookErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeInput` | `xarchive0/models/unions/time_input.py` |
| `TimeInputDict` | `xarchive0/models/unions/time_input.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseFullDepthL2OrderBook` | `xarchive0/models/api_response_full_depth_l2_order_book.py` |
| `GetHyperliquidFullDepthL2OrderbookErrorBody` | `xarchive0/errors/get_hyperliquid_full_depth_l2_orderbook_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

