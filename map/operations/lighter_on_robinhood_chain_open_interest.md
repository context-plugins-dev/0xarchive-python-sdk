<!-- Generated file — do not edit; regenerated with the SDK. -->

# LighterOnRobinhoodChainOpenInterest — operations

Accessor: `client.lighter_on_robinhood_chain_open_interest` · Source: `xarchive0/apis/lighter_on_robinhood_chain_open_interest.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.lighter_on_robinhood_chain_open_interest.get_current_rh_lighter_open_interest

- **Route**: `GET /v1/rh-lighter/openinterest/{symbol}/current`
- **Auth**: `api_key_auth`
- **Signature**: `def get_current_rh_lighter_open_interest(symbol: str, *, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseOpenInterest`
- **Returns (raw)**: `ApiResult[ApiResponseOpenInterest, GetCurrentRhLighterOpenInterestErrorBody]`
- **Error**: `GetCurrentRhLighterOpenInterestErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseOpenInterest` | `xarchive0/models/api_response_open_interest.py` |
| `GetCurrentRhLighterOpenInterestErrorBody` | `xarchive0/errors/get_current_rh_lighter_open_interest_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.lighter_on_robinhood_chain_open_interest.get_rh_lighter_open_interest

- **Route**: `GET /v1/rh-lighter/openinterest/{symbol}`
- **Auth**: `api_key_auth`
- **Signature**: `def get_rh_lighter_open_interest(symbol: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, cursor: str | None = None, limit: int | None = 100, interval: IntervalOrStr | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `start` — query · `end` — query · `cursor` — query · `limit` — query · `interval` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseOpenInterestArray`
- **Returns (raw)**: `ApiResult[ApiResponseOpenInterestArray, GetRhLighterOpenInterestErrorBody]`
- **Error**: `GetRhLighterOpenInterestErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeInput` | `xarchive0/models/unions/time_input.py` |
| `TimeInputDict` | `xarchive0/models/unions/time_input.py` |
| `IntervalOrStr` | `xarchive0/models/enums/interval.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseOpenInterestArray` | `xarchive0/models/api_response_open_interest_array.py` |
| `GetRhLighterOpenInterestErrorBody` | `xarchive0/errors/get_rh_lighter_open_interest_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

