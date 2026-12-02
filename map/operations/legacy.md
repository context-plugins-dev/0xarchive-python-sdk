<!-- Generated file — do not edit; regenerated with the SDK. -->

# Legacy — operations

Accessor: `client.legacy` · Source: `xarchive0/apis/legacy.py` · 10 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.legacy.get_current_funding

- **Route**: `GET /v1/funding/{symbol}/current`
- **Auth**: `api_key_auth`
- **Signature**: `def get_current_funding(symbol: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path
- **Returns (parsed)**: `ApiResponseFundingRate`
- **Returns (raw)**: `ApiResult[ApiResponseFundingRate, GetCurrentFundingErrorBody]`
- **Error**: `GetCurrentFundingErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApiResponseFundingRate` | `xarchive0/models/api_response_funding_rate.py` |
| `GetCurrentFundingErrorBody` | `xarchive0/errors/get_current_funding_error.py` |
| `Error` | `xarchive0/models/error.py` |

### client.legacy.get_current_open_interest

- **Route**: `GET /v1/openinterest/{symbol}/current`
- **Auth**: `api_key_auth`
- **Signature**: `def get_current_open_interest(symbol: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path
- **Returns (parsed)**: `ApiResponseOpenInterest`
- **Returns (raw)**: `ApiResult[ApiResponseOpenInterest, GetCurrentOpenInterestErrorBody]`
- **Error**: `GetCurrentOpenInterestErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApiResponseOpenInterest` | `xarchive0/models/api_response_open_interest.py` |
| `GetCurrentOpenInterestErrorBody` | `xarchive0/errors/get_current_open_interest_error.py` |
| `Error` | `xarchive0/models/error.py` |

### client.legacy.get_funding_history

- **Route**: `GET /v1/funding/{symbol}`
- **Auth**: `api_key_auth`
- **Signature**: `def get_funding_history(symbol: str, *, start: int | None = None, end: int | None = None, cursor: int | None = None, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `start` — query · `end` — query · `cursor` — query · `limit` — query
- **Returns (parsed)**: `ApiResponseFundingRateArray`
- **Returns (raw)**: `ApiResult[ApiResponseFundingRateArray, GetFundingHistoryErrorBody]`
- **Error**: `GetFundingHistoryErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApiResponseFundingRateArray` | `xarchive0/models/api_response_funding_rate_array.py` |
| `GetFundingHistoryErrorBody` | `xarchive0/errors/get_funding_history_error.py` |
| `Error` | `xarchive0/models/error.py` |

### client.legacy.get_instrument

- **Route**: `GET /v1/instruments/{symbol}`
- **Auth**: `api_key_auth`
- **Signature**: `def get_instrument(symbol: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path
- **Returns (parsed)**: `ApiResponseInstrument`
- **Returns (raw)**: `ApiResult[ApiResponseInstrument, GetInstrumentErrorBody]`
- **Error**: `GetInstrumentErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApiResponseInstrument` | `xarchive0/models/api_response_instrument.py` |
| `GetInstrumentErrorBody` | `xarchive0/errors/get_instrument_error.py` |
| `Error` | `xarchive0/models/error.py` |

### client.legacy.get_open_interest

- **Route**: `GET /v1/openinterest/{symbol}`
- **Auth**: `api_key_auth`
- **Signature**: `def get_open_interest(symbol: str, *, start: int | None = None, end: int | None = None, cursor: int | None = None, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `start` — query · `end` — query · `cursor` — query · `limit` — query
- **Returns (parsed)**: `ApiResponseOpenInterestArray`
- **Returns (raw)**: `ApiResult[ApiResponseOpenInterestArray, GetOpenInterestErrorBody]`
- **Error**: `GetOpenInterestErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApiResponseOpenInterestArray` | `xarchive0/models/api_response_open_interest_array.py` |
| `GetOpenInterestErrorBody` | `xarchive0/errors/get_open_interest_error.py` |
| `Error` | `xarchive0/models/error.py` |

### client.legacy.get_orderbook

- **Route**: `GET /v1/orderbook/{symbol}`
- **Auth**: `api_key_auth`
- **Signature**: `def get_orderbook(symbol: str, *, timestamp: int | None = None, depth: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `timestamp` — query · `depth` — query
- **Returns (parsed)**: `ApiResponseOrderBook`
- **Returns (raw)**: `ApiResult[ApiResponseOrderBook, GetOrderbookErrorBody]`
- **Error**: `GetOrderbookErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApiResponseOrderBook` | `xarchive0/models/api_response_order_book.py` |
| `GetOrderbookErrorBody` | `xarchive0/errors/get_orderbook_error.py` |
| `Error` | `xarchive0/models/error.py` |

### client.legacy.get_orderbook_history

- **Route**: `GET /v1/orderbook/{symbol}/history`
- **Auth**: `api_key_auth`
- **Signature**: `def get_orderbook_history(symbol: str, *, start: int | None = None, end: int | None = None, cursor: int | None = None, limit: int | None = 100, depth: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `start` — query · `end` — query · `cursor` — query · `limit` — query · `depth` — query
- **Returns (parsed)**: `ApiResponseOrderBookArray`
- **Returns (raw)**: `ApiResult[ApiResponseOrderBookArray, GetOrderbookHistoryErrorBody]`
- **Error**: `GetOrderbookHistoryErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApiResponseOrderBookArray` | `xarchive0/models/api_response_order_book_array.py` |
| `GetOrderbookHistoryErrorBody` | `xarchive0/errors/get_orderbook_history_error.py` |
| `Error` | `xarchive0/models/error.py` |

### client.legacy.get_trades

- **Route**: `GET /v1/trades/{symbol}`
- **Auth**: `api_key_auth`
- **Signature**: `def get_trades(symbol: str, *, start: int | None = None, end: int | None = None, cursor: str | None = None, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `start` — query · `end` — query · `cursor` — query · `limit` — query
- **Returns (parsed)**: `ApiResponseTradeArray`
- **Returns (raw)**: `ApiResult[ApiResponseTradeArray, GetTradesErrorBody]`
- **Error**: `GetTradesErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApiResponseTradeArray` | `xarchive0/models/api_response_trade_array.py` |
| `GetTradesErrorBody` | `xarchive0/errors/get_trades_error.py` |
| `Error` | `xarchive0/models/error.py` |

### client.legacy.get_trades_cursor

- **Route**: `GET /v1/trades/{symbol}/cursor`
- **Auth**: `api_key_auth`
- **Signature**: `def get_trades_cursor(symbol: str, *, start: int | None = None, end: int | None = None, cursor: str | None = None, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `start` — query · `end` — query · `cursor` — query · `limit` — query
- **Returns (parsed)**: `ApiResponseTradeArray`
- **Returns (raw)**: `ApiResult[ApiResponseTradeArray, GetTradesCursorErrorBody]`
- **Error**: `GetTradesCursorErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApiResponseTradeArray` | `xarchive0/models/api_response_trade_array.py` |
| `GetTradesCursorErrorBody` | `xarchive0/errors/get_trades_cursor_error.py` |
| `Error` | `xarchive0/models/error.py` |

### client.legacy.list_instruments

- **Route**: `GET /v1/instruments`
- **Auth**: `api_key_auth`
- **Signature**: `def list_instruments(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `ApiResponseInstrumentArray`
- **Returns (raw)**: `ApiResult[ApiResponseInstrumentArray, ListInstrumentsErrorBody]`
- **Error**: `ListInstrumentsErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApiResponseInstrumentArray` | `xarchive0/models/api_response_instrument_array.py` |
| `ListInstrumentsErrorBody` | `xarchive0/errors/list_instruments_error.py` |
| `Error` | `xarchive0/models/error.py` |

