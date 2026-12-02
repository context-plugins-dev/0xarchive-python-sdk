<!-- Generated file — do not edit; regenerated with the SDK. -->

# LighterOnRobinhoodChainOrderBook — operations

Accessor: `client.lighter_on_robinhood_chain_order_book` · Source: `xarchive0/apis/lighter_on_robinhood_chain_order_book.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.lighter_on_robinhood_chain_order_book.get_rh_lighter_orderbook

- **Route**: `GET /v1/rh-lighter/orderbook/{symbol}`
- **Auth**: `api_key_auth`
- **Signature**: `def get_rh_lighter_orderbook(symbol: str, *, timestamp: TimeInput | TimeInputDict | None = None, depth: int | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `timestamp` — query · `depth` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseOrderBook0XArchiveLighterOnRobinhoodChainOrderBookApi`
- **Returns (raw)**: `ApiResult[ApiResponseOrderBook0XArchiveLighterOnRobinhoodChainOrderBookApi, GetRhLighterOrderbookErrorBody]`
- **Error**: `GetRhLighterOrderbookErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeInput` | `xarchive0/models/unions/time_input.py` |
| `TimeInputDict` | `xarchive0/models/unions/time_input.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseOrderBook0XArchiveLighterOnRobinhoodChainOrderBookApi` | `xarchive0/models/api_response_order_book0_x_archive_lighter_on_robinhood_chain_order_book_api.py` |
| `GetRhLighterOrderbookErrorBody` | `xarchive0/errors/get_rh_lighter_orderbook_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.lighter_on_robinhood_chain_order_book.get_rh_lighter_orderbook_history

- **Route**: `GET /v1/rh-lighter/orderbook/{symbol}/history`
- **Auth**: `api_key_auth`
- **Signature**: `def get_rh_lighter_orderbook_history(symbol: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, cursor: str | None = None, cursor_seq: int | None = None, limit: int | None = 100, depth: int | None = None, granularity: Granularity0XArchiveLighterL3OrderBookApiOrStr | None = Granularity0XArchiveLighterL3OrderBookApi.CHECKPOINT, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `start` — query · `end` — query · `cursor` — query · `cursor_seq` — query · `limit` — query · `depth` — query · `granularity` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseOrderBookArray0XArchiveLighterOnRobinhoodChainOrderBookApi`
- **Returns (raw)**: `ApiResult[ApiResponseOrderBookArray0XArchiveLighterOnRobinhoodChainOrderBookApi, GetRhLighterOrderbookHistoryErrorBody]`
- **Error**: `GetRhLighterOrderbookHistoryErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeInput` | `xarchive0/models/unions/time_input.py` |
| `TimeInputDict` | `xarchive0/models/unions/time_input.py` |
| `Granularity0XArchiveLighterL3OrderBookApiOrStr` | `xarchive0/models/enums/granularity0_x_archive_lighter_l3_order_book_api.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseOrderBookArray0XArchiveLighterOnRobinhoodChainOrderBookApi` | `xarchive0/models/api_response_order_book_array0_x_archive_lighter_on_robinhood_chain_order_book_api.py` |
| `GetRhLighterOrderbookHistoryErrorBody` | `xarchive0/errors/get_rh_lighter_orderbook_history_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

