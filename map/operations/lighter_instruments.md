<!-- Generated file — do not edit; regenerated with the SDK. -->

# LighterInstruments — operations

Accessor: `client.lighter_instruments` · Source: `xarchive0/apis/lighter_instruments.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.lighter_instruments.get_lighter_instrument

- **Route**: `GET /v1/lighter/instruments/{symbol}`
- **Auth**: `api_key_auth`
- **Signature**: `def get_lighter_instrument(symbol: str, *, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseLighterInstrument`
- **Returns (raw)**: `ApiResult[ApiResponseLighterInstrument, GetLighterInstrumentErrorBody]`
- **Error**: `GetLighterInstrumentErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseLighterInstrument` | `xarchive0/models/api_response_lighter_instrument.py` |
| `GetLighterInstrumentErrorBody` | `xarchive0/errors/get_lighter_instrument_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.lighter_instruments.list_lighter_instruments

- **Route**: `GET /v1/lighter/instruments`
- **Auth**: `api_key_auth`
- **Signature**: `def list_lighter_instruments(*, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseLighterInstrumentArray`
- **Returns (raw)**: `ApiResult[ApiResponseLighterInstrumentArray, ListLighterInstrumentsErrorBody]`
- **Error**: `ListLighterInstrumentsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseLighterInstrumentArray` | `xarchive0/models/api_response_lighter_instrument_array.py` |
| `ListLighterInstrumentsErrorBody` | `xarchive0/errors/list_lighter_instruments_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

