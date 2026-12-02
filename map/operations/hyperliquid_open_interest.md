<!-- Generated file — do not edit; regenerated with the SDK. -->

# HyperliquidOpenInterest — operations

Accessor: `client.hyperliquid_open_interest` · Source: `xarchive0/apis/hyperliquid_open_interest.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.hyperliquid_open_interest.get_current_hyperliquid_open_interest

- **Route**: `GET /v1/hyperliquid/openinterest/{symbol}/current`
- **Auth**: `api_key_auth`
- **Signature**: `def get_current_hyperliquid_open_interest(symbol: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path
- **Returns (parsed)**: `ApiResponseOpenInterest`
- **Returns (raw)**: `ApiResult[ApiResponseOpenInterest, GetCurrentHyperliquidOpenInterestErrorBody]`
- **Error**: `GetCurrentHyperliquidOpenInterestErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApiResponseOpenInterest` | `xarchive0/models/api_response_open_interest.py` |
| `GetCurrentHyperliquidOpenInterestErrorBody` | `xarchive0/errors/get_current_hyperliquid_open_interest_error.py` |
| `Error` | `xarchive0/models/error.py` |

### client.hyperliquid_open_interest.get_hyperliquid_open_interest

- **Route**: `GET /v1/hyperliquid/openinterest/{symbol}`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hyperliquid_open_interest(symbol: str, *, start: int | None = None, end: int | None = None, cursor: int | None = None, limit: int | None = 100, interval: IntervalOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `start` — query · `end` — query · `cursor` — query · `limit` — query · `interval` — query
- **Returns (parsed)**: `ApiResponseOpenInterestArray`
- **Returns (raw)**: `ApiResult[ApiResponseOpenInterestArray, GetHyperliquidOpenInterestErrorBody]`
- **Error**: `GetHyperliquidOpenInterestErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IntervalOrStr` | `xarchive0/models/enums/interval.py` |
| `ApiResponseOpenInterestArray` | `xarchive0/models/api_response_open_interest_array.py` |
| `GetHyperliquidOpenInterestErrorBody` | `xarchive0/errors/get_hyperliquid_open_interest_error.py` |
| `Error` | `xarchive0/models/error.py` |

