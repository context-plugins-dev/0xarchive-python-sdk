<!-- Generated file — do not edit; regenerated with the SDK. -->

# System — operations

Accessor: `client.system` · Source: `xarchive0/apis/system.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.system.get_public_coverage_status

- **Route**: `GET /v1/status/coverage`
- **Signature**: `def get_public_coverage_status(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `CoverageResponse`
- **Returns (raw)**: `ApiResult[CoverageResponse, GetPublicCoverageStatusErrorBody]`
- **Error**: `GetPublicCoverageStatusErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CoverageResponse` | `xarchive0/models/coverage_response.py` |
| `GetPublicCoverageStatusErrorBody` | `xarchive0/errors/get_public_coverage_status_error.py` |
| `Error` | `xarchive0/models/error.py` |

### client.system.get_public_stats

- **Route**: `GET /v1/stats`
- **Signature**: `def get_public_stats(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `StatsResponse`
- **Returns (raw)**: `ApiResult[StatsResponse, GetPublicStatsErrorBody]`
- **Error**: `GetPublicStatsErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StatsResponse` | `xarchive0/models/stats_response.py` |
| `GetPublicStatsErrorBody` | `xarchive0/errors/get_public_stats_error.py` |
| `Error` | `xarchive0/models/error.py` |

### client.system.health_check

- **Route**: `GET /health`
- **Signature**: `def health_check(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `HealthResponse`
- **Returns (raw)**: `ApiResult[HealthResponse, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `HealthResponse` | `xarchive0/models/health_response.py` |

### client.system.list_symbols

- **Route**: `GET /v1/symbols`
- **Signature**: `def list_symbols(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `SymbolsResponse`
- **Returns (raw)**: `ApiResult[SymbolsResponse, ListSymbolsErrorBody]`
- **Error**: `ListSymbolsErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SymbolsResponse` | `xarchive0/models/symbols_response.py` |
| `ListSymbolsErrorBody` | `xarchive0/errors/list_symbols_error.py` |
| `Error` | `xarchive0/models/error.py` |

