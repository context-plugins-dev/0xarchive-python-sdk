<!-- Generated file — do not edit; regenerated with the SDK. -->

# Hip4OutcomesInstruments — operations

Accessor: `client.hip4_outcomes_instruments` · Source: `xarchive0/apis/hip4_outcomes_instruments.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.hip4_outcomes_instruments.get_hip4_instrument

- **Route**: `GET /v1/hyperliquid/hip4/instruments/{symbol}`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hip4_instrument(symbol: str, *, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseHip4Outcome`
- **Returns (raw)**: `ApiResult[ApiResponseHip4Outcome, GetHip4InstrumentErrorBody]`
- **Error**: `GetHip4InstrumentErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseHip4Outcome` | `xarchive0/models/api_response_hip4_outcome.py` |
| `GetHip4InstrumentErrorBody` | `xarchive0/errors/get_hip4_instrument_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.hip4_outcomes_instruments.list_hip4_instruments

- **Route**: `GET /v1/hyperliquid/hip4/instruments`
- **Auth**: `api_key_auth`
- **Signature**: `def list_hip4_instruments(*, cursor: str | None = None, limit: int | None = 100, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `cursor` — query · `limit` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseHip4OutcomeArray`
- **Returns (raw)**: `ApiResult[ApiResponseHip4OutcomeArray, ListHip4InstrumentsErrorBody]`
- **Error**: `ListHip4InstrumentsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 403, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseHip4OutcomeArray` | `xarchive0/models/api_response_hip4_outcome_array.py` |
| `ListHip4InstrumentsErrorBody` | `xarchive0/errors/list_hip4_instruments_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

