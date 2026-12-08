<!-- Generated file — do not edit; regenerated with the SDK. -->

# Hip3BuilderPerpsOracle — operations

Accessor: `client.hip3_builder_perps_oracle` · Source: `xarchive0/apis/hip3_builder_perps_oracle.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.hip3_builder_perps_oracle.get_hip3_oracle_discovery_bounds

- **Route**: `GET /v1/hyperliquid/hip3/oracle/discovery-bounds/{symbol}`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hip3_oracle_discovery_bounds(symbol: str, *, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseHip3OracleDiscoveryBounds`
- **Returns (raw)**: `ApiResult[ApiResponseHip3OracleDiscoveryBounds, GetHip3OracleDiscoveryBoundsErrorBody]`
- **Error**: `GetHip3OracleDiscoveryBoundsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseHip3OracleDiscoveryBounds` | `xarchive0/models/api_response_hip3_oracle_discovery_bounds.py` |
| `GetHip3OracleDiscoveryBoundsErrorBody` | `xarchive0/errors/get_hip3_oracle_discovery_bounds_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.hip3_builder_perps_oracle.get_hip3_oracle_external_price

- **Route**: `GET /v1/hyperliquid/hip3/oracle/external-price/{symbol}`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hip3_oracle_external_price(symbol: str, *, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseHip3OracleExternalPrice`
- **Returns (raw)**: `ApiResult[ApiResponseHip3OracleExternalPrice, GetHip3OracleExternalPriceErrorBody]`
- **Error**: `GetHip3OracleExternalPriceErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseHip3OracleExternalPrice` | `xarchive0/models/api_response_hip3_oracle_external_price.py` |
| `GetHip3OracleExternalPriceErrorBody` | `xarchive0/errors/get_hip3_oracle_external_price_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

