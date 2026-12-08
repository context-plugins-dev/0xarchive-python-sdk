<!-- Generated file — do not edit; regenerated with the SDK. -->

# System — operations

Accessor: `client.system` · Source: `xarchive0/apis/system.py` · 7 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.system.get_public_coverage_status

- **Route**: `GET /v1/status/coverage`
- **Signature**: `def get_public_coverage_status(*, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `V1StatusCoverageResponse`
- **Returns (raw)**: `ApiResult[V1StatusCoverageResponse, GetPublicCoverageStatusErrorBody]`
- **Error**: `GetPublicCoverageStatusErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `V1StatusCoverageResponse` | `xarchive0/models/unions/v1_status_coverage_response.py` |
| `GetPublicCoverageStatusErrorBody` | `xarchive0/errors/get_public_coverage_status_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.system.get_public_incident

- **Route**: `GET /v1/status/incidents/{id}`
- **Signature**: `def get_public_incident(id_: str, *, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `V1StatusIncidentsResponseGetPublicIncident`
- **Returns (raw)**: `ApiResult[V1StatusIncidentsResponseGetPublicIncident, GetPublicIncidentErrorBody]`
- **Error**: `GetPublicIncidentErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `V1StatusIncidentsResponseGetPublicIncident` | `xarchive0/models/v1_status_incidents_response_get_public_incident.py` |
| `GetPublicIncidentErrorBody` | `xarchive0/errors/get_public_incident_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.system.get_public_stats

- **Route**: `GET /v1/stats`
- **Signature**: `def get_public_stats(*, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `StatsResponse`
- **Returns (raw)**: `ApiResult[StatsResponse, GetPublicStatsErrorBody]`
- **Error**: `GetPublicStatsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `StatsResponse` | `xarchive0/models/stats_response.py` |
| `GetPublicStatsErrorBody` | `xarchive0/errors/get_public_stats_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.system.health_check

- **Route**: `GET /health`
- **Signature**: `def health_check(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `HealthResponse`
- **Returns (raw)**: `ApiResult[HealthResponse, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `HealthResponse` | `xarchive0/models/health_response.py` |

### client.system.list_capabilities

- **Route**: `GET /v1/capabilities`
- **Signature**: `def list_capabilities(*, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseCapabilityArray`
- **Returns (raw)**: `ApiResult[ApiResponseCapabilityArray, ListCapabilitiesErrorBody]`
- **Error**: `ListCapabilitiesErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseCapabilityArray` | `xarchive0/models/api_response_capability_array.py` |
| `ListCapabilitiesErrorBody` | `xarchive0/errors/list_capabilities_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.system.list_public_incidents

- **Route**: `GET /v1/status/incidents`
- **Signature**: `def list_public_incidents(*, status: StatusOpenOrStr | None = None, limit: int | None = 5, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `status` — query · `limit` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `V1StatusIncidentsResponse`
- **Returns (raw)**: `ApiResult[V1StatusIncidentsResponse, ListPublicIncidentsErrorBody]`
- **Error**: `ListPublicIncidentsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StatusOpenOrStr` | `xarchive0/models/enums/status_open.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `V1StatusIncidentsResponse` | `xarchive0/models/v1_status_incidents_response.py` |
| `ListPublicIncidentsErrorBody` | `xarchive0/errors/list_public_incidents_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.system.list_symbols

- **Route**: `GET /v1/symbols`
- **Signature**: `def list_symbols(*, exchange: list[Exchange0XarchiveSystemApiOrStr] | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `exchange` — query (comma-separated) · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `V1SymbolsResponse`
- **Returns (raw)**: `ApiResult[V1SymbolsResponse, ListSymbolsErrorBody]`
- **Error**: `ListSymbolsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Exchange0XarchiveSystemApiOrStr` | `xarchive0/models/enums/exchange0_xarchive_system_api.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `V1SymbolsResponse` | `xarchive0/models/unions/v1_symbols_response.py` |
| `ListSymbolsErrorBody` | `xarchive0/errors/list_symbols_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

