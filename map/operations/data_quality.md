<!-- Generated file — do not edit; regenerated with the SDK. -->

# DataQuality — operations

Accessor: `client.data_quality` · Source: `xarchive0/apis/data_quality.py` · 8 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.data_quality.get_data_quality_coverage

- **Route**: `GET /v1/data-quality/coverage`
- **Auth**: `api_key_auth`
- **Signature**: `def get_data_quality_coverage(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `CoverageResponse`
- **Returns (raw)**: `ApiResult[CoverageResponse, GetDataQualityCoverageErrorBody]`
- **Error**: `GetDataQualityCoverageErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CoverageResponse` | `xarchive0/models/coverage_response.py` |
| `GetDataQualityCoverageErrorBody` | `xarchive0/errors/get_data_quality_coverage_error.py` |
| `Error` | `xarchive0/models/error.py` |

### client.data_quality.get_data_quality_status

- **Route**: `GET /v1/data-quality/status`
- **Auth**: `api_key_auth`
- **Signature**: `def get_data_quality_status(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `StatusResponse`
- **Returns (raw)**: `ApiResult[StatusResponse, GetDataQualityStatusErrorBody]`
- **Error**: `GetDataQualityStatusErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StatusResponse` | `xarchive0/models/status_response.py` |
| `GetDataQualityStatusErrorBody` | `xarchive0/errors/get_data_quality_status_error.py` |
| `Error` | `xarchive0/models/error.py` |

### client.data_quality.get_exchange_coverage

- **Route**: `GET /v1/data-quality/coverage/{exchange}`
- **Auth**: `api_key_auth`
- **Signature**: `def get_exchange_coverage(exchange: ExchangeOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `exchange`
- **Params**: `exchange` — path
- **Returns (parsed)**: `ExchangeCoverageResponse`
- **Returns (raw)**: `ApiResult[ExchangeCoverageResponse, GetExchangeCoverageErrorBody]`
- **Error**: `GetExchangeCoverageErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [401, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ExchangeOrStr` | `xarchive0/models/enums/exchange.py` |
| `ExchangeCoverageResponse` | `xarchive0/models/exchange_coverage_response.py` |
| `GetExchangeCoverageErrorBody` | `xarchive0/errors/get_exchange_coverage_error.py` |
| `Error` | `xarchive0/models/error.py` |

### client.data_quality.get_incident

- **Route**: `GET /v1/data-quality/incidents/{id}`
- **Auth**: `api_key_auth`
- **Signature**: `def get_incident(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `Incident`
- **Returns (raw)**: `ApiResult[Incident, GetIncidentErrorBody]`
- **Error**: `GetIncidentErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [401, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Incident` | `xarchive0/models/incident.py` |
| `GetIncidentErrorBody` | `xarchive0/errors/get_incident_error.py` |
| `Error` | `xarchive0/models/error.py` |

### client.data_quality.get_latency_metrics

- **Route**: `GET /v1/data-quality/latency`
- **Auth**: `api_key_auth`
- **Signature**: `def get_latency_metrics(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `LatencyResponse`
- **Returns (raw)**: `ApiResult[LatencyResponse, GetLatencyMetricsErrorBody]`
- **Error**: `GetLatencyMetricsErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `LatencyResponse` | `xarchive0/models/latency_response.py` |
| `GetLatencyMetricsErrorBody` | `xarchive0/errors/get_latency_metrics_error.py` |
| `Error` | `xarchive0/models/error.py` |

### client.data_quality.get_sla_metrics

- **Route**: `GET /v1/data-quality/sla`
- **Auth**: `api_key_auth`
- **Signature**: `def get_sla_metrics(*, year: int | None = None, month: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `year` — query · `month` — query
- **Returns (parsed)**: `SlaResponse`
- **Returns (raw)**: `ApiResult[SlaResponse, GetSlaMetricsErrorBody]`
- **Error**: `GetSlaMetricsErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SlaResponse` | `xarchive0/models/sla_response.py` |
| `GetSlaMetricsErrorBody` | `xarchive0/errors/get_sla_metrics_error.py` |
| `Error` | `xarchive0/models/error.py` |

### client.data_quality.get_symbol_coverage

- **Route**: `GET /v1/data-quality/coverage/{exchange}/{symbol}`
- **Auth**: `api_key_auth`
- **Signature**: `def get_symbol_coverage(exchange: ExchangeOrStr, symbol: str, *, from_: int | None = None, to: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `exchange`, `symbol`
- **Params**: `exchange` — path · `symbol` — path · `from_` — query `from` · `to` — query
- **Returns (parsed)**: `SymbolCoverageResponse`
- **Returns (raw)**: `ApiResult[SymbolCoverageResponse, GetSymbolCoverageErrorBody]`
- **Error**: `GetSymbolCoverageErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ExchangeOrStr` | `xarchive0/models/enums/exchange.py` |
| `SymbolCoverageResponse` | `xarchive0/models/symbol_coverage_response.py` |
| `GetSymbolCoverageErrorBody` | `xarchive0/errors/get_symbol_coverage_error.py` |
| `Error` | `xarchive0/models/error.py` |

### client.data_quality.list_incidents

- **Route**: `GET /v1/data-quality/incidents`
- **Auth**: `api_key_auth`
- **Signature**: `def list_incidents(*, status: StatusOpenOrStr | None = None, exchange: str | None = None, since: int | None = None, limit: int | None = 20, offset: int | None = 0, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `status` — query · `exchange` — query · `since` — query · `limit` — query · `offset` — query
- **Returns (parsed)**: `IncidentsResponse`
- **Returns (raw)**: `ApiResult[IncidentsResponse, ListIncidentsErrorBody]`
- **Error**: `ListIncidentsErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StatusOpenOrStr` | `xarchive0/models/enums/status_open.py` |
| `IncidentsResponse` | `xarchive0/models/incidents_response.py` |
| `ListIncidentsErrorBody` | `xarchive0/errors/list_incidents_error.py` |
| `Error` | `xarchive0/models/error.py` |

