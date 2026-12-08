<!-- Generated file — do not edit; regenerated with the SDK. -->

# Hip4OutcomesOrderBook — operations

Accessor: `client.hip4_outcomes_order_book` · Source: `xarchive0/apis/hip4_outcomes_order_book.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.hip4_outcomes_order_book.get_hip4_l4_diffs

- **Route**: `GET /v1/hyperliquid/hip4/orderbook/{symbol}/l4/diffs`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hip4_l4_diffs(symbol: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, cursor: str | None = None, limit: int | None = 1000, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `start` — query · `end` — query · `cursor` — query · `limit` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `V1HyperliquidHip4OrderbookL4DiffsResponse`
- **Returns (raw)**: `ApiResult[V1HyperliquidHip4OrderbookL4DiffsResponse, GetHip4L4DiffsErrorBody]`
- **Error**: `GetHip4L4DiffsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeInput` | `xarchive0/models/unions/time_input.py` |
| `TimeInputDict` | `xarchive0/models/unions/time_input.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `V1HyperliquidHip4OrderbookL4DiffsResponse` | `xarchive0/models/v1_hyperliquid_hip4_orderbook_l4_diffs_response.py` |
| `GetHip4L4DiffsErrorBody` | `xarchive0/errors/get_hip4_l4_diffs_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.hip4_outcomes_order_book.get_hip4_l4_history

- **Route**: `GET /v1/hyperliquid/hip4/orderbook/{symbol}/l4/history`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hip4_l4_history(symbol: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, cursor: str | None = None, limit: int | None = 10, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `start` — query · `end` — query · `cursor` — query · `limit` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseL4OrderBookArray`
- **Returns (raw)**: `ApiResult[ApiResponseL4OrderBookArray, GetHip4L4HistoryErrorBody]`
- **Error**: `GetHip4L4HistoryErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeInput` | `xarchive0/models/unions/time_input.py` |
| `TimeInputDict` | `xarchive0/models/unions/time_input.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseL4OrderBookArray` | `xarchive0/models/api_response_l4_order_book_array.py` |
| `GetHip4L4HistoryErrorBody` | `xarchive0/errors/get_hip4_l4_history_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.hip4_outcomes_order_book.get_hip4_l4_orderbook

- **Route**: `GET /v1/hyperliquid/hip4/orderbook/{symbol}/l4`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hip4_l4_orderbook(symbol: str, *, timestamp: TimeInput | TimeInputDict | None = None, depth: int | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `timestamp` — query · `depth` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseL4OrderBook`
- **Returns (raw)**: `ApiResult[ApiResponseL4OrderBook, GetHip4L4OrderbookErrorBody]`
- **Error**: `GetHip4L4OrderbookErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeInput` | `xarchive0/models/unions/time_input.py` |
| `TimeInputDict` | `xarchive0/models/unions/time_input.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseL4OrderBook` | `xarchive0/models/api_response_l4_order_book.py` |
| `GetHip4L4OrderbookErrorBody` | `xarchive0/errors/get_hip4_l4_orderbook_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.hip4_outcomes_order_book.get_hip4_orderbook

- **Route**: `GET /v1/hyperliquid/hip4/orderbook/{symbol}`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hip4_orderbook(symbol: str, *, timestamp: TimeInput | TimeInputDict | None = None, depth: int | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `timestamp` — query · `depth` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseOrderBook`
- **Returns (raw)**: `ApiResult[ApiResponseOrderBook, GetHip4OrderbookErrorBody]`
- **Error**: `GetHip4OrderbookErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeInput` | `xarchive0/models/unions/time_input.py` |
| `TimeInputDict` | `xarchive0/models/unions/time_input.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseOrderBook` | `xarchive0/models/api_response_order_book.py` |
| `GetHip4OrderbookErrorBody` | `xarchive0/errors/get_hip4_orderbook_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.hip4_outcomes_order_book.get_hip4_orderbook_history

- **Route**: `GET /v1/hyperliquid/hip4/orderbook/{symbol}/history`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hip4_orderbook_history(symbol: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, cursor: str | None = None, limit: int | None = 100, depth: int | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `start` — query · `end` — query · `cursor` — query · `limit` — query · `depth` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseOrderBookArray`
- **Returns (raw)**: `ApiResult[ApiResponseOrderBookArray, GetHip4OrderbookHistoryErrorBody]`
- **Error**: `GetHip4OrderbookHistoryErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeInput` | `xarchive0/models/unions/time_input.py` |
| `TimeInputDict` | `xarchive0/models/unions/time_input.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseOrderBookArray` | `xarchive0/models/api_response_order_book_array.py` |
| `GetHip4OrderbookHistoryErrorBody` | `xarchive0/errors/get_hip4_orderbook_history_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

