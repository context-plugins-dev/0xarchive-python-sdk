<!-- Generated file — do not edit; regenerated with the SDK. -->

# LighterL3OrderBook — operations

Accessor: `client.lighter_l3_order_book` · Source: `xarchive0/apis/lighter_l3_order_book.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.lighter_l3_order_book.get_lighter_l3_orderbook

- **Route**: `GET /v1/lighter/l3orderbook/{symbol}`
- **Auth**: `api_key_auth`
- **Signature**: `def get_lighter_l3_orderbook(symbol: str, *, timestamp: TimeInput | TimeInputDict | None = None, account: int | None = None, depth: int | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `timestamp` — query · `account` — query · `depth` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseL3OrderBook`
- **Returns (raw)**: `ApiResult[ApiResponseL3OrderBook, GetLighterL3OrderbookErrorBody]`
- **Error**: `GetLighterL3OrderbookErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeInput` | `xarchive0/models/unions/time_input.py` |
| `TimeInputDict` | `xarchive0/models/unions/time_input.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseL3OrderBook` | `xarchive0/models/api_response_l3_order_book.py` |
| `GetLighterL3OrderbookErrorBody` | `xarchive0/errors/get_lighter_l3_orderbook_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.lighter_l3_order_book.get_lighter_l3_orderbook_history

- **Route**: `GET /v1/lighter/l3orderbook/{symbol}/history`
- **Auth**: `api_key_auth`
- **Signature**: `def get_lighter_l3_orderbook_history(symbol: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, cursor: str | None = None, limit: int | None = 100, account: int | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `start` — query · `end` — query · `cursor` — query · `limit` — query · `account` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseL3OrderBookArray`
- **Returns (raw)**: `ApiResult[ApiResponseL3OrderBookArray, GetLighterL3OrderbookHistoryErrorBody]`
- **Error**: `GetLighterL3OrderbookHistoryErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeInput` | `xarchive0/models/unions/time_input.py` |
| `TimeInputDict` | `xarchive0/models/unions/time_input.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseL3OrderBookArray` | `xarchive0/models/api_response_l3_order_book_array.py` |
| `GetLighterL3OrderbookHistoryErrorBody` | `xarchive0/errors/get_lighter_l3_orderbook_history_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

