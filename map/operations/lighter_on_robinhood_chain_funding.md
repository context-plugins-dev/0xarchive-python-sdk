<!-- Generated file — do not edit; regenerated with the SDK. -->

# LighterOnRobinhoodChainFunding — operations

Accessor: `client.lighter_on_robinhood_chain_funding` · Source: `xarchive0/apis/lighter_on_robinhood_chain_funding.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.lighter_on_robinhood_chain_funding.get_current_rh_lighter_funding

- **Route**: `GET /v1/rh-lighter/funding/{symbol}/current`
- **Auth**: `api_key_auth`
- **Signature**: `def get_current_rh_lighter_funding(symbol: str, *, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseFundingRate`
- **Returns (raw)**: `ApiResult[ApiResponseFundingRate, GetCurrentRhLighterFundingErrorBody]`
- **Error**: `GetCurrentRhLighterFundingErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseFundingRate` | `xarchive0/models/api_response_funding_rate.py` |
| `GetCurrentRhLighterFundingErrorBody` | `xarchive0/errors/get_current_rh_lighter_funding_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.lighter_on_robinhood_chain_funding.get_rh_lighter_funding_history

- **Route**: `GET /v1/rh-lighter/funding/{symbol}`
- **Auth**: `api_key_auth`
- **Signature**: `def get_rh_lighter_funding_history(symbol: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, cursor: str | None = None, limit: int | None = 100, interval: IntervalOrStr | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `start` — query · `end` — query · `cursor` — query · `limit` — query · `interval` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseFundingRateArray`
- **Returns (raw)**: `ApiResult[ApiResponseFundingRateArray, GetRhLighterFundingHistoryErrorBody]`
- **Error**: `GetRhLighterFundingHistoryErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeInput` | `xarchive0/models/unions/time_input.py` |
| `TimeInputDict` | `xarchive0/models/unions/time_input.py` |
| `IntervalOrStr` | `xarchive0/models/enums/interval.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseFundingRateArray` | `xarchive0/models/api_response_funding_rate_array.py` |
| `GetRhLighterFundingHistoryErrorBody` | `xarchive0/errors/get_rh_lighter_funding_history_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

