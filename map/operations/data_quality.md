<!-- Generated file — do not edit; regenerated with the SDK. -->

# DataQuality — operations

Accessor: `client.data_quality` · Source: `xarchive0/apis/data_quality.py` · 9 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.data_quality.get_data_quality_coverage

- **Route**: `GET /v1/data-quality/coverage`
- **Auth**: `api_key_auth`
- **Signature**: `def get_data_quality_coverage(*, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `V1DataQualityCoverageResponse`
- **Returns (raw)**: `ApiResult[V1DataQualityCoverageResponse, GetDataQualityCoverageErrorBody]`
- **Error**: `GetDataQualityCoverageErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `V1DataQualityCoverageResponse` | `xarchive0/models/unions/v1_data_quality_coverage_response.py` |
| `GetDataQualityCoverageErrorBody` | `xarchive0/errors/get_data_quality_coverage_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.data_quality.get_data_quality_status

- **Route**: `GET /v1/data-quality/status`
- **Auth**: `api_key_auth`
- **Signature**: `def get_data_quality_status(*, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `V1DataQualityStatusResponse`
- **Returns (raw)**: `ApiResult[V1DataQualityStatusResponse, GetDataQualityStatusErrorBody]`
- **Error**: `GetDataQualityStatusErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `V1DataQualityStatusResponse` | `xarchive0/models/unions/v1_data_quality_status_response.py` |
| `GetDataQualityStatusErrorBody` | `xarchive0/errors/get_data_quality_status_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.data_quality.get_exchange_coverage

- **Route**: `GET /v1/data-quality/coverage/{exchange}`
- **Auth**: `api_key_auth`
- **Signature**: `def get_exchange_coverage(exchange: ExchangeOrStr, *, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `exchange`
- **Params**: `exchange` — path · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `V1DataQualityCoverageResponseGetExchangeCoverage`
- **Returns (raw)**: `ApiResult[V1DataQualityCoverageResponseGetExchangeCoverage, GetExchangeCoverageErrorBody]`
- **Error**: `GetExchangeCoverageErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ExchangeOrStr` | `xarchive0/models/enums/exchange.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `V1DataQualityCoverageResponseGetExchangeCoverage` | `xarchive0/models/unions/v1_data_quality_coverage_response_get_exchange_coverage.py` |
| `GetExchangeCoverageErrorBody` | `xarchive0/errors/get_exchange_coverage_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.data_quality.get_incident

- **Route**: `GET /v1/data-quality/incidents/{id}`
- **Auth**: `api_key_auth`
- **Signature**: `def get_incident(id_: str, *, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `V1DataQualityIncidentsResponseGetIncident`
- **Returns (raw)**: `ApiResult[V1DataQualityIncidentsResponseGetIncident, GetIncidentErrorBody]`
- **Error**: `GetIncidentErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `V1DataQualityIncidentsResponseGetIncident` | `xarchive0/models/unions/v1_data_quality_incidents_response_get_incident.py` |
| `GetIncidentErrorBody` | `xarchive0/errors/get_incident_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.data_quality.get_latency_metrics

- **Route**: `GET /v1/data-quality/latency`
- **Auth**: `api_key_auth`
- **Signature**: `def get_latency_metrics(*, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `V1DataQualityLatencyResponse`
- **Returns (raw)**: `ApiResult[V1DataQualityLatencyResponse, GetLatencyMetricsErrorBody]`
- **Error**: `GetLatencyMetricsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `V1DataQualityLatencyResponse` | `xarchive0/models/unions/v1_data_quality_latency_response.py` |
| `GetLatencyMetricsErrorBody` | `xarchive0/errors/get_latency_metrics_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.data_quality.get_positions_freshness

- **Route**: `GET /v1/data-quality/positions`
- **Auth**: `api_key_auth`
- **Signature**: `def get_positions_freshness(*, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponsePositionsFreshnessArray`
- **Returns (raw)**: `ApiResult[ApiResponsePositionsFreshnessArray, GetPositionsFreshnessErrorBody]`
- **Error**: `GetPositionsFreshnessErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 429, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponsePositionsFreshnessArray` | `xarchive0/models/api_response_positions_freshness_array.py` |
| `GetPositionsFreshnessErrorBody` | `xarchive0/errors/get_positions_freshness_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.data_quality.get_sla_metrics

- **Route**: `GET /v1/data-quality/sla`
- **Auth**: `api_key_auth`
- **Signature**: `def get_sla_metrics(*, year: int | None = None, month: int | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `year` — query · `month` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `V1DataQualitySlaResponse`
- **Returns (raw)**: `ApiResult[V1DataQualitySlaResponse, GetSlaMetricsErrorBody]`
- **Error**: `GetSlaMetricsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `V1DataQualitySlaResponse` | `xarchive0/models/unions/v1_data_quality_sla_response.py` |
| `GetSlaMetricsErrorBody` | `xarchive0/errors/get_sla_metrics_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.data_quality.get_symbol_coverage

- **Route**: `GET /v1/data-quality/coverage/{exchange}/{symbol}`
- **Auth**: `api_key_auth`
- **Signature**: `def get_symbol_coverage(exchange: ExchangeOrStr, symbol: str, *, from_: int | None = None, to: int | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `exchange`, `symbol`
- **Params**: `exchange` — path · `symbol` — path · `from_` — query `from` · `to` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `V1DataQualityCoverageResponseGetSymbolCoverage`
- **Returns (raw)**: `ApiResult[V1DataQualityCoverageResponseGetSymbolCoverage, GetSymbolCoverageErrorBody]`
- **Error**: `GetSymbolCoverageErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ExchangeOrStr` | `xarchive0/models/enums/exchange.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `V1DataQualityCoverageResponseGetSymbolCoverage` | `xarchive0/models/unions/v1_data_quality_coverage_response_get_symbol_coverage.py` |
| `GetSymbolCoverageErrorBody` | `xarchive0/errors/get_symbol_coverage_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.data_quality.list_incidents

- **Route**: `GET /v1/data-quality/incidents`
- **Auth**: `api_key_auth`
- **Signature**: `def list_incidents(*, status: StatusOpenOrStr | None = None, exchange: str | None = None, since: int | None = None, limit: int | None = 20, offset: int | None = 0, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `status` — query · `exchange` — query · `since` — query · `limit` — query · `offset` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `V1DataQualityIncidentsResponse`
- **Returns (raw)**: `ApiResult[V1DataQualityIncidentsResponse, ListIncidentsErrorBody]`
- **Error**: `ListIncidentsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StatusOpenOrStr` | `xarchive0/models/enums/status_open.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `V1DataQualityIncidentsResponse` | `xarchive0/models/unions/v1_data_quality_incidents_response.py` |
| `ListIncidentsErrorBody` | `xarchive0/errors/list_incidents_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

