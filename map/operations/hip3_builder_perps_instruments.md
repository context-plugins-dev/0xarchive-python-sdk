<!-- Generated file — do not edit; regenerated with the SDK. -->

# Hip3BuilderPerpsInstruments — operations

Accessor: `client.hip3_builder_perps_instruments` · Source: `xarchive0/apis/hip3_builder_perps_instruments.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.hip3_builder_perps_instruments.get_hip3_instrument

- **Route**: `GET /v1/hyperliquid/hip3/instruments/{symbol}`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hip3_instrument(symbol: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path
- **Returns (parsed)**: `ApiResponseHip3Instrument`
- **Returns (raw)**: `ApiResult[ApiResponseHip3Instrument, GetHip3InstrumentErrorBody]`
- **Error**: `GetHip3InstrumentErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApiResponseHip3Instrument` | `xarchive0/models/api_response_hip3_instrument.py` |
| `GetHip3InstrumentErrorBody` | `xarchive0/errors/get_hip3_instrument_error.py` |
| `Error` | `xarchive0/models/error.py` |

### client.hip3_builder_perps_instruments.list_hip3_instruments

- **Route**: `GET /v1/hyperliquid/hip3/instruments`
- **Auth**: `api_key_auth`
- **Signature**: `def list_hip3_instruments(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `ApiResponseHip3InstrumentArray`
- **Returns (raw)**: `ApiResult[ApiResponseHip3InstrumentArray, ListHip3InstrumentsErrorBody]`
- **Error**: `ListHip3InstrumentsErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApiResponseHip3InstrumentArray` | `xarchive0/models/api_response_hip3_instrument_array.py` |
| `ListHip3InstrumentsErrorBody` | `xarchive0/errors/list_hip3_instruments_error.py` |
| `Error` | `xarchive0/models/error.py` |

