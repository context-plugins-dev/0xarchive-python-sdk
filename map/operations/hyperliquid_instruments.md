<!-- Generated file — do not edit; regenerated with the SDK. -->

# HyperliquidInstruments — operations

Accessor: `client.hyperliquid_instruments` · Source: `xarchive0/apis/hyperliquid_instruments.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.hyperliquid_instruments.get_hyperliquid_instrument

- **Route**: `GET /v1/hyperliquid/instruments/{symbol}`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hyperliquid_instrument(symbol: str, *, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseInstrument`
- **Returns (raw)**: `ApiResult[ApiResponseInstrument, GetHyperliquidInstrumentErrorBody]`
- **Error**: `GetHyperliquidInstrumentErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseInstrument` | `xarchive0/models/api_response_instrument.py` |
| `GetHyperliquidInstrumentErrorBody` | `xarchive0/errors/get_hyperliquid_instrument_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.hyperliquid_instruments.list_hyperliquid_instruments

- **Route**: `GET /v1/hyperliquid/instruments`
- **Auth**: `api_key_auth`
- **Signature**: `def list_hyperliquid_instruments(*, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseInstrumentArray`
- **Returns (raw)**: `ApiResult[ApiResponseInstrumentArray, ListHyperliquidInstrumentsErrorBody]`
- **Error**: `ListHyperliquidInstrumentsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseInstrumentArray` | `xarchive0/models/api_response_instrument_array.py` |
| `ListHyperliquidInstrumentsErrorBody` | `xarchive0/errors/list_hyperliquid_instruments_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

