<!-- Generated file — do not edit; regenerated with the SDK. -->

# Legacy — operations

Accessor: `client.legacy` · Source: `xarchive0/apis/legacy.py` · 10 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.legacy.get_current_funding

- **Route**: `GET /v1/funding/{symbol}/current`
- **Auth**: `api_key_auth`
- **Signature**: `def get_current_funding(symbol: str, *, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseFundingRate`
- **Returns (raw)**: `ApiResult[ApiResponseFundingRate, GetCurrentFundingErrorBody]`
- **Error**: `GetCurrentFundingErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseFundingRate` | `xarchive0/models/api_response_funding_rate.py` |
| `GetCurrentFundingErrorBody` | `xarchive0/errors/get_current_funding_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.legacy.get_current_open_interest

- **Route**: `GET /v1/openinterest/{symbol}/current`
- **Auth**: `api_key_auth`
- **Signature**: `def get_current_open_interest(symbol: str, *, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseOpenInterest`
- **Returns (raw)**: `ApiResult[ApiResponseOpenInterest, GetCurrentOpenInterestErrorBody]`
- **Error**: `GetCurrentOpenInterestErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseOpenInterest` | `xarchive0/models/api_response_open_interest.py` |
| `GetCurrentOpenInterestErrorBody` | `xarchive0/errors/get_current_open_interest_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.legacy.get_funding_history

- **Route**: `GET /v1/funding/{symbol}`
- **Auth**: `api_key_auth`
- **Signature**: `def get_funding_history(symbol: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, cursor: str | None = None, limit: int | None = 100, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `start` — query · `end` — query · `cursor` — query · `limit` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseFundingRateArray`
- **Returns (raw)**: `ApiResult[ApiResponseFundingRateArray, GetFundingHistoryErrorBody]`
- **Error**: `GetFundingHistoryErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeInput` | `xarchive0/models/unions/time_input.py` |
| `TimeInputDict` | `xarchive0/models/unions/time_input.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseFundingRateArray` | `xarchive0/models/api_response_funding_rate_array.py` |
| `GetFundingHistoryErrorBody` | `xarchive0/errors/get_funding_history_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.legacy.get_instrument

- **Route**: `GET /v1/instruments/{symbol}`
- **Auth**: `api_key_auth`
- **Signature**: `def get_instrument(symbol: str, *, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseInstrument`
- **Returns (raw)**: `ApiResult[ApiResponseInstrument, GetInstrumentErrorBody]`
- **Error**: `GetInstrumentErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseInstrument` | `xarchive0/models/api_response_instrument.py` |
| `GetInstrumentErrorBody` | `xarchive0/errors/get_instrument_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.legacy.get_open_interest

- **Route**: `GET /v1/openinterest/{symbol}`
- **Auth**: `api_key_auth`
- **Signature**: `def get_open_interest(symbol: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, cursor: str | None = None, limit: int | None = 100, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `start` — query · `end` — query · `cursor` — query · `limit` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseOpenInterestArray`
- **Returns (raw)**: `ApiResult[ApiResponseOpenInterestArray, GetOpenInterestErrorBody]`
- **Error**: `GetOpenInterestErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeInput` | `xarchive0/models/unions/time_input.py` |
| `TimeInputDict` | `xarchive0/models/unions/time_input.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseOpenInterestArray` | `xarchive0/models/api_response_open_interest_array.py` |
| `GetOpenInterestErrorBody` | `xarchive0/errors/get_open_interest_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.legacy.get_orderbook

- **Route**: `GET /v1/orderbook/{symbol}`
- **Auth**: `api_key_auth`
- **Signature**: `def get_orderbook(symbol: str, *, timestamp: TimeInput | TimeInputDict | None = None, depth: int | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `timestamp` — query · `depth` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseOrderBook`
- **Returns (raw)**: `ApiResult[ApiResponseOrderBook, GetOrderbookErrorBody]`
- **Error**: `GetOrderbookErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeInput` | `xarchive0/models/unions/time_input.py` |
| `TimeInputDict` | `xarchive0/models/unions/time_input.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseOrderBook` | `xarchive0/models/api_response_order_book.py` |
| `GetOrderbookErrorBody` | `xarchive0/errors/get_orderbook_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.legacy.get_orderbook_history

- **Route**: `GET /v1/orderbook/{symbol}/history`
- **Auth**: `api_key_auth`
- **Signature**: `def get_orderbook_history(symbol: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, cursor: str | None = None, limit: int | None = 100, depth: int | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `start` — query · `end` — query · `cursor` — query · `limit` — query · `depth` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseOrderBookArray`
- **Returns (raw)**: `ApiResult[ApiResponseOrderBookArray, GetOrderbookHistoryErrorBody]`
- **Error**: `GetOrderbookHistoryErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeInput` | `xarchive0/models/unions/time_input.py` |
| `TimeInputDict` | `xarchive0/models/unions/time_input.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseOrderBookArray` | `xarchive0/models/api_response_order_book_array.py` |
| `GetOrderbookHistoryErrorBody` | `xarchive0/errors/get_orderbook_history_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.legacy.get_trades

- **Route**: `GET /v1/trades/{symbol}`
- **Auth**: `api_key_auth`
- **Signature**: `def get_trades(symbol: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, side: SideBuyOrStr | None = None, cursor: str | None = None, limit: int | None = 100, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `start` — query · `end` — query · `side` — query · `cursor` — query · `limit` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseTradeArray`
- **Returns (raw)**: `ApiResult[ApiResponseTradeArray, GetTradesErrorBody]`
- **Error**: `GetTradesErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeInput` | `xarchive0/models/unions/time_input.py` |
| `TimeInputDict` | `xarchive0/models/unions/time_input.py` |
| `SideBuyOrStr` | `xarchive0/models/enums/side_buy.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseTradeArray` | `xarchive0/models/api_response_trade_array.py` |
| `GetTradesErrorBody` | `xarchive0/errors/get_trades_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.legacy.get_trades_cursor

- **Route**: `GET /v1/trades/{symbol}/cursor`
- **Auth**: `api_key_auth`
- **Signature**: `def get_trades_cursor(symbol: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, side: SideBuyOrStr | None = None, cursor: str | None = None, limit: int | None = 100, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `start` — query · `end` — query · `side` — query · `cursor` — query · `limit` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseTradeArray`
- **Returns (raw)**: `ApiResult[ApiResponseTradeArray, GetTradesCursorErrorBody]`
- **Error**: `GetTradesCursorErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeInput` | `xarchive0/models/unions/time_input.py` |
| `TimeInputDict` | `xarchive0/models/unions/time_input.py` |
| `SideBuyOrStr` | `xarchive0/models/enums/side_buy.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseTradeArray` | `xarchive0/models/api_response_trade_array.py` |
| `GetTradesCursorErrorBody` | `xarchive0/errors/get_trades_cursor_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.legacy.list_instruments

- **Route**: `GET /v1/instruments`
- **Auth**: `api_key_auth`
- **Signature**: `def list_instruments(*, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseInstrumentArray`
- **Returns (raw)**: `ApiResult[ApiResponseInstrumentArray, ListInstrumentsErrorBody]`
- **Error**: `ListInstrumentsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseInstrumentArray` | `xarchive0/models/api_response_instrument_array.py` |
| `ListInstrumentsErrorBody` | `xarchive0/errors/list_instruments_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

