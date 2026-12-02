<!-- Generated file — do not edit; regenerated with the SDK. -->

# Hip3BuilderPerpsFullDepthL2OrderBook — operations

Accessor: `client.hip3_builder_perps_full_depth_l2_order_book` · Source: `xarchive0/apis/hip3_builder_perps_full_depth_l2_order_book.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.hip3_builder_perps_full_depth_l2_order_book.get_hip3_full_depth_l2_diffs

- **Route**: `GET /v1/hyperliquid/hip3/orderbook/{symbol}/l2/diffs`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hip3_full_depth_l2_diffs(symbol: str, *, start: int | None = None, end: int | None = None, cursor: str | None = None, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `start` — query · `end` — query · `cursor` — query · `limit` — query
- **Returns (parsed)**: `ApiResponseL2OrderBookDiffArray`
- **Returns (raw)**: `ApiResult[ApiResponseL2OrderBookDiffArray, GetHip3FullDepthL2DiffsErrorBody]`
- **Error**: `GetHip3FullDepthL2DiffsErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApiResponseL2OrderBookDiffArray` | `xarchive0/models/api_response_l2_order_book_diff_array.py` |
| `GetHip3FullDepthL2DiffsErrorBody` | `xarchive0/errors/get_hip3_full_depth_l2_diffs_error.py` |
| `Error` | `xarchive0/models/error.py` |

### client.hip3_builder_perps_full_depth_l2_order_book.get_hip3_full_depth_l2_history

- **Route**: `GET /v1/hyperliquid/hip3/orderbook/{symbol}/l2/history`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hip3_full_depth_l2_history(symbol: str, *, start: int | None = None, end: int | None = None, cursor: int | None = None, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `start` — query · `end` — query · `cursor` — query · `limit` — query
- **Returns (parsed)**: `ApiResponseFullDepthL2OrderBookArray`
- **Returns (raw)**: `ApiResult[ApiResponseFullDepthL2OrderBookArray, GetHip3FullDepthL2HistoryErrorBody]`
- **Error**: `GetHip3FullDepthL2HistoryErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApiResponseFullDepthL2OrderBookArray` | `xarchive0/models/api_response_full_depth_l2_order_book_array.py` |
| `GetHip3FullDepthL2HistoryErrorBody` | `xarchive0/errors/get_hip3_full_depth_l2_history_error.py` |
| `Error` | `xarchive0/models/error.py` |

### client.hip3_builder_perps_full_depth_l2_order_book.get_hip3_full_depth_l2_orderbook

- **Route**: `GET /v1/hyperliquid/hip3/orderbook/{symbol}/l2`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hip3_full_depth_l2_orderbook(symbol: str, *, timestamp: int | None = None, depth: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `timestamp` — query · `depth` — query
- **Returns (parsed)**: `ApiResponseFullDepthL2OrderBook`
- **Returns (raw)**: `ApiResult[ApiResponseFullDepthL2OrderBook, GetHip3FullDepthL2OrderbookErrorBody]`
- **Error**: `GetHip3FullDepthL2OrderbookErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApiResponseFullDepthL2OrderBook` | `xarchive0/models/api_response_full_depth_l2_order_book.py` |
| `GetHip3FullDepthL2OrderbookErrorBody` | `xarchive0/errors/get_hip3_full_depth_l2_orderbook_error.py` |
| `Error` | `xarchive0/models/error.py` |

