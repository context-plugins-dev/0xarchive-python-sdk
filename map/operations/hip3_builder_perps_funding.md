<!-- Generated file — do not edit; regenerated with the SDK. -->

# Hip3BuilderPerpsFunding — operations

Accessor: `client.hip3_builder_perps_funding` · Source: `xarchive0/apis/hip3_builder_perps_funding.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.hip3_builder_perps_funding.get_current_hip3_funding

- **Route**: `GET /v1/hyperliquid/hip3/funding/{symbol}/current`
- **Auth**: `api_key_auth`
- **Signature**: `def get_current_hip3_funding(symbol: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path
- **Returns (parsed)**: `ApiResponseFundingRate`
- **Returns (raw)**: `ApiResult[ApiResponseFundingRate, GetCurrentHip3FundingErrorBody]`
- **Error**: `GetCurrentHip3FundingErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApiResponseFundingRate` | `xarchive0/models/api_response_funding_rate.py` |
| `GetCurrentHip3FundingErrorBody` | `xarchive0/errors/get_current_hip3_funding_error.py` |
| `Error` | `xarchive0/models/error.py` |

### client.hip3_builder_perps_funding.get_hip3_funding_history

- **Route**: `GET /v1/hyperliquid/hip3/funding/{symbol}`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hip3_funding_history(symbol: str, *, start: int | None = None, end: int | None = None, cursor: int | None = None, limit: int | None = 100, interval: IntervalOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `start` — query · `end` — query · `cursor` — query · `limit` — query · `interval` — query
- **Returns (parsed)**: `ApiResponseFundingRateArray`
- **Returns (raw)**: `ApiResult[ApiResponseFundingRateArray, GetHip3FundingHistoryErrorBody]`
- **Error**: `GetHip3FundingHistoryErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IntervalOrStr` | `xarchive0/models/enums/interval.py` |
| `ApiResponseFundingRateArray` | `xarchive0/models/api_response_funding_rate_array.py` |
| `GetHip3FundingHistoryErrorBody` | `xarchive0/errors/get_hip3_funding_history_error.py` |
| `Error` | `xarchive0/models/error.py` |

