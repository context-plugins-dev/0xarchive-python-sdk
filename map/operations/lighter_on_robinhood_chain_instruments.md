<!-- Generated file — do not edit; regenerated with the SDK. -->

# LighterOnRobinhoodChainInstruments — operations

Accessor: `client.lighter_on_robinhood_chain_instruments` · Source: `xarchive0/apis/lighter_on_robinhood_chain_instruments.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.lighter_on_robinhood_chain_instruments.get_rh_lighter_instrument

- **Route**: `GET /v1/rh-lighter/instruments/{symbol}`
- **Auth**: `api_key_auth`
- **Signature**: `def get_rh_lighter_instrument(symbol: str, *, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseLighterInstrument0XArchiveLighterOnRobinhoodChainInstrumentsApi`
- **Returns (raw)**: `ApiResult[ApiResponseLighterInstrument0XArchiveLighterOnRobinhoodChainInstrumentsApi, GetRhLighterInstrumentErrorBody]`
- **Error**: `GetRhLighterInstrumentErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseLighterInstrument0XArchiveLighterOnRobinhoodChainInstrumentsApi` | `xarchive0/models/api_response_lighter_instrument0_x_archive_lighter_on_robinhood_chain_instruments_api.py` |
| `GetRhLighterInstrumentErrorBody` | `xarchive0/errors/get_rh_lighter_instrument_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.lighter_on_robinhood_chain_instruments.list_rh_lighter_instruments

- **Route**: `GET /v1/rh-lighter/instruments`
- **Auth**: `api_key_auth`
- **Signature**: `def list_rh_lighter_instruments(*, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseLighterInstrumentArray0XArchiveLighterOnRobinhoodChainInstrumentsApi`
- **Returns (raw)**: `ApiResult[ApiResponseLighterInstrumentArray0XArchiveLighterOnRobinhoodChainInstrumentsApi, ListRhLighterInstrumentsErrorBody]`
- **Error**: `ListRhLighterInstrumentsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseLighterInstrumentArray0XArchiveLighterOnRobinhoodChainInstrumentsApi` | `xarchive0/models/api_response_lighter_instrument_array0_x_archive_lighter_on_robinhood_chain_instruments_api.py` |
| `ListRhLighterInstrumentsErrorBody` | `xarchive0/errors/list_rh_lighter_instruments_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

