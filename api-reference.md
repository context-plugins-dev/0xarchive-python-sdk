# Reference

**Parsed** endpoints return the typed payload and raise `ApiError` on a documented non-2xx. For the raw endpoints, see [Raw API Reference](raw-api-reference.md).

> Source: [Xarchive0Client](xarchive0/client.py)

## DataQuality

> Source: [DataQuality](xarchive0/apis/data_quality.py)

<details>
<summary><code>def get_data_quality_coverage(*, request_options: RequestOptionsOrDict | None = None) -> CoverageResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get data coverage summary for supported venue families, including earliest/latest data, record counts, and completeness. Note: May take 30-60 seconds on first request (results are cached server-side for 5 minutes).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.data_quality.get_data_quality_coverage()
    # TODO: Handle 'response' of type CoverageResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDataQualityCoverageErrorBody
```

**Async**

```python
try:
    response = await async_client.data_quality.get_data_quality_coverage()
    # TODO: Handle 'response' of type CoverageResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDataQualityCoverageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CoverageResponse](xarchive0/models/coverage_response.py)</code> -- Coverage summary

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetDataQualityCoverageErrorBody](xarchive0/errors/get_data_quality_coverage_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_data_quality_status(*, request_options: RequestOptionsOrDict | None = None) -> StatusResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get overall system health status including per-exchange and per-data-type status.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.data_quality.get_data_quality_status()
    # TODO: Handle 'response' of type StatusResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDataQualityStatusErrorBody
```

**Async**

```python
try:
    response = await async_client.data_quality.get_data_quality_status()
    # TODO: Handle 'response' of type StatusResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDataQualityStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[StatusResponse](xarchive0/models/status_response.py)</code> -- System status

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetDataQualityStatusErrorBody](xarchive0/errors/get_data_quality_status_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_exchange_coverage(exchange: ExchangeOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ExchangeCoverageResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get data coverage for a specific exchange. Note: May take 30-60 seconds on first request (results are cached server-side for 5 minutes).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.data_quality.get_exchange_coverage(Exchange.HYPERLIQUID)
    # TODO: Handle 'response' of type ExchangeCoverageResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetExchangeCoverageErrorBody
```

**Async**

```python
try:
    response = await async_client.data_quality.get_exchange_coverage(Exchange.HYPERLIQUID)
    # TODO: Handle 'response' of type ExchangeCoverageResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetExchangeCoverageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>exchange</code> | <code>[ExchangeOrStr](xarchive0/models/enums/exchange.py)</code> | Exchange name |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ExchangeCoverageResponse](xarchive0/models/exchange_coverage_response.py)</code> -- Exchange coverage

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetExchangeCoverageErrorBody](xarchive0/errors/get_exchange_coverage_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 404 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_incident(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> Incident</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a specific incident by ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.data_quality.get_incident("some example string")
    # TODO: Handle 'response' of type Incident
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetIncidentErrorBody
```

**Async**

```python
try:
    response = await async_client.data_quality.get_incident("some example string")
    # TODO: Handle 'response' of type Incident
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetIncidentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Incident ID |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[Incident](xarchive0/models/incident.py)</code> -- Incident details

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetIncidentErrorBody](xarchive0/errors/get_incident_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 404 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_latency_metrics(*, request_options: RequestOptionsOrDict | None = None) -> LatencyResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get current latency metrics for supported venue families including WebSocket, REST API, and data freshness.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.data_quality.get_latency_metrics()
    # TODO: Handle 'response' of type LatencyResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLatencyMetricsErrorBody
```

**Async**

```python
try:
    response = await async_client.data_quality.get_latency_metrics()
    # TODO: Handle 'response' of type LatencyResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLatencyMetricsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[LatencyResponse](xarchive0/models/latency_response.py)</code> -- Latency metrics

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetLatencyMetricsErrorBody](xarchive0/errors/get_latency_metrics_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_sla_metrics(*, year: int | None = None, month: int | None = None, request_options: RequestOptionsOrDict | None = None) -> SlaResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get SLA compliance metrics for a specific month including uptime, completeness, and latency targets vs actuals.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.data_quality.get_sla_metrics(year=2026, month=1)
    # TODO: Handle 'response' of type SlaResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSlaMetricsErrorBody
```

**Async**

```python
try:
    response = await async_client.data_quality.get_sla_metrics(year=2026, month=1)
    # TODO: Handle 'response' of type SlaResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSlaMetricsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>year</code> | <code>int \| None</code> | Year (defaults to current year)<br>**Default**: <code>None</code> |
| <code>month</code> | <code>int \| None</code> | Month 1-12 (defaults to current month)<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[SlaResponse](xarchive0/models/sla_response.py)</code> -- SLA metrics

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetSlaMetricsErrorBody](xarchive0/errors/get_sla_metrics_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_symbol_coverage(exchange: ExchangeOrStr, symbol: str, *, from_: int | None = None, to: int | None = None, request_options: RequestOptionsOrDict | None = None) -> SymbolCoverageResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get data coverage for a specific symbol on an exchange, including gap detection showing periods where data may be missing. Supports optional `from`/`to` query params (Unix ms) to bound the gap detection window (default: last 30 days). Returns empirical data cadence when sufficient data is available. Historical coverage uses hour-level granularity. Note: May take 30-60 seconds on first request (gap detection results are cached server-side for 1 hour).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.data_quality.get_symbol_coverage(
        Exchange.HYPERLIQUID, "BTC", from_=1704067200000, to=1706745600000
    )
    # TODO: Handle 'response' of type SymbolCoverageResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSymbolCoverageErrorBody
```

**Async**

```python
try:
    response = await async_client.data_quality.get_symbol_coverage(
        Exchange.HYPERLIQUID, "BTC", from_=1704067200000, to=1706745600000
    )
    # TODO: Handle 'response' of type SymbolCoverageResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSymbolCoverageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>exchange</code> | <code>[ExchangeOrStr](xarchive0/models/enums/exchange.py)</code> | Exchange name |
| <code>symbol</code> | <code>str</code> | Symbol name (e.g., BTC, ETH) |
| <code>from_</code> | <code>int \| None</code> | Start of gap detection window (Unix milliseconds). Default: now - 30 days.<br>**Default**: <code>None</code> |
| <code>to</code> | <code>int \| None</code> | End of gap detection window (Unix milliseconds). Default: now.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[SymbolCoverageResponse](xarchive0/models/symbol_coverage_response.py)</code> -- Symbol coverage with gaps

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetSymbolCoverageErrorBody](xarchive0/errors/get_symbol_coverage_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 404 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_incidents(*, status: Status3OrStr | None = None, exchange: str | None = None, since: int | None = None, limit: int | None = 20, offset: int | None = 0, request_options: RequestOptionsOrDict | None = None) -> IncidentsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List data quality incidents with filtering and pagination.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.data_quality.list_incidents()
    # TODO: Handle 'response' of type IncidentsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListIncidentsErrorBody
```

**Async**

```python
try:
    response = await async_client.data_quality.list_incidents()
    # TODO: Handle 'response' of type IncidentsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListIncidentsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>status</code> | <code>[Status3OrStr](xarchive0/models/enums/status3.py) \| None</code> | Filter by incident status<br>**Default**: <code>None</code> |
| <code>exchange</code> | <code>str \| None</code> | Filter by exchange<br>**Default**: <code>None</code> |
| <code>since</code> | <code>int \| None</code> | Only show incidents starting after this timestamp (Unix ms)<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum results per page (default: 20, max: 100)<br>**Default**: <code>20</code> |
| <code>offset</code> | <code>int \| None</code> | Pagination offset<br>**Default**: <code>0</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[IncidentsResponse](xarchive0/models/incidents_response.py)</code> -- List of incidents

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[ListIncidentsErrorBody](xarchive0/errors/list_incidents_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Hip3Liquidations

> Source: [Hip3Liquidations](xarchive0/apis/hip3_liquidations.py)

<details>
<summary><code>def get_hip3_liquidation_levels(symbol: str, *, range_pct: float | None = 10.0, buckets: int | None = 50, side: Side0XArchiveHip3LiquidationsApiOrStr | None = None, at: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseLiquidationLevels</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Projected forced-liquidation levels computed from clearinghouse positions and margin state, aggregated into price buckets around the snapshot mark price. Snapshots are computed roughly every 5 minutes; the response's snapshot_ts identifies the snapshot served. Historical snapshots are retained from 2026-07-27: use the at parameter for a point-in-time read, or the /history variant to enumerate snapshots with cursor pagination. Available on every plan; the endpoint carries a premium per-request credit cost. Note: before 2026-07-27 this path served a pending trigger-order map; that data now lives at /orders/{symbol}/trigger-levels. For HIP-3, cross-margined exposure is reported in flagged_notional and excluded from buckets.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hip3_liquidations.get_hip3_liquidation_levels("xyz:TSLA")
    # TODO: Handle 'response' of type ApiResponseLiquidationLevels
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip3LiquidationLevelsErrorBody
```

**Async**

```python
try:
    response = await async_client.hip3_liquidations.get_hip3_liquidation_levels("xyz:TSLA")
    # TODO: Handle 'response' of type ApiResponseLiquidationLevels
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip3LiquidationLevelsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Trading pair symbol. |
| <code>range_pct</code> | <code>float \| None</code> | Percentage range around the snapshot mid/mark price. Clamped between 1 and 50. Default 10.<br>**Default**: <code>10.0</code> |
| <code>buckets</code> | <code>int \| None</code> | Number of price buckets. Clamped between 10 and 200. Default 50.<br>**Default**: <code>50</code> |
| <code>side</code> | <code>[Side0XArchiveHip3LiquidationsApiOrStr](xarchive0/models/enums/side0_x_archive_hip3_liquidations_api.py) \| None</code> | Optional side filter. bid/buy/B keeps the long (or bid) side, ask/sell/A keeps the short (or ask) side; the other side is zeroed.<br>**Default**: <code>None</code> |
| <code>at</code> | <code>int \| None</code> | Point-in-time read: epoch milliseconds (UTC). Serves the newest snapshot at or before this instant. Omit for the latest snapshot. History begins 2026-07-27; earlier instants return 404.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseLiquidationLevels](xarchive0/models/api_response_liquidation_levels.py)</code> -- Get HIP-3 liquidation levels

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHip3LiquidationLevelsErrorBody](xarchive0/errors/get_hip3_liquidation_levels_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_hip3_liquidation_levels_history(symbol: str, *, start: int | None = None, end: int | None = None, cursor: str | None = None, limit: int | None = 24, summary: bool | None = False, range_pct: float | None = 10.0, buckets: int | None = 50, side: Side0XArchiveHip3LiquidationsApiOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseLiquidationLevelsHistory</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Historical liquidation-levels snapshots (about every 5 minutes, retained from 2026-07-27), ascending by `snapshot_ts`. Cursor pagination: pass `start`/`end`/`limit` and follow `meta.next_cursor` as the `cursor` parameter. `summary=true` omits only `levels` while retaining `snapshot_ts`, `block_number`, `mid_price`, `total_long`, `total_short`, and `flagged_notional`.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hip3_liquidations.get_hip3_liquidation_levels_history("xyz:TSLA")
    # TODO: Handle 'response' of type ApiResponseLiquidationLevelsHistory
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip3LiquidationLevelsHistoryErrorBody
```

**Async**

```python
try:
    response = await async_client.hip3_liquidations.get_hip3_liquidation_levels_history("xyz:TSLA")
    # TODO: Handle 'response' of type ApiResponseLiquidationLevelsHistory
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip3LiquidationLevelsHistoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Trading pair symbol. |
| <code>start</code> | <code>int \| None</code> | Range start, epoch milliseconds inclusive. Default: 24 hours before end.<br>**Default**: <code>None</code> |
| <code>end</code> | <code>int \| None</code> | Range end, epoch milliseconds inclusive. Default: now.<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>str \| None</code> | Cursor from meta.next_cursor of the previous page (a snapshot_ts in epoch milliseconds, exclusive). The page continues strictly after it.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Snapshots per page. Default 24, maximum 100. When a page is full, meta.next_cursor carries the cursor for the next page.<br>**Default**: <code>24</code> |
| <code>summary</code> | <code>bool \| None</code> | When true, omits only `levels` while retaining `snapshot_ts`, `block_number`, `mid_price`, `total_long`, `total_short`, and `flagged_notional`. Cheap way to discover which snapshots exist before fetching full histograms.<br>**Default**: <code>False</code> |
| <code>range_pct</code> | <code>float \| None</code> | Percentage range around the snapshot mid/mark price. Clamped between 1 and 50. Default 10.<br>**Default**: <code>10.0</code> |
| <code>buckets</code> | <code>int \| None</code> | Number of price buckets. Clamped between 10 and 200. Default 50.<br>**Default**: <code>50</code> |
| <code>side</code> | <code>[Side0XArchiveHip3LiquidationsApiOrStr](xarchive0/models/enums/side0_x_archive_hip3_liquidations_api.py) \| None</code> | Optional side filter. bid/buy/B keeps the long (or bid) side, ask/sell/A keeps the short (or ask) side; the other side is zeroed.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseLiquidationLevelsHistory](xarchive0/models/api_response_liquidation_levels_history.py)</code> -- Get HIP-3 liquidation levels history

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHip3LiquidationLevelsHistoryErrorBody](xarchive0/errors/get_hip3_liquidation_levels_history_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Hip3Orders

> Source: [Hip3Orders](xarchive0/apis/hip3_orders.py)

<details>
<summary><code>def get_hip3_trigger_levels(symbol: str, *, range_pct: float | None = 10.0, buckets: int | None = 50, side: Side0XArchiveHip3LiquidationsApiOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseTriggerLevels</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Currently pending stop-loss and take-profit trigger orders grouped into price buckets near the current mid/mark price. These are voluntary trigger orders, not projected forced liquidations; for forced-liquidation levels use /liquidations/{symbol}/levels. Current-state map with an as_of freshness timestamp. Historical snapshots (15-minute cadence, retained from 2026-07-27) are at the /history variant.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hip3_orders.get_hip3_trigger_levels("xyz:TSLA")
    # TODO: Handle 'response' of type ApiResponseTriggerLevels
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip3TriggerLevelsErrorBody
```

**Async**

```python
try:
    response = await async_client.hip3_orders.get_hip3_trigger_levels("xyz:TSLA")
    # TODO: Handle 'response' of type ApiResponseTriggerLevels
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip3TriggerLevelsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Trading pair symbol. |
| <code>range_pct</code> | <code>float \| None</code> | Percentage range around the snapshot mid/mark price. Clamped between 1 and 50. Default 10.<br>**Default**: <code>10.0</code> |
| <code>buckets</code> | <code>int \| None</code> | Number of price buckets. Clamped between 10 and 200. Default 50.<br>**Default**: <code>50</code> |
| <code>side</code> | <code>[Side0XArchiveHip3LiquidationsApiOrStr](xarchive0/models/enums/side0_x_archive_hip3_liquidations_api.py) \| None</code> | Optional side filter. bid/buy/B keeps the long (or bid) side, ask/sell/A keeps the short (or ask) side; the other side is zeroed.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseTriggerLevels](xarchive0/models/api_response_trigger_levels.py)</code> -- Get HIP-3 trigger levels

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHip3TriggerLevelsErrorBody](xarchive0/errors/get_hip3_trigger_levels_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_hip3_trigger_levels_history(symbol: str, *, start: int | None = None, end: int | None = None, cursor: str | None = None, limit: int | None = 24, summary: bool | None = False, range_pct: float | None = 10.0, buckets: int | None = 50, side: Side0XArchiveHip3LiquidationsApiOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseTriggerLevelsHistory</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Historical trigger-levels snapshots (15-minute cadence, retained from 2026-07-27), ascending by snapshot_ts. Cursor pagination: pass start/end/limit and follow meta.next_cursor as the cursor parameter. summary=true lists snapshots cheaply without histograms.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hip3_orders.get_hip3_trigger_levels_history("xyz:TSLA")
    # TODO: Handle 'response' of type ApiResponseTriggerLevelsHistory
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip3TriggerLevelsHistoryErrorBody
```

**Async**

```python
try:
    response = await async_client.hip3_orders.get_hip3_trigger_levels_history("xyz:TSLA")
    # TODO: Handle 'response' of type ApiResponseTriggerLevelsHistory
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip3TriggerLevelsHistoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Trading pair symbol. |
| <code>start</code> | <code>int \| None</code> | Range start, epoch milliseconds inclusive. Default: 24 hours before end.<br>**Default**: <code>None</code> |
| <code>end</code> | <code>int \| None</code> | Range end, epoch milliseconds inclusive. Default: now.<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>str \| None</code> | Cursor from meta.next_cursor of the previous page (a snapshot_ts in epoch milliseconds, exclusive). The page continues strictly after it.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Snapshots per page. Default 24, maximum 100. When a page is full, meta.next_cursor carries the cursor for the next page.<br>**Default**: <code>24</code> |
| <code>summary</code> | <code>bool \| None</code> | When true, items contain snapshot_ts, mid price and totals only (no levels array). Cheap way to discover which snapshots exist before fetching full histograms.<br>**Default**: <code>False</code> |
| <code>range_pct</code> | <code>float \| None</code> | Percentage range around the snapshot mid/mark price. Clamped between 1 and 50. Default 10.<br>**Default**: <code>10.0</code> |
| <code>buckets</code> | <code>int \| None</code> | Number of price buckets. Clamped between 10 and 200. Default 50.<br>**Default**: <code>50</code> |
| <code>side</code> | <code>[Side0XArchiveHip3LiquidationsApiOrStr](xarchive0/models/enums/side0_x_archive_hip3_liquidations_api.py) \| None</code> | Optional side filter. bid/buy/B keeps the long (or bid) side, ask/sell/A keeps the short (or ask) side; the other side is zeroed.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseTriggerLevelsHistory](xarchive0/models/api_response_trigger_levels_history.py)</code> -- Get HIP-3 trigger levels history

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHip3TriggerLevelsHistoryErrorBody](xarchive0/errors/get_hip3_trigger_levels_history_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Hip3BuilderPerpsBreadth

> Source: [Hip3BuilderPerpsBreadth](xarchive0/apis/hip3_builder_perps_breadth.py)

<details>
<summary><code>def get_hip3_breadth_above_vwap(*, start: int | None = None, end: int | None = None, cursor: str | None = None, limit: int | None = 100, interval: IntervalOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseBreadthSnapshotArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get historical aggregate HIP-3 breadth snapshots. Each row reports the percentage of eligible instruments above their current UTC-session VWAP and its auditable counts. Eligibility excludes instruments with no session volume or a last completed candle older than 5 minutes, so coverage varies by market hours. `start` and `end` are Unix timestamps in milliseconds and default to the last 24 hours. The optional `interval` downsamples by selecting the last stored snapshot in each bucket; percentages are never averaged because the denominator can vary. The optional `cursor` is an epoch-millisecond timestamp from `meta.next_cursor` and is exclusive. Snapshots are written every minute. Data collection begins August 28, 2026.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hip3_builder_perps_breadth.get_hip3_breadth_above_vwap()
    # TODO: Handle 'response' of type ApiResponseBreadthSnapshotArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip3BreadthAboveVwapErrorBody
```

**Async**

```python
try:
    response = await async_client.hip3_builder_perps_breadth.get_hip3_breadth_above_vwap()
    # TODO: Handle 'response' of type ApiResponseBreadthSnapshotArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip3BreadthAboveVwapErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>start</code> | <code>int \| None</code> | Start timestamp in Unix milliseconds. Defaults to 24h ago.<br>**Default**: <code>None</code> |
| <code>end</code> | <code>int \| None</code> | End timestamp in Unix milliseconds. Defaults to now.<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>str \| None</code> | Cursor timestamp in Unix milliseconds. Pass `meta.next_cursor` from the prior response; results after this timestamp are returned.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of snapshots (default: 100, max: 1000).<br>**Default**: <code>100</code> |
| <code>interval</code> | <code>[IntervalOrStr](xarchive0/models/enums/interval.py) \| None</code> | Optional aggregation interval. Downsampled intervals select the last stored snapshot in each bucket; percentages are never averaged.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseBreadthSnapshotArray](xarchive0/models/api_response_breadth_snapshot_array.py)</code> -- Historical HIP-3 breadth snapshots

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHip3BreadthAboveVwapErrorBody](xarchive0/errors/get_hip3_breadth_above_vwap_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_hip3_breadth_above_vwap_current(*, request_options: RequestOptionsOrDict | None = None) -> ApiResponseBreadthSnapshot</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get the latest aggregate percentage of eligible HIP-3 instruments trading above their current UTC-session VWAP. Each instrument contributes one vote; VWAP uses candle quote volume divided by base volume and compares the last completed 1-minute candle close. The session resets at 00:00 UTC. Instruments with no session volume or a last completed candle older than 5 minutes are excluded, so coverage varies by market hours. `value_pct` is null when no instruments are eligible, never 0. This route is aggregate-only and does not expose per-symbol VWAPs. Snapshots are written every minute. Data collection begins August 28, 2026.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hip3_builder_perps_breadth.get_hip3_breadth_above_vwap_current()
    # TODO: Handle 'response' of type ApiResponseBreadthSnapshot
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip3BreadthAboveVwapCurrentErrorBody
```

**Async**

```python
try:
    response = await async_client.hip3_builder_perps_breadth.get_hip3_breadth_above_vwap_current()
    # TODO: Handle 'response' of type ApiResponseBreadthSnapshot
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip3BreadthAboveVwapCurrentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseBreadthSnapshot](xarchive0/models/api_response_breadth_snapshot.py)</code> -- Current HIP-3 breadth snapshot

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHip3BreadthAboveVwapCurrentErrorBody](xarchive0/errors/get_hip3_breadth_above_vwap_current_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 404, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Hip3BuilderPerpsCandles

> Source: [Hip3BuilderPerpsCandles](xarchive0/apis/hip3_builder_perps_candles.py)

<details>
<summary><code>def get_hip3_candles(symbol: str, *, start: int | None = None, end: int | None = None, interval: Interval0XArchiveHip3BuilderPerpsCandlesApiOrStr | None = Interval0XArchiveHip3BuilderPerpsCandlesApi._1H, cursor: str | None = None, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None) -> ApiResponseCandleArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get historical OHLCV candle data aggregated from HIP-3 trades. Coverage is symbol-specific; verify the selected market before choosing a time range.

**Available Intervals:** 1m, 5m, 15m, 30m, 1h, 4h, 1d, 1w

**Pagination:** Use the `cursor` parameter with the value from the previous response's `next_cursor` for efficient pagination.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hip3_builder_perps_candles.get_hip3_candles("km:US500")
    # TODO: Handle 'response' of type ApiResponseCandleArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip3CandlesErrorBody
```

**Async**

```python
try:
    response = await async_client.hip3_builder_perps_candles.get_hip3_candles("km:US500")
    # TODO: Handle 'response' of type ApiResponseCandleArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip3CandlesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Trading pair symbol (e.g., km:US500, xyz:XYZ100). HIP-3 symbols are case-sensitive. |
| <code>start</code> | <code>int \| None</code> | Start timestamp in Unix milliseconds. Defaults to 24h ago.<br>**Default**: <code>None</code> |
| <code>end</code> | <code>int \| None</code> | End timestamp in Unix milliseconds. Defaults to now.<br>**Default**: <code>None</code> |
| <code>interval</code> | <code>[Interval0XArchiveHip3BuilderPerpsCandlesApiOrStr](xarchive0/models/enums/interval0_x_archive_hip3_builder_perps_candles_api.py) \| None</code> | Candle interval (default: 1h)<br>**Default**: <code>Interval0XArchiveHip3BuilderPerpsCandlesApi._1H</code> |
| <code>cursor</code> | <code>str \| None</code> | Cursor for pagination (use the value from previous response's `next_cursor`)<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of results (default: 100, max: 10000)<br>**Default**: <code>100</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseCandleArray](xarchive0/models/api_response_candle_array.py)</code> -- List of OHLCV candles with cursor for next page

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHip3CandlesErrorBody](xarchive0/errors/get_hip3_candles_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Hip3BuilderPerpsConvenience

> Source: [Hip3BuilderPerpsConvenience](xarchive0/apis/hip3_builder_perps_convenience.py)

<details>
<summary><code>def get_hip3_cvd(symbol: str, *, start: int | None = None, end: int | None = None, interval: Interval1OrStr | None = Interval1._1H, request_options: RequestOptionsOrDict | None = None) -> ApiResponseCvdBucketArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get hourly cumulative volume delta buckets for a HIP-3 builder-perp symbol. Live responses currently meter this route at 1 credit per request. Preserve the builder prefix and symbol case.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hip3_builder_perps_convenience.get_hip3_cvd("km:US500")
    # TODO: Handle 'response' of type ApiResponseCvdBucketArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip3CvdErrorBody
```

**Async**

```python
try:
    response = await async_client.hip3_builder_perps_convenience.get_hip3_cvd("km:US500")
    # TODO: Handle 'response' of type ApiResponseCvdBucketArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip3CvdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | HIP-3 symbol with builder prefix. Case-sensitive. |
| <code>start</code> | <code>int \| None</code> | Start timestamp in Unix milliseconds. Defaults depend on the route family.<br>**Default**: <code>None</code> |
| <code>end</code> | <code>int \| None</code> | End timestamp in Unix milliseconds. Defaults to now.<br>**Default**: <code>None</code> |
| <code>interval</code> | <code>[Interval1OrStr](xarchive0/models/enums/interval1.py) \| None</code> | Aggregation interval. Supported public buckets are 1h, 4h, 1d, and 1w.<br>**Default**: <code>Interval1._1H</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseCvdBucketArray](xarchive0/models/api_response_cvd_bucket_array.py)</code> -- HIP-3 CVD buckets

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHip3CvdErrorBody](xarchive0/errors/get_hip3_cvd_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_hip3_freshness(symbol: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResponseCoinFreshness</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Check when data was last updated for each data type for a specific HIP-3 coin. Coin names are case-sensitive.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hip3_builder_perps_convenience.get_hip3_freshness("km:US500")
    # TODO: Handle 'response' of type ApiResponseCoinFreshness
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip3FreshnessErrorBody
```

**Async**

```python
try:
    response = await async_client.hip3_builder_perps_convenience.get_hip3_freshness("km:US500")
    # TODO: Handle 'response' of type ApiResponseCoinFreshness
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip3FreshnessErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | HIP-3 symbol (case-sensitive, e.g., km:US500) |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseCoinFreshness](xarchive0/models/api_response_coin_freshness.py)</code> -- Data freshness for the coin

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHip3FreshnessErrorBody](xarchive0/errors/get_hip3_freshness_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_hip3_price_history(symbol: str, *, start: int | None = None, end: int | None = None, interval: IntervalOrStr | None = None, limit: int | None = 100, cursor: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponsePriceSnapshotArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get mark/oracle/mid price history. Lightweight projection of open interest data. Coin names are case-sensitive.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hip3_builder_perps_convenience.get_hip3_price_history("km:US500")
    # TODO: Handle 'response' of type ApiResponsePriceSnapshotArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip3PriceHistoryErrorBody
```

**Async**

```python
try:
    response = await async_client.hip3_builder_perps_convenience.get_hip3_price_history("km:US500")
    # TODO: Handle 'response' of type ApiResponsePriceSnapshotArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip3PriceHistoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | HIP-3 symbol (case-sensitive, e.g., km:US500) |
| <code>start</code> | <code>int \| None</code> | Start timestamp in milliseconds<br>**Default**: <code>None</code> |
| <code>end</code> | <code>int \| None</code> | End timestamp in milliseconds<br>**Default**: <code>None</code> |
| <code>interval</code> | <code>[IntervalOrStr](xarchive0/models/enums/interval.py) \| None</code> | Aggregation interval<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of results (default: 100, max: 1000)<br>**Default**: <code>100</code> |
| <code>cursor</code> | <code>str \| None</code> | Cursor for pagination<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponsePriceSnapshotArray](xarchive0/models/api_response_price_snapshot_array.py)</code> -- Price history data

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHip3PriceHistoryErrorBody](xarchive0/errors/get_hip3_price_history_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_hip3_summary(symbol: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResponseCoinSummary</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a combined market summary including price, mid price, funding, and open interest in a single call.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hip3_builder_perps_convenience.get_hip3_summary("km:US500")
    # TODO: Handle 'response' of type ApiResponseCoinSummary
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip3SummaryErrorBody
```

**Async**

```python
try:
    response = await async_client.hip3_builder_perps_convenience.get_hip3_summary("km:US500")
    # TODO: Handle 'response' of type ApiResponseCoinSummary
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip3SummaryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | HIP-3 symbol (case-sensitive, e.g., km:US500) |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseCoinSummary](xarchive0/models/api_response_coin_summary.py)</code> -- Market summary for the coin

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHip3SummaryErrorBody](xarchive0/errors/get_hip3_summary_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Hip3BuilderPerpsFullDepthL2OrderBook

> Source: [Hip3BuilderPerpsFullDepthL2OrderBook](xarchive0/apis/hip3_builder_perps_full_depth_l2_order_book.py)

<details>
<summary><code>def get_hip3_full_depth_l2_diffs(symbol: str, *, start: int | None = None, end: int | None = None, cursor: str | None = None, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None) -> ApiResponseL2OrderBookDiffArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get tick-level aggregate L2 diffs derived from L4 deltas for HIP-3.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hip3_builder_perps_full_depth_l2_order_book.get_hip3_full_depth_l2_diffs(
        "km:US500", start=1767225600000, end=1767229200000, cursor="1767225600000_1023882395"
    )
    # TODO: Handle 'response' of type ApiResponseL2OrderBookDiffArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip3FullDepthL2DiffsErrorBody
```

**Async**

```python
try:
    response = await async_client.hip3_builder_perps_full_depth_l2_order_book.get_hip3_full_depth_l2_diffs(
        "km:US500", start=1767225600000, end=1767229200000, cursor="1767225600000_1023882395"
    )
    # TODO: Handle 'response' of type ApiResponseL2OrderBookDiffArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip3FullDepthL2DiffsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | HIP-3 symbol (case-sensitive, e.g., hyna:BTC, km:US500) |
| <code>start</code> | <code>int \| None</code> | Start timestamp in Unix milliseconds. Defaults to 24h ago.<br>**Default**: <code>None</code> |
| <code>end</code> | <code>int \| None</code> | End timestamp in Unix milliseconds. Defaults to now.<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>str \| None</code> | Cursor for pagination in `timestamp_ms_block_number` form from the previous response's `next_cursor`.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of diff events (default: 100, max: 1000)<br>**Default**: <code>100</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseL2OrderBookDiffArray](xarchive0/models/api_response_l2_order_book_diff_array.py)</code> -- Full-depth L2 diff events

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHip3FullDepthL2DiffsErrorBody](xarchive0/errors/get_hip3_full_depth_l2_diffs_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 404, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_hip3_full_depth_l2_history(symbol: str, *, start: int | None = None, end: int | None = None, cursor: int | None = None, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None) -> ApiResponseFullDepthL2OrderBookArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get paginated full-depth L2 checkpoint snapshots derived from L4 data for HIP-3 from March 10, 2026 onward. The route returns full checkpoint depth; it does not currently accept a per-request depth override.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hip3_builder_perps_full_depth_l2_order_book.get_hip3_full_depth_l2_history(
        "km:US500", start=1767225600000, end=1767229200000
    )
    # TODO: Handle 'response' of type ApiResponseFullDepthL2OrderBookArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip3FullDepthL2HistoryErrorBody
```

**Async**

```python
try:
    response = await async_client.hip3_builder_perps_full_depth_l2_order_book.get_hip3_full_depth_l2_history(
        "km:US500", start=1767225600000, end=1767229200000
    )
    # TODO: Handle 'response' of type ApiResponseFullDepthL2OrderBookArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip3FullDepthL2HistoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | HIP-3 symbol (case-sensitive, e.g., hyna:BTC, km:US500) |
| <code>start</code> | <code>int \| None</code> | Start timestamp in Unix milliseconds. Defaults to 24h ago.<br>**Default**: <code>None</code> |
| <code>end</code> | <code>int \| None</code> | End timestamp in Unix milliseconds. Defaults to now.<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>int \| None</code> | Cursor for pagination (timestamp from previous response's `next_cursor`)<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of checkpoint snapshots (default: 100, max: 1000)<br>**Default**: <code>100</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseFullDepthL2OrderBookArray](xarchive0/models/api_response_full_depth_l2_order_book_array.py)</code> -- Full-depth L2 checkpoint snapshots

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHip3FullDepthL2HistoryErrorBody](xarchive0/errors/get_hip3_full_depth_l2_history_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 404, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_hip3_full_depth_l2_orderbook(symbol: str, *, timestamp: int | None = None, depth: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseFullDepthL2OrderBook</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a full-depth aggregated L2 order book snapshot derived from L4 data for HIP-3. Use this route when you need full-depth aggregated L2 from March 10, 2026 onward. The native /orderbook route remains capped at 20 venue-native levels.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hip3_builder_perps_full_depth_l2_order_book.get_hip3_full_depth_l2_orderbook(
        "km:US500", timestamp=1767225600000, depth=200
    )
    # TODO: Handle 'response' of type ApiResponseFullDepthL2OrderBook
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip3FullDepthL2OrderbookErrorBody
```

**Async**

```python
try:
    response = await async_client.hip3_builder_perps_full_depth_l2_order_book.get_hip3_full_depth_l2_orderbook(
        "km:US500", timestamp=1767225600000, depth=200
    )
    # TODO: Handle 'response' of type ApiResponseFullDepthL2OrderBook
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip3FullDepthL2OrderbookErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | HIP-3 symbol (case-sensitive, e.g., hyna:BTC, km:US500) |
| <code>timestamp</code> | <code>int \| None</code> | Unix timestamp in milliseconds. If not provided, returns the latest full-depth L2 snapshot.<br>**Default**: <code>None</code> |
| <code>depth</code> | <code>int \| None</code> | Requested aggregated L2 levels per side. This dedicated route returns all available aggregated levels for the selected symbol and checkpoint.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseFullDepthL2OrderBook](xarchive0/models/api_response_full_depth_l2_order_book.py)</code> -- Full-depth L2 order book snapshot

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHip3FullDepthL2OrderbookErrorBody](xarchive0/errors/get_hip3_full_depth_l2_orderbook_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 404, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Hip3BuilderPerpsFunding

> Source: [Hip3BuilderPerpsFunding](xarchive0/apis/hip3_builder_perps_funding.py)

<details>
<summary><code>def get_current_hip3_funding(symbol: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResponseFundingRate</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get the latest funding rate for a HIP-3 Builder Perps coin. Availability is symbol-specific; inspect `/v1/symbols` `coverage_by_type.funding` before relying on the route.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hip3_builder_perps_funding.get_current_hip3_funding("km:US500")
    # TODO: Handle 'response' of type ApiResponseFundingRate
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCurrentHip3FundingErrorBody
```

**Async**

```python
try:
    response = await async_client.hip3_builder_perps_funding.get_current_hip3_funding("km:US500")
    # TODO: Handle 'response' of type ApiResponseFundingRate
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCurrentHip3FundingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Trading pair symbol (e.g., km:US500, xyz:XYZ100). HIP-3 symbols are case-sensitive. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseFundingRate](xarchive0/models/api_response_funding_rate.py)</code> -- Current funding rate

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetCurrentHip3FundingErrorBody](xarchive0/errors/get_current_hip3_funding_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 404, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_hip3_funding_history(symbol: str, *, start: int | None = None, end: int | None = None, cursor: int | None = None, limit: int | None = 100, interval: IntervalOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseFundingRateArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get historical funding rates for a HIP-3 Builder Perps coin. Coverage is symbol-specific; inspect `/v1/symbols` `coverage_by_type.funding` before choosing a time range.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hip3_builder_perps_funding.get_hip3_funding_history("km:US500")
    # TODO: Handle 'response' of type ApiResponseFundingRateArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip3FundingHistoryErrorBody
```

**Async**

```python
try:
    response = await async_client.hip3_builder_perps_funding.get_hip3_funding_history("km:US500")
    # TODO: Handle 'response' of type ApiResponseFundingRateArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip3FundingHistoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Trading pair symbol (e.g., km:US500, xyz:XYZ100). HIP-3 symbols are case-sensitive. |
| <code>start</code> | <code>int \| None</code> | Start timestamp in Unix milliseconds. Defaults to 24h ago.<br>**Default**: <code>None</code> |
| <code>end</code> | <code>int \| None</code> | End timestamp in Unix milliseconds. Defaults to now.<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>int \| None</code> | Cursor for pagination<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of results (default: 100, max: 1000)<br>**Default**: <code>100</code> |
| <code>interval</code> | <code>[IntervalOrStr](xarchive0/models/enums/interval.py) \| None</code> | Aggregation interval. When omitted, returns raw ~10 sec updates.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseFundingRateArray](xarchive0/models/api_response_funding_rate_array.py)</code> -- Funding rate history

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHip3FundingHistoryErrorBody](xarchive0/errors/get_hip3_funding_history_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Hip3BuilderPerpsInstruments

> Source: [Hip3BuilderPerpsInstruments](xarchive0/apis/hip3_builder_perps_instruments.py)

<details>
<summary><code>def get_hip3_instrument(symbol: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResponseHip3Instrument</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a specific HIP-3 instrument by coin name with latest market data. Coin names are case-sensitive (e.g., km:US500, xyz:XYZ100).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hip3_builder_perps_instruments.get_hip3_instrument("km:US500")
    # TODO: Handle 'response' of type ApiResponseHip3Instrument
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip3InstrumentErrorBody
```

**Async**

```python
try:
    response = await async_client.hip3_builder_perps_instruments.get_hip3_instrument("km:US500")
    # TODO: Handle 'response' of type ApiResponseHip3Instrument
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip3InstrumentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | HIP-3 symbol name (e.g., km:US500, xyz:XYZ100). Case-sensitive. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseHip3Instrument](xarchive0/models/api_response_hip3_instrument.py)</code> -- HIP-3 instrument details

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHip3InstrumentErrorBody](xarchive0/errors/get_hip3_instrument_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 404, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_hip3_instruments(*, request_options: RequestOptionsOrDict | None = None) -> ApiResponseHip3InstrumentArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List currently available HIP-3 builder-deployed perpetuals with latest market data (mark price, open interest, mid price). Use this route for discovery before selecting a symbol-specific data route.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hip3_builder_perps_instruments.list_hip3_instruments()
    # TODO: Handle 'response' of type ApiResponseHip3InstrumentArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListHip3InstrumentsErrorBody
```

**Async**

```python
try:
    response = await async_client.hip3_builder_perps_instruments.list_hip3_instruments()
    # TODO: Handle 'response' of type ApiResponseHip3InstrumentArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListHip3InstrumentsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseHip3InstrumentArray](xarchive0/models/api_response_hip3_instrument_array.py)</code> -- List of HIP-3 instruments

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[ListHip3InstrumentsErrorBody](xarchive0/errors/list_hip3_instruments_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Hip3BuilderPerpsL4OrderBook

> Source: [Hip3BuilderPerpsL4OrderBook](xarchive0/apis/hip3_builder_perps_l4_order_book.py)

<details>
<summary><code>def get_hip3_l4_diffs(symbol: str, *, start: int | None = None, end: int | None = None, cursor: str | None = None, limit: int | None = 1000, request_options: RequestOptionsOrDict | None = None) -> V1HyperliquidHip3OrderbookL4DiffsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get per-order diff events for the HIP-3 L4 orderbook. Each diff represents an individual order placement, modification, fill, or cancellation. Diff items may include an optional insert_before field (order ID or null): for a new ALO order granted queue priority, it names the resting order this one is inserted ahead of within its price level. null or absent means tail append. Present on data from 2026-07-21 onward.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hip3_builder_perps_l4_order_book.get_hip3_l4_diffs(
        "km:US500", start=1767225600000, end=1767312000000
    )
    # TODO: Handle 'response' of type V1HyperliquidHip3OrderbookL4DiffsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip3L4DiffsErrorBody
```

**Async**

```python
try:
    response = await async_client.hip3_builder_perps_l4_order_book.get_hip3_l4_diffs(
        "km:US500", start=1767225600000, end=1767312000000
    )
    # TODO: Handle 'response' of type V1HyperliquidHip3OrderbookL4DiffsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip3L4DiffsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | HIP-3 symbol (case-sensitive, e.g., hyna:BTC, km:US500) |
| <code>start</code> | <code>int \| None</code> | Start of the requested window as a Unix timestamp in milliseconds. ISO 8601 strings are rejected.<br>**Default**: <code>None</code> |
| <code>end</code> | <code>int \| None</code> | End of the requested window as a Unix timestamp in milliseconds. ISO 8601 strings are rejected.<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>str \| None</code> | Cursor for pagination (use the value from previous response's `next_cursor`)<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of results (default: 1000, max: 10000)<br>**Default**: <code>1000</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[V1HyperliquidHip3OrderbookL4DiffsResponse](xarchive0/models/v1_hyperliquid_hip3_orderbook_l4_diffs_response.py)</code> -- L4 orderbook diff events

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHip3L4DiffsErrorBody](xarchive0/errors/get_hip3_l4_diffs_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_hip3_l4_history(symbol: str, *, start: int | None = None, end: int | None = None, cursor: int | None = None, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None) -> ApiResponseL4OrderBookArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get historical L4 orderbook checkpoint list for a HIP-3 symbol. Each checkpoint is a full L4 snapshot that can be used as a starting point for replay. Within each price level, bids and asks are ordered by true queue priority (ALO priority insertions included), not by placement time. Depth truncation is by order count, so the orders at a depth cut can differ from responses served before 2026-07-21.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hip3_builder_perps_l4_order_book.get_hip3_l4_history(
        "km:US500", start=1767225600000, end=1767312000000
    )
    # TODO: Handle 'response' of type ApiResponseL4OrderBookArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip3L4HistoryErrorBody
```

**Async**

```python
try:
    response = await async_client.hip3_builder_perps_l4_order_book.get_hip3_l4_history(
        "km:US500", start=1767225600000, end=1767312000000
    )
    # TODO: Handle 'response' of type ApiResponseL4OrderBookArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip3L4HistoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | HIP-3 symbol (case-sensitive, e.g., hyna:BTC, km:US500) |
| <code>start</code> | <code>int \| None</code> | Start of the requested window as a Unix timestamp in milliseconds. ISO 8601 strings are rejected.<br>**Default**: <code>None</code> |
| <code>end</code> | <code>int \| None</code> | End of the requested window as a Unix timestamp in milliseconds. ISO 8601 strings are rejected.<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>int \| None</code> | Timestamp cursor in Unix milliseconds from the previous response metadata.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of results (default: 100, max: 1000)<br>**Default**: <code>100</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseL4OrderBookArray](xarchive0/models/api_response_l4_order_book_array.py)</code> -- Typed L4 orderbook checkpoint array

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHip3L4HistoryErrorBody](xarchive0/errors/get_hip3_l4_history_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_hip3_l4_orderbook(symbol: str, *, timestamp: int | None = None, depth: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseL4OrderBook</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get the all-level L4 (individual order-level) orderbook reconstruction for a HIP-3 symbol. Shows resting orders across all served levels with price, size, and order ID. Returns the latest snapshot if no timestamp is provided. Within each price level, bids and asks are ordered by true queue priority (ALO priority insertions included), not by placement time. Depth truncation is by order count, so the orders at a depth cut can differ from responses served before 2026-07-21.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hip3_builder_perps_l4_order_book.get_hip3_l4_orderbook(
        "km:US500", timestamp=1767225600000, depth=20
    )
    # TODO: Handle 'response' of type ApiResponseL4OrderBook
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip3L4OrderbookErrorBody
```

**Async**

```python
try:
    response = await async_client.hip3_builder_perps_l4_order_book.get_hip3_l4_orderbook(
        "km:US500", timestamp=1767225600000, depth=20
    )
    # TODO: Handle 'response' of type ApiResponseL4OrderBook
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip3L4OrderbookErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | HIP-3 symbol (case-sensitive, e.g., hyna:BTC, km:US500) |
| <code>timestamp</code> | <code>int \| None</code> | Unix timestamp in milliseconds for the HIP-3 snapshot. If omitted, returns the latest snapshot. ISO 8601 strings are rejected.<br>**Default**: <code>None</code> |
| <code>depth</code> | <code>int \| None</code> | Maximum number of resting orders retained per side for this HIP-3 L4 snapshot. Omit for the full stored depth.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseL4OrderBook](xarchive0/models/api_response_l4_order_book.py)</code> -- Typed L4 orderbook snapshot

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHip3L4OrderbookErrorBody](xarchive0/errors/get_hip3_l4_orderbook_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Hip3BuilderPerpsLiquidations

> Source: [Hip3BuilderPerpsLiquidations](xarchive0/apis/hip3_builder_perps_liquidations.py)

<details>
<summary><code>def get_hip3_liquidation_volume(symbol: str, start: int, *, end: int | None = None, cursor: str | None = None, limit: int | None = 1000, interval: IntervalOrStr | None = Interval._1H, request_options: RequestOptionsOrDict | None = None) -> ApiResponseLiquidationVolumeArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get aggregated liquidation-related volume in time-bucketed intervals for a HIP-3 symbol. total_* covers all liquidation rows; long_* and short_* are directional-family subtotals and may not sum to total when upstream emits unclassified directions. Coverage is symbol-specific; verify the selected market before choosing a time range.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hip3_builder_perps_liquidations.get_hip3_liquidation_volume("hyna:BTC", 1769922000000)
    # TODO: Handle 'response' of type ApiResponseLiquidationVolumeArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip3LiquidationVolumeErrorBody
```

**Async**

```python
try:
    response = await async_client.hip3_builder_perps_liquidations.get_hip3_liquidation_volume("hyna:BTC", 1769922000000)
    # TODO: Handle 'response' of type ApiResponseLiquidationVolumeArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip3LiquidationVolumeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | HIP-3 trading pair symbol (e.g., hyna:BTC, km:US500). Case-sensitive. |
| <code>start</code> | <code>int</code> | Start timestamp (Unix milliseconds) |
| <code>end</code> | <code>int \| None</code> | End timestamp (Unix milliseconds). Defaults to now.<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>str \| None</code> | Pagination cursor (timestamp in milliseconds)<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum buckets to return (1-1000)<br>**Default**: <code>1000</code> |
| <code>interval</code> | <code>[IntervalOrStr](xarchive0/models/enums/interval.py) \| None</code> | Aggregation interval<br>**Default**: <code>Interval._1H</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseLiquidationVolumeArray](xarchive0/models/api_response_liquidation_volume_array.py)</code> -- Aggregated liquidation volume data

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHip3LiquidationVolumeErrorBody](xarchive0/errors/get_hip3_liquidation_volume_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_hip3_liquidations(symbol: str, start: int, *, end: int | None = None, cursor: str | None = None, limit: int | None = 1000, request_options: RequestOptionsOrDict | None = None) -> ApiResponseLiquidationArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get liquidation-related fills for a HIP-3 symbol. Results can include liquidated-user rows plus counterparty/open-side rows. Coverage is symbol-specific; verify the selected market before choosing a time range.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hip3_builder_perps_liquidations.get_hip3_liquidations("hyna:BTC", 1769922000000)
    # TODO: Handle 'response' of type ApiResponseLiquidationArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip3LiquidationsErrorBody
```

**Async**

```python
try:
    response = await async_client.hip3_builder_perps_liquidations.get_hip3_liquidations("hyna:BTC", 1769922000000)
    # TODO: Handle 'response' of type ApiResponseLiquidationArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip3LiquidationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | HIP-3 trading pair symbol (e.g., hyna:BTC, km:US500). Case-sensitive. |
| <code>start</code> | <code>int</code> | Start timestamp (Unix milliseconds) |
| <code>end</code> | <code>int \| None</code> | End timestamp (Unix milliseconds). Defaults to now.<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>str \| None</code> | Pagination cursor (format: {timestamp_ms}_{trade_id})<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum records to return (1-1000)<br>**Default**: <code>1000</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseLiquidationArray](xarchive0/models/api_response_liquidation_array.py)</code> -- Liquidation events

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHip3LiquidationsErrorBody](xarchive0/errors/get_hip3_liquidations_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Hip3BuilderPerpsOpenInterest

> Source: [Hip3BuilderPerpsOpenInterest](xarchive0/apis/hip3_builder_perps_open_interest.py)

<details>
<summary><code>def get_current_hip3_open_interest(symbol: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResponseOpenInterest</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get the latest open interest value for a HIP-3 Builder Perps coin. Availability is symbol-specific; inspect `/v1/symbols` `coverage_by_type.oi` before relying on the route.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hip3_builder_perps_open_interest.get_current_hip3_open_interest("km:US500")
    # TODO: Handle 'response' of type ApiResponseOpenInterest
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCurrentHip3OpenInterestErrorBody
```

**Async**

```python
try:
    response = await async_client.hip3_builder_perps_open_interest.get_current_hip3_open_interest("km:US500")
    # TODO: Handle 'response' of type ApiResponseOpenInterest
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCurrentHip3OpenInterestErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Trading pair symbol (e.g., km:US500, xyz:XYZ100). HIP-3 symbols are case-sensitive. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseOpenInterest](xarchive0/models/api_response_open_interest.py)</code> -- Current open interest

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetCurrentHip3OpenInterestErrorBody](xarchive0/errors/get_current_hip3_open_interest_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 404, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_hip3_open_interest(symbol: str, *, start: int | None = None, end: int | None = None, cursor: int | None = None, limit: int | None = 100, interval: IntervalOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseOpenInterestArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get historical open interest data for a HIP-3 Builder Perps coin. Coverage is symbol-specific; inspect `/v1/symbols` `coverage_by_type.oi` before choosing a time range.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hip3_builder_perps_open_interest.get_hip3_open_interest("km:US500")
    # TODO: Handle 'response' of type ApiResponseOpenInterestArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip3OpenInterestErrorBody
```

**Async**

```python
try:
    response = await async_client.hip3_builder_perps_open_interest.get_hip3_open_interest("km:US500")
    # TODO: Handle 'response' of type ApiResponseOpenInterestArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip3OpenInterestErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Trading pair symbol (e.g., km:US500, xyz:XYZ100). HIP-3 symbols are case-sensitive. |
| <code>start</code> | <code>int \| None</code> | Start timestamp in Unix milliseconds. Defaults to 24h ago.<br>**Default**: <code>None</code> |
| <code>end</code> | <code>int \| None</code> | End timestamp in Unix milliseconds. Defaults to now.<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>int \| None</code> | Cursor for pagination<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of results (default: 100, max: 1000)<br>**Default**: <code>100</code> |
| <code>interval</code> | <code>[IntervalOrStr](xarchive0/models/enums/interval.py) \| None</code> | Aggregation interval. When omitted, returns raw ~10 sec updates.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseOpenInterestArray](xarchive0/models/api_response_open_interest_array.py)</code> -- Open interest data

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHip3OpenInterestErrorBody](xarchive0/errors/get_hip3_open_interest_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Hip3BuilderPerpsOracle

> Source: [Hip3BuilderPerpsOracle](xarchive0/apis/hip3_builder_perps_oracle.py)

<details>
<summary><code>def get_hip3_oracle_discovery_bounds(symbol: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResponseHip3OracleDiscoveryBounds</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get the instantaneous discovery bounds for a HIP-3 market using the current reference price and max leverage. The full ratcheted range can be wider when deployer-specific reset config applies. Live responses currently meter this route at 1 credit per request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hip3_builder_perps_oracle.get_hip3_oracle_discovery_bounds("km:US500")
    # TODO: Handle 'response' of type ApiResponseHip3OracleDiscoveryBounds
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip3OracleDiscoveryBoundsErrorBody
```

**Async**

```python
try:
    response = await async_client.hip3_builder_perps_oracle.get_hip3_oracle_discovery_bounds("km:US500")
    # TODO: Handle 'response' of type ApiResponseHip3OracleDiscoveryBounds
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip3OracleDiscoveryBoundsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | HIP-3 symbol with builder prefix. Case-sensitive. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseHip3OracleDiscoveryBounds](xarchive0/models/api_response_hip3_oracle_discovery_bounds.py)</code> -- HIP-3 oracle discovery bounds

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHip3OracleDiscoveryBoundsErrorBody](xarchive0/errors/get_hip3_oracle_discovery_bounds_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_hip3_oracle_external_price(symbol: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResponseHip3OracleExternalPrice</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get the latest deployer-pushed external reference price and mark price for a HIP-3 market. Live responses currently meter this route at 1 credit per request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hip3_builder_perps_oracle.get_hip3_oracle_external_price("km:US500")
    # TODO: Handle 'response' of type ApiResponseHip3OracleExternalPrice
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip3OracleExternalPriceErrorBody
```

**Async**

```python
try:
    response = await async_client.hip3_builder_perps_oracle.get_hip3_oracle_external_price("km:US500")
    # TODO: Handle 'response' of type ApiResponseHip3OracleExternalPrice
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip3OracleExternalPriceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | HIP-3 symbol with builder prefix. Case-sensitive. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseHip3OracleExternalPrice](xarchive0/models/api_response_hip3_oracle_external_price.py)</code> -- HIP-3 oracle external price

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHip3OracleExternalPriceErrorBody](xarchive0/errors/get_hip3_oracle_external_price_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Hip3BuilderPerpsOrderBook

> Source: [Hip3BuilderPerpsOrderBook](xarchive0/apis/hip3_builder_perps_order_book.py)

<details>
<summary><code>def get_hip3_orderbook(symbol: str, *, timestamp: int | None = None, depth: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseOrderBook</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get the latest venue-native HIP-3 L2 order book snapshot, or a snapshot at a specific timestamp. This native route is capped at the 20 price levels per side provided by Hyperliquid source snapshots. Use `/v1/hyperliquid/hip3/orderbook/{symbol}/l2` for full-depth aggregated L2 derived from L4. Coverage is symbol-specific; inspect `/v1/symbols` `coverage_by_type.orderbook` before relying on historical availability.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hip3_builder_perps_order_book.get_hip3_orderbook("km:US500", timestamp=1739750400000, depth=20)
    # TODO: Handle 'response' of type ApiResponseOrderBook
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip3OrderbookErrorBody
```

**Async**

```python
try:
    response = await async_client.hip3_builder_perps_order_book.get_hip3_orderbook(
        "km:US500", timestamp=1739750400000, depth=20
    )
    # TODO: Handle 'response' of type ApiResponseOrderBook
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip3OrderbookErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | HIP-3 symbol name (e.g., xyz:XYZ100) |
| <code>timestamp</code> | <code>int \| None</code> | Unix timestamp in milliseconds. If not provided, returns latest snapshot.<br>**Default**: <code>None</code> |
| <code>depth</code> | <code>int \| None</code> | Requested price levels per side for this native venue snapshot. Hyperliquid native L2 data is capped at 20 levels per side; values above 20 do not return full depth on this route. Use the /l2 routes for full-depth aggregated L2.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseOrderBook](xarchive0/models/api_response_order_book.py)</code> -- Order book snapshot

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHip3OrderbookErrorBody](xarchive0/errors/get_hip3_orderbook_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 404, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_hip3_orderbook_history(symbol: str, *, start: int | None = None, end: int | None = None, cursor: int | None = None, limit: int | None = 100, depth: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseOrderBookArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get historical venue-native HIP-3 L2 order book snapshots within a time range. Historical windows use `start` and `end` Unix-millisecond query parameters. This native route is capped at 20 price levels per side; use `/v1/hyperliquid/hip3/orderbook/{symbol}/l2/history` for full-depth checkpoint history derived from L4.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hip3_builder_perps_order_book.get_hip3_orderbook_history("km:US500")
    # TODO: Handle 'response' of type ApiResponseOrderBookArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip3OrderbookHistoryErrorBody
```

**Async**

```python
try:
    response = await async_client.hip3_builder_perps_order_book.get_hip3_orderbook_history("km:US500")
    # TODO: Handle 'response' of type ApiResponseOrderBookArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip3OrderbookHistoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Trading pair symbol (e.g., km:US500, xyz:XYZ100). HIP-3 symbols are case-sensitive. |
| <code>start</code> | <code>int \| None</code> | Start timestamp in Unix milliseconds. Defaults to 24h ago.<br>**Default**: <code>None</code> |
| <code>end</code> | <code>int \| None</code> | End timestamp in Unix milliseconds. Defaults to now.<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>int \| None</code> | Cursor for pagination<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of results (default: 100, max: 1000)<br>**Default**: <code>100</code> |
| <code>depth</code> | <code>int \| None</code> | Requested price levels per side for this native venue snapshot. Hyperliquid native L2 data is capped at 20 levels per side; values above 20 do not return full depth on this route. Use the /l2 routes for full-depth aggregated L2.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseOrderBookArray](xarchive0/models/api_response_order_book_array.py)</code> -- List of order book snapshots

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHip3OrderbookHistoryErrorBody](xarchive0/errors/get_hip3_orderbook_history_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Hip3BuilderPerpsOrders

> Source: [Hip3BuilderPerpsOrders](xarchive0/apis/hip3_builder_perps_orders.py)

<details>
<summary><code>def get_hip3_order_flow(symbol: str, *, start: int | None = None, end: int | None = None, cursor: str | None = None, limit: int | None = 1000, granularity: GranularityOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> V1HyperliquidHip3OrdersFlowResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get per-minute order flow aggregation for a HIP-3 symbol. Shows order placement and cancellation rates over time.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hip3_builder_perps_orders.get_hip3_order_flow("km:US500", start=1767225600000, end=1767225600000)
    # TODO: Handle 'response' of type V1HyperliquidHip3OrdersFlowResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip3OrderFlowErrorBody
```

**Async**

```python
try:
    response = await async_client.hip3_builder_perps_orders.get_hip3_order_flow(
        "km:US500", start=1767225600000, end=1767225600000
    )
    # TODO: Handle 'response' of type V1HyperliquidHip3OrdersFlowResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip3OrderFlowErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | HIP-3 symbol (case-sensitive, e.g., hyna:BTC, km:US500) |
| <code>start</code> | <code>int \| None</code> | Start timestamp, Unix milliseconds (e.g. 1767225600000)<br>**Default**: <code>None</code> |
| <code>end</code> | <code>int \| None</code> | End timestamp, Unix milliseconds (e.g. 1767225600000)<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>str \| None</code> | Cursor for pagination (use the value from previous response's `next_cursor`)<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of results (default: 1000, max: 10000)<br>**Default**: <code>1000</code> |
| <code>granularity</code> | <code>[GranularityOrStr](xarchive0/models/enums/granularity.py) \| None</code> | Aggregation granularity<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[V1HyperliquidHip3OrdersFlowResponse](xarchive0/models/v1_hyperliquid_hip3_orders_flow_response.py)</code> -- Order flow aggregation data

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHip3OrderFlowErrorBody](xarchive0/errors/get_hip3_order_flow_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_hip3_order_history(symbol: str, *, start: int | None = None, end: int | None = None, cursor: str | None = None, limit: int | None = 1000, status: Status0XArchiveHip3BuilderPerpsOrdersApiOrStr | None = None, order_type: OrderTypeOrStr | None = None, triggered: bool | None = None, user: str | None = None, request_options: RequestOptionsOrDict | None = None) -> V1HyperliquidHip3OrdersHistoryResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get order lifecycle events for a HIP-3 symbol. Includes order placements, modifications, fills, cancellations, and triggers.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hip3_builder_perps_orders.get_hip3_order_history(
        "km:US500", start=1767225600000, end=1767225600000
    )
    # TODO: Handle 'response' of type V1HyperliquidHip3OrdersHistoryResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip3OrderHistoryErrorBody
```

**Async**

```python
try:
    response = await async_client.hip3_builder_perps_orders.get_hip3_order_history(
        "km:US500", start=1767225600000, end=1767225600000
    )
    # TODO: Handle 'response' of type V1HyperliquidHip3OrdersHistoryResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip3OrderHistoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | HIP-3 symbol (case-sensitive, e.g., hyna:BTC, km:US500) |
| <code>start</code> | <code>int \| None</code> | Start timestamp, Unix milliseconds (e.g. 1767225600000)<br>**Default**: <code>None</code> |
| <code>end</code> | <code>int \| None</code> | End timestamp, Unix milliseconds (e.g. 1767225600000)<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>str \| None</code> | Cursor for pagination (use the value from previous response's `next_cursor`)<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of results (default: 1000, max: 10000)<br>**Default**: <code>1000</code> |
| <code>status</code> | <code>[Status0XArchiveHip3BuilderPerpsOrdersApiOrStr](xarchive0/models/enums/status0_x_archive_hip3_builder_perps_orders_api.py) \| None</code> | Filter by order status<br>**Default**: <code>None</code> |
| <code>order_type</code> | <code>[OrderTypeOrStr](xarchive0/models/enums/order_type.py) \| None</code> | Filter by order type<br>**Default**: <code>None</code> |
| <code>triggered</code> | <code>bool \| None</code> | Filter by whether order was triggered<br>**Default**: <code>None</code> |
| <code>user</code> | <code>str \| None</code> | Filter by user wallet address<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[V1HyperliquidHip3OrdersHistoryResponse](xarchive0/models/v1_hyperliquid_hip3_orders_history_response.py)</code> -- Order lifecycle events

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHip3OrderHistoryErrorBody](xarchive0/errors/get_hip3_order_history_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_hip3_tpsl(symbol: str, *, start: int | None = None, end: int | None = None, cursor: str | None = None, limit: int | None = 1000, user: str | None = None, request_options: RequestOptionsOrDict | None = None) -> V1HyperliquidHip3OrdersTpslResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get take-profit and stop-loss order events for a HIP-3 symbol. Shows TP/SL placements, triggers, and cancellations.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hip3_builder_perps_orders.get_hip3_tpsl("km:US500", start=1767225600000, end=1767225600000)
    # TODO: Handle 'response' of type V1HyperliquidHip3OrdersTpslResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip3TpslErrorBody
```

**Async**

```python
try:
    response = await async_client.hip3_builder_perps_orders.get_hip3_tpsl(
        "km:US500", start=1767225600000, end=1767225600000
    )
    # TODO: Handle 'response' of type V1HyperliquidHip3OrdersTpslResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip3TpslErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | HIP-3 symbol (case-sensitive, e.g., hyna:BTC, km:US500) |
| <code>start</code> | <code>int \| None</code> | Start timestamp, Unix milliseconds (e.g. 1767225600000)<br>**Default**: <code>None</code> |
| <code>end</code> | <code>int \| None</code> | End timestamp, Unix milliseconds (e.g. 1767225600000)<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>str \| None</code> | Cursor for pagination (use the value from previous response's `next_cursor`)<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of results (default: 1000, max: 10000)<br>**Default**: <code>1000</code> |
| <code>user</code> | <code>str \| None</code> | Filter by user wallet address<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[V1HyperliquidHip3OrdersTpslResponse](xarchive0/models/v1_hyperliquid_hip3_orders_tpsl_response.py)</code> -- TP/SL order events

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHip3TpslErrorBody](xarchive0/errors/get_hip3_tpsl_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Hip3BuilderPerpsPositions

> Source: [Hip3BuilderPerpsPositions](xarchive0/apis/hip3_builder_perps_positions.py)

<details>
<summary><code>def get_hip3_all_positions(*, hour: int | None = None, limit: int | None = 1000, cursor: str | None = None, format_: FormatOrStr | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseMarketPositionArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Every open position across all markets at one committed hourly snapshot (default: the latest), for bulk loading. Each row carries `snapshot_ts`. Billed at 1 credit per 1,000 rows returned, minimum 1 credit per request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hip3_builder_perps_positions.get_hip3_all_positions(
        hour=1789999200000, x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseMarketPositionArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip3AllPositionsErrorBody
```

**Async**

```python
try:
    response = await async_client.hip3_builder_perps_positions.get_hip3_all_positions(
        hour=1789999200000, x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseMarketPositionArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip3AllPositionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>hour</code> | <code>int \| None</code> | Committed hourly snapshot to read, as an exact UTC hour in Unix milliseconds. Defaults to the latest committed hour.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum rows per page (default 1000; max 2000 as JSON, 50,000 as Arrow).<br>**Default**: <code>1000</code> |
| <code>cursor</code> | <code>str \| None</code> | Opaque pagination cursor: pass `meta.next_cursor` from the previous page unchanged, with the same filters. Omit it for the first page. Keep every other parameter unchanged.<br>**Default**: <code>None</code> |
| <code>format_</code> | <code>[FormatOrStr](xarchive0/models/enums/format.py) \| None</code> | `arrow` returns an Apache Arrow IPC stream (`application/vnd.apache.arrow.stream`) with up to 50,000 rows per page and the page metadata in the `x-count`, `x-next-cursor`, and `x-schema-version: positions.v1` headers, where Arrow output is enabled for this route; otherwise the response is JSON. Sending `Accept: application/vnd.apache.arrow.stream` has the same effect.<br>**Default**: <code>None</code> |
| <code>x_archive_version0</code> | <code>[XArchiveVersion0OrStr](xarchive0/models/enums/x_archive_version0.py) \| None</code> | Selects the 2026-10 response contract. Send `2026-10-01`; any dated version on or after it selects the same shapes. Without the header every response keeps its existing shape. With it:<br><br>- The data quality routes, `/v1/status/coverage` and `/v1/symbols` answer the standard `{success, data, meta}` envelope.<br>- Record times that are integer milliseconds by default become RFC 3339 UTC strings with millisecond precision, and the integer moves to a `*_ms` field: L4 resting-order `timestamp` (`timestamp_ms`), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood Chain liquidations and liquidation volume. Levels and trigger-levels `snapshot_ts` become RFC 3339 with `snapshot_ts_ms`.<br>- Error bodies carry the contract `error_code` names: `invalid_parameter` instead of `invalid_query_params` and `invalid_path_params`, `historical_depth_exceeded` instead of `history_window_exceeded`, and `historical_range_exceeded` instead of `request_range_exceeded`; a malformed cursor that fails to parse answers 400 `invalid_cursor` instead of `invalid_query_params`. With `0xArchive-Version: 2026-10-01`, malformed cursors on trades, liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 `invalid_cursor`. Without the header, the first six route families treat a malformed cursor as no cursor and return the first page; order flow answers 400 `invalid_query_params`. Malformed trade time inputs answer 400 `invalid_time_range` with the header and 400 `invalid_query_params` without it.<br><br>The response echoes the selected version in its own `0xArchive-Version` header.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseMarketPositionArray](xarchive0/models/api_response_market_position_array.py)</code> -- Get all HIP-3 positions

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHip3AllPositionsErrorBody](xarchive0/errors/get_hip3_all_positions_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 409, 429, 503 | <code>[ErrorResponse](xarchive0/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_hip3_market_positions(symbol: str, *, hour: int | None = None, side: Side2OrStr | None = None, min_value: float | None = None, limit: int | None = 100, cursor: str | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseMarketPositionArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Every open position in one market at the latest live snapshot, or at the committed hourly snapshot `hour`, sorted by position value, largest first. The first page carries `meta.totals` over the whole filtered set. Billed at 1 credit per 1,000 rows returned, minimum 1 credit per request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hip3_builder_perps_positions.get_hip3_market_positions(
        "xyz:TSLA", hour=1789999200000, x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseMarketPositionArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip3MarketPositionsErrorBody
```

**Async**

```python
try:
    response = await async_client.hip3_builder_perps_positions.get_hip3_market_positions(
        "xyz:TSLA", hour=1789999200000, x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseMarketPositionArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip3MarketPositionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | HIP-3 symbol in `dex:COIN` form (e.g. xyz:TSLA). |
| <code>hour</code> | <code>int \| None</code> | Committed hourly snapshot to read, as an exact UTC hour in Unix milliseconds. Echoed as `meta.snapshot_ts`. Defaults to the latest live snapshot.<br>**Default**: <code>None</code> |
| <code>side</code> | <code>[Side2OrStr](xarchive0/models/enums/side2.py) \| None</code> | Only long or only short positions.<br>**Default**: <code>None</code> |
| <code>min_value</code> | <code>float \| None</code> | Only positions worth at least this much in USD.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum rows per page (default 100, max 2000).<br>**Default**: <code>100</code> |
| <code>cursor</code> | <code>str \| None</code> | Opaque pagination cursor: pass `meta.next_cursor` from the previous page unchanged, with the same filters. Omit it for the first page. Keep every other parameter unchanged.<br>**Default**: <code>None</code> |
| <code>x_archive_version0</code> | <code>[XArchiveVersion0OrStr](xarchive0/models/enums/x_archive_version0.py) \| None</code> | Selects the 2026-10 response contract. Send `2026-10-01`; any dated version on or after it selects the same shapes. Without the header every response keeps its existing shape. With it:<br><br>- The data quality routes, `/v1/status/coverage` and `/v1/symbols` answer the standard `{success, data, meta}` envelope.<br>- Record times that are integer milliseconds by default become RFC 3339 UTC strings with millisecond precision, and the integer moves to a `*_ms` field: L4 resting-order `timestamp` (`timestamp_ms`), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood Chain liquidations and liquidation volume. Levels and trigger-levels `snapshot_ts` become RFC 3339 with `snapshot_ts_ms`.<br>- Error bodies carry the contract `error_code` names: `invalid_parameter` instead of `invalid_query_params` and `invalid_path_params`, `historical_depth_exceeded` instead of `history_window_exceeded`, and `historical_range_exceeded` instead of `request_range_exceeded`; a malformed cursor that fails to parse answers 400 `invalid_cursor` instead of `invalid_query_params`. With `0xArchive-Version: 2026-10-01`, malformed cursors on trades, liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 `invalid_cursor`. Without the header, the first six route families treat a malformed cursor as no cursor and return the first page; order flow answers 400 `invalid_query_params`. Malformed trade time inputs answer 400 `invalid_time_range` with the header and 400 `invalid_query_params` without it.<br><br>The response echoes the selected version in its own `0xArchive-Version` header.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseMarketPositionArray](xarchive0/models/api_response_market_position_array.py)</code> -- Get HIP-3 market positions

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHip3MarketPositionsErrorBody](xarchive0/errors/get_hip3_market_positions_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 409, 429, 503 | <code>[ErrorResponse](xarchive0/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_hip3_market_positions_summary(symbol: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, limit: int | None = 100, cursor: str | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseMarketPositionsSummaryArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Long and short counts, sizes, values, average entries, and top-10 concentration for one market. Without `start` and `end`, one point at the latest live snapshot; with them, one point per committed hour in `[start, end)`, at most 168 hours per page. Billed at 1 credit per 1,000 rows returned, minimum 1 credit per request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hip3_builder_perps_positions.get_hip3_market_positions_summary(
        "xyz:TSLA", x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseMarketPositionsSummaryArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip3MarketPositionsSummaryErrorBody
```

**Async**

```python
try:
    response = await async_client.hip3_builder_perps_positions.get_hip3_market_positions_summary(
        "xyz:TSLA", x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseMarketPositionsSummaryArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip3MarketPositionsSummaryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | HIP-3 symbol in `dex:COIN` form (e.g. xyz:TSLA). |
| <code>start</code> | <code>[TimeInput](xarchive0/models/unions/time_input.py) \| [TimeInputDict](xarchive0/models/unions/time_input.py) \| None</code> | Inclusive start. Defaults to 24 hours before `end`. Accepts Unix milliseconds or an RFC 3339 UTC string such as `2026-01-01T00:00:00Z`.<br>**Default**: <code>None</code> |
| <code>end</code> | <code>[TimeInput](xarchive0/models/unions/time_input.py) \| [TimeInputDict](xarchive0/models/unions/time_input.py) \| None</code> | Exclusive end. Defaults to now. Accepts Unix milliseconds or an RFC 3339 UTC string such as `2026-01-01T00:00:00Z`.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum rows per page (default 100, max 2000).<br>**Default**: <code>100</code> |
| <code>cursor</code> | <code>str \| None</code> | Opaque pagination cursor: pass `meta.next_cursor` from the previous page unchanged, with the same filters. Omit it for the first page. Keep every other parameter unchanged.<br>**Default**: <code>None</code> |
| <code>x_archive_version0</code> | <code>[XArchiveVersion0OrStr](xarchive0/models/enums/x_archive_version0.py) \| None</code> | Selects the 2026-10 response contract. Send `2026-10-01`; any dated version on or after it selects the same shapes. Without the header every response keeps its existing shape. With it:<br><br>- The data quality routes, `/v1/status/coverage` and `/v1/symbols` answer the standard `{success, data, meta}` envelope.<br>- Record times that are integer milliseconds by default become RFC 3339 UTC strings with millisecond precision, and the integer moves to a `*_ms` field: L4 resting-order `timestamp` (`timestamp_ms`), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood Chain liquidations and liquidation volume. Levels and trigger-levels `snapshot_ts` become RFC 3339 with `snapshot_ts_ms`.<br>- Error bodies carry the contract `error_code` names: `invalid_parameter` instead of `invalid_query_params` and `invalid_path_params`, `historical_depth_exceeded` instead of `history_window_exceeded`, and `historical_range_exceeded` instead of `request_range_exceeded`; a malformed cursor that fails to parse answers 400 `invalid_cursor` instead of `invalid_query_params`. With `0xArchive-Version: 2026-10-01`, malformed cursors on trades, liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 `invalid_cursor`. Without the header, the first six route families treat a malformed cursor as no cursor and return the first page; order flow answers 400 `invalid_query_params`. Malformed trade time inputs answer 400 `invalid_time_range` with the header and 400 `invalid_query_params` without it.<br><br>The response echoes the selected version in its own `0xArchive-Version` header.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseMarketPositionsSummaryArray](xarchive0/models/api_response_market_positions_summary_array.py)</code> -- Get HIP-3 market positions summary

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHip3MarketPositionsSummaryErrorBody](xarchive0/errors/get_hip3_market_positions_summary_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 429, 503 | <code>[ErrorResponse](xarchive0/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_hip3_wallet_account(address: str, *, dex: str | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseAccountSummaryArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Clearinghouse account summary of one wallet at the latest live snapshot: account value, margin used, and position totals. HIP-3 keeps one account per dex: the response has one row per dex, or one row with `dex`. Billed at 1 credit per request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hip3_builder_perps_positions.get_hip3_wallet_account(
        "0x31ca8395cf837de08b24da3f660e77761dfb974b", dex="xyz", x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseAccountSummaryArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip3WalletAccountErrorBody
```

**Async**

```python
try:
    response = await async_client.hip3_builder_perps_positions.get_hip3_wallet_account(
        "0x31ca8395cf837de08b24da3f660e77761dfb974b", dex="xyz", x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseAccountSummaryArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip3WalletAccountErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>address</code> | <code>str</code> | Wallet address: 0x followed by 40 hex characters (case-insensitive). |
| <code>dex</code> | <code>str \| None</code> | Restrict to one HIP-3 dex (for example `xyz`).<br>**Default**: <code>None</code> |
| <code>x_archive_version0</code> | <code>[XArchiveVersion0OrStr](xarchive0/models/enums/x_archive_version0.py) \| None</code> | Selects the 2026-10 response contract. Send `2026-10-01`; any dated version on or after it selects the same shapes. Without the header every response keeps its existing shape. With it:<br><br>- The data quality routes, `/v1/status/coverage` and `/v1/symbols` answer the standard `{success, data, meta}` envelope.<br>- Record times that are integer milliseconds by default become RFC 3339 UTC strings with millisecond precision, and the integer moves to a `*_ms` field: L4 resting-order `timestamp` (`timestamp_ms`), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood Chain liquidations and liquidation volume. Levels and trigger-levels `snapshot_ts` become RFC 3339 with `snapshot_ts_ms`.<br>- Error bodies carry the contract `error_code` names: `invalid_parameter` instead of `invalid_query_params` and `invalid_path_params`, `historical_depth_exceeded` instead of `history_window_exceeded`, and `historical_range_exceeded` instead of `request_range_exceeded`; a malformed cursor that fails to parse answers 400 `invalid_cursor` instead of `invalid_query_params`. With `0xArchive-Version: 2026-10-01`, malformed cursors on trades, liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 `invalid_cursor`. Without the header, the first six route families treat a malformed cursor as no cursor and return the first page; order flow answers 400 `invalid_query_params`. Malformed trade time inputs answer 400 `invalid_time_range` with the header and 400 `invalid_query_params` without it.<br><br>The response echoes the selected version in its own `0xArchive-Version` header.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseAccountSummaryArray](xarchive0/models/api_response_account_summary_array.py)</code> -- Get HIP-3 wallet account summary

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHip3WalletAccountErrorBody](xarchive0/errors/get_hip3_wallet_account_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429, 503 | <code>[ErrorResponse](xarchive0/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_hip3_wallet_account_history(address: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, dex: str | None = None, limit: int | None = 500, cursor: str | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseAccountSummaryArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Hourly account summaries of one wallet in `[start, end)`, each with `snapshot_ts`. Takes no `symbol` filter. Hourly history starts June 7, 2026 18:00 UTC. Billed at 1 credit per request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hip3_builder_perps_positions.get_hip3_wallet_account_history(
        "0x31ca8395cf837de08b24da3f660e77761dfb974b", dex="xyz", x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseAccountSummaryArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip3WalletAccountHistoryErrorBody
```

**Async**

```python
try:
    response = await async_client.hip3_builder_perps_positions.get_hip3_wallet_account_history(
        "0x31ca8395cf837de08b24da3f660e77761dfb974b", dex="xyz", x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseAccountSummaryArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip3WalletAccountHistoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>address</code> | <code>str</code> | Wallet address: 0x followed by 40 hex characters (case-insensitive). |
| <code>start</code> | <code>[TimeInput](xarchive0/models/unions/time_input.py) \| [TimeInputDict](xarchive0/models/unions/time_input.py) \| None</code> | Inclusive start. Defaults to 24 hours before `end`. Accepts Unix milliseconds or an RFC 3339 UTC string such as `2026-01-01T00:00:00Z`.<br>**Default**: <code>None</code> |
| <code>end</code> | <code>[TimeInput](xarchive0/models/unions/time_input.py) \| [TimeInputDict](xarchive0/models/unions/time_input.py) \| None</code> | Exclusive end. Defaults to now. Accepts Unix milliseconds or an RFC 3339 UTC string such as `2026-01-01T00:00:00Z`.<br>**Default**: <code>None</code> |
| <code>dex</code> | <code>str \| None</code> | Restrict to one HIP-3 dex (for example `xyz`).<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum rows per page (default 500, max 5000).<br>**Default**: <code>500</code> |
| <code>cursor</code> | <code>str \| None</code> | Opaque pagination cursor: pass `meta.next_cursor` from the previous page unchanged, with the same filters. Omit it for the first page. Keep every other parameter unchanged.<br>**Default**: <code>None</code> |
| <code>x_archive_version0</code> | <code>[XArchiveVersion0OrStr](xarchive0/models/enums/x_archive_version0.py) \| None</code> | Selects the 2026-10 response contract. Send `2026-10-01`; any dated version on or after it selects the same shapes. Without the header every response keeps its existing shape. With it:<br><br>- The data quality routes, `/v1/status/coverage` and `/v1/symbols` answer the standard `{success, data, meta}` envelope.<br>- Record times that are integer milliseconds by default become RFC 3339 UTC strings with millisecond precision, and the integer moves to a `*_ms` field: L4 resting-order `timestamp` (`timestamp_ms`), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood Chain liquidations and liquidation volume. Levels and trigger-levels `snapshot_ts` become RFC 3339 with `snapshot_ts_ms`.<br>- Error bodies carry the contract `error_code` names: `invalid_parameter` instead of `invalid_query_params` and `invalid_path_params`, `historical_depth_exceeded` instead of `history_window_exceeded`, and `historical_range_exceeded` instead of `request_range_exceeded`; a malformed cursor that fails to parse answers 400 `invalid_cursor` instead of `invalid_query_params`. With `0xArchive-Version: 2026-10-01`, malformed cursors on trades, liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 `invalid_cursor`. Without the header, the first six route families treat a malformed cursor as no cursor and return the first page; order flow answers 400 `invalid_query_params`. Malformed trade time inputs answer 400 `invalid_time_range` with the header and 400 `invalid_query_params` without it.<br><br>The response echoes the selected version in its own `0xArchive-Version` header.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseAccountSummaryArray](xarchive0/models/api_response_account_summary_array.py)</code> -- Get HIP-3 wallet account history

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHip3WalletAccountHistoryErrorBody](xarchive0/errors/get_hip3_wallet_account_history_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429, 503 | <code>[ErrorResponse](xarchive0/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_hip3_wallet_position_changes(address: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, symbol: str | None = None, dex: str | None = None, limit: int | None = 500, cursor: str | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponsePositionChangeArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Position change log of one wallet in `[start, end)`: every trade, liquidation, deleverage, or settlement leg with the position before and after, in timestamp order. `end` is clamped to `meta.built_through`. A window too large to answer in time returns an error asking for a narrower one. The change log starts October 13, 2025; hourly history starts June 7, 2026 18:00 UTC (later for some dexes); live snapshots refresh every 5 minutes. Billed at 1 credit per 1,000 rows returned, minimum 1 credit per request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hip3_builder_perps_positions.get_hip3_wallet_position_changes(
        "0x31ca8395cf837de08b24da3f660e77761dfb974b", dex="xyz", x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponsePositionChangeArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip3WalletPositionChangesErrorBody
```

**Async**

```python
try:
    response = await async_client.hip3_builder_perps_positions.get_hip3_wallet_position_changes(
        "0x31ca8395cf837de08b24da3f660e77761dfb974b", dex="xyz", x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponsePositionChangeArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip3WalletPositionChangesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>address</code> | <code>str</code> | Wallet address: 0x followed by 40 hex characters (case-insensitive). |
| <code>start</code> | <code>[TimeInput](xarchive0/models/unions/time_input.py) \| [TimeInputDict](xarchive0/models/unions/time_input.py) \| None</code> | Inclusive start. Defaults to 24 hours before `end`. Accepts Unix milliseconds or an RFC 3339 UTC string such as `2026-01-01T00:00:00Z`.<br>**Default**: <code>None</code> |
| <code>end</code> | <code>[TimeInput](xarchive0/models/unions/time_input.py) \| [TimeInputDict](xarchive0/models/unions/time_input.py) \| None</code> | Exclusive end. Defaults to now. Accepts Unix milliseconds or an RFC 3339 UTC string such as `2026-01-01T00:00:00Z`.<br>**Default**: <code>None</code> |
| <code>symbol</code> | <code>str \| None</code> | Only this market, in `dex:COIN` form (e.g. xyz:TSLA). Must agree with `dex` when both are set.<br>**Default**: <code>None</code> |
| <code>dex</code> | <code>str \| None</code> | Restrict to one HIP-3 dex (for example `xyz`).<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum rows per page (default 500, max 5000).<br>**Default**: <code>500</code> |
| <code>cursor</code> | <code>str \| None</code> | Opaque pagination cursor: pass `meta.next_cursor` from the previous page unchanged, with the same filters. Omit it for the first page. Keep every other parameter unchanged.<br>**Default**: <code>None</code> |
| <code>x_archive_version0</code> | <code>[XArchiveVersion0OrStr](xarchive0/models/enums/x_archive_version0.py) \| None</code> | Selects the 2026-10 response contract. Send `2026-10-01`; any dated version on or after it selects the same shapes. Without the header every response keeps its existing shape. With it:<br><br>- The data quality routes, `/v1/status/coverage` and `/v1/symbols` answer the standard `{success, data, meta}` envelope.<br>- Record times that are integer milliseconds by default become RFC 3339 UTC strings with millisecond precision, and the integer moves to a `*_ms` field: L4 resting-order `timestamp` (`timestamp_ms`), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood Chain liquidations and liquidation volume. Levels and trigger-levels `snapshot_ts` become RFC 3339 with `snapshot_ts_ms`.<br>- Error bodies carry the contract `error_code` names: `invalid_parameter` instead of `invalid_query_params` and `invalid_path_params`, `historical_depth_exceeded` instead of `history_window_exceeded`, and `historical_range_exceeded` instead of `request_range_exceeded`; a malformed cursor that fails to parse answers 400 `invalid_cursor` instead of `invalid_query_params`. With `0xArchive-Version: 2026-10-01`, malformed cursors on trades, liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 `invalid_cursor`. Without the header, the first six route families treat a malformed cursor as no cursor and return the first page; order flow answers 400 `invalid_query_params`. Malformed trade time inputs answer 400 `invalid_time_range` with the header and 400 `invalid_query_params` without it.<br><br>The response echoes the selected version in its own `0xArchive-Version` header.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponsePositionChangeArray](xarchive0/models/api_response_position_change_array.py)</code> -- Get HIP-3 wallet position changes

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHip3WalletPositionChangesErrorBody](xarchive0/errors/get_hip3_wallet_position_changes_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 429, 503 | <code>[ErrorResponse](xarchive0/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_hip3_wallet_positions(address: str, *, timestamp: TimeInput | TimeInputDict | None = None, symbol: str | None = None, dex: str | None = None, limit: int | None = 500, cursor: str | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseWalletPositions</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Open positions of one wallet: the latest live snapshot, or the state at `timestamp`. Scope to one dex with `dex` to also get that dex's account summary. An empty result reports `account_seen`. The change log starts October 13, 2025; hourly history starts June 7, 2026 18:00 UTC (later for some dexes); live snapshots refresh every 5 minutes. Billed at 1 credit per 1,000 rows returned, minimum 1 credit per request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hip3_builder_perps_positions.get_hip3_wallet_positions(
        "0x31ca8395cf837de08b24da3f660e77761dfb974b", dex="xyz", x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseWalletPositions
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip3WalletPositionsErrorBody
```

**Async**

```python
try:
    response = await async_client.hip3_builder_perps_positions.get_hip3_wallet_positions(
        "0x31ca8395cf837de08b24da3f660e77761dfb974b", dex="xyz", x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseWalletPositions
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip3WalletPositionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>address</code> | <code>str</code> | Wallet address: 0x followed by 40 hex characters (case-insensitive). |
| <code>timestamp</code> | <code>[TimeInput](xarchive0/models/unions/time_input.py) \| [TimeInputDict](xarchive0/models/unions/time_input.py) \| None</code> | As-of instant: the state after every event before it. An exact hour with a committed snapshot serves that snapshot; any other instant is reconstructed (`meta.source: reconstructed`) and clamped to `meta.built_through`. Omit for the latest live snapshot. Accepts Unix milliseconds or an RFC 3339 UTC string such as `2026-01-01T00:00:00Z`.<br>**Default**: <code>None</code> |
| <code>symbol</code> | <code>str \| None</code> | Only this market, in `dex:COIN` form (e.g. xyz:TSLA). Must agree with `dex` when both are set.<br>**Default**: <code>None</code> |
| <code>dex</code> | <code>str \| None</code> | Restrict to one HIP-3 dex (for example `xyz`).<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum rows per page (default 500, max 5000).<br>**Default**: <code>500</code> |
| <code>cursor</code> | <code>str \| None</code> | Opaque pagination cursor: pass `meta.next_cursor` from the previous page unchanged, with the same filters. Omit it for the first page. Keep every other parameter unchanged.<br>**Default**: <code>None</code> |
| <code>x_archive_version0</code> | <code>[XArchiveVersion0OrStr](xarchive0/models/enums/x_archive_version0.py) \| None</code> | Selects the 2026-10 response contract. Send `2026-10-01`; any dated version on or after it selects the same shapes. Without the header every response keeps its existing shape. With it:<br><br>- The data quality routes, `/v1/status/coverage` and `/v1/symbols` answer the standard `{success, data, meta}` envelope.<br>- Record times that are integer milliseconds by default become RFC 3339 UTC strings with millisecond precision, and the integer moves to a `*_ms` field: L4 resting-order `timestamp` (`timestamp_ms`), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood Chain liquidations and liquidation volume. Levels and trigger-levels `snapshot_ts` become RFC 3339 with `snapshot_ts_ms`.<br>- Error bodies carry the contract `error_code` names: `invalid_parameter` instead of `invalid_query_params` and `invalid_path_params`, `historical_depth_exceeded` instead of `history_window_exceeded`, and `historical_range_exceeded` instead of `request_range_exceeded`; a malformed cursor that fails to parse answers 400 `invalid_cursor` instead of `invalid_query_params`. With `0xArchive-Version: 2026-10-01`, malformed cursors on trades, liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 `invalid_cursor`. Without the header, the first six route families treat a malformed cursor as no cursor and return the first page; order flow answers 400 `invalid_query_params`. Malformed trade time inputs answer 400 `invalid_time_range` with the header and 400 `invalid_query_params` without it.<br><br>The response echoes the selected version in its own `0xArchive-Version` header.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseWalletPositions](xarchive0/models/api_response_wallet_positions.py)</code> -- Get HIP-3 wallet positions

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHip3WalletPositionsErrorBody](xarchive0/errors/get_hip3_wallet_positions_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 429, 503 | <code>[ErrorResponse](xarchive0/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_hip3_wallet_positions_history(address: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, symbol: str | None = None, dex: str | None = None, limit: int | None = 500, cursor: str | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponsePositionArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Hourly position rows of one wallet in `[start, end)`, one row per open position per committed hour, each with `snapshot_ts`. The change log starts October 13, 2025; hourly history starts June 7, 2026 18:00 UTC (later for some dexes); live snapshots refresh every 5 minutes. Billed at 1 credit per 1,000 rows returned, minimum 1 credit per request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hip3_builder_perps_positions.get_hip3_wallet_positions_history(
        "0x31ca8395cf837de08b24da3f660e77761dfb974b", dex="xyz", x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponsePositionArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip3WalletPositionsHistoryErrorBody
```

**Async**

```python
try:
    response = await async_client.hip3_builder_perps_positions.get_hip3_wallet_positions_history(
        "0x31ca8395cf837de08b24da3f660e77761dfb974b", dex="xyz", x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponsePositionArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip3WalletPositionsHistoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>address</code> | <code>str</code> | Wallet address: 0x followed by 40 hex characters (case-insensitive). |
| <code>start</code> | <code>[TimeInput](xarchive0/models/unions/time_input.py) \| [TimeInputDict](xarchive0/models/unions/time_input.py) \| None</code> | Inclusive start. Defaults to 24 hours before `end`. Accepts Unix milliseconds or an RFC 3339 UTC string such as `2026-01-01T00:00:00Z`.<br>**Default**: <code>None</code> |
| <code>end</code> | <code>[TimeInput](xarchive0/models/unions/time_input.py) \| [TimeInputDict](xarchive0/models/unions/time_input.py) \| None</code> | Exclusive end. Defaults to now. Accepts Unix milliseconds or an RFC 3339 UTC string such as `2026-01-01T00:00:00Z`.<br>**Default**: <code>None</code> |
| <code>symbol</code> | <code>str \| None</code> | Only this market, in `dex:COIN` form (e.g. xyz:TSLA). Must agree with `dex` when both are set.<br>**Default**: <code>None</code> |
| <code>dex</code> | <code>str \| None</code> | Restrict to one HIP-3 dex (for example `xyz`).<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum rows per page (default 500, max 5000).<br>**Default**: <code>500</code> |
| <code>cursor</code> | <code>str \| None</code> | Opaque pagination cursor: pass `meta.next_cursor` from the previous page unchanged, with the same filters. Omit it for the first page. Keep every other parameter unchanged.<br>**Default**: <code>None</code> |
| <code>x_archive_version0</code> | <code>[XArchiveVersion0OrStr](xarchive0/models/enums/x_archive_version0.py) \| None</code> | Selects the 2026-10 response contract. Send `2026-10-01`; any dated version on or after it selects the same shapes. Without the header every response keeps its existing shape. With it:<br><br>- The data quality routes, `/v1/status/coverage` and `/v1/symbols` answer the standard `{success, data, meta}` envelope.<br>- Record times that are integer milliseconds by default become RFC 3339 UTC strings with millisecond precision, and the integer moves to a `*_ms` field: L4 resting-order `timestamp` (`timestamp_ms`), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood Chain liquidations and liquidation volume. Levels and trigger-levels `snapshot_ts` become RFC 3339 with `snapshot_ts_ms`.<br>- Error bodies carry the contract `error_code` names: `invalid_parameter` instead of `invalid_query_params` and `invalid_path_params`, `historical_depth_exceeded` instead of `history_window_exceeded`, and `historical_range_exceeded` instead of `request_range_exceeded`; a malformed cursor that fails to parse answers 400 `invalid_cursor` instead of `invalid_query_params`. With `0xArchive-Version: 2026-10-01`, malformed cursors on trades, liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 `invalid_cursor`. Without the header, the first six route families treat a malformed cursor as no cursor and return the first page; order flow answers 400 `invalid_query_params`. Malformed trade time inputs answer 400 `invalid_time_range` with the header and 400 `invalid_query_params` without it.<br><br>The response echoes the selected version in its own `0xArchive-Version` header.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponsePositionArray](xarchive0/models/api_response_position_array.py)</code> -- Get HIP-3 wallet position history

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHip3WalletPositionsHistoryErrorBody](xarchive0/errors/get_hip3_wallet_positions_history_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 429, 503 | <code>[ErrorResponse](xarchive0/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Hip3BuilderPerpsTrades

> Source: [Hip3BuilderPerpsTrades](xarchive0/apis/hip3_builder_perps_trades.py)

<details>
<summary><code>def get_hip3_recent_trades(symbol: str, *, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None) -> ApiResponseTradeArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get the most recent trades for a HIP-3 Builder Perps coin, ordered by timestamp descending. Coverage is symbol-specific; inspect `/v1/symbols` `coverage_by_type.trades` before relying on availability.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hip3_builder_perps_trades.get_hip3_recent_trades("km:US500")
    # TODO: Handle 'response' of type ApiResponseTradeArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip3RecentTradesErrorBody
```

**Async**

```python
try:
    response = await async_client.hip3_builder_perps_trades.get_hip3_recent_trades("km:US500")
    # TODO: Handle 'response' of type ApiResponseTradeArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip3RecentTradesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Trading pair symbol (e.g., km:US500, xyz:XYZ100). HIP-3 symbols are case-sensitive. |
| <code>limit</code> | <code>int \| None</code> | Number of trades to return (default: 100, max: 1000)<br>**Default**: <code>100</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseTradeArray](xarchive0/models/api_response_trade_array.py)</code> -- List of recent trades

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHip3RecentTradesErrorBody](xarchive0/errors/get_hip3_recent_trades_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_hip3_trades(symbol: str, *, start: int | None = None, end: int | None = None, cursor: str | None = None, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None) -> ApiResponseTradeArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get historical trades (fills) for a HIP-3 Builder Perps coin within a time range. Coverage is symbol-specific; inspect `/v1/symbols` `coverage_by_type.trades` before choosing a time range.

**Pagination:** Use the `cursor` parameter with the value from the previous response's `next_cursor` for efficient pagination.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hip3_builder_perps_trades.get_hip3_trades("km:US500")
    # TODO: Handle 'response' of type ApiResponseTradeArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip3TradesErrorBody
```

**Async**

```python
try:
    response = await async_client.hip3_builder_perps_trades.get_hip3_trades("km:US500")
    # TODO: Handle 'response' of type ApiResponseTradeArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip3TradesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Trading pair symbol (e.g., km:US500, xyz:XYZ100). HIP-3 symbols are case-sensitive. |
| <code>start</code> | <code>int \| None</code> | Start timestamp in Unix milliseconds. Defaults to 24h ago.<br>**Default**: <code>None</code> |
| <code>end</code> | <code>int \| None</code> | End timestamp in Unix milliseconds. Defaults to now.<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>str \| None</code> | Cursor for pagination<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of results (default: 100, max: 1000)<br>**Default**: <code>100</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseTradeArray](xarchive0/models/api_response_trade_array.py)</code> -- List of trades with cursor for next page

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHip3TradesErrorBody](xarchive0/errors/get_hip3_trades_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Hip3BuilderPerpsWallets

> Source: [Hip3BuilderPerpsWallets](xarchive0/apis/hip3_builder_perps_wallets.py)

<details>
<summary><code>def classify_hip3_wallets(*, min_orders: int | None = 100, min_volume_usd: float | None = 0.0, sort: SortOrStr | None = Sort.TOTAL_ORDERS, order: OrderOrStr | None = Order.DESC, limit: int | None = 100, offset: int | None = 0, uses_twap: bool | None = None, uses_priority_gas: bool | None = None, min_cancel_rate: float | None = None, max_cancel_rate: float | None = None, date: Date | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseWalletClassifyData</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Return precomputed daily behavioral metrics for active HIP-3 wallets with filtering, sorting, and pagination. Explicit endpoint cost is 10 credits per request, with row-based metering applied to returned wallet count where enabled.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hip3_builder_perps_wallets.classify_hip3_wallets(date=date(2026, 6, 16))
    # TODO: Handle 'response' of type ApiResponseWalletClassifyData
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ClassifyHip3WalletsErrorBody
```

**Async**

```python
try:
    response = await async_client.hip3_builder_perps_wallets.classify_hip3_wallets(date=date(2026, 6, 16))
    # TODO: Handle 'response' of type ApiResponseWalletClassifyData
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ClassifyHip3WalletsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>min_orders</code> | <code>int \| None</code> | Minimum order count. Default 100.<br>**Default**: <code>100</code> |
| <code>min_volume_usd</code> | <code>float \| None</code> | Minimum fill volume in USD.<br>**Default**: <code>0.0</code> |
| <code>sort</code> | <code>[SortOrStr](xarchive0/models/enums/sort.py) \| None</code> | Metric to sort by.<br>**Default**: <code>Sort.TOTAL_ORDERS</code> |
| <code>order</code> | <code>[OrderOrStr](xarchive0/models/enums/order.py) \| None</code> | Sort order.<br>**Default**: <code>Order.DESC</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum wallets to return (default: 100, max: 1000).<br>**Default**: <code>100</code> |
| <code>offset</code> | <code>int \| None</code> | Pagination offset. Capped at 100000.<br>**Default**: <code>0</code> |
| <code>uses_twap</code> | <code>bool \| None</code> | Filter wallets by TWAP usage.<br>**Default**: <code>None</code> |
| <code>uses_priority_gas</code> | <code>bool \| None</code> | Filter wallets by priority-gas usage.<br>**Default**: <code>None</code> |
| <code>min_cancel_rate</code> | <code>float \| None</code> | Minimum cancel rate, from 0.0 to 1.0.<br>**Default**: <code>None</code> |
| <code>max_cancel_rate</code> | <code>float \| None</code> | Maximum cancel rate, from 0.0 to 1.0.<br>**Default**: <code>None</code> |
| <code>date</code> | <code>Date \| None</code> | Daily snapshot date (YYYY-MM-DD). Defaults to yesterday.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseWalletClassifyData](xarchive0/models/api_response_wallet_classify_data.py)</code> -- HIP-3 wallet classification results

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[ClassifyHip3WalletsErrorBody](xarchive0/errors/classify_hip3_wallets_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Hip4OutcomesCandles

> Source: [Hip4OutcomesCandles](xarchive0/apis/hip4_outcomes_candles.py)

<details>
<summary><code>def get_hip4_candles(symbol: str, *, start: int | None = None, end: int | None = None, interval: Interval0XArchiveHip3BuilderPerpsCandlesApiOrStr | None = Interval0XArchiveHip3BuilderPerpsCandlesApi._1H, cursor: str | None = None, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None) -> ApiResponseCandleArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Historical OHLCV candle data for a HIP-4 outcome side, aggregated from archived HIP-4 trade data. Coverage begins 2026-05-02 (HIP-4 mainnet launch).

**Note on HIP-4 prices:** HIP-4 prices are implied probabilities (0..1), not USD. `quote_volume` is denominated in USDH (the collateral). The OHLCV shape is identical to perp candles so SDKs work unchanged.

**Available Intervals:** 1m, 5m, 15m, 30m, 1h, 4h, 1d, 1w

**Pagination:** Use the `cursor` parameter with the value from the previous response's `next_cursor`.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hip4_outcomes_candles.get_hip4_candles("0")
    # TODO: Handle 'response' of type ApiResponseCandleArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip4CandlesErrorBody
```

**Async**

```python
try:
    response = await async_client.hip4_outcomes_candles.get_hip4_candles("0")
    # TODO: Handle 'response' of type ApiResponseCandleArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip4CandlesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | HIP-4 coin id (numeric `0`, `1`, `10`, `11`, ...) where id = `10*outcome_id + side`. The `#`-prefixed form (`#0`, `#10`) is also accepted. |
| <code>start</code> | <code>int \| None</code> | Start timestamp in Unix milliseconds. Defaults to 24h ago.<br>**Default**: <code>None</code> |
| <code>end</code> | <code>int \| None</code> | End timestamp in Unix milliseconds. Defaults to now.<br>**Default**: <code>None</code> |
| <code>interval</code> | <code>[Interval0XArchiveHip3BuilderPerpsCandlesApiOrStr](xarchive0/models/enums/interval0_x_archive_hip3_builder_perps_candles_api.py) \| None</code> | Candle interval (default: 1h)<br>**Default**: <code>Interval0XArchiveHip3BuilderPerpsCandlesApi._1H</code> |
| <code>cursor</code> | <code>str \| None</code> | Cursor for pagination (use the value from previous response's `next_cursor`)<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of results (default: 100, max: 1000)<br>**Default**: <code>100</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseCandleArray](xarchive0/models/api_response_candle_array.py)</code> -- List of OHLCV candles with cursor for next page

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHip4CandlesErrorBody](xarchive0/errors/get_hip4_candles_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Hip4OutcomesConvenience

> Source: [Hip4OutcomesConvenience](xarchive0/apis/hip4_outcomes_convenience.py)

<details>
<summary><code>def get_hip4_freshness(symbol: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResponseCoinFreshness</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Check when HIP-4 order book, trade, and outcome-side open-interest data was last updated. The shared freshness envelope can describe funding and liquidations for other families; those buckets are omitted for HIP-4 because HIP-4 has no funding dataset or liquidation endpoint.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hip4_outcomes_convenience.get_hip4_freshness("0")
    # TODO: Handle 'response' of type ApiResponseCoinFreshness
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip4FreshnessErrorBody
```

**Async**

```python
try:
    response = await async_client.hip4_outcomes_convenience.get_hip4_freshness("0")
    # TODO: Handle 'response' of type ApiResponseCoinFreshness
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip4FreshnessErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | HIP-4 coin id (e.g., `0` for outcome 0 Yes side, `1` for No side). The `#`-prefixed form (`#0`, `#1`) is also accepted. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseCoinFreshness](xarchive0/models/api_response_coin_freshness.py)</code> -- Data freshness for the coin

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHip4FreshnessErrorBody](xarchive0/errors/get_hip4_freshness_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_hip4_price_history(symbol: str, *, start: int | None = None, end: int | None = None, interval: IntervalOrStr | None = None, limit: int | None = 100, cursor: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponsePriceSnapshotArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get mark/mid price history for a HIP-4 outcome side. Lightweight projection of open interest data. Note: `mark_price` for HIP-4 outcomes is an implied probability in [0,1], not a USD price; same field name as perps because Hyperliquid upstream uses `markPx` for both. `oracle_price` is omitted for HIP-4 (outcomes have no oracle feed).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hip4_outcomes_convenience.get_hip4_price_history("0")
    # TODO: Handle 'response' of type ApiResponsePriceSnapshotArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip4PriceHistoryErrorBody
```

**Async**

```python
try:
    response = await async_client.hip4_outcomes_convenience.get_hip4_price_history("0")
    # TODO: Handle 'response' of type ApiResponsePriceSnapshotArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip4PriceHistoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | HIP-4 coin id (e.g., `0` for outcome 0 Yes side, `1` for No side). The `#`-prefixed form (`#0`, `#1`) is also accepted. |
| <code>start</code> | <code>int \| None</code> | Start timestamp in milliseconds<br>**Default**: <code>None</code> |
| <code>end</code> | <code>int \| None</code> | End timestamp in milliseconds<br>**Default**: <code>None</code> |
| <code>interval</code> | <code>[IntervalOrStr](xarchive0/models/enums/interval.py) \| None</code> | Aggregation interval<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of results (default: 100, max: 1000)<br>**Default**: <code>100</code> |
| <code>cursor</code> | <code>str \| None</code> | Cursor for pagination<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponsePriceSnapshotArray](xarchive0/models/api_response_price_snapshot_array.py)</code> -- Price history data

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHip4PriceHistoryErrorBody](xarchive0/errors/get_hip4_price_history_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_hip4_summary(symbol: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResponseCoinSummary</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a combined market summary for a HIP-4 outcome side: latest mark price (implied probability in [0,1] for HIP-4, NOT USD), mid price, outcome-side open interest, and 24h volume. The shared summary schema retains optional funding, premium, oracle-price, and liquidation fields for compatibility across venue families; those fields are omitted for HIP-4 because they are not applicable. HIP-4 has no funding dataset or liquidation endpoint.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hip4_outcomes_convenience.get_hip4_summary("0")
    # TODO: Handle 'response' of type ApiResponseCoinSummary
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip4SummaryErrorBody
```

**Async**

```python
try:
    response = await async_client.hip4_outcomes_convenience.get_hip4_summary("0")
    # TODO: Handle 'response' of type ApiResponseCoinSummary
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip4SummaryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | HIP-4 coin id (e.g., `0` for outcome 0 Yes side, `1` for No side). The `#`-prefixed form (`#0`, `#1`) is also accepted. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseCoinSummary](xarchive0/models/api_response_coin_summary.py)</code> -- Market summary for the coin

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHip4SummaryErrorBody](xarchive0/errors/get_hip4_summary_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Hip4OutcomesInstruments

> Source: [Hip4OutcomesInstruments](xarchive0/apis/hip4_outcomes_instruments.py)

<details>
<summary><code>def get_hip4_instrument(symbol: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResponseHip4Outcome</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a single HIP-4 per-side instrument by coin id (e.g., `0`, `1`). The `#`-prefixed form (`#0`, `#1`) is also accepted.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hip4_outcomes_instruments.get_hip4_instrument("0")
    # TODO: Handle 'response' of type ApiResponseHip4Outcome
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip4InstrumentErrorBody
```

**Async**

```python
try:
    response = await async_client.hip4_outcomes_instruments.get_hip4_instrument("0")
    # TODO: Handle 'response' of type ApiResponseHip4Outcome
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip4InstrumentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | HIP-4 coin id (e.g., `0` for outcome 0 Yes side, `1` for No side). The `#`-prefixed form (`#0`, `#1`) is also accepted. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseHip4Outcome](xarchive0/models/api_response_hip4_outcome.py)</code> -- HIP-4 instrument detail

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHip4InstrumentErrorBody](xarchive0/errors/get_hip4_instrument_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 404, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_hip4_instruments(*, request_options: RequestOptionsOrDict | None = None) -> ApiResponseHip4OutcomeArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List all HIP-4 outcome-market per-side instruments (one row per `#N` coin). Each outcome has two sides: side 0 (Yes) and side 1 (No). Coins are `#`-prefixed.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hip4_outcomes_instruments.list_hip4_instruments()
    # TODO: Handle 'response' of type ApiResponseHip4OutcomeArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListHip4InstrumentsErrorBody
```

**Async**

```python
try:
    response = await async_client.hip4_outcomes_instruments.list_hip4_instruments()
    # TODO: Handle 'response' of type ApiResponseHip4OutcomeArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListHip4InstrumentsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseHip4OutcomeArray](xarchive0/models/api_response_hip4_outcome_array.py)</code> -- List of HIP-4 per-side instruments

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[ListHip4InstrumentsErrorBody](xarchive0/errors/list_hip4_instruments_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Hip4OutcomesOpenInterest

> Source: [Hip4OutcomesOpenInterest](xarchive0/apis/hip4_outcomes_open_interest.py)

<details>
<summary><code>def get_current_hip4_open_interest(symbol: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResponseHip4OpenInterest</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get the latest per-side open interest value for a HIP-4 outcome side. Mirrors HIP-3 OI shape plus `outcome_id` and `side` fields. Note: `mark_price` for HIP-4 outcomes is an implied probability in [0,1], not a USD price; same field name as perps because Hyperliquid upstream uses `markPx` for both.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hip4_outcomes_open_interest.get_current_hip4_open_interest("0")
    # TODO: Handle 'response' of type ApiResponseHip4OpenInterest
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCurrentHip4OpenInterestErrorBody
```

**Async**

```python
try:
    response = await async_client.hip4_outcomes_open_interest.get_current_hip4_open_interest("0")
    # TODO: Handle 'response' of type ApiResponseHip4OpenInterest
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCurrentHip4OpenInterestErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | HIP-4 coin id (e.g., `0` for outcome 0 Yes side, `1` for No side). The `#`-prefixed form (`#0`, `#1`) is also accepted. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseHip4OpenInterest](xarchive0/models/api_response_hip4_open_interest.py)</code> -- Current open interest

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetCurrentHip4OpenInterestErrorBody](xarchive0/errors/get_current_hip4_open_interest_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 404, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_hip4_open_interest(symbol: str, *, start: int | None = None, end: int | None = None, cursor: int | None = None, limit: int | None = 100, interval: IntervalOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseHip4OpenInterestArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get historical per-side open interest data for a HIP-4 outcome side. Mirrors HIP-3 OI shape plus `outcome_id` and `side` fields. Display/paired/parity aggregates (sum across both sides, paired-set supply, side-supply parity check) live on `/outcomes/{outcome_id}.aggregated_oi`, NOT on this endpoint. Note: `mark_price` for HIP-4 outcomes is an implied probability in [0,1], not a USD price; same field name as perps because Hyperliquid upstream uses `markPx` for both. Data available from May 2026.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hip4_outcomes_open_interest.get_hip4_open_interest("0")
    # TODO: Handle 'response' of type ApiResponseHip4OpenInterestArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip4OpenInterestErrorBody
```

**Async**

```python
try:
    response = await async_client.hip4_outcomes_open_interest.get_hip4_open_interest("0")
    # TODO: Handle 'response' of type ApiResponseHip4OpenInterestArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip4OpenInterestErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | HIP-4 coin id (e.g., `0` for outcome 0 Yes side, `1` for No side). The `#`-prefixed form (`#0`, `#1`) is also accepted. |
| <code>start</code> | <code>int \| None</code> | Start timestamp in Unix milliseconds. Defaults to 24h ago.<br>**Default**: <code>None</code> |
| <code>end</code> | <code>int \| None</code> | End timestamp in Unix milliseconds. Defaults to now.<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>int \| None</code> | Cursor for pagination<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of results (default: 100, max: 1000)<br>**Default**: <code>100</code> |
| <code>interval</code> | <code>[IntervalOrStr](xarchive0/models/enums/interval.py) \| None</code> | Aggregation interval. When omitted, returns raw ~10 sec outcome-side open-interest updates.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseHip4OpenInterestArray](xarchive0/models/api_response_hip4_open_interest_array.py)</code> -- Open interest data

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHip4OpenInterestErrorBody](xarchive0/errors/get_hip4_open_interest_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Hip4OutcomesOrderBook

> Source: [Hip4OutcomesOrderBook](xarchive0/apis/hip4_outcomes_order_book.py)

<details>
<summary><code>def get_hip4_l4_diffs(symbol: str, *, start: int | None = None, end: int | None = None, cursor: str | None = None, limit: int | None = 1000, request_options: RequestOptionsOrDict | None = None) -> V1HyperliquidHip4OrderbookL4DiffsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get per-order diff events for the HIP-4 L4 orderbook. Each diff represents an individual order placement, modification, fill, or cancellation. Diff items may include an optional insert_before field (order ID or null): for a new ALO order granted queue priority, it names the resting order this one is inserted ahead of within its price level. null or absent means tail append. Present on data from 2026-07-21 onward.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hip4_outcomes_order_book.get_hip4_l4_diffs("0", start=1777680000000, end=1777766400000)
    # TODO: Handle 'response' of type V1HyperliquidHip4OrderbookL4DiffsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip4L4DiffsErrorBody
```

**Async**

```python
try:
    response = await async_client.hip4_outcomes_order_book.get_hip4_l4_diffs(
        "0", start=1777680000000, end=1777766400000
    )
    # TODO: Handle 'response' of type V1HyperliquidHip4OrderbookL4DiffsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip4L4DiffsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | HIP-4 coin id (e.g., `0` for outcome 0 Yes side, `1` for No side). The `#`-prefixed form (`#0`, `#1`) is also accepted. |
| <code>start</code> | <code>int \| None</code> | Start of the requested window as a Unix timestamp in milliseconds. ISO 8601 strings are rejected.<br>**Default**: <code>None</code> |
| <code>end</code> | <code>int \| None</code> | End of the requested window as a Unix timestamp in milliseconds. ISO 8601 strings are rejected.<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>str \| None</code> | Cursor for pagination (use the value from previous response's `next_cursor`)<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of results (default: 1000, max: 10000)<br>**Default**: <code>1000</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[V1HyperliquidHip4OrderbookL4DiffsResponse](xarchive0/models/v1_hyperliquid_hip4_orderbook_l4_diffs_response.py)</code> -- L4 orderbook diff events

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHip4L4DiffsErrorBody](xarchive0/errors/get_hip4_l4_diffs_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_hip4_l4_history(symbol: str, *, start: int | None = None, end: int | None = None, cursor: int | None = None, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None) -> ApiResponseL4OrderBookArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get historical L4 orderbook checkpoint list for a HIP-4 outcome side. Each checkpoint is a full L4 snapshot that can be used as a starting point for replay. The `limit` parameter defaults to 100 and is capped at 1000. Within each price level, bids and asks are ordered by true queue priority (ALO priority insertions included), not by placement time. Depth truncation is by order count, so the orders at a depth cut can differ from responses served before 2026-07-21.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hip4_outcomes_order_book.get_hip4_l4_history("0", start=1777680000000, end=1777766400000)
    # TODO: Handle 'response' of type ApiResponseL4OrderBookArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip4L4HistoryErrorBody
```

**Async**

```python
try:
    response = await async_client.hip4_outcomes_order_book.get_hip4_l4_history(
        "0", start=1777680000000, end=1777766400000
    )
    # TODO: Handle 'response' of type ApiResponseL4OrderBookArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip4L4HistoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | HIP-4 coin id (e.g., `0` for outcome 0 Yes side, `1` for No side). The `#`-prefixed form (`#0`, `#1`) is also accepted. |
| <code>start</code> | <code>int \| None</code> | Start of the requested window as a Unix timestamp in milliseconds. ISO 8601 strings are rejected.<br>**Default**: <code>None</code> |
| <code>end</code> | <code>int \| None</code> | End of the requested window as a Unix timestamp in milliseconds. ISO 8601 strings are rejected.<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>int \| None</code> | Timestamp cursor in Unix milliseconds from the previous response metadata.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of results (default: 100, max: 1000)<br>**Default**: <code>100</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseL4OrderBookArray](xarchive0/models/api_response_l4_order_book_array.py)</code> -- Typed L4 orderbook checkpoint array

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHip4L4HistoryErrorBody](xarchive0/errors/get_hip4_l4_history_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_hip4_l4_orderbook(symbol: str, *, timestamp: int | None = None, depth: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseL4OrderBook</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get the full L4 (individual order-level) orderbook reconstruction for a HIP-4 outcome side. Returns the latest snapshot if no timestamp is provided. Within each price level, bids and asks are ordered by true queue priority (ALO priority insertions included), not by placement time. Depth truncation is by order count, so the orders at a depth cut can differ from responses served before 2026-07-21.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hip4_outcomes_order_book.get_hip4_l4_orderbook("0", timestamp=1777680000000, depth=20)
    # TODO: Handle 'response' of type ApiResponseL4OrderBook
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip4L4OrderbookErrorBody
```

**Async**

```python
try:
    response = await async_client.hip4_outcomes_order_book.get_hip4_l4_orderbook("0", timestamp=1777680000000, depth=20)
    # TODO: Handle 'response' of type ApiResponseL4OrderBook
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip4L4OrderbookErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | HIP-4 coin id (e.g., `0` for outcome 0 Yes side, `1` for No side). The `#`-prefixed form (`#0`, `#1`) is also accepted. |
| <code>timestamp</code> | <code>int \| None</code> | Unix timestamp in milliseconds for the HIP-4 snapshot. If omitted, returns the latest snapshot. ISO 8601 strings are rejected.<br>**Default**: <code>None</code> |
| <code>depth</code> | <code>int \| None</code> | Maximum number of resting orders retained per side for this HIP-4 L4 snapshot. Omit for the full stored depth.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseL4OrderBook](xarchive0/models/api_response_l4_order_book.py)</code> -- Typed L4 orderbook snapshot

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHip4L4OrderbookErrorBody](xarchive0/errors/get_hip4_l4_orderbook_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_hip4_orderbook(symbol: str, *, timestamp: int | None = None, depth: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseOrderBook</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get the latest L2 order book snapshot for a HIP-4 outcome side, or at a specific timestamp. Returns L2 depth with price, size, and order count at each level. Data available from May 2026.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hip4_outcomes_order_book.get_hip4_orderbook("0", depth=20)
    # TODO: Handle 'response' of type ApiResponseOrderBook
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip4OrderbookErrorBody
```

**Async**

```python
try:
    response = await async_client.hip4_outcomes_order_book.get_hip4_orderbook("0", depth=20)
    # TODO: Handle 'response' of type ApiResponseOrderBook
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip4OrderbookErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | HIP-4 coin id (e.g., `0` for outcome 0 Yes side, `1` for No side). The `#`-prefixed form (`#0`, `#1`) is also accepted. |
| <code>timestamp</code> | <code>int \| None</code> | Unix timestamp in milliseconds. If not provided, returns latest snapshot.<br>**Default**: <code>None</code> |
| <code>depth</code> | <code>int \| None</code> | Requested price levels per side. The HIP-4 native L2 route is capped at 20 levels per side.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseOrderBook](xarchive0/models/api_response_order_book.py)</code> -- Order book snapshot

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHip4OrderbookErrorBody](xarchive0/errors/get_hip4_orderbook_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 404, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_hip4_orderbook_history(symbol: str, *, start: int | None = None, end: int | None = None, cursor: int | None = None, limit: int | None = 100, depth: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseOrderBookArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get historical L2 order book snapshots within a time range with cursor pagination. Data available from May 2026.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hip4_outcomes_order_book.get_hip4_orderbook_history("0")
    # TODO: Handle 'response' of type ApiResponseOrderBookArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip4OrderbookHistoryErrorBody
```

**Async**

```python
try:
    response = await async_client.hip4_outcomes_order_book.get_hip4_orderbook_history("0")
    # TODO: Handle 'response' of type ApiResponseOrderBookArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip4OrderbookHistoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | HIP-4 coin id (e.g., `0` for outcome 0 Yes side, `1` for No side). The `#`-prefixed form (`#0`, `#1`) is also accepted. |
| <code>start</code> | <code>int \| None</code> | Start timestamp in Unix milliseconds. Defaults to 24h ago.<br>**Default**: <code>None</code> |
| <code>end</code> | <code>int \| None</code> | End timestamp in Unix milliseconds. Defaults to now.<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>int \| None</code> | Cursor for pagination<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of results (default: 100, max: 1000)<br>**Default**: <code>100</code> |
| <code>depth</code> | <code>int \| None</code> | Requested price levels per side. The HIP-4 native L2 route is capped at 20 levels per side.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseOrderBookArray](xarchive0/models/api_response_order_book_array.py)</code> -- List of order book snapshots

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHip4OrderbookHistoryErrorBody](xarchive0/errors/get_hip4_orderbook_history_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Hip4OutcomesOrders

> Source: [Hip4OutcomesOrders](xarchive0/apis/hip4_outcomes_orders.py)

<details>
<summary><code>def get_hip4_order_flow(symbol: str, *, start: int | None = None, end: int | None = None, cursor: str | None = None, limit: int | None = 1000, granularity: GranularityOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> V1HyperliquidHip4OrdersFlowResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get per-minute order flow aggregation for a HIP-4 outcome side. Shows order placement and cancellation rates over time.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hip4_outcomes_orders.get_hip4_order_flow("0", start=1767225600000, end=1767225600000)
    # TODO: Handle 'response' of type V1HyperliquidHip4OrdersFlowResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip4OrderFlowErrorBody
```

**Async**

```python
try:
    response = await async_client.hip4_outcomes_orders.get_hip4_order_flow("0", start=1767225600000, end=1767225600000)
    # TODO: Handle 'response' of type V1HyperliquidHip4OrdersFlowResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip4OrderFlowErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | HIP-4 coin id (e.g., `0` for outcome 0 Yes side, `1` for No side). The `#`-prefixed form (`#0`, `#1`) is also accepted. |
| <code>start</code> | <code>int \| None</code> | Start timestamp, Unix milliseconds (e.g. 1767225600000)<br>**Default**: <code>None</code> |
| <code>end</code> | <code>int \| None</code> | End timestamp, Unix milliseconds (e.g. 1767225600000)<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>str \| None</code> | Cursor for pagination (use the value from previous response's `next_cursor`)<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of results (default: 1000, max: 10000)<br>**Default**: <code>1000</code> |
| <code>granularity</code> | <code>[GranularityOrStr](xarchive0/models/enums/granularity.py) \| None</code> | Aggregation granularity<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[V1HyperliquidHip4OrdersFlowResponse](xarchive0/models/v1_hyperliquid_hip4_orders_flow_response.py)</code> -- Order flow aggregation data

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHip4OrderFlowErrorBody](xarchive0/errors/get_hip4_order_flow_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_hip4_order_history(symbol: str, *, start: int | None = None, end: int | None = None, cursor: str | None = None, limit: int | None = 1000, status: Status0XArchiveHip3BuilderPerpsOrdersApiOrStr | None = None, order_type: OrderTypeOrStr | None = None, triggered: bool | None = None, user: str | None = None, request_options: RequestOptionsOrDict | None = None) -> V1HyperliquidHip4OrdersHistoryResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get order lifecycle events for a HIP-4 outcome side. Includes order placements, modifications, fills, cancellations, and triggers.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hip4_outcomes_orders.get_hip4_order_history("0", start=1767225600000, end=1767225600000)
    # TODO: Handle 'response' of type V1HyperliquidHip4OrdersHistoryResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip4OrderHistoryErrorBody
```

**Async**

```python
try:
    response = await async_client.hip4_outcomes_orders.get_hip4_order_history(
        "0", start=1767225600000, end=1767225600000
    )
    # TODO: Handle 'response' of type V1HyperliquidHip4OrdersHistoryResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip4OrderHistoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | HIP-4 coin id (e.g., `0` for outcome 0 Yes side, `1` for No side). The `#`-prefixed form (`#0`, `#1`) is also accepted. |
| <code>start</code> | <code>int \| None</code> | Start timestamp, Unix milliseconds (e.g. 1767225600000)<br>**Default**: <code>None</code> |
| <code>end</code> | <code>int \| None</code> | End timestamp, Unix milliseconds (e.g. 1767225600000)<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>str \| None</code> | Cursor for pagination (use the value from previous response's `next_cursor`)<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of results (default: 1000, max: 10000)<br>**Default**: <code>1000</code> |
| <code>status</code> | <code>[Status0XArchiveHip3BuilderPerpsOrdersApiOrStr](xarchive0/models/enums/status0_x_archive_hip3_builder_perps_orders_api.py) \| None</code> | Filter by order status<br>**Default**: <code>None</code> |
| <code>order_type</code> | <code>[OrderTypeOrStr](xarchive0/models/enums/order_type.py) \| None</code> | Filter by order type<br>**Default**: <code>None</code> |
| <code>triggered</code> | <code>bool \| None</code> | Filter by whether order was triggered<br>**Default**: <code>None</code> |
| <code>user</code> | <code>str \| None</code> | Filter by user wallet address<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[V1HyperliquidHip4OrdersHistoryResponse](xarchive0/models/v1_hyperliquid_hip4_orders_history_response.py)</code> -- Order lifecycle events

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHip4OrderHistoryErrorBody](xarchive0/errors/get_hip4_order_history_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_hip4_tpsl(symbol: str, *, start: int | None = None, end: int | None = None, cursor: str | None = None, limit: int | None = 1000, user: str | None = None, request_options: RequestOptionsOrDict | None = None) -> V1HyperliquidHip4OrdersTpslResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get take-profit and stop-loss order events for a HIP-4 outcome side. Shows TP/SL placements, triggers, and cancellations.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hip4_outcomes_orders.get_hip4_tpsl("0", start=1767225600000, end=1767225600000)
    # TODO: Handle 'response' of type V1HyperliquidHip4OrdersTpslResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip4TpslErrorBody
```

**Async**

```python
try:
    response = await async_client.hip4_outcomes_orders.get_hip4_tpsl("0", start=1767225600000, end=1767225600000)
    # TODO: Handle 'response' of type V1HyperliquidHip4OrdersTpslResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip4TpslErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | HIP-4 coin id (e.g., `0` for outcome 0 Yes side, `1` for No side). The `#`-prefixed form (`#0`, `#1`) is also accepted. |
| <code>start</code> | <code>int \| None</code> | Start timestamp, Unix milliseconds (e.g. 1767225600000)<br>**Default**: <code>None</code> |
| <code>end</code> | <code>int \| None</code> | End timestamp, Unix milliseconds (e.g. 1767225600000)<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>str \| None</code> | Cursor for pagination (use the value from previous response's `next_cursor`)<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of results (default: 1000, max: 10000)<br>**Default**: <code>1000</code> |
| <code>user</code> | <code>str \| None</code> | Filter by user wallet address<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[V1HyperliquidHip4OrdersTpslResponse](xarchive0/models/v1_hyperliquid_hip4_orders_tpsl_response.py)</code> -- TP/SL order events

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHip4TpslErrorBody](xarchive0/errors/get_hip4_tpsl_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Hip4OutcomesOutcomes

> Source: [Hip4OutcomesOutcomes](xarchive0/apis/hip4_outcomes_outcomes.py)

<details>
<summary><code>def get_hip4_outcome(outcome_id: int, *, request_options: RequestOptionsOrDict | None = None) -> ApiResponseHip4OutcomeAggregate</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a single HIP-4 outcome by `outcome_id`. Response uses `Hip4OutcomeAggregate` WITH `aggregated_oi` populated: latest both-sides OI snapshot including `outcome_display_open_interest_contracts` (sum of side0 + side1), `paired_set_supply_contracts` (paired-set notional), and `side_supply_parity` (whether side0 == side1 within tolerance). Currency is always `USDH`. Data available from May 2026.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hip4_outcomes_outcomes.get_hip4_outcome(0)
    # TODO: Handle 'response' of type ApiResponseHip4OutcomeAggregate
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip4OutcomeErrorBody
```

**Async**

```python
try:
    response = await async_client.hip4_outcomes_outcomes.get_hip4_outcome(0)
    # TODO: Handle 'response' of type ApiResponseHip4OutcomeAggregate
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip4OutcomeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>outcome_id</code> | <code>int</code> | Numeric outcome ID (integer >= 0). Each outcome has two sides: side 0 (Yes) and side 1 (No). |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseHip4OutcomeAggregate](xarchive0/models/api_response_hip4_outcome_aggregate.py)</code> -- HIP-4 outcome detail (with `aggregated_oi`)

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHip4OutcomeErrorBody](xarchive0/errors/get_hip4_outcome_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 404, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_hip4_outcome_by_slug(slug: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResponseHip4OutcomeAggregate</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Look up a HIP-4 outcome aggregate by synthesized outcome slug or side slug, for example `btc-above-78213-may-04-0600` or `btc-above-78213-yes-may-04-0600`. Returns the same aggregate shape as `/outcomes/{outcome_id}` with `aggregated_oi` populated when available.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hip4_outcomes_outcomes.get_hip4_outcome_by_slug("btc-above-78213-may-04-0600")
    # TODO: Handle 'response' of type ApiResponseHip4OutcomeAggregate
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip4OutcomeBySlugErrorBody
```

**Async**

```python
try:
    response = await async_client.hip4_outcomes_outcomes.get_hip4_outcome_by_slug("btc-above-78213-may-04-0600")
    # TODO: Handle 'response' of type ApiResponseHip4OutcomeAggregate
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip4OutcomeBySlugErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>slug</code> | <code>str</code> | HIP-4 outcome or side slug. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseHip4OutcomeAggregate](xarchive0/models/api_response_hip4_outcome_aggregate.py)</code> -- HIP-4 outcome aggregate

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHip4OutcomeBySlugErrorBody](xarchive0/errors/get_hip4_outcome_by_slug_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_hip4_outcomes(*, is_settled: bool | None = None, cursor: str | None = None, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None) -> ApiResponseHip4OutcomeAggregateArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List HIP-4 outcome markets (one row per outcome, both sides combined). Optional `is_settled` filter. Cursor pagination. Response uses `Hip4OutcomeAggregate` and OMITS the `aggregated_oi` field. Use `/outcomes/{outcome_id}` to fetch a single outcome with `aggregated_oi` populated. Data available from May 2026.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hip4_outcomes_outcomes.list_hip4_outcomes()
    # TODO: Handle 'response' of type ApiResponseHip4OutcomeAggregateArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListHip4OutcomesErrorBody
```

**Async**

```python
try:
    response = await async_client.hip4_outcomes_outcomes.list_hip4_outcomes()
    # TODO: Handle 'response' of type ApiResponseHip4OutcomeAggregateArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListHip4OutcomesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>is_settled</code> | <code>bool \| None</code> | Filter by settlement status. Omit to return both live and settled outcomes.<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>str \| None</code> | Cursor for pagination (use the value from previous response's `next_cursor`)<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of results (default: 100, max: 1000)<br>**Default**: <code>100</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseHip4OutcomeAggregateArray](xarchive0/models/api_response_hip4_outcome_aggregate_array.py)</code> -- List of HIP-4 outcomes (without `aggregated_oi`)

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[ListHip4OutcomesErrorBody](xarchive0/errors/list_hip4_outcomes_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Hip4OutcomesQuestions

> Source: [Hip4OutcomesQuestions](xarchive0/apis/hip4_outcomes_questions.py)

<details>
<summary><code>def get_hip4_question(question_id: int, *, request_options: RequestOptionsOrDict | None = None) -> ApiResponseHip4Question</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get one HIP-4 question grouping by question ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hip4_outcomes_questions.get_hip4_question(0)
    # TODO: Handle 'response' of type ApiResponseHip4Question
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip4QuestionErrorBody
```

**Async**

```python
try:
    response = await async_client.hip4_outcomes_questions.get_hip4_question(0)
    # TODO: Handle 'response' of type ApiResponseHip4Question
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip4QuestionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>question_id</code> | <code>int</code> | Numeric HIP-4 question ID. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseHip4Question](xarchive0/models/api_response_hip4_question.py)</code> -- HIP-4 question

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHip4QuestionErrorBody](xarchive0/errors/get_hip4_question_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_hip4_questions(*, cursor: int | None = None, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None) -> ApiResponseHip4QuestionArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List HIP-4 question groupings. A question groups one or more binary outcome markets. Use cursor pagination for full crawls.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hip4_outcomes_questions.list_hip4_questions()
    # TODO: Handle 'response' of type ApiResponseHip4QuestionArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListHip4QuestionsErrorBody
```

**Async**

```python
try:
    response = await async_client.hip4_outcomes_questions.list_hip4_questions()
    # TODO: Handle 'response' of type ApiResponseHip4QuestionArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListHip4QuestionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>cursor</code> | <code>int \| None</code> | Question ID cursor for pagination.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of results (default: 100, max: 1000)<br>**Default**: <code>100</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseHip4QuestionArray](xarchive0/models/api_response_hip4_question_array.py)</code> -- HIP-4 questions

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[ListHip4QuestionsErrorBody](xarchive0/errors/list_hip4_questions_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Hip4OutcomesTrades

> Source: [Hip4OutcomesTrades](xarchive0/apis/hip4_outcomes_trades.py)

<details>
<summary><code>def get_hip4_recent_trades(symbol: str, *, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None) -> ApiResponseTradeArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get the most recent trades for a HIP-4 outcome side, ordered by timestamp descending. Data available from May 2026.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hip4_outcomes_trades.get_hip4_recent_trades("0")
    # TODO: Handle 'response' of type ApiResponseTradeArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip4RecentTradesErrorBody
```

**Async**

```python
try:
    response = await async_client.hip4_outcomes_trades.get_hip4_recent_trades("0")
    # TODO: Handle 'response' of type ApiResponseTradeArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip4RecentTradesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | HIP-4 coin id (e.g., `0` for outcome 0 Yes side, `1` for No side). The `#`-prefixed form (`#0`, `#1`) is also accepted. |
| <code>limit</code> | <code>int \| None</code> | Number of trades to return (default: 100, max: 1000)<br>**Default**: <code>100</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseTradeArray](xarchive0/models/api_response_trade_array.py)</code> -- List of recent trades

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHip4RecentTradesErrorBody](xarchive0/errors/get_hip4_recent_trades_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_hip4_trades(symbol: str, *, start: int | None = None, end: int | None = None, cursor: str | None = None, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None) -> ApiResponseTradeArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get historical trades (fills) for a HIP-4 outcome side within a time range. Data available from May 2026.

**Pagination:** Use the `cursor` parameter with the value from the previous response's `next_cursor` for efficient pagination.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hip4_outcomes_trades.get_hip4_trades("0")
    # TODO: Handle 'response' of type ApiResponseTradeArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip4TradesErrorBody
```

**Async**

```python
try:
    response = await async_client.hip4_outcomes_trades.get_hip4_trades("0")
    # TODO: Handle 'response' of type ApiResponseTradeArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHip4TradesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | HIP-4 coin id (e.g., `0` for outcome 0 Yes side, `1` for No side). The `#`-prefixed form (`#0`, `#1`) is also accepted. |
| <code>start</code> | <code>int \| None</code> | Start timestamp in Unix milliseconds. Defaults to 24h ago.<br>**Default**: <code>None</code> |
| <code>end</code> | <code>int \| None</code> | End timestamp in Unix milliseconds. Defaults to now.<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>str \| None</code> | Cursor for pagination<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of results (default: 100, max: 1000)<br>**Default**: <code>100</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseTradeArray](xarchive0/models/api_response_trade_array.py)</code> -- List of trades with cursor for next page

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHip4TradesErrorBody](xarchive0/errors/get_hip4_trades_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## HyperliquidBreadth

> Source: [HyperliquidBreadth](xarchive0/apis/hyperliquid_breadth.py)

<details>
<summary><code>def get_breadth_above_vwap(*, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, cursor: str | None = None, limit: int | None = 100, interval: Interval0XArchiveHyperliquidBreadthApiOrStr | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseBreadthSnapshotArray0XArchiveHyperliquidBreadthApi</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get historical aggregate Hyperliquid core perpetual breadth snapshots. Each row reports the percentage of eligible instruments above their current UTC-session VWAP and its auditable counts. Eligibility excludes instruments with no session volume or a last completed candle older than 5 minutes. Coverage reflects per-instrument eligibility at the calculation cutoff. `start` and `end` are Unix timestamps in milliseconds. If omitted, `start` defaults independently to now minus 24 hours and `end` defaults to now; the start default is not derived from a supplied `end`. The optional `interval` downsamples by selecting the last stored snapshot in each bucket; percentages are never averaged because the denominator can vary. The optional `cursor` is an epoch-millisecond timestamp from `meta.next_cursor` and is exclusive. Validated snapshots are stored every minute when the calculation passes its invariants; failed or invalid calculations do not create a row. `calculated_at` is the UTC cutoff used to calculate each validated snapshot, not a source-freshness guarantee. Core history begins 2026-08-24; values before 2026-08-31 13:43 UTC were recomputed from canonical settled candles with a point-in-time registry, not synthesized. `counts.candidates` is the cumulative candidate universe considered at each cutoff, not a fixed inventory and not guaranteed to increase monotonically in historical data.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hyperliquid_breadth.get_breadth_above_vwap(x_archive_version0=XArchiveVersion0._2026_10_01)
    # TODO: Handle 'response' of type ApiResponseBreadthSnapshotArray0XArchiveHyperliquidBreadthApi
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetBreadthAboveVwapErrorBody
```

**Async**

```python
try:
    response = await async_client.hyperliquid_breadth.get_breadth_above_vwap(
        x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseBreadthSnapshotArray0XArchiveHyperliquidBreadthApi
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetBreadthAboveVwapErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>start</code> | <code>[TimeInput](xarchive0/models/unions/time_input.py) \| [TimeInputDict](xarchive0/models/unions/time_input.py) \| None</code> | Start timestamp. Defaults independently to now minus 24 hours; this default is not derived from a supplied `end`. Accepts Unix milliseconds or an RFC 3339 UTC string such as `2026-01-01T00:00:00Z`.<br>**Default**: <code>None</code> |
| <code>end</code> | <code>[TimeInput](xarchive0/models/unions/time_input.py) \| [TimeInputDict](xarchive0/models/unions/time_input.py) \| None</code> | End timestamp. Defaults to now. Accepts Unix milliseconds or an RFC 3339 UTC string such as `2026-01-01T00:00:00Z`.<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>str \| None</code> | Opaque pagination cursor: pass `meta.next_cursor` from the previous page unchanged, with the same filters. Omit it for the first page.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of snapshots (default: 100, max: 1000).<br>**Default**: <code>100</code> |
| <code>interval</code> | <code>[Interval0XArchiveHyperliquidBreadthApiOrStr](xarchive0/models/enums/interval0_x_archive_hyperliquid_breadth_api.py) \| None</code> | Optional aggregation interval. Downsampled intervals select the last stored snapshot in each bucket; percentages are never averaged.<br>**Default**: <code>None</code> |
| <code>x_archive_version0</code> | <code>[XArchiveVersion0OrStr](xarchive0/models/enums/x_archive_version0.py) \| None</code> | Selects the 2026-10 response contract. Send `2026-10-01`; any dated version on or after it selects the same shapes. Without the header every response keeps its existing shape. With it:<br><br>- The data quality routes, `/v1/status/coverage` and `/v1/symbols` answer the standard `{success, data, meta}` envelope.<br>- Record times that are integer milliseconds by default become RFC 3339 UTC strings with millisecond precision, and the integer moves to a `*_ms` field: L4 resting-order `timestamp` (`timestamp_ms`), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood Chain liquidations and liquidation volume. Levels and trigger-levels `snapshot_ts` become RFC 3339 with `snapshot_ts_ms`.<br>- Error bodies carry the contract `error_code` names: `invalid_parameter` instead of `invalid_query_params` and `invalid_path_params`, `historical_depth_exceeded` instead of `history_window_exceeded`, and `historical_range_exceeded` instead of `request_range_exceeded`; a malformed cursor that fails to parse answers 400 `invalid_cursor` instead of `invalid_query_params`. With `0xArchive-Version: 2026-10-01`, malformed cursors on trades, liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 `invalid_cursor`. Without the header, the first six route families treat a malformed cursor as no cursor and return the first page; order flow answers 400 `invalid_query_params`. Malformed trade time inputs answer 400 `invalid_time_range` with the header and 400 `invalid_query_params` without it.<br><br>The response echoes the selected version in its own `0xArchive-Version` header.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseBreadthSnapshotArray0XArchiveHyperliquidBreadthApi](xarchive0/models/api_response_breadth_snapshot_array0_x_archive_hyperliquid_breadth_api.py)</code> -- Historical Hyperliquid breadth snapshots

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetBreadthAboveVwapErrorBody](xarchive0/errors/get_breadth_above_vwap_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429 | <code>[ErrorResponse](xarchive0/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_breadth_above_vwap_current(*, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseBreadthSnapshot0XArchiveHyperliquidBreadthApi</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get the latest validated aggregate percentage of eligible Hyperliquid core perpetual instruments trading above their current UTC-session VWAP. Each instrument contributes one vote; VWAP uses candle quote volume divided by base volume and compares the last completed 1-minute candle close. The session resets at 00:00 UTC. Instruments with no session volume or a last completed candle older than 5 minutes are excluded. Coverage reflects per-instrument eligibility at the calculation cutoff. `value_pct` is null when no instruments are eligible, never 0. Core perpetual responses always return empty `namespaces` maps; this route is aggregate-only and does not expose per-symbol VWAPs. Validated snapshots are stored every minute when the calculation passes its invariants; failed or invalid calculations do not create a row. `calculated_at` is the UTC cutoff used to calculate the validated snapshot, not a source-freshness guarantee. Core history begins 2026-08-24; values before 2026-08-31 13:43 UTC were recomputed from canonical settled candles with a point-in-time registry, not synthesized.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hyperliquid_breadth.get_breadth_above_vwap_current(
        x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseBreadthSnapshot0XArchiveHyperliquidBreadthApi
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetBreadthAboveVwapCurrentErrorBody
```

**Async**

```python
try:
    response = await async_client.hyperliquid_breadth.get_breadth_above_vwap_current(
        x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseBreadthSnapshot0XArchiveHyperliquidBreadthApi
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetBreadthAboveVwapCurrentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_archive_version0</code> | <code>[XArchiveVersion0OrStr](xarchive0/models/enums/x_archive_version0.py) \| None</code> | Selects the 2026-10 response contract. Send `2026-10-01`; any dated version on or after it selects the same shapes. Without the header every response keeps its existing shape. With it:<br><br>- The data quality routes, `/v1/status/coverage` and `/v1/symbols` answer the standard `{success, data, meta}` envelope.<br>- Record times that are integer milliseconds by default become RFC 3339 UTC strings with millisecond precision, and the integer moves to a `*_ms` field: L4 resting-order `timestamp` (`timestamp_ms`), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood Chain liquidations and liquidation volume. Levels and trigger-levels `snapshot_ts` become RFC 3339 with `snapshot_ts_ms`.<br>- Error bodies carry the contract `error_code` names: `invalid_parameter` instead of `invalid_query_params` and `invalid_path_params`, `historical_depth_exceeded` instead of `history_window_exceeded`, and `historical_range_exceeded` instead of `request_range_exceeded`; a malformed cursor that fails to parse answers 400 `invalid_cursor` instead of `invalid_query_params`. With `0xArchive-Version: 2026-10-01`, malformed cursors on trades, liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 `invalid_cursor`. Without the header, the first six route families treat a malformed cursor as no cursor and return the first page; order flow answers 400 `invalid_query_params`. Malformed trade time inputs answer 400 `invalid_time_range` with the header and 400 `invalid_query_params` without it.<br><br>The response echoes the selected version in its own `0xArchive-Version` header.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseBreadthSnapshot0XArchiveHyperliquidBreadthApi](xarchive0/models/api_response_breadth_snapshot0_x_archive_hyperliquid_breadth_api.py)</code> -- Current Hyperliquid breadth snapshot

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetBreadthAboveVwapCurrentErrorBody](xarchive0/errors/get_breadth_above_vwap_current_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 404, 429 | <code>[ErrorResponse](xarchive0/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## HyperliquidCandles

> Source: [HyperliquidCandles](xarchive0/apis/hyperliquid_candles.py)

<details>
<summary><code>def get_hyperliquid_candles(symbol: str, *, start: int | None = None, end: int | None = None, interval: Interval0XArchiveHip3BuilderPerpsCandlesApiOrStr | None = Interval0XArchiveHip3BuilderPerpsCandlesApi._1H, cursor: str | None = None, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None) -> ApiResponseCandleArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get historical OHLCV candle data. Data available from March 2025.

**Available Intervals:** 1m, 5m, 15m, 30m, 1h, 4h, 1d, 1w

**Pagination:** Use the `cursor` parameter with the value from the previous response's `next_cursor` for efficient pagination.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hyperliquid_candles.get_hyperliquid_candles("BTC")
    # TODO: Handle 'response' of type ApiResponseCandleArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidCandlesErrorBody
```

**Async**

```python
try:
    response = await async_client.hyperliquid_candles.get_hyperliquid_candles("BTC")
    # TODO: Handle 'response' of type ApiResponseCandleArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidCandlesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Trading pair symbol (e.g., BTC, ETH, SOL) |
| <code>start</code> | <code>int \| None</code> | Start timestamp in Unix milliseconds. Defaults to 24h ago.<br>**Default**: <code>None</code> |
| <code>end</code> | <code>int \| None</code> | End timestamp in Unix milliseconds. Defaults to now.<br>**Default**: <code>None</code> |
| <code>interval</code> | <code>[Interval0XArchiveHip3BuilderPerpsCandlesApiOrStr](xarchive0/models/enums/interval0_x_archive_hip3_builder_perps_candles_api.py) \| None</code> | Candle interval (default: 1h)<br>**Default**: <code>Interval0XArchiveHip3BuilderPerpsCandlesApi._1H</code> |
| <code>cursor</code> | <code>str \| None</code> | Cursor for pagination (use the value from previous response's `next_cursor`)<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of results (default: 100, max: 10000)<br>**Default**: <code>100</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseCandleArray](xarchive0/models/api_response_candle_array.py)</code> -- List of OHLCV candles with cursor for next page

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHyperliquidCandlesErrorBody](xarchive0/errors/get_hyperliquid_candles_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## HyperliquidConvenience

> Source: [HyperliquidConvenience](xarchive0/apis/hyperliquid_convenience.py)

<details>
<summary><code>def get_hyperliquid_cvd(symbol: str, *, start: int | None = None, end: int | None = None, interval: Interval1OrStr | None = Interval1._1H, request_options: RequestOptionsOrDict | None = None) -> ApiResponseCvdBucketArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get hourly cumulative volume delta buckets for a Hyperliquid core symbol. Live responses currently meter this route at 1 credit per request. Use `start`, `end`, and `interval` to bound the returned window.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hyperliquid_convenience.get_hyperliquid_cvd("BTC")
    # TODO: Handle 'response' of type ApiResponseCvdBucketArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidCvdErrorBody
```

**Async**

```python
try:
    response = await async_client.hyperliquid_convenience.get_hyperliquid_cvd("BTC")
    # TODO: Handle 'response' of type ApiResponseCvdBucketArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidCvdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Trading pair symbol (e.g., BTC, ETH) |
| <code>start</code> | <code>int \| None</code> | Start timestamp in Unix milliseconds. Defaults depend on the route family.<br>**Default**: <code>None</code> |
| <code>end</code> | <code>int \| None</code> | End timestamp in Unix milliseconds. Defaults to now.<br>**Default**: <code>None</code> |
| <code>interval</code> | <code>[Interval1OrStr](xarchive0/models/enums/interval1.py) \| None</code> | Aggregation interval. Supported public buckets are 1h, 4h, 1d, and 1w.<br>**Default**: <code>Interval1._1H</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseCvdBucketArray](xarchive0/models/api_response_cvd_bucket_array.py)</code> -- CVD buckets

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHyperliquidCvdErrorBody](xarchive0/errors/get_hyperliquid_cvd_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_hyperliquid_freshness(symbol: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResponseCoinFreshness</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Check when data was last updated for each data type for a specific coin.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hyperliquid_convenience.get_hyperliquid_freshness("BTC")
    # TODO: Handle 'response' of type ApiResponseCoinFreshness
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidFreshnessErrorBody
```

**Async**

```python
try:
    response = await async_client.hyperliquid_convenience.get_hyperliquid_freshness("BTC")
    # TODO: Handle 'response' of type ApiResponseCoinFreshness
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidFreshnessErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Coin symbol (e.g., BTC, ETH, SOL) |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseCoinFreshness](xarchive0/models/api_response_coin_freshness.py)</code> -- Data freshness for the coin

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHyperliquidFreshnessErrorBody](xarchive0/errors/get_hyperliquid_freshness_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_hyperliquid_liquidation_volume(symbol: str, *, start: int | None = None, end: int | None = None, interval: IntervalOrStr | None = None, limit: int | None = 100, cursor: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseLiquidationVolumeArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get pre-aggregated liquidation volumes in time-bucketed intervals. Returns total, long, and short USD volumes with counts.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hyperliquid_convenience.get_hyperliquid_liquidation_volume("BTC")
    # TODO: Handle 'response' of type ApiResponseLiquidationVolumeArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidLiquidationVolumeErrorBody
```

**Async**

```python
try:
    response = await async_client.hyperliquid_convenience.get_hyperliquid_liquidation_volume("BTC")
    # TODO: Handle 'response' of type ApiResponseLiquidationVolumeArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidLiquidationVolumeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Coin symbol (e.g., BTC, ETH, SOL) |
| <code>start</code> | <code>int \| None</code> | Start timestamp in milliseconds<br>**Default**: <code>None</code> |
| <code>end</code> | <code>int \| None</code> | End timestamp in milliseconds<br>**Default**: <code>None</code> |
| <code>interval</code> | <code>[IntervalOrStr](xarchive0/models/enums/interval.py) \| None</code> | Aggregation interval<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of results (default: 100, max: 1000)<br>**Default**: <code>100</code> |
| <code>cursor</code> | <code>str \| None</code> | Cursor for pagination<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseLiquidationVolumeArray](xarchive0/models/api_response_liquidation_volume_array.py)</code> -- Aggregated liquidation volume data

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHyperliquidLiquidationVolumeErrorBody](xarchive0/errors/get_hyperliquid_liquidation_volume_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_hyperliquid_price_history(symbol: str, *, start: int | None = None, end: int | None = None, interval: IntervalOrStr | None = None, limit: int | None = 100, cursor: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponsePriceSnapshotArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get mark/oracle price history. Lightweight projection of open interest data returning only price fields.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hyperliquid_convenience.get_hyperliquid_price_history("BTC")
    # TODO: Handle 'response' of type ApiResponsePriceSnapshotArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidPriceHistoryErrorBody
```

**Async**

```python
try:
    response = await async_client.hyperliquid_convenience.get_hyperliquid_price_history("BTC")
    # TODO: Handle 'response' of type ApiResponsePriceSnapshotArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidPriceHistoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Coin symbol (e.g., BTC, ETH, SOL) |
| <code>start</code> | <code>int \| None</code> | Start timestamp in milliseconds<br>**Default**: <code>None</code> |
| <code>end</code> | <code>int \| None</code> | End timestamp in milliseconds<br>**Default**: <code>None</code> |
| <code>interval</code> | <code>[IntervalOrStr](xarchive0/models/enums/interval.py) \| None</code> | Aggregation interval<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of results (default: 100, max: 1000)<br>**Default**: <code>100</code> |
| <code>cursor</code> | <code>str \| None</code> | Cursor for pagination<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponsePriceSnapshotArray](xarchive0/models/api_response_price_snapshot_array.py)</code> -- Price history data

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHyperliquidPriceHistoryErrorBody](xarchive0/errors/get_hyperliquid_price_history_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_hyperliquid_summary(symbol: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResponseCoinSummary</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a combined market summary including price, funding, OI, volume, and liquidation data in a single call.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hyperliquid_convenience.get_hyperliquid_summary("BTC")
    # TODO: Handle 'response' of type ApiResponseCoinSummary
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidSummaryErrorBody
```

**Async**

```python
try:
    response = await async_client.hyperliquid_convenience.get_hyperliquid_summary("BTC")
    # TODO: Handle 'response' of type ApiResponseCoinSummary
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidSummaryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Coin symbol (e.g., BTC, ETH, SOL) |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseCoinSummary](xarchive0/models/api_response_coin_summary.py)</code> -- Market summary for the coin

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHyperliquidSummaryErrorBody](xarchive0/errors/get_hyperliquid_summary_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## HyperliquidFullDepthL2OrderBook

> Source: [HyperliquidFullDepthL2OrderBook](xarchive0/apis/hyperliquid_full_depth_l2_order_book.py)

<details>
<summary><code>def get_hyperliquid_full_depth_l2_diffs(symbol: str, *, start: int | None = None, end: int | None = None, cursor: str | None = None, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None) -> ApiResponseL2OrderBookDiffArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get tick-level aggregate L2 diffs derived from L4 deltas for Hyperliquid.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hyperliquid_full_depth_l2_order_book.get_hyperliquid_full_depth_l2_diffs(
        "BTC", start=1767225600000, end=1767229200000, cursor="1767225600000_1023882395"
    )
    # TODO: Handle 'response' of type ApiResponseL2OrderBookDiffArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidFullDepthL2DiffsErrorBody
```

**Async**

```python
try:
    response = await async_client.hyperliquid_full_depth_l2_order_book.get_hyperliquid_full_depth_l2_diffs(
        "BTC", start=1767225600000, end=1767229200000, cursor="1767225600000_1023882395"
    )
    # TODO: Handle 'response' of type ApiResponseL2OrderBookDiffArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidFullDepthL2DiffsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Trading pair symbol (e.g., BTC, ETH, SOL) |
| <code>start</code> | <code>int \| None</code> | Start timestamp in Unix milliseconds. Defaults to 24h ago.<br>**Default**: <code>None</code> |
| <code>end</code> | <code>int \| None</code> | End timestamp in Unix milliseconds. Defaults to now.<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>str \| None</code> | Cursor for pagination in `timestamp_ms_block_number` form from the previous response's `next_cursor`.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of diff events (default: 100, max: 1000)<br>**Default**: <code>100</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseL2OrderBookDiffArray](xarchive0/models/api_response_l2_order_book_diff_array.py)</code> -- Full-depth L2 diff events

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHyperliquidFullDepthL2DiffsErrorBody](xarchive0/errors/get_hyperliquid_full_depth_l2_diffs_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 404, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_hyperliquid_full_depth_l2_history(symbol: str, *, start: int | None = None, end: int | None = None, cursor: int | None = None, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None) -> ApiResponseFullDepthL2OrderBookArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get paginated full-depth L2 checkpoint snapshots derived from L4 data for Hyperliquid from March 10, 2026 onward. The route returns full checkpoint depth; it does not currently accept a per-request depth override.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hyperliquid_full_depth_l2_order_book.get_hyperliquid_full_depth_l2_history(
        "BTC", start=1767225600000, end=1767229200000
    )
    # TODO: Handle 'response' of type ApiResponseFullDepthL2OrderBookArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidFullDepthL2HistoryErrorBody
```

**Async**

```python
try:
    response = await async_client.hyperliquid_full_depth_l2_order_book.get_hyperliquid_full_depth_l2_history(
        "BTC", start=1767225600000, end=1767229200000
    )
    # TODO: Handle 'response' of type ApiResponseFullDepthL2OrderBookArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidFullDepthL2HistoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Trading pair symbol (e.g., BTC, ETH, SOL) |
| <code>start</code> | <code>int \| None</code> | Start timestamp in Unix milliseconds. Defaults to 24h ago.<br>**Default**: <code>None</code> |
| <code>end</code> | <code>int \| None</code> | End timestamp in Unix milliseconds. Defaults to now.<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>int \| None</code> | Cursor for pagination (timestamp from previous response's `next_cursor`)<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of checkpoint snapshots (default: 100, max: 1000)<br>**Default**: <code>100</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseFullDepthL2OrderBookArray](xarchive0/models/api_response_full_depth_l2_order_book_array.py)</code> -- Full-depth L2 checkpoint snapshots

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHyperliquidFullDepthL2HistoryErrorBody](xarchive0/errors/get_hyperliquid_full_depth_l2_history_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 404, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_hyperliquid_full_depth_l2_orderbook(symbol: str, *, timestamp: int | None = None, depth: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseFullDepthL2OrderBook</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a full-depth aggregated L2 order book snapshot derived from L4 data for Hyperliquid. Use this route when you need full-depth aggregated L2 from March 10, 2026 onward. The native /orderbook route remains capped at 20 venue-native levels.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hyperliquid_full_depth_l2_order_book.get_hyperliquid_full_depth_l2_orderbook(
        "BTC", timestamp=1767225600000, depth=200
    )
    # TODO: Handle 'response' of type ApiResponseFullDepthL2OrderBook
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidFullDepthL2OrderbookErrorBody
```

**Async**

```python
try:
    response = await async_client.hyperliquid_full_depth_l2_order_book.get_hyperliquid_full_depth_l2_orderbook(
        "BTC", timestamp=1767225600000, depth=200
    )
    # TODO: Handle 'response' of type ApiResponseFullDepthL2OrderBook
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidFullDepthL2OrderbookErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Trading pair symbol (e.g., BTC, ETH, SOL) |
| <code>timestamp</code> | <code>int \| None</code> | Unix timestamp in milliseconds. If not provided, returns the latest full-depth L2 snapshot.<br>**Default**: <code>None</code> |
| <code>depth</code> | <code>int \| None</code> | Requested aggregated L2 levels per side. This dedicated route returns all available aggregated levels for the selected symbol and checkpoint.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseFullDepthL2OrderBook](xarchive0/models/api_response_full_depth_l2_order_book.py)</code> -- Full-depth L2 order book snapshot

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHyperliquidFullDepthL2OrderbookErrorBody](xarchive0/errors/get_hyperliquid_full_depth_l2_orderbook_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 404, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## HyperliquidFunding

> Source: [HyperliquidFunding](xarchive0/apis/hyperliquid_funding.py)

<details>
<summary><code>def get_current_hyperliquid_funding(symbol: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResponseFundingRate</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get the latest funding rate for a coin.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hyperliquid_funding.get_current_hyperliquid_funding("BTC")
    # TODO: Handle 'response' of type ApiResponseFundingRate
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCurrentHyperliquidFundingErrorBody
```

**Async**

```python
try:
    response = await async_client.hyperliquid_funding.get_current_hyperliquid_funding("BTC")
    # TODO: Handle 'response' of type ApiResponseFundingRate
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCurrentHyperliquidFundingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Trading pair symbol (e.g., BTC, ETH, SOL) |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseFundingRate](xarchive0/models/api_response_funding_rate.py)</code> -- Current funding rate

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetCurrentHyperliquidFundingErrorBody](xarchive0/errors/get_current_hyperliquid_funding_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 404, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_hyperliquid_funding_history(symbol: str, *, start: int | None = None, end: int | None = None, cursor: int | None = None, limit: int | None = 100, interval: IntervalOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseFundingRateArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get historical funding rates. Funding is settled every 8 hours on Hyperliquid. Data available from May 2023.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hyperliquid_funding.get_hyperliquid_funding_history("BTC")
    # TODO: Handle 'response' of type ApiResponseFundingRateArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidFundingHistoryErrorBody
```

**Async**

```python
try:
    response = await async_client.hyperliquid_funding.get_hyperliquid_funding_history("BTC")
    # TODO: Handle 'response' of type ApiResponseFundingRateArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidFundingHistoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Trading pair symbol (e.g., BTC, ETH, SOL) |
| <code>start</code> | <code>int \| None</code> | Start timestamp in Unix milliseconds. Defaults to 24h ago.<br>**Default**: <code>None</code> |
| <code>end</code> | <code>int \| None</code> | End timestamp in Unix milliseconds. Defaults to now.<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>int \| None</code> | Cursor for pagination<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of results (default: 100, max: 1000)<br>**Default**: <code>100</code> |
| <code>interval</code> | <code>[IntervalOrStr](xarchive0/models/enums/interval.py) \| None</code> | Aggregation interval. When omitted, returns raw ~1 min updates.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseFundingRateArray](xarchive0/models/api_response_funding_rate_array.py)</code> -- Funding rate history

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHyperliquidFundingHistoryErrorBody](xarchive0/errors/get_hyperliquid_funding_history_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## HyperliquidInstruments

> Source: [HyperliquidInstruments](xarchive0/apis/hyperliquid_instruments.py)

<details>
<summary><code>def get_hyperliquid_instrument(symbol: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResponseInstrument</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get details for a specific Hyperliquid trading instrument.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hyperliquid_instruments.get_hyperliquid_instrument("BTC")
    # TODO: Handle 'response' of type ApiResponseInstrument
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidInstrumentErrorBody
```

**Async**

```python
try:
    response = await async_client.hyperliquid_instruments.get_hyperliquid_instrument("BTC")
    # TODO: Handle 'response' of type ApiResponseInstrument
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidInstrumentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Trading pair symbol (e.g., BTC, ETH, SOL) |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseInstrument](xarchive0/models/api_response_instrument.py)</code> -- Instrument details

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHyperliquidInstrumentErrorBody](xarchive0/errors/get_hyperliquid_instrument_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 404, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_hyperliquid_instruments(*, request_options: RequestOptionsOrDict | None = None) -> ApiResponseInstrumentArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get all available Hyperliquid trading instruments with their specifications.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hyperliquid_instruments.list_hyperliquid_instruments()
    # TODO: Handle 'response' of type ApiResponseInstrumentArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListHyperliquidInstrumentsErrorBody
```

**Async**

```python
try:
    response = await async_client.hyperliquid_instruments.list_hyperliquid_instruments()
    # TODO: Handle 'response' of type ApiResponseInstrumentArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListHyperliquidInstrumentsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseInstrumentArray](xarchive0/models/api_response_instrument_array.py)</code> -- List of instruments

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[ListHyperliquidInstrumentsErrorBody](xarchive0/errors/list_hyperliquid_instruments_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## HyperliquidL4OrderBook

> Source: [HyperliquidL4OrderBook](xarchive0/apis/hyperliquid_l4_order_book.py)

<details>
<summary><code>def get_hyperliquid_l4_diffs(symbol: str, *, start: int | None = None, end: int | None = None, cursor: str | None = None, limit: int | None = 1000, request_options: RequestOptionsOrDict | None = None) -> V1HyperliquidOrderbookL4DiffsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get per-order diff events for the L4 orderbook. Each diff represents an individual order placement, modification, fill, or cancellation. Diff items may include an optional insert_before field (order ID or null): for a new ALO order granted queue priority, it names the resting order this one is inserted ahead of within its price level. null or absent means tail append. Present on data from 2026-07-21 onward.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hyperliquid_l4_order_book.get_hyperliquid_l4_diffs("BTC", start=1767225600000, end=1767312000000)
    # TODO: Handle 'response' of type V1HyperliquidOrderbookL4DiffsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidL4DiffsErrorBody
```

**Async**

```python
try:
    response = await async_client.hyperliquid_l4_order_book.get_hyperliquid_l4_diffs(
        "BTC", start=1767225600000, end=1767312000000
    )
    # TODO: Handle 'response' of type V1HyperliquidOrderbookL4DiffsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidL4DiffsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Trading pair symbol (e.g., BTC, ETH, SOL) |
| <code>start</code> | <code>int \| None</code> | Start of the requested window as a Unix timestamp in milliseconds. ISO 8601 strings are rejected.<br>**Default**: <code>None</code> |
| <code>end</code> | <code>int \| None</code> | End of the requested window as a Unix timestamp in milliseconds. ISO 8601 strings are rejected.<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>str \| None</code> | Cursor for pagination (use the value from previous response's `next_cursor`)<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of results (default: 1000, max: 10000)<br>**Default**: <code>1000</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[V1HyperliquidOrderbookL4DiffsResponse](xarchive0/models/v1_hyperliquid_orderbook_l4_diffs_response.py)</code> -- L4 orderbook diff events

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHyperliquidL4DiffsErrorBody](xarchive0/errors/get_hyperliquid_l4_diffs_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_hyperliquid_l4_history(symbol: str, *, start: int | None = None, end: int | None = None, cursor: int | None = None, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None) -> ApiResponseL4OrderBookArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get historical L4 orderbook checkpoint list. Each checkpoint is a full L4 snapshot that can be used as a starting point for replay. Within each price level, bids and asks are ordered by true queue priority (ALO priority insertions included), not by placement time. Depth truncation is by order count, so the orders at a depth cut can differ from responses served before 2026-07-21.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hyperliquid_l4_order_book.get_hyperliquid_l4_history(
        "BTC", start=1767225600000, end=1767312000000
    )
    # TODO: Handle 'response' of type ApiResponseL4OrderBookArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidL4HistoryErrorBody
```

**Async**

```python
try:
    response = await async_client.hyperliquid_l4_order_book.get_hyperliquid_l4_history(
        "BTC", start=1767225600000, end=1767312000000
    )
    # TODO: Handle 'response' of type ApiResponseL4OrderBookArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidL4HistoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Trading pair symbol (e.g., BTC, ETH, SOL) |
| <code>start</code> | <code>int \| None</code> | Start of the requested window as a Unix timestamp in milliseconds. ISO 8601 strings are rejected.<br>**Default**: <code>None</code> |
| <code>end</code> | <code>int \| None</code> | End of the requested window as a Unix timestamp in milliseconds. ISO 8601 strings are rejected.<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>int \| None</code> | Timestamp cursor in Unix milliseconds from the previous response metadata.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of results (default: 100, max: 1000)<br>**Default**: <code>100</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseL4OrderBookArray](xarchive0/models/api_response_l4_order_book_array.py)</code> -- Typed L4 orderbook checkpoint array

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHyperliquidL4HistoryErrorBody](xarchive0/errors/get_hyperliquid_l4_history_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_hyperliquid_l4_orderbook(symbol: str, *, timestamp: int | None = None, depth: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseL4OrderBook</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get the all-level L4 (individual order-level) orderbook reconstruction for a symbol. Shows resting orders across all served levels with price, size, and order ID. Returns the latest snapshot if no timestamp is provided. Within each price level, bids and asks are ordered by true queue priority (ALO priority insertions included), not by placement time. Depth truncation is by order count, so the orders at a depth cut can differ from responses served before 2026-07-21.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hyperliquid_l4_order_book.get_hyperliquid_l4_orderbook("BTC", timestamp=1767225600000, depth=20)
    # TODO: Handle 'response' of type ApiResponseL4OrderBook
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidL4OrderbookErrorBody
```

**Async**

```python
try:
    response = await async_client.hyperliquid_l4_order_book.get_hyperliquid_l4_orderbook(
        "BTC", timestamp=1767225600000, depth=20
    )
    # TODO: Handle 'response' of type ApiResponseL4OrderBook
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidL4OrderbookErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Trading pair symbol (e.g., BTC, ETH, SOL) |
| <code>timestamp</code> | <code>int \| None</code> | Unix timestamp in milliseconds for the Hyperliquid snapshot. If omitted, returns the latest snapshot. ISO 8601 strings are rejected.<br>**Default**: <code>None</code> |
| <code>depth</code> | <code>int \| None</code> | Maximum number of resting orders retained per side for this Hyperliquid L4 snapshot. Omit for the full stored depth.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseL4OrderBook](xarchive0/models/api_response_l4_order_book.py)</code> -- Typed L4 orderbook snapshot

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHyperliquidL4OrderbookErrorBody](xarchive0/errors/get_hyperliquid_l4_orderbook_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## HyperliquidLiquidations

> Source: [HyperliquidLiquidations](xarchive0/apis/hyperliquid_liquidations.py)

<details>
<summary><code>def get_hyperliquid_liquidation_levels(symbol: str, *, range_pct: float | None = 10.0, buckets: int | None = 50, side: Side0XArchiveHip3LiquidationsApiOrStr | None = None, at: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseLiquidationLevels</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Projected forced-liquidation levels computed from clearinghouse positions and margin state, aggregated into price buckets around the snapshot mark price. Snapshots are computed roughly every 5 minutes; the response's snapshot_ts identifies the snapshot served. Historical snapshots are retained from 2026-07-27: use the at parameter for a point-in-time read, or the /history variant to enumerate snapshots with cursor pagination. Available on every plan; the endpoint carries a premium per-request credit cost. Note: before 2026-07-23 this path served a pending trigger-order map; that data now lives at /orders/{symbol}/trigger-levels.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hyperliquid_liquidations.get_hyperliquid_liquidation_levels("BTC")
    # TODO: Handle 'response' of type ApiResponseLiquidationLevels
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidLiquidationLevelsErrorBody
```

**Async**

```python
try:
    response = await async_client.hyperliquid_liquidations.get_hyperliquid_liquidation_levels("BTC")
    # TODO: Handle 'response' of type ApiResponseLiquidationLevels
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidLiquidationLevelsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Trading pair symbol. |
| <code>range_pct</code> | <code>float \| None</code> | Percentage range around the snapshot mid/mark price. Clamped between 1 and 50. Default 10.<br>**Default**: <code>10.0</code> |
| <code>buckets</code> | <code>int \| None</code> | Number of price buckets. Clamped between 10 and 200. Default 50.<br>**Default**: <code>50</code> |
| <code>side</code> | <code>[Side0XArchiveHip3LiquidationsApiOrStr](xarchive0/models/enums/side0_x_archive_hip3_liquidations_api.py) \| None</code> | Optional side filter. bid/buy/B keeps the long (or bid) side, ask/sell/A keeps the short (or ask) side; the other side is zeroed.<br>**Default**: <code>None</code> |
| <code>at</code> | <code>int \| None</code> | Point-in-time read: epoch milliseconds (UTC). Serves the newest snapshot at or before this instant. Omit for the latest snapshot. History begins 2026-07-27; earlier instants return 404.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseLiquidationLevels](xarchive0/models/api_response_liquidation_levels.py)</code> -- Get Hyperliquid liquidation levels

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHyperliquidLiquidationLevelsErrorBody](xarchive0/errors/get_hyperliquid_liquidation_levels_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_hyperliquid_liquidation_levels_history(symbol: str, *, start: int | None = None, end: int | None = None, cursor: str | None = None, limit: int | None = 24, summary: bool | None = False, range_pct: float | None = 10.0, buckets: int | None = 50, side: Side0XArchiveHip3LiquidationsApiOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseLiquidationLevelsHistory</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Historical liquidation-levels snapshots (about every 5 minutes, retained from 2026-07-27), ascending by `snapshot_ts`. Cursor pagination: pass `start`/`end`/`limit` and follow `meta.next_cursor` as the `cursor` parameter. `summary=true` omits only `levels` while retaining `snapshot_ts`, `block_number`, `mid_price`, `total_long`, `total_short`, and `flagged_notional`.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hyperliquid_liquidations.get_hyperliquid_liquidation_levels_history("BTC")
    # TODO: Handle 'response' of type ApiResponseLiquidationLevelsHistory
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidLiquidationLevelsHistoryErrorBody
```

**Async**

```python
try:
    response = await async_client.hyperliquid_liquidations.get_hyperliquid_liquidation_levels_history("BTC")
    # TODO: Handle 'response' of type ApiResponseLiquidationLevelsHistory
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidLiquidationLevelsHistoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Trading pair symbol. |
| <code>start</code> | <code>int \| None</code> | Range start, epoch milliseconds inclusive. Default: 24 hours before end.<br>**Default**: <code>None</code> |
| <code>end</code> | <code>int \| None</code> | Range end, epoch milliseconds inclusive. Default: now.<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>str \| None</code> | Cursor from meta.next_cursor of the previous page (a snapshot_ts in epoch milliseconds, exclusive). The page continues strictly after it.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Snapshots per page. Default 24, maximum 100. When a page is full, meta.next_cursor carries the cursor for the next page.<br>**Default**: <code>24</code> |
| <code>summary</code> | <code>bool \| None</code> | When true, omits only `levels` while retaining `snapshot_ts`, `block_number`, `mid_price`, `total_long`, `total_short`, and `flagged_notional`. Cheap way to discover which snapshots exist before fetching full histograms.<br>**Default**: <code>False</code> |
| <code>range_pct</code> | <code>float \| None</code> | Percentage range around the snapshot mid/mark price. Clamped between 1 and 50. Default 10.<br>**Default**: <code>10.0</code> |
| <code>buckets</code> | <code>int \| None</code> | Number of price buckets. Clamped between 10 and 200. Default 50.<br>**Default**: <code>50</code> |
| <code>side</code> | <code>[Side0XArchiveHip3LiquidationsApiOrStr](xarchive0/models/enums/side0_x_archive_hip3_liquidations_api.py) \| None</code> | Optional side filter. bid/buy/B keeps the long (or bid) side, ask/sell/A keeps the short (or ask) side; the other side is zeroed.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseLiquidationLevelsHistory](xarchive0/models/api_response_liquidation_levels_history.py)</code> -- Get Hyperliquid liquidation levels history

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHyperliquidLiquidationLevelsHistoryErrorBody](xarchive0/errors/get_hyperliquid_liquidation_levels_history_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_hyperliquid_liquidations(symbol: str, *, start: int | None = None, end: int | None = None, cursor: str | None = None, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None) -> ApiResponseLiquidationArray0XArchiveHyperliquidLiquidationsApi</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get historical liquidation events for a coin. The observed global floor is July 27, 2025; exact starts vary by symbol.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hyperliquid_liquidations.get_hyperliquid_liquidations("BTC")
    # TODO: Handle 'response' of type ApiResponseLiquidationArray0XArchiveHyperliquidLiquidationsApi
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidLiquidationsErrorBody
```

**Async**

```python
try:
    response = await async_client.hyperliquid_liquidations.get_hyperliquid_liquidations("BTC")
    # TODO: Handle 'response' of type ApiResponseLiquidationArray0XArchiveHyperliquidLiquidationsApi
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidLiquidationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Trading pair symbol (e.g., BTC, ETH) |
| <code>start</code> | <code>int \| None</code> | Start timestamp in Unix milliseconds. Defaults to 24h ago.<br>**Default**: <code>None</code> |
| <code>end</code> | <code>int \| None</code> | End timestamp in Unix milliseconds. Defaults to now.<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>str \| None</code> | Cursor for pagination (format: timestamp_tradeId)<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of results (default: 100, max: 1000)<br>**Default**: <code>100</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseLiquidationArray0XArchiveHyperliquidLiquidationsApi](xarchive0/models/api_response_liquidation_array0_x_archive_hyperliquid_liquidations_api.py)</code> -- Liquidation events

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHyperliquidLiquidationsErrorBody](xarchive0/errors/get_hyperliquid_liquidations_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_hyperliquid_liquidations_by_user(user: str, *, start: int | None = None, end: int | None = None, symbol: str | None = None, cursor: str | None = None, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None) -> ApiResponseLiquidationArray0XArchiveHyperliquidLiquidationsApi</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get historical liquidation events for a specific user address. Returns liquidations where the user was the liquidated party. The observed global floor is July 27, 2025; exact starts vary by symbol.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hyperliquid_liquidations.get_hyperliquid_liquidations_by_user(
        "0x84eec0068b37919cc8f13d7454073ac167374cc0"
    )
    # TODO: Handle 'response' of type ApiResponseLiquidationArray0XArchiveHyperliquidLiquidationsApi
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidLiquidationsByUserErrorBody
```

**Async**

```python
try:
    response = await async_client.hyperliquid_liquidations.get_hyperliquid_liquidations_by_user(
        "0x84eec0068b37919cc8f13d7454073ac167374cc0"
    )
    # TODO: Handle 'response' of type ApiResponseLiquidationArray0XArchiveHyperliquidLiquidationsApi
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidLiquidationsByUserErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>user</code> | <code>str</code> | User wallet address (e.g., 0x...) |
| <code>start</code> | <code>int \| None</code> | Start timestamp in Unix milliseconds. Defaults to 24h ago.<br>**Default**: <code>None</code> |
| <code>end</code> | <code>int \| None</code> | End timestamp in Unix milliseconds. Defaults to now.<br>**Default**: <code>None</code> |
| <code>symbol</code> | <code>str \| None</code> | Optional symbol filter (e.g., BTC, ETH)<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>str \| None</code> | Cursor for pagination (timestamp in milliseconds)<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of results (default: 100, max: 1000)<br>**Default**: <code>100</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseLiquidationArray0XArchiveHyperliquidLiquidationsApi](xarchive0/models/api_response_liquidation_array0_x_archive_hyperliquid_liquidations_api.py)</code> -- User liquidation events

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHyperliquidLiquidationsByUserErrorBody](xarchive0/errors/get_hyperliquid_liquidations_by_user_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## HyperliquidOpenInterest

> Source: [HyperliquidOpenInterest](xarchive0/apis/hyperliquid_open_interest.py)

<details>
<summary><code>def get_current_hyperliquid_open_interest(symbol: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResponseOpenInterest</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get the latest open interest value and market context.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hyperliquid_open_interest.get_current_hyperliquid_open_interest("BTC")
    # TODO: Handle 'response' of type ApiResponseOpenInterest
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCurrentHyperliquidOpenInterestErrorBody
```

**Async**

```python
try:
    response = await async_client.hyperliquid_open_interest.get_current_hyperliquid_open_interest("BTC")
    # TODO: Handle 'response' of type ApiResponseOpenInterest
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCurrentHyperliquidOpenInterestErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Trading pair symbol (e.g., BTC, ETH, SOL) |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseOpenInterest](xarchive0/models/api_response_open_interest.py)</code> -- Current open interest

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetCurrentHyperliquidOpenInterestErrorBody](xarchive0/errors/get_current_hyperliquid_open_interest_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 404, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_hyperliquid_open_interest(symbol: str, *, start: int | None = None, end: int | None = None, cursor: int | None = None, limit: int | None = 100, interval: IntervalOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseOpenInterestArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get historical open interest data with associated market context (mark price, oracle price, volume, etc.). Data available from May 2023.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hyperliquid_open_interest.get_hyperliquid_open_interest("BTC")
    # TODO: Handle 'response' of type ApiResponseOpenInterestArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidOpenInterestErrorBody
```

**Async**

```python
try:
    response = await async_client.hyperliquid_open_interest.get_hyperliquid_open_interest("BTC")
    # TODO: Handle 'response' of type ApiResponseOpenInterestArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidOpenInterestErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Trading pair symbol (e.g., BTC, ETH, SOL) |
| <code>start</code> | <code>int \| None</code> | Start timestamp in Unix milliseconds. Defaults to 24h ago.<br>**Default**: <code>None</code> |
| <code>end</code> | <code>int \| None</code> | End timestamp in Unix milliseconds. Defaults to now.<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>int \| None</code> | Cursor for pagination<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of results (default: 100, max: 1000)<br>**Default**: <code>100</code> |
| <code>interval</code> | <code>[IntervalOrStr](xarchive0/models/enums/interval.py) \| None</code> | Aggregation interval. When omitted, returns raw ~1 min updates.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseOpenInterestArray](xarchive0/models/api_response_open_interest_array.py)</code> -- Open interest data

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHyperliquidOpenInterestErrorBody](xarchive0/errors/get_hyperliquid_open_interest_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## HyperliquidOrderBook

> Source: [HyperliquidOrderBook](xarchive0/apis/hyperliquid_order_book.py)

<details>
<summary><code>def get_hyperliquid_orderbook(symbol: str, *, timestamp: int | None = None, depth: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseOrderBook</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get the latest venue-native Hyperliquid L2 order book snapshot, or a snapshot at a specific timestamp. This native route is capped at the 20 price levels per side provided by Hyperliquid source snapshots. Use `/v1/hyperliquid/orderbook/{symbol}/l2` for full-depth aggregated L2 derived from L4.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hyperliquid_order_book.get_hyperliquid_orderbook("BTC", timestamp=1704067200000, depth=20)
    # TODO: Handle 'response' of type ApiResponseOrderBook
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidOrderbookErrorBody
```

**Async**

```python
try:
    response = await async_client.hyperliquid_order_book.get_hyperliquid_orderbook(
        "BTC", timestamp=1704067200000, depth=20
    )
    # TODO: Handle 'response' of type ApiResponseOrderBook
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidOrderbookErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Trading pair symbol (e.g., BTC, ETH, SOL) |
| <code>timestamp</code> | <code>int \| None</code> | Unix timestamp in milliseconds. If not provided, returns latest snapshot.<br>**Default**: <code>None</code> |
| <code>depth</code> | <code>int \| None</code> | Requested price levels per side for this native venue snapshot. Hyperliquid native L2 data is capped at 20 levels per side; values above 20 do not return full depth on this route. Use the /l2 routes for full-depth aggregated L2.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseOrderBook](xarchive0/models/api_response_order_book.py)</code> -- Order book snapshot

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHyperliquidOrderbookErrorBody](xarchive0/errors/get_hyperliquid_orderbook_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 404, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_hyperliquid_orderbook_history(symbol: str, *, start: int | None = None, end: int | None = None, cursor: int | None = None, limit: int | None = 100, depth: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseOrderBookArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get historical venue-native Hyperliquid L2 order book snapshots within a time range. Historical windows use `start` and `end` Unix-millisecond query parameters. This native route is capped at 20 price levels per side; use `/v1/hyperliquid/orderbook/{symbol}/l2/history` for full-depth checkpoint history derived from L4.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hyperliquid_order_book.get_hyperliquid_orderbook_history("BTC")
    # TODO: Handle 'response' of type ApiResponseOrderBookArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidOrderbookHistoryErrorBody
```

**Async**

```python
try:
    response = await async_client.hyperliquid_order_book.get_hyperliquid_orderbook_history("BTC")
    # TODO: Handle 'response' of type ApiResponseOrderBookArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidOrderbookHistoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Trading pair symbol (e.g., BTC, ETH, SOL) |
| <code>start</code> | <code>int \| None</code> | Start timestamp in Unix milliseconds. Defaults to 24h ago.<br>**Default**: <code>None</code> |
| <code>end</code> | <code>int \| None</code> | End timestamp in Unix milliseconds. Defaults to now.<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>int \| None</code> | Cursor for pagination (timestamp from previous response's `next_cursor`)<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of results (default: 100, max: 1000)<br>**Default**: <code>100</code> |
| <code>depth</code> | <code>int \| None</code> | Requested price levels per side for this native venue snapshot. Hyperliquid native L2 data is capped at 20 levels per side; values above 20 do not return full depth on this route. Use the /l2 routes for full-depth aggregated L2.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseOrderBookArray](xarchive0/models/api_response_order_book_array.py)</code> -- List of order book snapshots

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHyperliquidOrderbookHistoryErrorBody](xarchive0/errors/get_hyperliquid_orderbook_history_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## HyperliquidOrders

> Source: [HyperliquidOrders](xarchive0/apis/hyperliquid_orders.py)

<details>
<summary><code>def get_hyperliquid_order_flow(symbol: str, *, start: int | None = None, end: int | None = None, cursor: str | None = None, limit: int | None = 1000, granularity: GranularityOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> V1HyperliquidOrdersFlowResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get per-minute order flow aggregation for a symbol. Shows order placement and cancellation rates over time.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hyperliquid_orders.get_hyperliquid_order_flow("BTC", start=1767225600000, end=1767225600000)
    # TODO: Handle 'response' of type V1HyperliquidOrdersFlowResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidOrderFlowErrorBody
```

**Async**

```python
try:
    response = await async_client.hyperliquid_orders.get_hyperliquid_order_flow(
        "BTC", start=1767225600000, end=1767225600000
    )
    # TODO: Handle 'response' of type V1HyperliquidOrdersFlowResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidOrderFlowErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Trading pair symbol (e.g., BTC, ETH, SOL) |
| <code>start</code> | <code>int \| None</code> | Start timestamp, Unix milliseconds (e.g. 1767225600000)<br>**Default**: <code>None</code> |
| <code>end</code> | <code>int \| None</code> | End timestamp, Unix milliseconds (e.g. 1767225600000)<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>str \| None</code> | Cursor for pagination (use the value from previous response's `next_cursor`)<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of results (default: 1000, max: 10000)<br>**Default**: <code>1000</code> |
| <code>granularity</code> | <code>[GranularityOrStr](xarchive0/models/enums/granularity.py) \| None</code> | Aggregation granularity<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[V1HyperliquidOrdersFlowResponse](xarchive0/models/v1_hyperliquid_orders_flow_response.py)</code> -- Order flow aggregation data

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHyperliquidOrderFlowErrorBody](xarchive0/errors/get_hyperliquid_order_flow_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_hyperliquid_order_history(symbol: str, *, start: int | None = None, end: int | None = None, cursor: str | None = None, limit: int | None = 1000, status: Status0XArchiveHip3BuilderPerpsOrdersApiOrStr | None = None, order_type: OrderTypeOrStr | None = None, triggered: bool | None = None, user: str | None = None, request_options: RequestOptionsOrDict | None = None) -> V1HyperliquidOrdersHistoryResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get order lifecycle events for a symbol. Includes order placements, modifications, fills, cancellations, and triggers.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hyperliquid_orders.get_hyperliquid_order_history("BTC", start=1767225600000, end=1767225600000)
    # TODO: Handle 'response' of type V1HyperliquidOrdersHistoryResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidOrderHistoryErrorBody
```

**Async**

```python
try:
    response = await async_client.hyperliquid_orders.get_hyperliquid_order_history(
        "BTC", start=1767225600000, end=1767225600000
    )
    # TODO: Handle 'response' of type V1HyperliquidOrdersHistoryResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidOrderHistoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Trading pair symbol (e.g., BTC, ETH, SOL) |
| <code>start</code> | <code>int \| None</code> | Start timestamp, Unix milliseconds (e.g. 1767225600000)<br>**Default**: <code>None</code> |
| <code>end</code> | <code>int \| None</code> | End timestamp, Unix milliseconds (e.g. 1767225600000)<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>str \| None</code> | Cursor for pagination (use the value from previous response's `next_cursor`)<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of results (default: 1000, max: 10000)<br>**Default**: <code>1000</code> |
| <code>status</code> | <code>[Status0XArchiveHip3BuilderPerpsOrdersApiOrStr](xarchive0/models/enums/status0_x_archive_hip3_builder_perps_orders_api.py) \| None</code> | Filter by order status<br>**Default**: <code>None</code> |
| <code>order_type</code> | <code>[OrderTypeOrStr](xarchive0/models/enums/order_type.py) \| None</code> | Filter by order type<br>**Default**: <code>None</code> |
| <code>triggered</code> | <code>bool \| None</code> | Filter by whether order was triggered<br>**Default**: <code>None</code> |
| <code>user</code> | <code>str \| None</code> | Filter by user wallet address<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[V1HyperliquidOrdersHistoryResponse](xarchive0/models/v1_hyperliquid_orders_history_response.py)</code> -- Order lifecycle events

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHyperliquidOrderHistoryErrorBody](xarchive0/errors/get_hyperliquid_order_history_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_hyperliquid_tpsl(symbol: str, *, start: int | None = None, end: int | None = None, cursor: str | None = None, limit: int | None = 1000, user: str | None = None, request_options: RequestOptionsOrDict | None = None) -> V1HyperliquidOrdersTpslResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get take-profit and stop-loss order events for a symbol. Shows TP/SL placements, triggers, and cancellations.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hyperliquid_orders.get_hyperliquid_tpsl("BTC", start=1767225600000, end=1767225600000)
    # TODO: Handle 'response' of type V1HyperliquidOrdersTpslResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidTpslErrorBody
```

**Async**

```python
try:
    response = await async_client.hyperliquid_orders.get_hyperliquid_tpsl("BTC", start=1767225600000, end=1767225600000)
    # TODO: Handle 'response' of type V1HyperliquidOrdersTpslResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidTpslErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Trading pair symbol (e.g., BTC, ETH, SOL) |
| <code>start</code> | <code>int \| None</code> | Start timestamp, Unix milliseconds (e.g. 1767225600000)<br>**Default**: <code>None</code> |
| <code>end</code> | <code>int \| None</code> | End timestamp, Unix milliseconds (e.g. 1767225600000)<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>str \| None</code> | Cursor for pagination (use the value from previous response's `next_cursor`)<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of results (default: 1000, max: 10000)<br>**Default**: <code>1000</code> |
| <code>user</code> | <code>str \| None</code> | Filter by user wallet address<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[V1HyperliquidOrdersTpslResponse](xarchive0/models/v1_hyperliquid_orders_tpsl_response.py)</code> -- TP/SL order events

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHyperliquidTpslErrorBody](xarchive0/errors/get_hyperliquid_tpsl_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_hyperliquid_trigger_levels(symbol: str, *, range_pct: float | None = 10.0, buckets: int | None = 50, side: Side0XArchiveHip3LiquidationsApiOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseTriggerLevels</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Currently pending stop-loss and take-profit trigger orders grouped into price buckets near the current mid/mark price. These are voluntary trigger orders, not projected forced liquidations; for forced-liquidation levels use /liquidations/{symbol}/levels. Current-state map with an as_of freshness timestamp. Historical snapshots (15-minute cadence, retained from 2026-07-27) are at the /history variant.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hyperliquid_orders.get_hyperliquid_trigger_levels("BTC")
    # TODO: Handle 'response' of type ApiResponseTriggerLevels
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidTriggerLevelsErrorBody
```

**Async**

```python
try:
    response = await async_client.hyperliquid_orders.get_hyperliquid_trigger_levels("BTC")
    # TODO: Handle 'response' of type ApiResponseTriggerLevels
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidTriggerLevelsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Trading pair symbol. |
| <code>range_pct</code> | <code>float \| None</code> | Percentage range around the snapshot mid/mark price. Clamped between 1 and 50. Default 10.<br>**Default**: <code>10.0</code> |
| <code>buckets</code> | <code>int \| None</code> | Number of price buckets. Clamped between 10 and 200. Default 50.<br>**Default**: <code>50</code> |
| <code>side</code> | <code>[Side0XArchiveHip3LiquidationsApiOrStr](xarchive0/models/enums/side0_x_archive_hip3_liquidations_api.py) \| None</code> | Optional side filter. bid/buy/B keeps the long (or bid) side, ask/sell/A keeps the short (or ask) side; the other side is zeroed.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseTriggerLevels](xarchive0/models/api_response_trigger_levels.py)</code> -- Get Hyperliquid trigger levels

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHyperliquidTriggerLevelsErrorBody](xarchive0/errors/get_hyperliquid_trigger_levels_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_hyperliquid_trigger_levels_history(symbol: str, *, start: int | None = None, end: int | None = None, cursor: str | None = None, limit: int | None = 24, summary: bool | None = False, range_pct: float | None = 10.0, buckets: int | None = 50, side: Side0XArchiveHip3LiquidationsApiOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseTriggerLevelsHistory</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Historical trigger-levels snapshots (15-minute cadence, retained from 2026-07-27), ascending by snapshot_ts. Cursor pagination: pass start/end/limit and follow meta.next_cursor as the cursor parameter. summary=true lists snapshots cheaply without histograms.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hyperliquid_orders.get_hyperliquid_trigger_levels_history("BTC")
    # TODO: Handle 'response' of type ApiResponseTriggerLevelsHistory
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidTriggerLevelsHistoryErrorBody
```

**Async**

```python
try:
    response = await async_client.hyperliquid_orders.get_hyperliquid_trigger_levels_history("BTC")
    # TODO: Handle 'response' of type ApiResponseTriggerLevelsHistory
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidTriggerLevelsHistoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Trading pair symbol. |
| <code>start</code> | <code>int \| None</code> | Range start, epoch milliseconds inclusive. Default: 24 hours before end.<br>**Default**: <code>None</code> |
| <code>end</code> | <code>int \| None</code> | Range end, epoch milliseconds inclusive. Default: now.<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>str \| None</code> | Cursor from meta.next_cursor of the previous page (a snapshot_ts in epoch milliseconds, exclusive). The page continues strictly after it.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Snapshots per page. Default 24, maximum 100. When a page is full, meta.next_cursor carries the cursor for the next page.<br>**Default**: <code>24</code> |
| <code>summary</code> | <code>bool \| None</code> | When true, items contain snapshot_ts, mid price and totals only (no levels array). Cheap way to discover which snapshots exist before fetching full histograms.<br>**Default**: <code>False</code> |
| <code>range_pct</code> | <code>float \| None</code> | Percentage range around the snapshot mid/mark price. Clamped between 1 and 50. Default 10.<br>**Default**: <code>10.0</code> |
| <code>buckets</code> | <code>int \| None</code> | Number of price buckets. Clamped between 10 and 200. Default 50.<br>**Default**: <code>50</code> |
| <code>side</code> | <code>[Side0XArchiveHip3LiquidationsApiOrStr](xarchive0/models/enums/side0_x_archive_hip3_liquidations_api.py) \| None</code> | Optional side filter. bid/buy/B keeps the long (or bid) side, ask/sell/A keeps the short (or ask) side; the other side is zeroed.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseTriggerLevelsHistory](xarchive0/models/api_response_trigger_levels_history.py)</code> -- Get Hyperliquid trigger levels history

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHyperliquidTriggerLevelsHistoryErrorBody](xarchive0/errors/get_hyperliquid_trigger_levels_history_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## HyperliquidPositions

> Source: [HyperliquidPositions](xarchive0/apis/hyperliquid_positions.py)

<details>
<summary><code>def get_hyperliquid_all_positions(*, hour: int | None = None, limit: int | None = 1000, cursor: str | None = None, format_: FormatOrStr | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseMarketPositionArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Every open position across all markets at one committed hourly snapshot (default: the latest), for bulk loading. Each row carries `snapshot_ts`. Billed at 1 credit per 1,000 rows returned, minimum 1 credit per request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hyperliquid_positions.get_hyperliquid_all_positions(
        hour=1789999200000, x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseMarketPositionArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidAllPositionsErrorBody
```

**Async**

```python
try:
    response = await async_client.hyperliquid_positions.get_hyperliquid_all_positions(
        hour=1789999200000, x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseMarketPositionArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidAllPositionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>hour</code> | <code>int \| None</code> | Committed hourly snapshot to read, as an exact UTC hour in Unix milliseconds. Defaults to the latest committed hour.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum rows per page (default 1000; max 2000 as JSON, 50,000 as Arrow).<br>**Default**: <code>1000</code> |
| <code>cursor</code> | <code>str \| None</code> | Opaque pagination cursor: pass `meta.next_cursor` from the previous page unchanged, with the same filters. Omit it for the first page. Keep every other parameter unchanged.<br>**Default**: <code>None</code> |
| <code>format_</code> | <code>[FormatOrStr](xarchive0/models/enums/format.py) \| None</code> | `arrow` returns an Apache Arrow IPC stream (`application/vnd.apache.arrow.stream`) with up to 50,000 rows per page and the page metadata in the `x-count`, `x-next-cursor`, and `x-schema-version: positions.v1` headers, where Arrow output is enabled for this route; otherwise the response is JSON. Sending `Accept: application/vnd.apache.arrow.stream` has the same effect.<br>**Default**: <code>None</code> |
| <code>x_archive_version0</code> | <code>[XArchiveVersion0OrStr](xarchive0/models/enums/x_archive_version0.py) \| None</code> | Selects the 2026-10 response contract. Send `2026-10-01`; any dated version on or after it selects the same shapes. Without the header every response keeps its existing shape. With it:<br><br>- The data quality routes, `/v1/status/coverage` and `/v1/symbols` answer the standard `{success, data, meta}` envelope.<br>- Record times that are integer milliseconds by default become RFC 3339 UTC strings with millisecond precision, and the integer moves to a `*_ms` field: L4 resting-order `timestamp` (`timestamp_ms`), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood Chain liquidations and liquidation volume. Levels and trigger-levels `snapshot_ts` become RFC 3339 with `snapshot_ts_ms`.<br>- Error bodies carry the contract `error_code` names: `invalid_parameter` instead of `invalid_query_params` and `invalid_path_params`, `historical_depth_exceeded` instead of `history_window_exceeded`, and `historical_range_exceeded` instead of `request_range_exceeded`; a malformed cursor that fails to parse answers 400 `invalid_cursor` instead of `invalid_query_params`. With `0xArchive-Version: 2026-10-01`, malformed cursors on trades, liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 `invalid_cursor`. Without the header, the first six route families treat a malformed cursor as no cursor and return the first page; order flow answers 400 `invalid_query_params`. Malformed trade time inputs answer 400 `invalid_time_range` with the header and 400 `invalid_query_params` without it.<br><br>The response echoes the selected version in its own `0xArchive-Version` header.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseMarketPositionArray](xarchive0/models/api_response_market_position_array.py)</code> -- Get all Hyperliquid positions

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHyperliquidAllPositionsErrorBody](xarchive0/errors/get_hyperliquid_all_positions_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 409, 429, 503 | <code>[ErrorResponse](xarchive0/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_hyperliquid_market_positions(symbol: str, *, hour: int | None = None, side: Side2OrStr | None = None, min_value: float | None = None, limit: int | None = 100, cursor: str | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseMarketPositionArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Every open position in one market at the latest live snapshot, or at the committed hourly snapshot `hour`, sorted by position value, largest first. The first page carries `meta.totals` over the whole filtered set. Billed at 1 credit per 1,000 rows returned, minimum 1 credit per request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hyperliquid_positions.get_hyperliquid_market_positions(
        "BTC", hour=1789999200000, x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseMarketPositionArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidMarketPositionsErrorBody
```

**Async**

```python
try:
    response = await async_client.hyperliquid_positions.get_hyperliquid_market_positions(
        "BTC", hour=1789999200000, x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseMarketPositionArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidMarketPositionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Hyperliquid perpetual symbol (e.g. BTC). |
| <code>hour</code> | <code>int \| None</code> | Committed hourly snapshot to read, as an exact UTC hour in Unix milliseconds. Echoed as `meta.snapshot_ts`. Defaults to the latest live snapshot.<br>**Default**: <code>None</code> |
| <code>side</code> | <code>[Side2OrStr](xarchive0/models/enums/side2.py) \| None</code> | Only long or only short positions.<br>**Default**: <code>None</code> |
| <code>min_value</code> | <code>float \| None</code> | Only positions worth at least this much in USD.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum rows per page (default 100, max 2000).<br>**Default**: <code>100</code> |
| <code>cursor</code> | <code>str \| None</code> | Opaque pagination cursor: pass `meta.next_cursor` from the previous page unchanged, with the same filters. Omit it for the first page. Keep every other parameter unchanged.<br>**Default**: <code>None</code> |
| <code>x_archive_version0</code> | <code>[XArchiveVersion0OrStr](xarchive0/models/enums/x_archive_version0.py) \| None</code> | Selects the 2026-10 response contract. Send `2026-10-01`; any dated version on or after it selects the same shapes. Without the header every response keeps its existing shape. With it:<br><br>- The data quality routes, `/v1/status/coverage` and `/v1/symbols` answer the standard `{success, data, meta}` envelope.<br>- Record times that are integer milliseconds by default become RFC 3339 UTC strings with millisecond precision, and the integer moves to a `*_ms` field: L4 resting-order `timestamp` (`timestamp_ms`), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood Chain liquidations and liquidation volume. Levels and trigger-levels `snapshot_ts` become RFC 3339 with `snapshot_ts_ms`.<br>- Error bodies carry the contract `error_code` names: `invalid_parameter` instead of `invalid_query_params` and `invalid_path_params`, `historical_depth_exceeded` instead of `history_window_exceeded`, and `historical_range_exceeded` instead of `request_range_exceeded`; a malformed cursor that fails to parse answers 400 `invalid_cursor` instead of `invalid_query_params`. With `0xArchive-Version: 2026-10-01`, malformed cursors on trades, liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 `invalid_cursor`. Without the header, the first six route families treat a malformed cursor as no cursor and return the first page; order flow answers 400 `invalid_query_params`. Malformed trade time inputs answer 400 `invalid_time_range` with the header and 400 `invalid_query_params` without it.<br><br>The response echoes the selected version in its own `0xArchive-Version` header.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseMarketPositionArray](xarchive0/models/api_response_market_position_array.py)</code> -- Get Hyperliquid market positions

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHyperliquidMarketPositionsErrorBody](xarchive0/errors/get_hyperliquid_market_positions_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 409, 429, 503 | <code>[ErrorResponse](xarchive0/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_hyperliquid_market_positions_summary(symbol: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, limit: int | None = 100, cursor: str | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseMarketPositionsSummaryArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Long and short counts, sizes, values, average entries, and top-10 concentration for one market. Without `start` and `end`, one point at the latest live snapshot; with them, one point per committed hour in `[start, end)`, at most 168 hours per page. Billed at 1 credit per 1,000 rows returned, minimum 1 credit per request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hyperliquid_positions.get_hyperliquid_market_positions_summary(
        "BTC", x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseMarketPositionsSummaryArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidMarketPositionsSummaryErrorBody
```

**Async**

```python
try:
    response = await async_client.hyperliquid_positions.get_hyperliquid_market_positions_summary(
        "BTC", x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseMarketPositionsSummaryArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidMarketPositionsSummaryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Hyperliquid perpetual symbol (e.g. BTC). |
| <code>start</code> | <code>[TimeInput](xarchive0/models/unions/time_input.py) \| [TimeInputDict](xarchive0/models/unions/time_input.py) \| None</code> | Inclusive start. Defaults to 24 hours before `end`. Accepts Unix milliseconds or an RFC 3339 UTC string such as `2026-01-01T00:00:00Z`.<br>**Default**: <code>None</code> |
| <code>end</code> | <code>[TimeInput](xarchive0/models/unions/time_input.py) \| [TimeInputDict](xarchive0/models/unions/time_input.py) \| None</code> | Exclusive end. Defaults to now. Accepts Unix milliseconds or an RFC 3339 UTC string such as `2026-01-01T00:00:00Z`.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum rows per page (default 100, max 2000).<br>**Default**: <code>100</code> |
| <code>cursor</code> | <code>str \| None</code> | Opaque pagination cursor: pass `meta.next_cursor` from the previous page unchanged, with the same filters. Omit it for the first page. Keep every other parameter unchanged.<br>**Default**: <code>None</code> |
| <code>x_archive_version0</code> | <code>[XArchiveVersion0OrStr](xarchive0/models/enums/x_archive_version0.py) \| None</code> | Selects the 2026-10 response contract. Send `2026-10-01`; any dated version on or after it selects the same shapes. Without the header every response keeps its existing shape. With it:<br><br>- The data quality routes, `/v1/status/coverage` and `/v1/symbols` answer the standard `{success, data, meta}` envelope.<br>- Record times that are integer milliseconds by default become RFC 3339 UTC strings with millisecond precision, and the integer moves to a `*_ms` field: L4 resting-order `timestamp` (`timestamp_ms`), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood Chain liquidations and liquidation volume. Levels and trigger-levels `snapshot_ts` become RFC 3339 with `snapshot_ts_ms`.<br>- Error bodies carry the contract `error_code` names: `invalid_parameter` instead of `invalid_query_params` and `invalid_path_params`, `historical_depth_exceeded` instead of `history_window_exceeded`, and `historical_range_exceeded` instead of `request_range_exceeded`; a malformed cursor that fails to parse answers 400 `invalid_cursor` instead of `invalid_query_params`. With `0xArchive-Version: 2026-10-01`, malformed cursors on trades, liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 `invalid_cursor`. Without the header, the first six route families treat a malformed cursor as no cursor and return the first page; order flow answers 400 `invalid_query_params`. Malformed trade time inputs answer 400 `invalid_time_range` with the header and 400 `invalid_query_params` without it.<br><br>The response echoes the selected version in its own `0xArchive-Version` header.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseMarketPositionsSummaryArray](xarchive0/models/api_response_market_positions_summary_array.py)</code> -- Get Hyperliquid market positions summary

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHyperliquidMarketPositionsSummaryErrorBody](xarchive0/errors/get_hyperliquid_market_positions_summary_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 429, 503 | <code>[ErrorResponse](xarchive0/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_hyperliquid_wallet_account(address: str, *, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseAccountSummaryArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Clearinghouse account summary of one wallet at the latest live snapshot: account value, margin used, and position totals. Billed at 1 credit per request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hyperliquid_positions.get_hyperliquid_wallet_account(
        "0x31ca8395cf837de08b24da3f660e77761dfb974b", x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseAccountSummaryArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidWalletAccountErrorBody
```

**Async**

```python
try:
    response = await async_client.hyperliquid_positions.get_hyperliquid_wallet_account(
        "0x31ca8395cf837de08b24da3f660e77761dfb974b", x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseAccountSummaryArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidWalletAccountErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>address</code> | <code>str</code> | Wallet address: 0x followed by 40 hex characters (case-insensitive). |
| <code>x_archive_version0</code> | <code>[XArchiveVersion0OrStr](xarchive0/models/enums/x_archive_version0.py) \| None</code> | Selects the 2026-10 response contract. Send `2026-10-01`; any dated version on or after it selects the same shapes. Without the header every response keeps its existing shape. With it:<br><br>- The data quality routes, `/v1/status/coverage` and `/v1/symbols` answer the standard `{success, data, meta}` envelope.<br>- Record times that are integer milliseconds by default become RFC 3339 UTC strings with millisecond precision, and the integer moves to a `*_ms` field: L4 resting-order `timestamp` (`timestamp_ms`), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood Chain liquidations and liquidation volume. Levels and trigger-levels `snapshot_ts` become RFC 3339 with `snapshot_ts_ms`.<br>- Error bodies carry the contract `error_code` names: `invalid_parameter` instead of `invalid_query_params` and `invalid_path_params`, `historical_depth_exceeded` instead of `history_window_exceeded`, and `historical_range_exceeded` instead of `request_range_exceeded`; a malformed cursor that fails to parse answers 400 `invalid_cursor` instead of `invalid_query_params`. With `0xArchive-Version: 2026-10-01`, malformed cursors on trades, liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 `invalid_cursor`. Without the header, the first six route families treat a malformed cursor as no cursor and return the first page; order flow answers 400 `invalid_query_params`. Malformed trade time inputs answer 400 `invalid_time_range` with the header and 400 `invalid_query_params` without it.<br><br>The response echoes the selected version in its own `0xArchive-Version` header.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseAccountSummaryArray](xarchive0/models/api_response_account_summary_array.py)</code> -- Get Hyperliquid wallet account summary

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHyperliquidWalletAccountErrorBody](xarchive0/errors/get_hyperliquid_wallet_account_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429, 503 | <code>[ErrorResponse](xarchive0/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_hyperliquid_wallet_account_history(address: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, limit: int | None = 500, cursor: str | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseAccountSummaryArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Hourly account summaries of one wallet in `[start, end)`, each with `snapshot_ts`. Takes no `symbol` filter. Hourly history starts June 7, 2026 18:00 UTC. Billed at 1 credit per request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hyperliquid_positions.get_hyperliquid_wallet_account_history(
        "0x31ca8395cf837de08b24da3f660e77761dfb974b", x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseAccountSummaryArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidWalletAccountHistoryErrorBody
```

**Async**

```python
try:
    response = await async_client.hyperliquid_positions.get_hyperliquid_wallet_account_history(
        "0x31ca8395cf837de08b24da3f660e77761dfb974b", x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseAccountSummaryArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidWalletAccountHistoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>address</code> | <code>str</code> | Wallet address: 0x followed by 40 hex characters (case-insensitive). |
| <code>start</code> | <code>[TimeInput](xarchive0/models/unions/time_input.py) \| [TimeInputDict](xarchive0/models/unions/time_input.py) \| None</code> | Inclusive start. Defaults to 24 hours before `end`. Accepts Unix milliseconds or an RFC 3339 UTC string such as `2026-01-01T00:00:00Z`.<br>**Default**: <code>None</code> |
| <code>end</code> | <code>[TimeInput](xarchive0/models/unions/time_input.py) \| [TimeInputDict](xarchive0/models/unions/time_input.py) \| None</code> | Exclusive end. Defaults to now. Accepts Unix milliseconds or an RFC 3339 UTC string such as `2026-01-01T00:00:00Z`.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum rows per page (default 500, max 5000).<br>**Default**: <code>500</code> |
| <code>cursor</code> | <code>str \| None</code> | Opaque pagination cursor: pass `meta.next_cursor` from the previous page unchanged, with the same filters. Omit it for the first page. Keep every other parameter unchanged.<br>**Default**: <code>None</code> |
| <code>x_archive_version0</code> | <code>[XArchiveVersion0OrStr](xarchive0/models/enums/x_archive_version0.py) \| None</code> | Selects the 2026-10 response contract. Send `2026-10-01`; any dated version on or after it selects the same shapes. Without the header every response keeps its existing shape. With it:<br><br>- The data quality routes, `/v1/status/coverage` and `/v1/symbols` answer the standard `{success, data, meta}` envelope.<br>- Record times that are integer milliseconds by default become RFC 3339 UTC strings with millisecond precision, and the integer moves to a `*_ms` field: L4 resting-order `timestamp` (`timestamp_ms`), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood Chain liquidations and liquidation volume. Levels and trigger-levels `snapshot_ts` become RFC 3339 with `snapshot_ts_ms`.<br>- Error bodies carry the contract `error_code` names: `invalid_parameter` instead of `invalid_query_params` and `invalid_path_params`, `historical_depth_exceeded` instead of `history_window_exceeded`, and `historical_range_exceeded` instead of `request_range_exceeded`; a malformed cursor that fails to parse answers 400 `invalid_cursor` instead of `invalid_query_params`. With `0xArchive-Version: 2026-10-01`, malformed cursors on trades, liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 `invalid_cursor`. Without the header, the first six route families treat a malformed cursor as no cursor and return the first page; order flow answers 400 `invalid_query_params`. Malformed trade time inputs answer 400 `invalid_time_range` with the header and 400 `invalid_query_params` without it.<br><br>The response echoes the selected version in its own `0xArchive-Version` header.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseAccountSummaryArray](xarchive0/models/api_response_account_summary_array.py)</code> -- Get Hyperliquid wallet account history

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHyperliquidWalletAccountHistoryErrorBody](xarchive0/errors/get_hyperliquid_wallet_account_history_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429, 503 | <code>[ErrorResponse](xarchive0/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_hyperliquid_wallet_position_changes(address: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, symbol: str | None = None, limit: int | None = 500, cursor: str | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponsePositionChangeArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Position change log of one wallet in `[start, end)`: every trade, liquidation, deleverage, or settlement leg with the position before and after, in timestamp order. `end` is clamped to `meta.built_through`. A window too large to answer in time returns an error asking for a narrower one. The change log starts May 25, 2025 15:00 UTC, so as-of reads reach back to then; hourly history starts June 7, 2026 18:00 UTC; live snapshots refresh every 5 minutes. Billed at 1 credit per 1,000 rows returned, minimum 1 credit per request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hyperliquid_positions.get_hyperliquid_wallet_position_changes(
        "0x31ca8395cf837de08b24da3f660e77761dfb974b", x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponsePositionChangeArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidWalletPositionChangesErrorBody
```

**Async**

```python
try:
    response = await async_client.hyperliquid_positions.get_hyperliquid_wallet_position_changes(
        "0x31ca8395cf837de08b24da3f660e77761dfb974b", x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponsePositionChangeArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidWalletPositionChangesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>address</code> | <code>str</code> | Wallet address: 0x followed by 40 hex characters (case-insensitive). |
| <code>start</code> | <code>[TimeInput](xarchive0/models/unions/time_input.py) \| [TimeInputDict](xarchive0/models/unions/time_input.py) \| None</code> | Inclusive start. Defaults to 24 hours before `end`. Accepts Unix milliseconds or an RFC 3339 UTC string such as `2026-01-01T00:00:00Z`.<br>**Default**: <code>None</code> |
| <code>end</code> | <code>[TimeInput](xarchive0/models/unions/time_input.py) \| [TimeInputDict](xarchive0/models/unions/time_input.py) \| None</code> | Exclusive end. Defaults to now. Accepts Unix milliseconds or an RFC 3339 UTC string such as `2026-01-01T00:00:00Z`.<br>**Default**: <code>None</code> |
| <code>symbol</code> | <code>str \| None</code> | Only this perpetual (e.g. BTC).<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum rows per page (default 500, max 5000).<br>**Default**: <code>500</code> |
| <code>cursor</code> | <code>str \| None</code> | Opaque pagination cursor: pass `meta.next_cursor` from the previous page unchanged, with the same filters. Omit it for the first page. Keep every other parameter unchanged.<br>**Default**: <code>None</code> |
| <code>x_archive_version0</code> | <code>[XArchiveVersion0OrStr](xarchive0/models/enums/x_archive_version0.py) \| None</code> | Selects the 2026-10 response contract. Send `2026-10-01`; any dated version on or after it selects the same shapes. Without the header every response keeps its existing shape. With it:<br><br>- The data quality routes, `/v1/status/coverage` and `/v1/symbols` answer the standard `{success, data, meta}` envelope.<br>- Record times that are integer milliseconds by default become RFC 3339 UTC strings with millisecond precision, and the integer moves to a `*_ms` field: L4 resting-order `timestamp` (`timestamp_ms`), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood Chain liquidations and liquidation volume. Levels and trigger-levels `snapshot_ts` become RFC 3339 with `snapshot_ts_ms`.<br>- Error bodies carry the contract `error_code` names: `invalid_parameter` instead of `invalid_query_params` and `invalid_path_params`, `historical_depth_exceeded` instead of `history_window_exceeded`, and `historical_range_exceeded` instead of `request_range_exceeded`; a malformed cursor that fails to parse answers 400 `invalid_cursor` instead of `invalid_query_params`. With `0xArchive-Version: 2026-10-01`, malformed cursors on trades, liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 `invalid_cursor`. Without the header, the first six route families treat a malformed cursor as no cursor and return the first page; order flow answers 400 `invalid_query_params`. Malformed trade time inputs answer 400 `invalid_time_range` with the header and 400 `invalid_query_params` without it.<br><br>The response echoes the selected version in its own `0xArchive-Version` header.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponsePositionChangeArray](xarchive0/models/api_response_position_change_array.py)</code> -- Get Hyperliquid wallet position changes

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHyperliquidWalletPositionChangesErrorBody](xarchive0/errors/get_hyperliquid_wallet_position_changes_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 429, 503 | <code>[ErrorResponse](xarchive0/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_hyperliquid_wallet_positions(address: str, *, timestamp: TimeInput | TimeInputDict | None = None, symbol: str | None = None, limit: int | None = 500, cursor: str | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseWalletPositions</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Open positions of one wallet: the latest live snapshot, or the state at `timestamp`. Hyperliquid core also returns the account summary on the first page of a snapshot read. An empty result reports `account_seen`. The change log starts May 25, 2025 15:00 UTC, so as-of reads reach back to then; hourly history starts June 7, 2026 18:00 UTC; live snapshots refresh every 5 minutes. Billed at 1 credit per 1,000 rows returned, minimum 1 credit per request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hyperliquid_positions.get_hyperliquid_wallet_positions(
        "0x31ca8395cf837de08b24da3f660e77761dfb974b", x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseWalletPositions
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidWalletPositionsErrorBody
```

**Async**

```python
try:
    response = await async_client.hyperliquid_positions.get_hyperliquid_wallet_positions(
        "0x31ca8395cf837de08b24da3f660e77761dfb974b", x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseWalletPositions
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidWalletPositionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>address</code> | <code>str</code> | Wallet address: 0x followed by 40 hex characters (case-insensitive). |
| <code>timestamp</code> | <code>[TimeInput](xarchive0/models/unions/time_input.py) \| [TimeInputDict](xarchive0/models/unions/time_input.py) \| None</code> | As-of instant: the state after every event before it. An exact hour with a committed snapshot serves that snapshot; any other instant is reconstructed (`meta.source: reconstructed`) and clamped to `meta.built_through`. Omit for the latest live snapshot. Accepts Unix milliseconds or an RFC 3339 UTC string such as `2026-01-01T00:00:00Z`.<br>**Default**: <code>None</code> |
| <code>symbol</code> | <code>str \| None</code> | Only this perpetual (e.g. BTC).<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum rows per page (default 500, max 5000).<br>**Default**: <code>500</code> |
| <code>cursor</code> | <code>str \| None</code> | Opaque pagination cursor: pass `meta.next_cursor` from the previous page unchanged, with the same filters. Omit it for the first page. Keep every other parameter unchanged.<br>**Default**: <code>None</code> |
| <code>x_archive_version0</code> | <code>[XArchiveVersion0OrStr](xarchive0/models/enums/x_archive_version0.py) \| None</code> | Selects the 2026-10 response contract. Send `2026-10-01`; any dated version on or after it selects the same shapes. Without the header every response keeps its existing shape. With it:<br><br>- The data quality routes, `/v1/status/coverage` and `/v1/symbols` answer the standard `{success, data, meta}` envelope.<br>- Record times that are integer milliseconds by default become RFC 3339 UTC strings with millisecond precision, and the integer moves to a `*_ms` field: L4 resting-order `timestamp` (`timestamp_ms`), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood Chain liquidations and liquidation volume. Levels and trigger-levels `snapshot_ts` become RFC 3339 with `snapshot_ts_ms`.<br>- Error bodies carry the contract `error_code` names: `invalid_parameter` instead of `invalid_query_params` and `invalid_path_params`, `historical_depth_exceeded` instead of `history_window_exceeded`, and `historical_range_exceeded` instead of `request_range_exceeded`; a malformed cursor that fails to parse answers 400 `invalid_cursor` instead of `invalid_query_params`. With `0xArchive-Version: 2026-10-01`, malformed cursors on trades, liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 `invalid_cursor`. Without the header, the first six route families treat a malformed cursor as no cursor and return the first page; order flow answers 400 `invalid_query_params`. Malformed trade time inputs answer 400 `invalid_time_range` with the header and 400 `invalid_query_params` without it.<br><br>The response echoes the selected version in its own `0xArchive-Version` header.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseWalletPositions](xarchive0/models/api_response_wallet_positions.py)</code> -- Get Hyperliquid wallet positions

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHyperliquidWalletPositionsErrorBody](xarchive0/errors/get_hyperliquid_wallet_positions_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 429, 503 | <code>[ErrorResponse](xarchive0/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_hyperliquid_wallet_positions_history(address: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, symbol: str | None = None, limit: int | None = 500, cursor: str | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponsePositionArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Hourly position rows of one wallet in `[start, end)`, one row per open position per committed hour, each with `snapshot_ts`. The change log starts May 25, 2025 15:00 UTC, so as-of reads reach back to then; hourly history starts June 7, 2026 18:00 UTC; live snapshots refresh every 5 minutes. Billed at 1 credit per 1,000 rows returned, minimum 1 credit per request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hyperliquid_positions.get_hyperliquid_wallet_positions_history(
        "0x31ca8395cf837de08b24da3f660e77761dfb974b", x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponsePositionArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidWalletPositionsHistoryErrorBody
```

**Async**

```python
try:
    response = await async_client.hyperliquid_positions.get_hyperliquid_wallet_positions_history(
        "0x31ca8395cf837de08b24da3f660e77761dfb974b", x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponsePositionArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidWalletPositionsHistoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>address</code> | <code>str</code> | Wallet address: 0x followed by 40 hex characters (case-insensitive). |
| <code>start</code> | <code>[TimeInput](xarchive0/models/unions/time_input.py) \| [TimeInputDict](xarchive0/models/unions/time_input.py) \| None</code> | Inclusive start. Defaults to 24 hours before `end`. Accepts Unix milliseconds or an RFC 3339 UTC string such as `2026-01-01T00:00:00Z`.<br>**Default**: <code>None</code> |
| <code>end</code> | <code>[TimeInput](xarchive0/models/unions/time_input.py) \| [TimeInputDict](xarchive0/models/unions/time_input.py) \| None</code> | Exclusive end. Defaults to now. Accepts Unix milliseconds or an RFC 3339 UTC string such as `2026-01-01T00:00:00Z`.<br>**Default**: <code>None</code> |
| <code>symbol</code> | <code>str \| None</code> | Only this perpetual (e.g. BTC).<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum rows per page (default 500, max 5000).<br>**Default**: <code>500</code> |
| <code>cursor</code> | <code>str \| None</code> | Opaque pagination cursor: pass `meta.next_cursor` from the previous page unchanged, with the same filters. Omit it for the first page. Keep every other parameter unchanged.<br>**Default**: <code>None</code> |
| <code>x_archive_version0</code> | <code>[XArchiveVersion0OrStr](xarchive0/models/enums/x_archive_version0.py) \| None</code> | Selects the 2026-10 response contract. Send `2026-10-01`; any dated version on or after it selects the same shapes. Without the header every response keeps its existing shape. With it:<br><br>- The data quality routes, `/v1/status/coverage` and `/v1/symbols` answer the standard `{success, data, meta}` envelope.<br>- Record times that are integer milliseconds by default become RFC 3339 UTC strings with millisecond precision, and the integer moves to a `*_ms` field: L4 resting-order `timestamp` (`timestamp_ms`), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood Chain liquidations and liquidation volume. Levels and trigger-levels `snapshot_ts` become RFC 3339 with `snapshot_ts_ms`.<br>- Error bodies carry the contract `error_code` names: `invalid_parameter` instead of `invalid_query_params` and `invalid_path_params`, `historical_depth_exceeded` instead of `history_window_exceeded`, and `historical_range_exceeded` instead of `request_range_exceeded`; a malformed cursor that fails to parse answers 400 `invalid_cursor` instead of `invalid_query_params`. With `0xArchive-Version: 2026-10-01`, malformed cursors on trades, liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 `invalid_cursor`. Without the header, the first six route families treat a malformed cursor as no cursor and return the first page; order flow answers 400 `invalid_query_params`. Malformed trade time inputs answer 400 `invalid_time_range` with the header and 400 `invalid_query_params` without it.<br><br>The response echoes the selected version in its own `0xArchive-Version` header.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponsePositionArray](xarchive0/models/api_response_position_array.py)</code> -- Get Hyperliquid wallet position history

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHyperliquidWalletPositionsHistoryErrorBody](xarchive0/errors/get_hyperliquid_wallet_positions_history_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 429, 503 | <code>[ErrorResponse](xarchive0/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## HyperliquidTrades

> Source: [HyperliquidTrades](xarchive0/apis/hyperliquid_trades.py)

<details>
<summary><code>def get_hyperliquid_trades(symbol: str, *, start: int | None = None, end: int | None = None, cursor: str | None = None, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None) -> ApiResponseTradeArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get historical trades (fills) for a coin within a time range. Includes full execution details like fees, PnL, and position direction. Data available from April 2023. History before 2025-03-22 comes from a capped per-user API backfill and is incomplete, especially for maker-side and high-volume activity.

**Pagination:** Use the `cursor` parameter with the value from the previous response's `next_cursor` for efficient pagination.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hyperliquid_trades.get_hyperliquid_trades("BTC")
    # TODO: Handle 'response' of type ApiResponseTradeArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidTradesErrorBody
```

**Async**

```python
try:
    response = await async_client.hyperliquid_trades.get_hyperliquid_trades("BTC")
    # TODO: Handle 'response' of type ApiResponseTradeArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidTradesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Trading pair symbol (e.g., BTC, ETH, SOL) |
| <code>start</code> | <code>int \| None</code> | Start timestamp in Unix milliseconds. Defaults to 24h ago.<br>**Default**: <code>None</code> |
| <code>end</code> | <code>int \| None</code> | End timestamp in Unix milliseconds. Defaults to now.<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>str \| None</code> | Cursor for pagination (use the value from previous response's `next_cursor`)<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of results (default: 100, max: 1000)<br>**Default**: <code>100</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseTradeArray](xarchive0/models/api_response_trade_array.py)</code> -- List of trades with cursor for next page

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHyperliquidTradesErrorBody](xarchive0/errors/get_hyperliquid_trades_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## HyperliquidWallets

> Source: [HyperliquidWallets](xarchive0/apis/hyperliquid_wallets.py)

<details>
<summary><code>def classify_hyperliquid_wallets(*, min_orders: int | None = 100, min_volume_usd: float | None = 0.0, sort: SortOrStr | None = Sort.TOTAL_ORDERS, order: OrderOrStr | None = Order.DESC, limit: int | None = 100, offset: int | None = 0, uses_twap: bool | None = None, uses_priority_gas: bool | None = None, min_cancel_rate: float | None = None, max_cancel_rate: float | None = None, date: Date | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseWalletClassifyData</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Return precomputed daily behavioral metrics for active Hyperliquid wallets with filtering, sorting, and pagination. Explicit endpoint cost is 10 credits per request, with row-based metering applied to returned wallet count where enabled.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hyperliquid_wallets.classify_hyperliquid_wallets(date=date(2026, 6, 16))
    # TODO: Handle 'response' of type ApiResponseWalletClassifyData
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ClassifyHyperliquidWalletsErrorBody
```

**Async**

```python
try:
    response = await async_client.hyperliquid_wallets.classify_hyperliquid_wallets(date=date(2026, 6, 16))
    # TODO: Handle 'response' of type ApiResponseWalletClassifyData
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ClassifyHyperliquidWalletsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>min_orders</code> | <code>int \| None</code> | Minimum order count. Default 100.<br>**Default**: <code>100</code> |
| <code>min_volume_usd</code> | <code>float \| None</code> | Minimum fill volume in USD.<br>**Default**: <code>0.0</code> |
| <code>sort</code> | <code>[SortOrStr](xarchive0/models/enums/sort.py) \| None</code> | Metric to sort by.<br>**Default**: <code>Sort.TOTAL_ORDERS</code> |
| <code>order</code> | <code>[OrderOrStr](xarchive0/models/enums/order.py) \| None</code> | Sort order.<br>**Default**: <code>Order.DESC</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum wallets to return (default: 100, max: 1000).<br>**Default**: <code>100</code> |
| <code>offset</code> | <code>int \| None</code> | Pagination offset. Capped at 100000.<br>**Default**: <code>0</code> |
| <code>uses_twap</code> | <code>bool \| None</code> | Filter wallets by TWAP usage.<br>**Default**: <code>None</code> |
| <code>uses_priority_gas</code> | <code>bool \| None</code> | Filter wallets by priority-gas usage.<br>**Default**: <code>None</code> |
| <code>min_cancel_rate</code> | <code>float \| None</code> | Minimum cancel rate, from 0.0 to 1.0.<br>**Default**: <code>None</code> |
| <code>max_cancel_rate</code> | <code>float \| None</code> | Maximum cancel rate, from 0.0 to 1.0.<br>**Default**: <code>None</code> |
| <code>date</code> | <code>Date \| None</code> | Daily snapshot date (YYYY-MM-DD). Defaults to yesterday.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseWalletClassifyData](xarchive0/models/api_response_wallet_classify_data.py)</code> -- Wallet classification results

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[ClassifyHyperliquidWalletsErrorBody](xarchive0/errors/classify_hyperliquid_wallets_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## HyperliquidSpot

> Source: [HyperliquidSpot](xarchive0/apis/hyperliquid_spot.py)

<details>
<summary><code>def get_hyperliquid_spot_freshness(symbol: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResponseSpotFreshness</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Check when Spot order book, trade, L4, orders, and TWAP data was last updated for a Hyperliquid Spot pair.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hyperliquid_spot.get_hyperliquid_spot_freshness("HYPE-USDC")
    # TODO: Handle 'response' of type ApiResponseSpotFreshness
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidSpotFreshnessErrorBody
```

**Async**

```python
try:
    response = await async_client.hyperliquid_spot.get_hyperliquid_spot_freshness("HYPE-USDC")
    # TODO: Handle 'response' of type ApiResponseSpotFreshness
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidSpotFreshnessErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Hyperliquid Spot pair symbol, for example HYPE-USDC |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseSpotFreshness](xarchive0/models/api_response_spot_freshness.py)</code> -- Hyperliquid Spot freshness data

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHyperliquidSpotFreshnessErrorBody](xarchive0/errors/get_hyperliquid_spot_freshness_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 404, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_hyperliquid_spot_l4_diffs(symbol: str, *, start: int | None = None, end: int | None = None, cursor: str | None = None, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None) -> V1HyperliquidSpotOrderbookL4DiffsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get per-order diff events for Hyperliquid Spot L4 reconstruction. Diff items may include an optional insert_before field (order ID or null): for a new ALO order granted queue priority, it names the resting order this one is inserted ahead of within its price level. null or absent means tail append. Present on data from 2026-07-21 onward.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hyperliquid_spot.get_hyperliquid_spot_l4_diffs(
        "HYPE-USDC", start=1704067200000, end=1704070800000
    )
    # TODO: Handle 'response' of type V1HyperliquidSpotOrderbookL4DiffsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidSpotL4DiffsErrorBody
```

**Async**

```python
try:
    response = await async_client.hyperliquid_spot.get_hyperliquid_spot_l4_diffs(
        "HYPE-USDC", start=1704067200000, end=1704070800000
    )
    # TODO: Handle 'response' of type V1HyperliquidSpotOrderbookL4DiffsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidSpotL4DiffsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Hyperliquid Spot pair symbol, for example HYPE-USDC |
| <code>start</code> | <code>int \| None</code> | Start of the requested window as a Unix timestamp in milliseconds. ISO 8601 strings are rejected.<br>**Default**: <code>None</code> |
| <code>end</code> | <code>int \| None</code> | End of the requested window as a Unix timestamp in milliseconds. ISO 8601 strings are rejected.<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>str \| None</code> | Cursor for pagination. Use the value from the previous response metadata.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of records to return.<br>**Default**: <code>100</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[V1HyperliquidSpotOrderbookL4DiffsResponse](xarchive0/models/v1_hyperliquid_spot_orderbook_l4_diffs_response.py)</code> -- L4 orderbook diff events

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHyperliquidSpotL4DiffsErrorBody](xarchive0/errors/get_hyperliquid_spot_l4_diffs_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_hyperliquid_spot_l4_history(symbol: str, *, start: int | None = None, end: int | None = None, cursor: int | None = None, limit: int | None = 10, request_options: RequestOptionsOrDict | None = None) -> ApiResponseL4OrderBookArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get historical Hyperliquid Spot L4 order book reconstruction windows. Within each price level, bids and asks are ordered by true queue priority (ALO priority insertions included), not by placement time. Depth truncation is by order count, so the orders at a depth cut can differ from responses served before 2026-07-21.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hyperliquid_spot.get_hyperliquid_spot_l4_history(
        "HYPE-USDC", start=1704067200000, end=1704070800000
    )
    # TODO: Handle 'response' of type ApiResponseL4OrderBookArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidSpotL4HistoryErrorBody
```

**Async**

```python
try:
    response = await async_client.hyperliquid_spot.get_hyperliquid_spot_l4_history(
        "HYPE-USDC", start=1704067200000, end=1704070800000
    )
    # TODO: Handle 'response' of type ApiResponseL4OrderBookArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidSpotL4HistoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Hyperliquid Spot pair symbol, for example HYPE-USDC |
| <code>start</code> | <code>int \| None</code> | Start of the requested window as a Unix timestamp in milliseconds. ISO 8601 strings are rejected.<br>**Default**: <code>None</code> |
| <code>end</code> | <code>int \| None</code> | End of the requested window as a Unix timestamp in milliseconds. ISO 8601 strings are rejected.<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>int \| None</code> | Timestamp cursor in Unix milliseconds from the previous response metadata.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of records to return (default: 10, hard cap: 10).<br>**Default**: <code>10</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseL4OrderBookArray](xarchive0/models/api_response_l4_order_book_array.py)</code> -- Typed L4 orderbook checkpoint array

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHyperliquidSpotL4HistoryErrorBody](xarchive0/errors/get_hyperliquid_spot_l4_history_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_hyperliquid_spot_l4_orderbook(symbol: str, *, timestamp: int | None = None, depth: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseL4OrderBook</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get the L4 order-level reconstruction checkpoint for a Hyperliquid Spot pair. Within each price level, bids and asks are ordered by true queue priority (ALO priority insertions included), not by placement time. Depth truncation is by order count, so the orders at a depth cut can differ from responses served before 2026-07-21.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hyperliquid_spot.get_hyperliquid_spot_l4_orderbook("HYPE-USDC", timestamp=1767225600000, depth=20)
    # TODO: Handle 'response' of type ApiResponseL4OrderBook
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidSpotL4OrderbookErrorBody
```

**Async**

```python
try:
    response = await async_client.hyperliquid_spot.get_hyperliquid_spot_l4_orderbook(
        "HYPE-USDC", timestamp=1767225600000, depth=20
    )
    # TODO: Handle 'response' of type ApiResponseL4OrderBook
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidSpotL4OrderbookErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Hyperliquid Spot pair symbol, for example HYPE-USDC |
| <code>timestamp</code> | <code>int \| None</code> | Unix timestamp in milliseconds for the Hyperliquid Spot snapshot. If omitted, returns the latest snapshot. ISO 8601 strings are rejected.<br>**Default**: <code>None</code> |
| <code>depth</code> | <code>int \| None</code> | Maximum number of resting orders retained per side for this Hyperliquid Spot L4 snapshot. Omit for the full stored depth.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseL4OrderBook](xarchive0/models/api_response_l4_order_book.py)</code> -- Typed L4 orderbook snapshot

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHyperliquidSpotL4OrderbookErrorBody](xarchive0/errors/get_hyperliquid_spot_l4_orderbook_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_hyperliquid_spot_order_history(symbol: str, *, start: int | None = None, end: int | None = None, cursor: str | None = None, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None) -> V1HyperliquidSpotOrdersHistoryResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get historical order events for a Hyperliquid Spot pair.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hyperliquid_spot.get_hyperliquid_spot_order_history(
        "HYPE-USDC", start=1767225600000, end=1767225600000
    )
    # TODO: Handle 'response' of type V1HyperliquidSpotOrdersHistoryResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidSpotOrderHistoryErrorBody
```

**Async**

```python
try:
    response = await async_client.hyperliquid_spot.get_hyperliquid_spot_order_history(
        "HYPE-USDC", start=1767225600000, end=1767225600000
    )
    # TODO: Handle 'response' of type V1HyperliquidSpotOrdersHistoryResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidSpotOrderHistoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Hyperliquid Spot pair symbol, for example HYPE-USDC |
| <code>start</code> | <code>int \| None</code> | Start timestamp, Unix milliseconds (e.g. 1767225600000)<br>**Default**: <code>None</code> |
| <code>end</code> | <code>int \| None</code> | End timestamp, Unix milliseconds<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>str \| None</code> | Cursor for pagination. Use the value from the previous response metadata.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of records to return.<br>**Default**: <code>100</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[V1HyperliquidSpotOrdersHistoryResponse](xarchive0/models/v1_hyperliquid_spot_orders_history_response.py)</code> -- Order lifecycle events

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHyperliquidSpotOrderHistoryErrorBody](xarchive0/errors/get_hyperliquid_spot_order_history_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_hyperliquid_spot_orderbook(symbol: str, *, timestamp: TimestampModel | TimestampModelDict | None = None, depth: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseOrderBook</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get the latest Hyperliquid Spot order book snapshot for a pair, or a historical snapshot when timestamp is supplied.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hyperliquid_spot.get_hyperliquid_spot_orderbook("HYPE-USDC", depth=20)
    # TODO: Handle 'response' of type ApiResponseOrderBook
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidSpotOrderbookErrorBody
```

**Async**

```python
try:
    response = await async_client.hyperliquid_spot.get_hyperliquid_spot_orderbook("HYPE-USDC", depth=20)
    # TODO: Handle 'response' of type ApiResponseOrderBook
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidSpotOrderbookErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Hyperliquid Spot pair symbol, for example HYPE-USDC |
| <code>timestamp</code> | <code>[TimestampModel](xarchive0/models/unions/timestamp_model.py) \| [TimestampModelDict](xarchive0/models/unions/timestamp_model.py) \| None</code> | Timestamp for historical lookup. Supports the timestamp format used by the route family.<br>**Default**: <code>None</code> |
| <code>depth</code> | <code>int \| None</code> | Number of price levels per side.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseOrderBook](xarchive0/models/api_response_order_book.py)</code> -- Order book snapshot

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHyperliquidSpotOrderbookErrorBody](xarchive0/errors/get_hyperliquid_spot_orderbook_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 404, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_hyperliquid_spot_pair(symbol: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResponseSpotPair</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get metadata for one Hyperliquid Spot pair.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hyperliquid_spot.get_hyperliquid_spot_pair("HYPE-USDC")
    # TODO: Handle 'response' of type ApiResponseSpotPair
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidSpotPairErrorBody
```

**Async**

```python
try:
    response = await async_client.hyperliquid_spot.get_hyperliquid_spot_pair("HYPE-USDC")
    # TODO: Handle 'response' of type ApiResponseSpotPair
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidSpotPairErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Hyperliquid Spot pair symbol, for example HYPE-USDC |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseSpotPair](xarchive0/models/api_response_spot_pair.py)</code> -- Hyperliquid Spot pair metadata

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHyperliquidSpotPairErrorBody](xarchive0/errors/get_hyperliquid_spot_pair_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 404, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_hyperliquid_spot_pairs(*, request_options: RequestOptionsOrDict | None = None) -> ApiResponseSpotPairArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List Hyperliquid Spot pairs available through 0xArchive.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hyperliquid_spot.get_hyperliquid_spot_pairs()
    # TODO: Handle 'response' of type ApiResponseSpotPairArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidSpotPairsErrorBody
```

**Async**

```python
try:
    response = await async_client.hyperliquid_spot.get_hyperliquid_spot_pairs()
    # TODO: Handle 'response' of type ApiResponseSpotPairArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidSpotPairsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseSpotPairArray](xarchive0/models/api_response_spot_pair_array.py)</code> -- List of Hyperliquid Spot pairs

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHyperliquidSpotPairsErrorBody](xarchive0/errors/get_hyperliquid_spot_pairs_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_hyperliquid_spot_trades(symbol: str, *, start: Start | StartDict | None = None, end: End | EndDict | None = None, cursor: str | None = None, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None) -> ApiResponseTradeArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get bounded historical trades for a Hyperliquid Spot pair.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hyperliquid_spot.get_hyperliquid_spot_trades("HYPE-USDC")
    # TODO: Handle 'response' of type ApiResponseTradeArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidSpotTradesErrorBody
```

**Async**

```python
try:
    response = await async_client.hyperliquid_spot.get_hyperliquid_spot_trades("HYPE-USDC")
    # TODO: Handle 'response' of type ApiResponseTradeArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidSpotTradesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Hyperliquid Spot pair symbol, for example HYPE-USDC |
| <code>start</code> | <code>[Start](xarchive0/models/unions/start.py) \| [StartDict](xarchive0/models/unions/start.py) \| None</code> | Start timestamp for bounded historical queries.<br>**Default**: <code>None</code> |
| <code>end</code> | <code>[End](xarchive0/models/unions/end.py) \| [EndDict](xarchive0/models/unions/end.py) \| None</code> | End timestamp for bounded historical queries.<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>str \| None</code> | Cursor for pagination. Use the value from the previous response metadata.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of records to return.<br>**Default**: <code>100</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseTradeArray](xarchive0/models/api_response_trade_array.py)</code> -- List of trades with cursor for next page

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHyperliquidSpotTradesErrorBody](xarchive0/errors/get_hyperliquid_spot_trades_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_hyperliquid_spot_twap(symbol: str, *, start: Start | StartDict | None = None, end: End | EndDict | None = None, cursor: str | None = None, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None) -> ApiResponseSpotTwapArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get TWAP data for a Hyperliquid Spot pair.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hyperliquid_spot.get_hyperliquid_spot_twap("HYPE-USDC")
    # TODO: Handle 'response' of type ApiResponseSpotTwapArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidSpotTwapErrorBody
```

**Async**

```python
try:
    response = await async_client.hyperliquid_spot.get_hyperliquid_spot_twap("HYPE-USDC")
    # TODO: Handle 'response' of type ApiResponseSpotTwapArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidSpotTwapErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Hyperliquid Spot pair symbol, for example HYPE-USDC |
| <code>start</code> | <code>[Start](xarchive0/models/unions/start.py) \| [StartDict](xarchive0/models/unions/start.py) \| None</code> | Start timestamp for bounded historical queries.<br>**Default**: <code>None</code> |
| <code>end</code> | <code>[End](xarchive0/models/unions/end.py) \| [EndDict](xarchive0/models/unions/end.py) \| None</code> | End timestamp for bounded historical queries.<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>str \| None</code> | Cursor for pagination. Use the value from the previous response metadata.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of records to return.<br>**Default**: <code>100</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseSpotTwapArray](xarchive0/models/api_response_spot_twap_array.py)</code> -- Hyperliquid Spot TWAP data

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHyperliquidSpotTwapErrorBody](xarchive0/errors/get_hyperliquid_spot_twap_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 404, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_hyperliquid_spot_user_twap(user: str, *, start: Start | StartDict | None = None, end: End | EndDict | None = None, cursor: str | None = None, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None) -> ApiResponseSpotTwapArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get TWAP data scoped to a Hyperliquid user address.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hyperliquid_spot.get_hyperliquid_spot_user_twap("0x0000000000000000000000000000000000000000")
    # TODO: Handle 'response' of type ApiResponseSpotTwapArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidSpotUserTwapErrorBody
```

**Async**

```python
try:
    response = await async_client.hyperliquid_spot.get_hyperliquid_spot_user_twap(
        "0x0000000000000000000000000000000000000000"
    )
    # TODO: Handle 'response' of type ApiResponseSpotTwapArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidSpotUserTwapErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>user</code> | <code>str</code> | Hyperliquid user address. |
| <code>start</code> | <code>[Start](xarchive0/models/unions/start.py) \| [StartDict](xarchive0/models/unions/start.py) \| None</code> | Start timestamp for bounded historical queries.<br>**Default**: <code>None</code> |
| <code>end</code> | <code>[End](xarchive0/models/unions/end.py) \| [EndDict](xarchive0/models/unions/end.py) \| None</code> | End timestamp for bounded historical queries.<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>str \| None</code> | Cursor for pagination. Use the value from the previous response metadata.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of records to return.<br>**Default**: <code>100</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseSpotTwapArray](xarchive0/models/api_response_spot_twap_array.py)</code> -- Hyperliquid Spot user TWAP data

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHyperliquidSpotUserTwapErrorBody](xarchive0/errors/get_hyperliquid_spot_user_twap_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 404, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_spot_trades_recent(symbol: str, *, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None) -> ApiResponseTradeArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get the most recent trades for a Hyperliquid spot pair, ordered by timestamp descending.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hyperliquid_spot.get_spot_trades_recent("HYPE-USDC")
    # TODO: Handle 'response' of type ApiResponseTradeArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSpotTradesRecentErrorBody
```

**Async**

```python
try:
    response = await async_client.hyperliquid_spot.get_spot_trades_recent("HYPE-USDC")
    # TODO: Handle 'response' of type ApiResponseTradeArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSpotTradesRecentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Spot trading pair symbol in dashed form (e.g., HYPE-USDC, PURR-USDC) |
| <code>limit</code> | <code>int \| None</code> | Number of trades to return (default: 100, max: 10000)<br>**Default**: <code>100</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseTradeArray](xarchive0/models/api_response_trade_array.py)</code> -- List of recent trades

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetSpotTradesRecentErrorBody](xarchive0/errors/get_spot_trades_recent_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## HyperliquidSpotCandles

> Source: [HyperliquidSpotCandles](xarchive0/apis/hyperliquid_spot_candles.py)

<details>
<summary><code>def get_spot_candles(symbol: str, *, start: int | None = None, end: int | None = None, interval: Interval0XArchiveHip3BuilderPerpsCandlesApiOrStr | None = Interval0XArchiveHip3BuilderPerpsCandlesApi._1H, cursor: str | None = None, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None) -> ApiResponseCandleArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Historical OHLCV candle data for a Hyperliquid spot pair, aggregated from archived spot trade data. Coverage matches archived spot trade history, beginning 2025-03-22.

**Available Intervals:** 1m, 5m, 15m, 30m, 1h, 4h, 1d, 1w

**Pagination:** Use the `cursor` parameter with the value from the previous response's `next_cursor`.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hyperliquid_spot_candles.get_spot_candles("PURR-USDC")
    # TODO: Handle 'response' of type ApiResponseCandleArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSpotCandlesErrorBody
```

**Async**

```python
try:
    response = await async_client.hyperliquid_spot_candles.get_spot_candles("PURR-USDC")
    # TODO: Handle 'response' of type ApiResponseCandleArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSpotCandlesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Spot pair symbol. Accepts dashed canonical (`PURR-USDC`, `HYPE-USDC`), the wire-format coin (`@107`), or a bare base-token name (`HFUN`). |
| <code>start</code> | <code>int \| None</code> | Start timestamp in Unix milliseconds. Defaults to 24h ago.<br>**Default**: <code>None</code> |
| <code>end</code> | <code>int \| None</code> | End timestamp in Unix milliseconds. Defaults to now.<br>**Default**: <code>None</code> |
| <code>interval</code> | <code>[Interval0XArchiveHip3BuilderPerpsCandlesApiOrStr](xarchive0/models/enums/interval0_x_archive_hip3_builder_perps_candles_api.py) \| None</code> | Candle interval (default: 1h)<br>**Default**: <code>Interval0XArchiveHip3BuilderPerpsCandlesApi._1H</code> |
| <code>cursor</code> | <code>str \| None</code> | Cursor for pagination (use the value from previous response's `next_cursor`)<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of results (default: 100, max: 1000)<br>**Default**: <code>100</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseCandleArray](xarchive0/models/api_response_candle_array.py)</code> -- List of OHLCV candles with cursor for next page

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetSpotCandlesErrorBody](xarchive0/errors/get_spot_candles_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## HyperliquidSpotOrderBook

> Source: [HyperliquidSpotOrderBook](xarchive0/apis/hyperliquid_spot_order_book.py)

<details>
<summary><code>def get_hyperliquid_spot_orderbook_history(symbol: str, *, start: int | None = None, end: int | None = None, cursor: str | None = None, limit: int | None = 100, depth: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseOrderBookArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get historical Hyperliquid Spot L2 order book snapshots for a pair. The route is scoped to Spot pair symbols such as `HYPE-USDC`; do not use core perp symbols or HIP identifiers. Explicit endpoint cost is 5 credits per request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.hyperliquid_spot_order_book.get_hyperliquid_spot_orderbook_history("HYPE-USDC", depth=20)
    # TODO: Handle 'response' of type ApiResponseOrderBookArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidSpotOrderbookHistoryErrorBody
```

**Async**

```python
try:
    response = await async_client.hyperliquid_spot_order_book.get_hyperliquid_spot_orderbook_history(
        "HYPE-USDC", depth=20
    )
    # TODO: Handle 'response' of type ApiResponseOrderBookArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetHyperliquidSpotOrderbookHistoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Hyperliquid Spot pair symbol, for example HYPE-USDC. |
| <code>start</code> | <code>int \| None</code> | Start timestamp in Unix milliseconds. Defaults depend on the route family.<br>**Default**: <code>None</code> |
| <code>end</code> | <code>int \| None</code> | End timestamp in Unix milliseconds. Defaults to now.<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>str \| None</code> | Cursor for pagination. Use the value from the previous response metadata.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of results (default: 100, max: 1000)<br>**Default**: <code>100</code> |
| <code>depth</code> | <code>int \| None</code> | Number of price levels per side.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseOrderBookArray](xarchive0/models/api_response_order_book_array.py)</code> -- Spot order book snapshots

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetHyperliquidSpotOrderbookHistoryErrorBody](xarchive0/errors/get_hyperliquid_spot_orderbook_history_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Legacy

> Source: [Legacy](xarchive0/apis/legacy.py)

<details>
<summary><code>def get_current_funding(symbol: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResponseFundingRate</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

**Deprecated:** Use `/v1/hyperliquid/funding/{symbol}/current` or `/v1/lighter/funding/{symbol}/current` instead.

Get the latest funding rate for a coin.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.legacy.get_current_funding("BTC")
    # TODO: Handle 'response' of type ApiResponseFundingRate
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCurrentFundingErrorBody
```

**Async**

```python
try:
    response = await async_client.legacy.get_current_funding("BTC")
    # TODO: Handle 'response' of type ApiResponseFundingRate
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCurrentFundingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Trading pair symbol (e.g., BTC, ETH, SOL) |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseFundingRate](xarchive0/models/api_response_funding_rate.py)</code> -- Current funding rate

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetCurrentFundingErrorBody](xarchive0/errors/get_current_funding_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 404, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_current_open_interest(symbol: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResponseOpenInterest</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

**Deprecated:** Use `/v1/hyperliquid/openinterest/{symbol}/current` or `/v1/lighter/openinterest/{symbol}/current` instead.

Get the latest open interest value and market context.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.legacy.get_current_open_interest("BTC")
    # TODO: Handle 'response' of type ApiResponseOpenInterest
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCurrentOpenInterestErrorBody
```

**Async**

```python
try:
    response = await async_client.legacy.get_current_open_interest("BTC")
    # TODO: Handle 'response' of type ApiResponseOpenInterest
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCurrentOpenInterestErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Trading pair symbol (e.g., BTC, ETH, SOL) |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseOpenInterest](xarchive0/models/api_response_open_interest.py)</code> -- Current open interest

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetCurrentOpenInterestErrorBody](xarchive0/errors/get_current_open_interest_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 404, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_funding_history(symbol: str, *, start: int | None = None, end: int | None = None, cursor: int | None = None, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None) -> ApiResponseFundingRateArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

**Deprecated:** Use `/v1/hyperliquid/funding/{symbol}` or `/v1/lighter/funding/{symbol}` instead.

Get historical funding rates. Funding is settled every 8 hours on Hyperliquid.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.legacy.get_funding_history("BTC")
    # TODO: Handle 'response' of type ApiResponseFundingRateArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetFundingHistoryErrorBody
```

**Async**

```python
try:
    response = await async_client.legacy.get_funding_history("BTC")
    # TODO: Handle 'response' of type ApiResponseFundingRateArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetFundingHistoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Trading pair symbol (e.g., BTC, ETH, SOL) |
| <code>start</code> | <code>int \| None</code> | Start timestamp in Unix milliseconds. Defaults to 24h ago.<br>**Default**: <code>None</code> |
| <code>end</code> | <code>int \| None</code> | End timestamp in Unix milliseconds. Defaults to now.<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>int \| None</code> | Cursor for pagination (timestamp from previous response's `next_cursor`). If not provided, starts from the beginning of the range.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of results (default: 100, max: 1000)<br>**Default**: <code>100</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseFundingRateArray](xarchive0/models/api_response_funding_rate_array.py)</code> -- Funding rate history

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetFundingHistoryErrorBody](xarchive0/errors/get_funding_history_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_instrument(symbol: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResponseInstrument</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

**Deprecated:** Use `/v1/hyperliquid/instruments/{symbol}` or `/v1/lighter/instruments/{symbol}` instead.

Get details for a specific trading instrument.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.legacy.get_instrument("BTC")
    # TODO: Handle 'response' of type ApiResponseInstrument
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetInstrumentErrorBody
```

**Async**

```python
try:
    response = await async_client.legacy.get_instrument("BTC")
    # TODO: Handle 'response' of type ApiResponseInstrument
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetInstrumentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Trading pair symbol (e.g., BTC, ETH, SOL) |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseInstrument](xarchive0/models/api_response_instrument.py)</code> -- Instrument details

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetInstrumentErrorBody](xarchive0/errors/get_instrument_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 404, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_open_interest(symbol: str, *, start: int | None = None, end: int | None = None, cursor: int | None = None, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None) -> ApiResponseOpenInterestArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

**Deprecated:** Use `/v1/hyperliquid/openinterest/{symbol}` or `/v1/lighter/openinterest/{symbol}` instead.

Get historical open interest data with associated market context (mark price, oracle price, volume, etc.).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.legacy.get_open_interest("BTC")
    # TODO: Handle 'response' of type ApiResponseOpenInterestArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetOpenInterestErrorBody
```

**Async**

```python
try:
    response = await async_client.legacy.get_open_interest("BTC")
    # TODO: Handle 'response' of type ApiResponseOpenInterestArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetOpenInterestErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Trading pair symbol (e.g., BTC, ETH, SOL) |
| <code>start</code> | <code>int \| None</code> | Start timestamp in Unix milliseconds. Defaults to 24h ago.<br>**Default**: <code>None</code> |
| <code>end</code> | <code>int \| None</code> | End timestamp in Unix milliseconds. Defaults to now.<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>int \| None</code> | Cursor for pagination (timestamp from previous response's `next_cursor`). If not provided, starts from the beginning of the range.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of results (default: 100, max: 1000)<br>**Default**: <code>100</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseOpenInterestArray](xarchive0/models/api_response_open_interest_array.py)</code> -- Open interest data

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetOpenInterestErrorBody](xarchive0/errors/get_open_interest_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_orderbook(symbol: str, *, timestamp: int | None = None, depth: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseOrderBook</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

**Deprecated:** Use `/v1/hyperliquid/orderbook/{symbol}` for the native 20-level Hyperliquid snapshot or `/v1/hyperliquid/orderbook/{symbol}/l2` for full-depth aggregated L2. Use `/v1/lighter/orderbook/{symbol}` for Lighter.

Get the latest deprecated compatibility order book snapshot for a coin, or at a specific timestamp. This Hyperliquid compatibility route is capped at the native 20 price levels per side.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.legacy.get_orderbook("BTC", timestamp=1704067200000, depth=20)
    # TODO: Handle 'response' of type ApiResponseOrderBook
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetOrderbookErrorBody
```

**Async**

```python
try:
    response = await async_client.legacy.get_orderbook("BTC", timestamp=1704067200000, depth=20)
    # TODO: Handle 'response' of type ApiResponseOrderBook
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetOrderbookErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Trading pair symbol (e.g., BTC, ETH, SOL) |
| <code>timestamp</code> | <code>int \| None</code> | Unix timestamp in milliseconds. If not provided, returns latest snapshot.<br>**Default**: <code>None</code> |
| <code>depth</code> | <code>int \| None</code> | Requested price levels per side for this deprecated Hyperliquid compatibility route. Native Hyperliquid L2 data is capped at 20 levels per side; values above 20 do not return full depth here. Use /v1/hyperliquid/orderbook/{symbol}/l2 for full-depth aggregated L2.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseOrderBook](xarchive0/models/api_response_order_book.py)</code> -- Order book snapshot

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetOrderbookErrorBody](xarchive0/errors/get_orderbook_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 404, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_orderbook_history(symbol: str, *, start: int | None = None, end: int | None = None, cursor: int | None = None, limit: int | None = 100, depth: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseOrderBookArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

**Deprecated:** Use `/v1/hyperliquid/orderbook/{symbol}/history` for native 20-level Hyperliquid history or `/v1/hyperliquid/orderbook/{symbol}/l2/history` for full-depth L2 checkpoint history. Use `/v1/lighter/orderbook/{symbol}/history` for Lighter.

Get historical deprecated compatibility order book snapshots within a time range. Historical windows use `start` and `end` Unix-millisecond query parameters. This Hyperliquid compatibility route is capped at 20 levels per side.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.legacy.get_orderbook_history("BTC")
    # TODO: Handle 'response' of type ApiResponseOrderBookArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetOrderbookHistoryErrorBody
```

**Async**

```python
try:
    response = await async_client.legacy.get_orderbook_history("BTC")
    # TODO: Handle 'response' of type ApiResponseOrderBookArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetOrderbookHistoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Trading pair symbol (e.g., BTC, ETH, SOL) |
| <code>start</code> | <code>int \| None</code> | Start timestamp in Unix milliseconds. Defaults to 24h ago.<br>**Default**: <code>None</code> |
| <code>end</code> | <code>int \| None</code> | End timestamp in Unix milliseconds. Defaults to now.<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>int \| None</code> | Cursor for pagination (timestamp from previous response's `next_cursor`). If not provided, starts from the beginning of the range.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of results (default: 100, max: 1000)<br>**Default**: <code>100</code> |
| <code>depth</code> | <code>int \| None</code> | Requested price levels per side for this deprecated Hyperliquid compatibility route. Native Hyperliquid L2 data is capped at 20 levels per side; values above 20 do not return full depth here. Use /v1/hyperliquid/orderbook/{symbol}/l2 for full-depth aggregated L2.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseOrderBookArray](xarchive0/models/api_response_order_book_array.py)</code> -- List of order book snapshots

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetOrderbookHistoryErrorBody](xarchive0/errors/get_orderbook_history_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_trades(symbol: str, *, start: int | None = None, end: int | None = None, cursor: str | None = None, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None) -> ApiResponseTradeArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

**Deprecated:** Use `/v1/hyperliquid/trades/{symbol}` or `/v1/lighter/trades/{symbol}` instead.

Get historical trades (fills) for a coin within a time range. Includes full execution details like fees, PnL, and position direction.

**Pagination:** Use the `cursor` parameter with the timestamp from the previous response's `next_cursor` for efficient pagination through large datasets.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.legacy.get_trades("BTC")
    # TODO: Handle 'response' of type ApiResponseTradeArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetTradesErrorBody
```

**Async**

```python
try:
    response = await async_client.legacy.get_trades("BTC")
    # TODO: Handle 'response' of type ApiResponseTradeArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetTradesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Trading pair symbol (e.g., BTC, ETH, SOL) |
| <code>start</code> | <code>int \| None</code> | Start timestamp in Unix milliseconds. Defaults to 24h ago.<br>**Default**: <code>None</code> |
| <code>end</code> | <code>int \| None</code> | End timestamp in Unix milliseconds. Defaults to now.<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>str \| None</code> | **Recommended.** Cursor for pagination (use the value from previous response's `next_cursor`). The cursor is an opaque string that should be passed as-is.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of results (default: 100, max: 1000)<br>**Default**: <code>100</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseTradeArray](xarchive0/models/api_response_trade_array.py)</code> -- List of trades with cursor for next page

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetTradesErrorBody](xarchive0/errors/get_trades_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_trades_cursor(symbol: str, *, start: int | None = None, end: int | None = None, cursor: str | None = None, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None) -> ApiResponseTradeArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

**Deprecated:** Use `/v1/hyperliquid/trades/{symbol}` or `/v1/lighter/trades/{symbol}` instead.

Get historical trades using cursor-based pagination. This is the same as `/v1/trades/{symbol}` with cursor pagination (which is now the default). This endpoint is maintained for backwards compatibility and explicit cursor-only usage.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.legacy.get_trades_cursor("BTC")
    # TODO: Handle 'response' of type ApiResponseTradeArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetTradesCursorErrorBody
```

**Async**

```python
try:
    response = await async_client.legacy.get_trades_cursor("BTC")
    # TODO: Handle 'response' of type ApiResponseTradeArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetTradesCursorErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Trading pair symbol (e.g., BTC, ETH, SOL) |
| <code>start</code> | <code>int \| None</code> | Start timestamp in Unix milliseconds. Defaults to 24h ago.<br>**Default**: <code>None</code> |
| <code>end</code> | <code>int \| None</code> | End timestamp in Unix milliseconds. Defaults to now.<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>str \| None</code> | Cursor for pagination (use the value from previous response's `next_cursor`). The cursor is an opaque string that should be passed as-is.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of results (default: 100, max: 1000)<br>**Default**: <code>100</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseTradeArray](xarchive0/models/api_response_trade_array.py)</code> -- List of trades with cursor for next page

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetTradesCursorErrorBody](xarchive0/errors/get_trades_cursor_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_instruments(*, request_options: RequestOptionsOrDict | None = None) -> ApiResponseInstrumentArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

**Deprecated:** Use `/v1/hyperliquid/instruments` or `/v1/lighter/instruments` instead.

Get all available trading instruments with their specifications.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.legacy.list_instruments()
    # TODO: Handle 'response' of type ApiResponseInstrumentArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListInstrumentsErrorBody
```

**Async**

```python
try:
    response = await async_client.legacy.list_instruments()
    # TODO: Handle 'response' of type ApiResponseInstrumentArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListInstrumentsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseInstrumentArray](xarchive0/models/api_response_instrument_array.py)</code> -- List of instruments

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[ListInstrumentsErrorBody](xarchive0/errors/list_instruments_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## LighterCandles

> Source: [LighterCandles](xarchive0/apis/lighter_candles.py)

<details>
<summary><code>def get_lighter_candles(symbol: str, *, start: int | None = None, end: int | None = None, interval: Interval0XArchiveHip3BuilderPerpsCandlesApiOrStr | None = Interval0XArchiveHip3BuilderPerpsCandlesApi._1H, cursor: str | None = None, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None) -> ApiResponseCandleArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get historical OHLCV candle data. Supports multiple intervals from 1 minute to 1 week. Data available from August 2025.

**Available Intervals:** 1m, 5m, 15m, 30m, 1h, 4h, 1d, 1w

**Pagination:** Use the `cursor` parameter with the value from the previous response's `next_cursor` for efficient pagination.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.lighter_candles.get_lighter_candles("ETH")
    # TODO: Handle 'response' of type ApiResponseCandleArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLighterCandlesErrorBody
```

**Async**

```python
try:
    response = await async_client.lighter_candles.get_lighter_candles("ETH")
    # TODO: Handle 'response' of type ApiResponseCandleArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLighterCandlesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Trading pair symbol (e.g., ETH, BTC) |
| <code>start</code> | <code>int \| None</code> | Start timestamp in Unix milliseconds. Defaults to 24h ago.<br>**Default**: <code>None</code> |
| <code>end</code> | <code>int \| None</code> | End timestamp in Unix milliseconds. Defaults to now.<br>**Default**: <code>None</code> |
| <code>interval</code> | <code>[Interval0XArchiveHip3BuilderPerpsCandlesApiOrStr](xarchive0/models/enums/interval0_x_archive_hip3_builder_perps_candles_api.py) \| None</code> | Candle interval (default: 1h)<br>**Default**: <code>Interval0XArchiveHip3BuilderPerpsCandlesApi._1H</code> |
| <code>cursor</code> | <code>str \| None</code> | Cursor for pagination (use the value from previous response's `next_cursor`)<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of results (default: 100, max: 10000)<br>**Default**: <code>100</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseCandleArray](xarchive0/models/api_response_candle_array.py)</code> -- List of OHLCV candles with cursor for next page

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetLighterCandlesErrorBody](xarchive0/errors/get_lighter_candles_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## LighterConvenience

> Source: [LighterConvenience](xarchive0/apis/lighter_convenience.py)

<details>
<summary><code>def get_lighter_freshness(symbol: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResponseCoinFreshness</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Check when data was last updated for each data type for a specific Lighter coin.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.lighter_convenience.get_lighter_freshness("ETH")
    # TODO: Handle 'response' of type ApiResponseCoinFreshness
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLighterFreshnessErrorBody
```

**Async**

```python
try:
    response = await async_client.lighter_convenience.get_lighter_freshness("ETH")
    # TODO: Handle 'response' of type ApiResponseCoinFreshness
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLighterFreshnessErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Coin symbol (e.g., BTC, ETH) |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseCoinFreshness](xarchive0/models/api_response_coin_freshness.py)</code> -- Data freshness for the coin

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetLighterFreshnessErrorBody](xarchive0/errors/get_lighter_freshness_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_lighter_price_history(symbol: str, *, start: int | None = None, end: int | None = None, interval: IntervalOrStr | None = None, limit: int | None = 100, cursor: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponsePriceSnapshotArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get mark/oracle price history. Lightweight projection of open interest data returning only price fields.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.lighter_convenience.get_lighter_price_history("ETH")
    # TODO: Handle 'response' of type ApiResponsePriceSnapshotArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLighterPriceHistoryErrorBody
```

**Async**

```python
try:
    response = await async_client.lighter_convenience.get_lighter_price_history("ETH")
    # TODO: Handle 'response' of type ApiResponsePriceSnapshotArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLighterPriceHistoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Coin symbol (e.g., BTC, ETH) |
| <code>start</code> | <code>int \| None</code> | Start timestamp in milliseconds<br>**Default**: <code>None</code> |
| <code>end</code> | <code>int \| None</code> | End timestamp in milliseconds<br>**Default**: <code>None</code> |
| <code>interval</code> | <code>[IntervalOrStr](xarchive0/models/enums/interval.py) \| None</code> | Aggregation interval<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of results (default: 100, max: 1000)<br>**Default**: <code>100</code> |
| <code>cursor</code> | <code>str \| None</code> | Cursor for pagination<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponsePriceSnapshotArray](xarchive0/models/api_response_price_snapshot_array.py)</code> -- Price history data

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetLighterPriceHistoryErrorBody](xarchive0/errors/get_lighter_price_history_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_lighter_summary(symbol: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResponseCoinSummary</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a combined market summary including price, funding, and open interest in a single call.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.lighter_convenience.get_lighter_summary("ETH")
    # TODO: Handle 'response' of type ApiResponseCoinSummary
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLighterSummaryErrorBody
```

**Async**

```python
try:
    response = await async_client.lighter_convenience.get_lighter_summary("ETH")
    # TODO: Handle 'response' of type ApiResponseCoinSummary
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLighterSummaryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Coin symbol (e.g., BTC, ETH) |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseCoinSummary](xarchive0/models/api_response_coin_summary.py)</code> -- Market summary for the coin

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetLighterSummaryErrorBody](xarchive0/errors/get_lighter_summary_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## LighterFunding

> Source: [LighterFunding](xarchive0/apis/lighter_funding.py)

<details>
<summary><code>def get_current_lighter_funding(symbol: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResponseFundingRate</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get the latest Lighter funding rate for a coin. `funding_rate` is a fractional, non-annualized decimal, not percentage points.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.lighter_funding.get_current_lighter_funding("ETH")
    # TODO: Handle 'response' of type ApiResponseFundingRate
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCurrentLighterFundingErrorBody
```

**Async**

```python
try:
    response = await async_client.lighter_funding.get_current_lighter_funding("ETH")
    # TODO: Handle 'response' of type ApiResponseFundingRate
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCurrentLighterFundingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Trading pair symbol (e.g., ETH, BTC) |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseFundingRate](xarchive0/models/api_response_funding_rate.py)</code> -- Current funding rate

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetCurrentLighterFundingErrorBody](xarchive0/errors/get_current_lighter_funding_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 404, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_lighter_funding_history(symbol: str, *, start: int | None = None, end: int | None = None, cursor: int | None = None, limit: int | None = 100, interval: IntervalOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseFundingRateArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get historical Lighter funding rates. `funding_rate` is a fractional, non-annualized decimal, not percentage points. Data available from August 2025.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.lighter_funding.get_lighter_funding_history("ETH")
    # TODO: Handle 'response' of type ApiResponseFundingRateArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLighterFundingHistoryErrorBody
```

**Async**

```python
try:
    response = await async_client.lighter_funding.get_lighter_funding_history("ETH")
    # TODO: Handle 'response' of type ApiResponseFundingRateArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLighterFundingHistoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Trading pair symbol (e.g., ETH, BTC) |
| <code>start</code> | <code>int \| None</code> | Start timestamp in Unix milliseconds. Defaults to 24h ago.<br>**Default**: <code>None</code> |
| <code>end</code> | <code>int \| None</code> | End timestamp in Unix milliseconds. Defaults to now.<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>int \| None</code> | Cursor for pagination<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of results (default: 100, max: 1000)<br>**Default**: <code>100</code> |
| <code>interval</code> | <code>[IntervalOrStr](xarchive0/models/enums/interval.py) \| None</code> | Aggregation interval. When omitted, returns raw ~10 sec updates.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseFundingRateArray](xarchive0/models/api_response_funding_rate_array.py)</code> -- Funding rate history

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetLighterFundingHistoryErrorBody](xarchive0/errors/get_lighter_funding_history_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## LighterInstruments

> Source: [LighterInstruments](xarchive0/apis/lighter_instruments.py)

<details>
<summary><code>def get_lighter_instrument(symbol: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResponseLighterInstrument</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get details for a specific Lighter trading instrument. Returns a `LighterInstrument` object which includes fees, market ID, and minimum order amounts.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.lighter_instruments.get_lighter_instrument("ETH")
    # TODO: Handle 'response' of type ApiResponseLighterInstrument
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLighterInstrumentErrorBody
```

**Async**

```python
try:
    response = await async_client.lighter_instruments.get_lighter_instrument("ETH")
    # TODO: Handle 'response' of type ApiResponseLighterInstrument
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLighterInstrumentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Trading pair symbol (e.g., ETH, BTC) |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseLighterInstrument](xarchive0/models/api_response_lighter_instrument.py)</code> -- Lighter instrument details

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetLighterInstrumentErrorBody](xarchive0/errors/get_lighter_instrument_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 404, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_lighter_instruments(*, request_options: RequestOptionsOrDict | None = None) -> ApiResponseLighterInstrumentArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get all available Lighter trading instruments with their specifications. Returns `LighterInstrument` objects which include fees, market IDs, and minimum order amounts.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.lighter_instruments.list_lighter_instruments()
    # TODO: Handle 'response' of type ApiResponseLighterInstrumentArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListLighterInstrumentsErrorBody
```

**Async**

```python
try:
    response = await async_client.lighter_instruments.list_lighter_instruments()
    # TODO: Handle 'response' of type ApiResponseLighterInstrumentArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListLighterInstrumentsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseLighterInstrumentArray](xarchive0/models/api_response_lighter_instrument_array.py)</code> -- List of Lighter instruments

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[ListLighterInstrumentsErrorBody](xarchive0/errors/list_lighter_instruments_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## LighterL3OrderBook

> Source: [LighterL3OrderBook](xarchive0/apis/lighter_l3_order_book.py)

<details>
<summary><code>def get_lighter_l3_orderbook(symbol: str, *, timestamp: int | None = None, account: int | None = None, depth: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseL3OrderBook</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get the current Lighter L3 order-level snapshot with price, remaining size, order_index, and owner_account_index. Returns up to 250 resting orders per side.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.lighter_l3_order_book.get_lighter_l3_orderbook(
        "ETH", timestamp=1773273600000, account=281474976710654, depth=50
    )
    # TODO: Handle 'response' of type ApiResponseL3OrderBook
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLighterL3OrderbookErrorBody
```

**Async**

```python
try:
    response = await async_client.lighter_l3_order_book.get_lighter_l3_orderbook(
        "ETH", timestamp=1773273600000, account=281474976710654, depth=50
    )
    # TODO: Handle 'response' of type ApiResponseL3OrderBook
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLighterL3OrderbookErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Trading pair symbol (e.g., BTC, ETH, SOL) |
| <code>timestamp</code> | <code>int \| None</code> | Unix timestamp in milliseconds for the requested Lighter snapshot. If omitted, returns the latest snapshot. ISO 8601 strings are rejected.<br>**Default**: <code>None</code> |
| <code>account</code> | <code>int \| None</code> | Optional numeric Lighter account index filter.<br>**Default**: <code>None</code> |
| <code>depth</code> | <code>int \| None</code> | Optional maximum number of resting orders returned per side. Values are clamped to the 1–250 ingestion cap.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseL3OrderBook](xarchive0/models/api_response_l3_order_book.py)</code> -- Typed L3 orderbook snapshot

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetLighterL3OrderbookErrorBody](xarchive0/errors/get_lighter_l3_orderbook_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_lighter_l3_orderbook_history(symbol: str, *, start: int | None = None, end: int | None = None, cursor: int | None = None, limit: int | None = 100, granularity: Granularity0XArchiveLighterL3OrderBookApiOrStr | None = Granularity0XArchiveLighterL3OrderBookApi.CHECKPOINT, account: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseL3OrderBookArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get historical Lighter L3 order-level snapshots with price, remaining size, order_index, and owner_account_index. The public checkpoint-history response is an array of snapshots; each snapshot returns up to 250 resting orders per side. Optional `granularity` selects checkpoint, 30s, 10s, 1s, or tick resolution (checkpoint default); optional `account` filters by numeric account index. Data available from March 2026.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.lighter_l3_order_book.get_lighter_l3_orderbook_history(
        "ETH", start=1773273600000, end=1773273900000, account=281474976710654
    )
    # TODO: Handle 'response' of type ApiResponseL3OrderBookArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLighterL3OrderbookHistoryErrorBody
```

**Async**

```python
try:
    response = await async_client.lighter_l3_order_book.get_lighter_l3_orderbook_history(
        "ETH", start=1773273600000, end=1773273900000, account=281474976710654
    )
    # TODO: Handle 'response' of type ApiResponseL3OrderBookArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLighterL3OrderbookHistoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Trading pair symbol (e.g., BTC, ETH, SOL) |
| <code>start</code> | <code>int \| None</code> | Start timestamp in Unix milliseconds. Defaults to 24 hours before the request. ISO 8601 strings are rejected.<br>**Default**: <code>None</code> |
| <code>end</code> | <code>int \| None</code> | End timestamp in Unix milliseconds. Defaults to now. ISO 8601 strings are rejected.<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>int \| None</code> | Timestamp cursor in Unix milliseconds from the previous response metadata.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of snapshots per response; effective values are clamped to 1–1000 (default: 100).<br>**Default**: <code>100</code> |
| <code>granularity</code> | <code>[Granularity0XArchiveLighterL3OrderBookApiOrStr](xarchive0/models/enums/granularity0_x_archive_lighter_l3_order_book_api.py) \| None</code> | Optional history resolution. Canonical values are checkpoint (default), 30s, 10s, 1s, and tick.<br>**Default**: <code>Granularity0XArchiveLighterL3OrderBookApi.CHECKPOINT</code> |
| <code>account</code> | <code>int \| None</code> | Optional numeric Lighter account index filter.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseL3OrderBookArray](xarchive0/models/api_response_l3_order_book_array.py)</code> -- Typed historical L3 orderbook snapshot array

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetLighterL3OrderbookHistoryErrorBody](xarchive0/errors/get_lighter_l3_orderbook_history_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## LighterLiquidations

> Source: [LighterLiquidations](xarchive0/apis/lighter_liquidations.py)

<details>
<summary><code>def get_lighter_liquidation_volume(symbol: str, *, start: int | None = None, end: int | None = None, cursor: str | None = None, limit: int | None = 100, interval: IntervalOrStr | None = Interval._1H, request_options: RequestOptionsOrDict | None = None) -> ApiResponseLiquidationVolumeArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get aggregated Lighter liquidation volume in time-bucketed intervals. Long/short classification follows Lighter liquidation trade semantics. Explicit endpoint cost is 3 credits per request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.lighter_liquidations.get_lighter_liquidation_volume("BTC")
    # TODO: Handle 'response' of type ApiResponseLiquidationVolumeArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLighterLiquidationVolumeErrorBody
```

**Async**

```python
try:
    response = await async_client.lighter_liquidations.get_lighter_liquidation_volume("BTC")
    # TODO: Handle 'response' of type ApiResponseLiquidationVolumeArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLighterLiquidationVolumeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Lighter market symbol. |
| <code>start</code> | <code>int \| None</code> | Start timestamp in Unix milliseconds. Defaults depend on the route family.<br>**Default**: <code>None</code> |
| <code>end</code> | <code>int \| None</code> | End timestamp in Unix milliseconds. Defaults to now.<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>str \| None</code> | Cursor for pagination. Use the value from the previous response metadata.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of results (default: 100, max: 1000)<br>**Default**: <code>100</code> |
| <code>interval</code> | <code>[IntervalOrStr](xarchive0/models/enums/interval.py) \| None</code> | Aggregation interval. Defaults to 1h.<br>**Default**: <code>Interval._1H</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseLiquidationVolumeArray](xarchive0/models/api_response_liquidation_volume_array.py)</code> -- Lighter liquidation volume buckets

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetLighterLiquidationVolumeErrorBody](xarchive0/errors/get_lighter_liquidation_volume_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_lighter_liquidations(symbol: str, *, start: int | None = None, end: int | None = None, cursor: str | None = None, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None) -> ApiResponseLighterLiquidationArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get Lighter liquidation events in a bounded time range using cursor pagination. Lighter liquidations are available only from the start of live capture; no public historical backfill is available before that window. Explicit endpoint cost is 3 credits per request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.lighter_liquidations.get_lighter_liquidations("BTC")
    # TODO: Handle 'response' of type ApiResponseLighterLiquidationArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLighterLiquidationsErrorBody
```

**Async**

```python
try:
    response = await async_client.lighter_liquidations.get_lighter_liquidations("BTC")
    # TODO: Handle 'response' of type ApiResponseLighterLiquidationArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLighterLiquidationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Lighter market symbol. |
| <code>start</code> | <code>int \| None</code> | Start timestamp in Unix milliseconds. Defaults depend on the route family.<br>**Default**: <code>None</code> |
| <code>end</code> | <code>int \| None</code> | End timestamp in Unix milliseconds. Defaults to now.<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>str \| None</code> | Cursor for pagination. Use the value from the previous response metadata.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of results (default: 100, max: 1000)<br>**Default**: <code>100</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseLighterLiquidationArray](xarchive0/models/api_response_lighter_liquidation_array.py)</code> -- Lighter liquidation events

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetLighterLiquidationsErrorBody](xarchive0/errors/get_lighter_liquidations_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## LighterOpenInterest

> Source: [LighterOpenInterest](xarchive0/apis/lighter_open_interest.py)

<details>
<summary><code>def get_current_lighter_open_interest(symbol: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResponseOpenInterest</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get the latest open interest value.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.lighter_open_interest.get_current_lighter_open_interest("ETH")
    # TODO: Handle 'response' of type ApiResponseOpenInterest
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCurrentLighterOpenInterestErrorBody
```

**Async**

```python
try:
    response = await async_client.lighter_open_interest.get_current_lighter_open_interest("ETH")
    # TODO: Handle 'response' of type ApiResponseOpenInterest
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCurrentLighterOpenInterestErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Trading pair symbol (e.g., ETH, BTC) |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseOpenInterest](xarchive0/models/api_response_open_interest.py)</code> -- Current open interest

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetCurrentLighterOpenInterestErrorBody](xarchive0/errors/get_current_lighter_open_interest_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 404, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_lighter_open_interest(symbol: str, *, start: int | None = None, end: int | None = None, cursor: int | None = None, limit: int | None = 100, interval: IntervalOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseOpenInterestArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get historical open interest data. Data available from August 2025.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.lighter_open_interest.get_lighter_open_interest("ETH")
    # TODO: Handle 'response' of type ApiResponseOpenInterestArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLighterOpenInterestErrorBody
```

**Async**

```python
try:
    response = await async_client.lighter_open_interest.get_lighter_open_interest("ETH")
    # TODO: Handle 'response' of type ApiResponseOpenInterestArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLighterOpenInterestErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Trading pair symbol (e.g., ETH, BTC) |
| <code>start</code> | <code>int \| None</code> | Start timestamp in Unix milliseconds. Defaults to 24h ago.<br>**Default**: <code>None</code> |
| <code>end</code> | <code>int \| None</code> | End timestamp in Unix milliseconds. Defaults to now.<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>int \| None</code> | Cursor for pagination<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of results (default: 100, max: 1000)<br>**Default**: <code>100</code> |
| <code>interval</code> | <code>[IntervalOrStr](xarchive0/models/enums/interval.py) \| None</code> | Aggregation interval. When omitted, returns raw ~10 sec updates.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseOpenInterestArray](xarchive0/models/api_response_open_interest_array.py)</code> -- Open interest data

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetLighterOpenInterestErrorBody](xarchive0/errors/get_lighter_open_interest_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## LighterOrderBook

> Source: [LighterOrderBook](xarchive0/apis/lighter_order_book.py)

<details>
<summary><code>def get_lighter_orderbook(symbol: str, *, timestamp: int | None = None, depth: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseOrderBook</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get the latest order book snapshot for a coin, or at a specific timestamp. Returns L2 depth with price, size, and order count at each level. Tick-level resolution.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.lighter_order_book.get_lighter_orderbook("ETH", timestamp=1704067200000, depth=20)
    # TODO: Handle 'response' of type ApiResponseOrderBook
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLighterOrderbookErrorBody
```

**Async**

```python
try:
    response = await async_client.lighter_order_book.get_lighter_orderbook("ETH", timestamp=1704067200000, depth=20)
    # TODO: Handle 'response' of type ApiResponseOrderBook
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLighterOrderbookErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Trading pair symbol (e.g., BTC, ETH) |
| <code>timestamp</code> | <code>int \| None</code> | Unix timestamp in milliseconds. If not provided, returns latest snapshot.<br>**Default**: <code>None</code> |
| <code>depth</code> | <code>int \| None</code> | Requested price levels per side. The Lighter native L2 route includes all served levels.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseOrderBook](xarchive0/models/api_response_order_book.py)</code> -- Order book snapshot

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetLighterOrderbookErrorBody](xarchive0/errors/get_lighter_orderbook_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 404, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_lighter_orderbook_history(symbol: str, *, start: int | None = None, end: int | None = None, cursor: int | None = None, limit: int | None = 100, depth: int | None = None, granularity: Granularity0XArchiveLighterL3OrderBookApiOrStr | None = Granularity0XArchiveLighterL3OrderBookApi.CHECKPOINT, request_options: RequestOptionsOrDict | None = None) -> ApiResponseOrderBookArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get historical order book snapshots within a time range with configurable resolution. Checkpoint history starts January 29, 2026; 30s/10s/1s start January 30, 2026. Use 'granularity' parameter to control data resolution.

**Tick-Level Data:**
When `granularity=tick`, the response format changes. Instead of returning snapshots in the `data` array, it returns:
- `checkpoint`: Full orderbook state at the start of the time range
- `deltas`: Array of incremental changes to apply to the checkpoint

This is the most efficient format for reconstructing high-frequency orderbook states. Use the SDK's `OrderBookReconstructor` class for client-side reconstruction.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.lighter_order_book.get_lighter_orderbook_history("ETH")
    # TODO: Handle 'response' of type ApiResponseOrderBookArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLighterOrderbookHistoryErrorBody
```

**Async**

```python
try:
    response = await async_client.lighter_order_book.get_lighter_orderbook_history("ETH")
    # TODO: Handle 'response' of type ApiResponseOrderBookArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLighterOrderbookHistoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Trading pair symbol (e.g., ETH, BTC) |
| <code>start</code> | <code>int \| None</code> | Start timestamp in Unix milliseconds. Defaults to 24h ago.<br>**Default**: <code>None</code> |
| <code>end</code> | <code>int \| None</code> | End timestamp in Unix milliseconds. Defaults to now.<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>int \| None</code> | Cursor for pagination<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of results (default: 100, max: 1000)<br>**Default**: <code>100</code> |
| <code>depth</code> | <code>int \| None</code> | Requested price levels per side. The Lighter native L2 route includes all served levels.<br>**Default**: <code>None</code> |
| <code>granularity</code> | <code>[Granularity0XArchiveLighterL3OrderBookApiOrStr](xarchive0/models/enums/granularity0_x_archive_lighter_l3_order_book_api.py) \| None</code> | Data resolution: checkpoint (1min, default), 30s, 10s, 1s, tick. Checkpoint history starts January 29, 2026; 30s/10s/1s start January 30, 2026. Billed per row returned (about 1 credit per 1,000 rows, minimum 1 credit per request). Higher resolutions return more rows. **Note:** When granularity=tick, the response format changes to return `checkpoint` and `deltas` instead of a `data` array.<br>**Default**: <code>Granularity0XArchiveLighterL3OrderBookApi.CHECKPOINT</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseOrderBookArray](xarchive0/models/api_response_order_book_array.py)</code> -- List of order book snapshots

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetLighterOrderbookHistoryErrorBody](xarchive0/errors/get_lighter_orderbook_history_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## LighterPositions

> Source: [LighterPositions](xarchive0/apis/lighter_positions.py)

<details>
<summary><code>def get_lighter_account_position_changes(account_index: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, symbol: str | None = None, limit: int | None = 500, cursor: str | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponsePositionChangeArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Position change log of one account in `[start, end)`: every trade, liquidation, deleverage, or settlement leg with the position before and after, in timestamp order. `end` is clamped to `meta.built_through`. A window too large to answer in time returns an error asking for a narrower one. The change log and hourly history start January 17, 2025; live snapshots refresh every 2 minutes. Rows past the trade finalization watermark are preliminary (`finalized: false`). Billed at 1 credit per 1,000 rows returned, minimum 1 credit per request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.lighter_positions.get_lighter_account_position_changes(
        "513030", x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponsePositionChangeArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLighterAccountPositionChangesErrorBody
```

**Async**

```python
try:
    response = await async_client.lighter_positions.get_lighter_account_position_changes(
        "513030", x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponsePositionChangeArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLighterAccountPositionChangesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_index</code> | <code>str</code> | Lighter account index (an integer). Resolve an L1 address on Lighter mainnet with GET /v1/lighter/accounts?l1_address=0x... |
| <code>start</code> | <code>[TimeInput](xarchive0/models/unions/time_input.py) \| [TimeInputDict](xarchive0/models/unions/time_input.py) \| None</code> | Inclusive start. Defaults to 24 hours before `end`. Accepts Unix milliseconds or an RFC 3339 UTC string such as `2026-01-01T00:00:00Z`.<br>**Default**: <code>None</code> |
| <code>end</code> | <code>[TimeInput](xarchive0/models/unions/time_input.py) \| [TimeInputDict](xarchive0/models/unions/time_input.py) \| None</code> | Exclusive end. Defaults to now. Accepts Unix milliseconds or an RFC 3339 UTC string such as `2026-01-01T00:00:00Z`.<br>**Default**: <code>None</code> |
| <code>symbol</code> | <code>str \| None</code> | Only this perpetual (e.g. BTC). Pass it exactly as the instruments route lists it, in uppercase.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum rows per page (default 500, max 5000).<br>**Default**: <code>500</code> |
| <code>cursor</code> | <code>str \| None</code> | Opaque pagination cursor: pass `meta.next_cursor` from the previous page unchanged, with the same filters. Omit it for the first page. Keep every other parameter unchanged.<br>**Default**: <code>None</code> |
| <code>x_archive_version0</code> | <code>[XArchiveVersion0OrStr](xarchive0/models/enums/x_archive_version0.py) \| None</code> | Selects the 2026-10 response contract. Send `2026-10-01`; any dated version on or after it selects the same shapes. Without the header every response keeps its existing shape. With it:<br><br>- The data quality routes, `/v1/status/coverage` and `/v1/symbols` answer the standard `{success, data, meta}` envelope.<br>- Record times that are integer milliseconds by default become RFC 3339 UTC strings with millisecond precision, and the integer moves to a `*_ms` field: L4 resting-order `timestamp` (`timestamp_ms`), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood Chain liquidations and liquidation volume. Levels and trigger-levels `snapshot_ts` become RFC 3339 with `snapshot_ts_ms`.<br>- Error bodies carry the contract `error_code` names: `invalid_parameter` instead of `invalid_query_params` and `invalid_path_params`, `historical_depth_exceeded` instead of `history_window_exceeded`, and `historical_range_exceeded` instead of `request_range_exceeded`; a malformed cursor that fails to parse answers 400 `invalid_cursor` instead of `invalid_query_params`. With `0xArchive-Version: 2026-10-01`, malformed cursors on trades, liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 `invalid_cursor`. Without the header, the first six route families treat a malformed cursor as no cursor and return the first page; order flow answers 400 `invalid_query_params`. Malformed trade time inputs answer 400 `invalid_time_range` with the header and 400 `invalid_query_params` without it.<br><br>The response echoes the selected version in its own `0xArchive-Version` header.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponsePositionChangeArray](xarchive0/models/api_response_position_change_array.py)</code> -- Get Lighter account position changes

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetLighterAccountPositionChangesErrorBody](xarchive0/errors/get_lighter_account_position_changes_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 429, 503 | <code>[ErrorResponse](xarchive0/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_lighter_account_positions(account_index: str, *, timestamp: TimeInput | TimeInputDict | None = None, symbol: str | None = None, limit: int | None = 500, cursor: str | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseWalletPositions</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Open positions of one account: the latest live snapshot, or the state at `timestamp`. The first page of a snapshot read without `symbol` also returns the account's position aggregates. An empty result reports `account_seen`. The change log and hourly history start January 17, 2025; live snapshots refresh every 2 minutes. Rows past the trade finalization watermark are preliminary (`finalized: false`). Billed at 1 credit per 1,000 rows returned, minimum 1 credit per request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.lighter_positions.get_lighter_account_positions(
        "513030", x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseWalletPositions
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLighterAccountPositionsErrorBody
```

**Async**

```python
try:
    response = await async_client.lighter_positions.get_lighter_account_positions(
        "513030", x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseWalletPositions
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLighterAccountPositionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_index</code> | <code>str</code> | Lighter account index (an integer). Resolve an L1 address on Lighter mainnet with GET /v1/lighter/accounts?l1_address=0x... |
| <code>timestamp</code> | <code>[TimeInput](xarchive0/models/unions/time_input.py) \| [TimeInputDict](xarchive0/models/unions/time_input.py) \| None</code> | As-of instant: the state after every event before it. An exact hour with a committed snapshot serves that snapshot; any other instant is reconstructed (`meta.source: reconstructed`) and clamped to `meta.built_through`. Omit for the latest live snapshot. Accepts Unix milliseconds or an RFC 3339 UTC string such as `2026-01-01T00:00:00Z`.<br>**Default**: <code>None</code> |
| <code>symbol</code> | <code>str \| None</code> | Only this perpetual (e.g. BTC). Pass it exactly as the instruments route lists it, in uppercase.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum rows per page (default 500, max 5000).<br>**Default**: <code>500</code> |
| <code>cursor</code> | <code>str \| None</code> | Opaque pagination cursor: pass `meta.next_cursor` from the previous page unchanged, with the same filters. Omit it for the first page. Keep every other parameter unchanged.<br>**Default**: <code>None</code> |
| <code>x_archive_version0</code> | <code>[XArchiveVersion0OrStr](xarchive0/models/enums/x_archive_version0.py) \| None</code> | Selects the 2026-10 response contract. Send `2026-10-01`; any dated version on or after it selects the same shapes. Without the header every response keeps its existing shape. With it:<br><br>- The data quality routes, `/v1/status/coverage` and `/v1/symbols` answer the standard `{success, data, meta}` envelope.<br>- Record times that are integer milliseconds by default become RFC 3339 UTC strings with millisecond precision, and the integer moves to a `*_ms` field: L4 resting-order `timestamp` (`timestamp_ms`), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood Chain liquidations and liquidation volume. Levels and trigger-levels `snapshot_ts` become RFC 3339 with `snapshot_ts_ms`.<br>- Error bodies carry the contract `error_code` names: `invalid_parameter` instead of `invalid_query_params` and `invalid_path_params`, `historical_depth_exceeded` instead of `history_window_exceeded`, and `historical_range_exceeded` instead of `request_range_exceeded`; a malformed cursor that fails to parse answers 400 `invalid_cursor` instead of `invalid_query_params`. With `0xArchive-Version: 2026-10-01`, malformed cursors on trades, liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 `invalid_cursor`. Without the header, the first six route families treat a malformed cursor as no cursor and return the first page; order flow answers 400 `invalid_query_params`. Malformed trade time inputs answer 400 `invalid_time_range` with the header and 400 `invalid_query_params` without it.<br><br>The response echoes the selected version in its own `0xArchive-Version` header.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseWalletPositions](xarchive0/models/api_response_wallet_positions.py)</code> -- Get Lighter account positions

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetLighterAccountPositionsErrorBody](xarchive0/errors/get_lighter_account_positions_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 429, 503 | <code>[ErrorResponse](xarchive0/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_lighter_account_positions_history(account_index: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, symbol: str | None = None, limit: int | None = 500, cursor: str | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponsePositionArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Hourly position rows of one account in `[start, end)`, one row per open position per committed hour, each with `snapshot_ts`. The change log and hourly history start January 17, 2025; live snapshots refresh every 2 minutes. Rows past the trade finalization watermark are preliminary (`finalized: false`). Billed at 1 credit per 1,000 rows returned, minimum 1 credit per request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.lighter_positions.get_lighter_account_positions_history(
        "513030", x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponsePositionArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLighterAccountPositionsHistoryErrorBody
```

**Async**

```python
try:
    response = await async_client.lighter_positions.get_lighter_account_positions_history(
        "513030", x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponsePositionArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLighterAccountPositionsHistoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_index</code> | <code>str</code> | Lighter account index (an integer). Resolve an L1 address on Lighter mainnet with GET /v1/lighter/accounts?l1_address=0x... |
| <code>start</code> | <code>[TimeInput](xarchive0/models/unions/time_input.py) \| [TimeInputDict](xarchive0/models/unions/time_input.py) \| None</code> | Inclusive start. Defaults to 24 hours before `end`. Accepts Unix milliseconds or an RFC 3339 UTC string such as `2026-01-01T00:00:00Z`.<br>**Default**: <code>None</code> |
| <code>end</code> | <code>[TimeInput](xarchive0/models/unions/time_input.py) \| [TimeInputDict](xarchive0/models/unions/time_input.py) \| None</code> | Exclusive end. Defaults to now. Accepts Unix milliseconds or an RFC 3339 UTC string such as `2026-01-01T00:00:00Z`.<br>**Default**: <code>None</code> |
| <code>symbol</code> | <code>str \| None</code> | Only this perpetual (e.g. BTC). Pass it exactly as the instruments route lists it, in uppercase.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum rows per page (default 500, max 5000).<br>**Default**: <code>500</code> |
| <code>cursor</code> | <code>str \| None</code> | Opaque pagination cursor: pass `meta.next_cursor` from the previous page unchanged, with the same filters. Omit it for the first page. Keep every other parameter unchanged.<br>**Default**: <code>None</code> |
| <code>x_archive_version0</code> | <code>[XArchiveVersion0OrStr](xarchive0/models/enums/x_archive_version0.py) \| None</code> | Selects the 2026-10 response contract. Send `2026-10-01`; any dated version on or after it selects the same shapes. Without the header every response keeps its existing shape. With it:<br><br>- The data quality routes, `/v1/status/coverage` and `/v1/symbols` answer the standard `{success, data, meta}` envelope.<br>- Record times that are integer milliseconds by default become RFC 3339 UTC strings with millisecond precision, and the integer moves to a `*_ms` field: L4 resting-order `timestamp` (`timestamp_ms`), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood Chain liquidations and liquidation volume. Levels and trigger-levels `snapshot_ts` become RFC 3339 with `snapshot_ts_ms`.<br>- Error bodies carry the contract `error_code` names: `invalid_parameter` instead of `invalid_query_params` and `invalid_path_params`, `historical_depth_exceeded` instead of `history_window_exceeded`, and `historical_range_exceeded` instead of `request_range_exceeded`; a malformed cursor that fails to parse answers 400 `invalid_cursor` instead of `invalid_query_params`. With `0xArchive-Version: 2026-10-01`, malformed cursors on trades, liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 `invalid_cursor`. Without the header, the first six route families treat a malformed cursor as no cursor and return the first page; order flow answers 400 `invalid_query_params`. Malformed trade time inputs answer 400 `invalid_time_range` with the header and 400 `invalid_query_params` without it.<br><br>The response echoes the selected version in its own `0xArchive-Version` header.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponsePositionArray](xarchive0/models/api_response_position_array.py)</code> -- Get Lighter account position history

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetLighterAccountPositionsHistoryErrorBody](xarchive0/errors/get_lighter_account_positions_history_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 429, 503 | <code>[ErrorResponse](xarchive0/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_lighter_account_summary(account_index: str, *, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseAccountSummaryArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Position aggregates of one account at the latest live snapshot: totals, long and short value, and the number of open positions. Lighter returns position aggregates only, not balances. Billed at 1 credit per request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.lighter_positions.get_lighter_account_summary(
        "513030", x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseAccountSummaryArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLighterAccountSummaryErrorBody
```

**Async**

```python
try:
    response = await async_client.lighter_positions.get_lighter_account_summary(
        "513030", x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseAccountSummaryArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLighterAccountSummaryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_index</code> | <code>str</code> | Lighter account index (an integer). Resolve an L1 address on Lighter mainnet with GET /v1/lighter/accounts?l1_address=0x... |
| <code>x_archive_version0</code> | <code>[XArchiveVersion0OrStr](xarchive0/models/enums/x_archive_version0.py) \| None</code> | Selects the 2026-10 response contract. Send `2026-10-01`; any dated version on or after it selects the same shapes. Without the header every response keeps its existing shape. With it:<br><br>- The data quality routes, `/v1/status/coverage` and `/v1/symbols` answer the standard `{success, data, meta}` envelope.<br>- Record times that are integer milliseconds by default become RFC 3339 UTC strings with millisecond precision, and the integer moves to a `*_ms` field: L4 resting-order `timestamp` (`timestamp_ms`), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood Chain liquidations and liquidation volume. Levels and trigger-levels `snapshot_ts` become RFC 3339 with `snapshot_ts_ms`.<br>- Error bodies carry the contract `error_code` names: `invalid_parameter` instead of `invalid_query_params` and `invalid_path_params`, `historical_depth_exceeded` instead of `history_window_exceeded`, and `historical_range_exceeded` instead of `request_range_exceeded`; a malformed cursor that fails to parse answers 400 `invalid_cursor` instead of `invalid_query_params`. With `0xArchive-Version: 2026-10-01`, malformed cursors on trades, liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 `invalid_cursor`. Without the header, the first six route families treat a malformed cursor as no cursor and return the first page; order flow answers 400 `invalid_query_params`. Malformed trade time inputs answer 400 `invalid_time_range` with the header and 400 `invalid_query_params` without it.<br><br>The response echoes the selected version in its own `0xArchive-Version` header.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseAccountSummaryArray](xarchive0/models/api_response_account_summary_array.py)</code> -- Get Lighter account summary

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetLighterAccountSummaryErrorBody](xarchive0/errors/get_lighter_account_summary_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429, 503 | <code>[ErrorResponse](xarchive0/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_lighter_account_summary_history(account_index: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, limit: int | None = 500, cursor: str | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseAccountSummaryArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Hourly position aggregates of one account in `[start, end)`, one point per committed hour (hours with no open position read as zeros). Takes no `symbol` or `dex` filter. Billed at 1 credit per request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.lighter_positions.get_lighter_account_summary_history(
        "513030", x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseAccountSummaryArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLighterAccountSummaryHistoryErrorBody
```

**Async**

```python
try:
    response = await async_client.lighter_positions.get_lighter_account_summary_history(
        "513030", x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseAccountSummaryArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLighterAccountSummaryHistoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_index</code> | <code>str</code> | Lighter account index (an integer). Resolve an L1 address on Lighter mainnet with GET /v1/lighter/accounts?l1_address=0x... |
| <code>start</code> | <code>[TimeInput](xarchive0/models/unions/time_input.py) \| [TimeInputDict](xarchive0/models/unions/time_input.py) \| None</code> | Inclusive start. Defaults to 24 hours before `end`. Accepts Unix milliseconds or an RFC 3339 UTC string such as `2026-01-01T00:00:00Z`.<br>**Default**: <code>None</code> |
| <code>end</code> | <code>[TimeInput](xarchive0/models/unions/time_input.py) \| [TimeInputDict](xarchive0/models/unions/time_input.py) \| None</code> | Exclusive end. Defaults to now. Accepts Unix milliseconds or an RFC 3339 UTC string such as `2026-01-01T00:00:00Z`.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum rows per page (default 500, max 5000).<br>**Default**: <code>500</code> |
| <code>cursor</code> | <code>str \| None</code> | Opaque pagination cursor: pass `meta.next_cursor` from the previous page unchanged, with the same filters. Omit it for the first page. Keep every other parameter unchanged.<br>**Default**: <code>None</code> |
| <code>x_archive_version0</code> | <code>[XArchiveVersion0OrStr](xarchive0/models/enums/x_archive_version0.py) \| None</code> | Selects the 2026-10 response contract. Send `2026-10-01`; any dated version on or after it selects the same shapes. Without the header every response keeps its existing shape. With it:<br><br>- The data quality routes, `/v1/status/coverage` and `/v1/symbols` answer the standard `{success, data, meta}` envelope.<br>- Record times that are integer milliseconds by default become RFC 3339 UTC strings with millisecond precision, and the integer moves to a `*_ms` field: L4 resting-order `timestamp` (`timestamp_ms`), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood Chain liquidations and liquidation volume. Levels and trigger-levels `snapshot_ts` become RFC 3339 with `snapshot_ts_ms`.<br>- Error bodies carry the contract `error_code` names: `invalid_parameter` instead of `invalid_query_params` and `invalid_path_params`, `historical_depth_exceeded` instead of `history_window_exceeded`, and `historical_range_exceeded` instead of `request_range_exceeded`; a malformed cursor that fails to parse answers 400 `invalid_cursor` instead of `invalid_query_params`. With `0xArchive-Version: 2026-10-01`, malformed cursors on trades, liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 `invalid_cursor`. Without the header, the first six route families treat a malformed cursor as no cursor and return the first page; order flow answers 400 `invalid_query_params`. Malformed trade time inputs answer 400 `invalid_time_range` with the header and 400 `invalid_query_params` without it.<br><br>The response echoes the selected version in its own `0xArchive-Version` header.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseAccountSummaryArray](xarchive0/models/api_response_account_summary_array.py)</code> -- Get Lighter account summary history

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetLighterAccountSummaryHistoryErrorBody](xarchive0/errors/get_lighter_account_summary_history_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429, 503 | <code>[ErrorResponse](xarchive0/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_lighter_accounts_by_l1(l1_address: str, *, limit: int | None = 500, cursor: str | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseLighterL1Accounts</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List the Lighter mainnet account indices owned by an L1 address, with `total_accounts`. Lighter position routes take account indices. Not available on Lighter on Robinhood Chain. Billed at 1 credit per request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.lighter_positions.get_lighter_accounts_by_l1(
        "0x31ca8395cf837de08b24da3f660e77761dfb974b", x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseLighterL1Accounts
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLighterAccountsByL1ErrorBody
```

**Async**

```python
try:
    response = await async_client.lighter_positions.get_lighter_accounts_by_l1(
        "0x31ca8395cf837de08b24da3f660e77761dfb974b", x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseLighterL1Accounts
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLighterAccountsByL1ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>l1_address</code> | <code>str</code> | L1 address: 0x followed by 40 hex characters. |
| <code>limit</code> | <code>int \| None</code> | Maximum rows per page (default 500, max 5000).<br>**Default**: <code>500</code> |
| <code>cursor</code> | <code>str \| None</code> | Opaque pagination cursor: pass `meta.next_cursor` from the previous page unchanged, with the same filters. Omit it for the first page. Keep every other parameter unchanged.<br>**Default**: <code>None</code> |
| <code>x_archive_version0</code> | <code>[XArchiveVersion0OrStr](xarchive0/models/enums/x_archive_version0.py) \| None</code> | Selects the 2026-10 response contract. Send `2026-10-01`; any dated version on or after it selects the same shapes. Without the header every response keeps its existing shape. With it:<br><br>- The data quality routes, `/v1/status/coverage` and `/v1/symbols` answer the standard `{success, data, meta}` envelope.<br>- Record times that are integer milliseconds by default become RFC 3339 UTC strings with millisecond precision, and the integer moves to a `*_ms` field: L4 resting-order `timestamp` (`timestamp_ms`), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood Chain liquidations and liquidation volume. Levels and trigger-levels `snapshot_ts` become RFC 3339 with `snapshot_ts_ms`.<br>- Error bodies carry the contract `error_code` names: `invalid_parameter` instead of `invalid_query_params` and `invalid_path_params`, `historical_depth_exceeded` instead of `history_window_exceeded`, and `historical_range_exceeded` instead of `request_range_exceeded`; a malformed cursor that fails to parse answers 400 `invalid_cursor` instead of `invalid_query_params`. With `0xArchive-Version: 2026-10-01`, malformed cursors on trades, liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 `invalid_cursor`. Without the header, the first six route families treat a malformed cursor as no cursor and return the first page; order flow answers 400 `invalid_query_params`. Malformed trade time inputs answer 400 `invalid_time_range` with the header and 400 `invalid_query_params` without it.<br><br>The response echoes the selected version in its own `0xArchive-Version` header.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseLighterL1Accounts](xarchive0/models/api_response_lighter_l1_accounts.py)</code> -- Resolve Lighter accounts by L1 address

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetLighterAccountsByL1ErrorBody](xarchive0/errors/get_lighter_accounts_by_l1_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429, 503 | <code>[ErrorResponse](xarchive0/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_lighter_all_positions(*, hour: int | None = None, include_system: bool | None = False, limit: int | None = 1000, cursor: str | None = None, format_: FormatOrStr | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseMarketPositionArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Every open position across all markets at one committed hourly snapshot (default: the latest), for bulk loading. Each row carries `snapshot_ts`. System accounts are excluded unless `include_system=true`. Billed at 1 credit per 1,000 rows returned, minimum 1 credit per request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.lighter_positions.get_lighter_all_positions(
        hour=1789999200000, x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseMarketPositionArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLighterAllPositionsErrorBody
```

**Async**

```python
try:
    response = await async_client.lighter_positions.get_lighter_all_positions(
        hour=1789999200000, x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseMarketPositionArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLighterAllPositionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>hour</code> | <code>int \| None</code> | Committed hourly snapshot to read, as an exact UTC hour in Unix milliseconds. Defaults to the latest committed hour.<br>**Default**: <code>None</code> |
| <code>include_system</code> | <code>bool \| None</code> | Include settlement, insurance, and other system accounts (excluded by default).<br>**Default**: <code>False</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum rows per page (default 1000; max 2000 as JSON, 50,000 as Arrow).<br>**Default**: <code>1000</code> |
| <code>cursor</code> | <code>str \| None</code> | Opaque pagination cursor: pass `meta.next_cursor` from the previous page unchanged, with the same filters. Omit it for the first page. Keep every other parameter unchanged.<br>**Default**: <code>None</code> |
| <code>format_</code> | <code>[FormatOrStr](xarchive0/models/enums/format.py) \| None</code> | `arrow` returns an Apache Arrow IPC stream (`application/vnd.apache.arrow.stream`) with up to 50,000 rows per page and the page metadata in the `x-count`, `x-next-cursor`, and `x-schema-version: positions.v1` headers, where Arrow output is enabled for this route; otherwise the response is JSON. Sending `Accept: application/vnd.apache.arrow.stream` has the same effect.<br>**Default**: <code>None</code> |
| <code>x_archive_version0</code> | <code>[XArchiveVersion0OrStr](xarchive0/models/enums/x_archive_version0.py) \| None</code> | Selects the 2026-10 response contract. Send `2026-10-01`; any dated version on or after it selects the same shapes. Without the header every response keeps its existing shape. With it:<br><br>- The data quality routes, `/v1/status/coverage` and `/v1/symbols` answer the standard `{success, data, meta}` envelope.<br>- Record times that are integer milliseconds by default become RFC 3339 UTC strings with millisecond precision, and the integer moves to a `*_ms` field: L4 resting-order `timestamp` (`timestamp_ms`), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood Chain liquidations and liquidation volume. Levels and trigger-levels `snapshot_ts` become RFC 3339 with `snapshot_ts_ms`.<br>- Error bodies carry the contract `error_code` names: `invalid_parameter` instead of `invalid_query_params` and `invalid_path_params`, `historical_depth_exceeded` instead of `history_window_exceeded`, and `historical_range_exceeded` instead of `request_range_exceeded`; a malformed cursor that fails to parse answers 400 `invalid_cursor` instead of `invalid_query_params`. With `0xArchive-Version: 2026-10-01`, malformed cursors on trades, liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 `invalid_cursor`. Without the header, the first six route families treat a malformed cursor as no cursor and return the first page; order flow answers 400 `invalid_query_params`. Malformed trade time inputs answer 400 `invalid_time_range` with the header and 400 `invalid_query_params` without it.<br><br>The response echoes the selected version in its own `0xArchive-Version` header.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseMarketPositionArray](xarchive0/models/api_response_market_position_array.py)</code> -- Get all Lighter positions

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetLighterAllPositionsErrorBody](xarchive0/errors/get_lighter_all_positions_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 409, 429, 503 | <code>[ErrorResponse](xarchive0/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_lighter_market_positions(symbol: str, *, hour: int | None = None, side: Side2OrStr | None = None, min_value: float | None = None, include_system: bool | None = False, limit: int | None = 100, cursor: str | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseMarketPositionArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Every open position in one market at the latest live snapshot, or at the committed hourly snapshot `hour`, sorted by position value, largest first. The first page carries `meta.totals` over the whole filtered set. System accounts are excluded unless `include_system=true`. Billed at 1 credit per 1,000 rows returned, minimum 1 credit per request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.lighter_positions.get_lighter_market_positions(
        "BTC", hour=1789999200000, x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseMarketPositionArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLighterMarketPositionsErrorBody
```

**Async**

```python
try:
    response = await async_client.lighter_positions.get_lighter_market_positions(
        "BTC", hour=1789999200000, x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseMarketPositionArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLighterMarketPositionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Lighter perpetual symbol (e.g. BTC). Spot markets have no positions. Pass it exactly as the instruments route lists it, in uppercase. |
| <code>hour</code> | <code>int \| None</code> | Committed hourly snapshot to read, as an exact UTC hour in Unix milliseconds. Echoed as `meta.snapshot_ts`. Defaults to the latest live snapshot.<br>**Default**: <code>None</code> |
| <code>side</code> | <code>[Side2OrStr](xarchive0/models/enums/side2.py) \| None</code> | Only long or only short positions.<br>**Default**: <code>None</code> |
| <code>min_value</code> | <code>float \| None</code> | Only positions worth at least this much in USD.<br>**Default**: <code>None</code> |
| <code>include_system</code> | <code>bool \| None</code> | Include settlement, insurance, and other system accounts (excluded by default).<br>**Default**: <code>False</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum rows per page (default 100, max 2000).<br>**Default**: <code>100</code> |
| <code>cursor</code> | <code>str \| None</code> | Opaque pagination cursor: pass `meta.next_cursor` from the previous page unchanged, with the same filters. Omit it for the first page. Keep every other parameter unchanged.<br>**Default**: <code>None</code> |
| <code>x_archive_version0</code> | <code>[XArchiveVersion0OrStr](xarchive0/models/enums/x_archive_version0.py) \| None</code> | Selects the 2026-10 response contract. Send `2026-10-01`; any dated version on or after it selects the same shapes. Without the header every response keeps its existing shape. With it:<br><br>- The data quality routes, `/v1/status/coverage` and `/v1/symbols` answer the standard `{success, data, meta}` envelope.<br>- Record times that are integer milliseconds by default become RFC 3339 UTC strings with millisecond precision, and the integer moves to a `*_ms` field: L4 resting-order `timestamp` (`timestamp_ms`), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood Chain liquidations and liquidation volume. Levels and trigger-levels `snapshot_ts` become RFC 3339 with `snapshot_ts_ms`.<br>- Error bodies carry the contract `error_code` names: `invalid_parameter` instead of `invalid_query_params` and `invalid_path_params`, `historical_depth_exceeded` instead of `history_window_exceeded`, and `historical_range_exceeded` instead of `request_range_exceeded`; a malformed cursor that fails to parse answers 400 `invalid_cursor` instead of `invalid_query_params`. With `0xArchive-Version: 2026-10-01`, malformed cursors on trades, liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 `invalid_cursor`. Without the header, the first six route families treat a malformed cursor as no cursor and return the first page; order flow answers 400 `invalid_query_params`. Malformed trade time inputs answer 400 `invalid_time_range` with the header and 400 `invalid_query_params` without it.<br><br>The response echoes the selected version in its own `0xArchive-Version` header.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseMarketPositionArray](xarchive0/models/api_response_market_position_array.py)</code> -- Get Lighter market positions

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetLighterMarketPositionsErrorBody](xarchive0/errors/get_lighter_market_positions_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 409, 429, 503 | <code>[ErrorResponse](xarchive0/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_lighter_market_positions_summary(symbol: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, include_system: bool | None = False, limit: int | None = 100, cursor: str | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseMarketPositionsSummaryArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Long and short counts, sizes, values, average entries, and top-10 concentration for one market. Without `start` and `end`, one point at the latest live snapshot; with them, one point per committed hour in `[start, end)`, at most 168 hours per page. Billed at 1 credit per 1,000 rows returned, minimum 1 credit per request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.lighter_positions.get_lighter_market_positions_summary(
        "BTC", x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseMarketPositionsSummaryArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLighterMarketPositionsSummaryErrorBody
```

**Async**

```python
try:
    response = await async_client.lighter_positions.get_lighter_market_positions_summary(
        "BTC", x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseMarketPositionsSummaryArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLighterMarketPositionsSummaryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Lighter perpetual symbol (e.g. BTC). Spot markets have no positions. Pass it exactly as the instruments route lists it, in uppercase. |
| <code>start</code> | <code>[TimeInput](xarchive0/models/unions/time_input.py) \| [TimeInputDict](xarchive0/models/unions/time_input.py) \| None</code> | Inclusive start. Defaults to 24 hours before `end`. Accepts Unix milliseconds or an RFC 3339 UTC string such as `2026-01-01T00:00:00Z`.<br>**Default**: <code>None</code> |
| <code>end</code> | <code>[TimeInput](xarchive0/models/unions/time_input.py) \| [TimeInputDict](xarchive0/models/unions/time_input.py) \| None</code> | Exclusive end. Defaults to now. Accepts Unix milliseconds or an RFC 3339 UTC string such as `2026-01-01T00:00:00Z`.<br>**Default**: <code>None</code> |
| <code>include_system</code> | <code>bool \| None</code> | Include settlement, insurance, and other system accounts (excluded by default).<br>**Default**: <code>False</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum rows per page (default 100, max 2000).<br>**Default**: <code>100</code> |
| <code>cursor</code> | <code>str \| None</code> | Opaque pagination cursor: pass `meta.next_cursor` from the previous page unchanged, with the same filters. Omit it for the first page. Keep every other parameter unchanged.<br>**Default**: <code>None</code> |
| <code>x_archive_version0</code> | <code>[XArchiveVersion0OrStr](xarchive0/models/enums/x_archive_version0.py) \| None</code> | Selects the 2026-10 response contract. Send `2026-10-01`; any dated version on or after it selects the same shapes. Without the header every response keeps its existing shape. With it:<br><br>- The data quality routes, `/v1/status/coverage` and `/v1/symbols` answer the standard `{success, data, meta}` envelope.<br>- Record times that are integer milliseconds by default become RFC 3339 UTC strings with millisecond precision, and the integer moves to a `*_ms` field: L4 resting-order `timestamp` (`timestamp_ms`), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood Chain liquidations and liquidation volume. Levels and trigger-levels `snapshot_ts` become RFC 3339 with `snapshot_ts_ms`.<br>- Error bodies carry the contract `error_code` names: `invalid_parameter` instead of `invalid_query_params` and `invalid_path_params`, `historical_depth_exceeded` instead of `history_window_exceeded`, and `historical_range_exceeded` instead of `request_range_exceeded`; a malformed cursor that fails to parse answers 400 `invalid_cursor` instead of `invalid_query_params`. With `0xArchive-Version: 2026-10-01`, malformed cursors on trades, liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 `invalid_cursor`. Without the header, the first six route families treat a malformed cursor as no cursor and return the first page; order flow answers 400 `invalid_query_params`. Malformed trade time inputs answer 400 `invalid_time_range` with the header and 400 `invalid_query_params` without it.<br><br>The response echoes the selected version in its own `0xArchive-Version` header.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseMarketPositionsSummaryArray](xarchive0/models/api_response_market_positions_summary_array.py)</code> -- Get Lighter market positions summary

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetLighterMarketPositionsSummaryErrorBody](xarchive0/errors/get_lighter_market_positions_summary_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 429, 503 | <code>[ErrorResponse](xarchive0/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## LighterTrades

> Source: [LighterTrades](xarchive0/apis/lighter_trades.py)

<details>
<summary><code>def get_lighter_recent_trades(symbol: str, *, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None) -> ApiResponseLighterTradeArray0XArchiveLighterTradesApi</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get the most recent trades for a coin, ordered by timestamp descending.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.lighter_trades.get_lighter_recent_trades("ETH")
    # TODO: Handle 'response' of type ApiResponseLighterTradeArray0XArchiveLighterTradesApi
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLighterRecentTradesErrorBody
```

**Async**

```python
try:
    response = await async_client.lighter_trades.get_lighter_recent_trades("ETH")
    # TODO: Handle 'response' of type ApiResponseLighterTradeArray0XArchiveLighterTradesApi
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLighterRecentTradesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Trading pair symbol (e.g., ETH, BTC) |
| <code>limit</code> | <code>int \| None</code> | Number of trades to return (default: 100, max: 1000)<br>**Default**: <code>100</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseLighterTradeArray0XArchiveLighterTradesApi](xarchive0/models/api_response_lighter_trade_array0_x_archive_lighter_trades_api.py)</code> -- List of recent trades

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetLighterRecentTradesErrorBody](xarchive0/errors/get_lighter_recent_trades_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_lighter_trades(symbol: str, *, start: int | None = None, end: int | None = None, cursor: str | None = None, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None) -> ApiResponseLighterTradeArray0XArchiveLighterTradesApi</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get historical trades (fills) for a coin within a time range. Served fill history begins August 27, 2025; exact starts vary by market.

**Pagination:** Use the `cursor` parameter with the value from the previous response's `next_cursor` for efficient pagination.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.lighter_trades.get_lighter_trades("ETH")
    # TODO: Handle 'response' of type ApiResponseLighterTradeArray0XArchiveLighterTradesApi
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLighterTradesErrorBody
```

**Async**

```python
try:
    response = await async_client.lighter_trades.get_lighter_trades("ETH")
    # TODO: Handle 'response' of type ApiResponseLighterTradeArray0XArchiveLighterTradesApi
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetLighterTradesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Trading pair symbol (e.g., ETH, BTC) |
| <code>start</code> | <code>int \| None</code> | Start timestamp in Unix milliseconds. Defaults to 24h ago.<br>**Default**: <code>None</code> |
| <code>end</code> | <code>int \| None</code> | End timestamp in Unix milliseconds. Defaults to now.<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>str \| None</code> | Cursor for pagination<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of results (default: 100, max: 1000)<br>**Default**: <code>100</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseLighterTradeArray0XArchiveLighterTradesApi](xarchive0/models/api_response_lighter_trade_array0_x_archive_lighter_trades_api.py)</code> -- List of trades with cursor for next page

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetLighterTradesErrorBody](xarchive0/errors/get_lighter_trades_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## LighterOnRobinhoodChainCandles

> Source: [LighterOnRobinhoodChainCandles](xarchive0/apis/lighter_on_robinhood_chain_candles.py)

<details>
<summary><code>def get_rh_lighter_candles(symbol: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, interval: Interval0XArchiveHip3BuilderPerpsCandlesApiOrStr | None = Interval0XArchiveHip3BuilderPerpsCandlesApi._1H, cursor: str | None = None, limit: int | None = 100, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseCandleArray0XArchiveLighterOnRobinhoodChainCandlesApi</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get Lighter on Robinhood Chain OHLCV candles derived from canonical trades, from June 26, 2026. Supports intervals from 1 minute to 1 week. Until candles are enabled for this deployment the route answers with an error instead of empty data.

**Available Intervals:** 1m, 5m, 15m, 30m, 1h, 4h, 1d, 1w

**Pagination:** Use the `cursor` parameter with the value from the previous response's `next_cursor` for efficient pagination.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.lighter_on_robinhood_chain_candles.get_rh_lighter_candles(
        "BTC", x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseCandleArray0XArchiveLighterOnRobinhoodChainCandlesApi
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRhLighterCandlesErrorBody
```

**Async**

```python
try:
    response = await async_client.lighter_on_robinhood_chain_candles.get_rh_lighter_candles(
        "BTC", x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseCandleArray0XArchiveLighterOnRobinhoodChainCandlesApi
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRhLighterCandlesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Market symbol on Lighter on Robinhood Chain. Perpetuals use the uppercase base symbol (BTC); spot pairs are dashed and USDG-quoted (AAPL-USDG). List markets with GET /v1/rh-lighter/instruments. |
| <code>start</code> | <code>[TimeInput](xarchive0/models/unions/time_input.py) \| [TimeInputDict](xarchive0/models/unions/time_input.py) \| None</code> | Start timestamp. Defaults to 24h ago. Accepts Unix milliseconds or an RFC 3339 UTC string such as `2026-01-01T00:00:00Z`.<br>**Default**: <code>None</code> |
| <code>end</code> | <code>[TimeInput](xarchive0/models/unions/time_input.py) \| [TimeInputDict](xarchive0/models/unions/time_input.py) \| None</code> | End timestamp. Defaults to now. Accepts Unix milliseconds or an RFC 3339 UTC string such as `2026-01-01T00:00:00Z`.<br>**Default**: <code>None</code> |
| <code>interval</code> | <code>[Interval0XArchiveHip3BuilderPerpsCandlesApiOrStr](xarchive0/models/enums/interval0_x_archive_hip3_builder_perps_candles_api.py) \| None</code> | Candle interval (default: 1h)<br>**Default**: <code>Interval0XArchiveHip3BuilderPerpsCandlesApi._1H</code> |
| <code>cursor</code> | <code>str \| None</code> | Opaque pagination cursor: pass `meta.next_cursor` from the previous page unchanged, with the same filters. Omit it for the first page.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of candles (default: 100, max: 10000).<br>**Default**: <code>100</code> |
| <code>x_archive_version0</code> | <code>[XArchiveVersion0OrStr](xarchive0/models/enums/x_archive_version0.py) \| None</code> | Selects the 2026-10 response contract. Send `2026-10-01`; any dated version on or after it selects the same shapes. Without the header every response keeps its existing shape. With it:<br><br>- The data quality routes, `/v1/status/coverage` and `/v1/symbols` answer the standard `{success, data, meta}` envelope.<br>- Record times that are integer milliseconds by default become RFC 3339 UTC strings with millisecond precision, and the integer moves to a `*_ms` field: L4 resting-order `timestamp` (`timestamp_ms`), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood Chain liquidations and liquidation volume. Levels and trigger-levels `snapshot_ts` become RFC 3339 with `snapshot_ts_ms`.<br>- Error bodies carry the contract `error_code` names: `invalid_parameter` instead of `invalid_query_params` and `invalid_path_params`, `historical_depth_exceeded` instead of `history_window_exceeded`, and `historical_range_exceeded` instead of `request_range_exceeded`; a malformed cursor that fails to parse answers 400 `invalid_cursor` instead of `invalid_query_params`. With `0xArchive-Version: 2026-10-01`, malformed cursors on trades, liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 `invalid_cursor`. Without the header, the first six route families treat a malformed cursor as no cursor and return the first page; order flow answers 400 `invalid_query_params`. Malformed trade time inputs answer 400 `invalid_time_range` with the header and 400 `invalid_query_params` without it.<br><br>The response echoes the selected version in its own `0xArchive-Version` header.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseCandleArray0XArchiveLighterOnRobinhoodChainCandlesApi](xarchive0/models/api_response_candle_array0_x_archive_lighter_on_robinhood_chain_candles_api.py)</code> -- List of OHLCV candles with cursor for next page

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetRhLighterCandlesErrorBody](xarchive0/errors/get_rh_lighter_candles_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429 | <code>[ErrorResponse](xarchive0/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## LighterOnRobinhoodChainConvenience

> Source: [LighterOnRobinhoodChainConvenience](xarchive0/apis/lighter_on_robinhood_chain_convenience.py)

<details>
<summary><code>def get_rh_lighter_freshness(symbol: str, *, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseCoinFreshness0XArchiveLighterOnRobinhoodChainConvenienceApi</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Check when data was last updated for each data type for one Lighter on Robinhood Chain market.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.lighter_on_robinhood_chain_convenience.get_rh_lighter_freshness(
        "BTC", x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseCoinFreshness0XArchiveLighterOnRobinhoodChainConvenienceApi
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRhLighterFreshnessErrorBody
```

**Async**

```python
try:
    response = await async_client.lighter_on_robinhood_chain_convenience.get_rh_lighter_freshness(
        "BTC", x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseCoinFreshness0XArchiveLighterOnRobinhoodChainConvenienceApi
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRhLighterFreshnessErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Market symbol on Lighter on Robinhood Chain. Perpetuals use the uppercase base symbol (BTC); spot pairs are dashed and USDG-quoted (AAPL-USDG). List markets with GET /v1/rh-lighter/instruments. |
| <code>x_archive_version0</code> | <code>[XArchiveVersion0OrStr](xarchive0/models/enums/x_archive_version0.py) \| None</code> | Selects the 2026-10 response contract. Send `2026-10-01`; any dated version on or after it selects the same shapes. Without the header every response keeps its existing shape. With it:<br><br>- The data quality routes, `/v1/status/coverage` and `/v1/symbols` answer the standard `{success, data, meta}` envelope.<br>- Record times that are integer milliseconds by default become RFC 3339 UTC strings with millisecond precision, and the integer moves to a `*_ms` field: L4 resting-order `timestamp` (`timestamp_ms`), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood Chain liquidations and liquidation volume. Levels and trigger-levels `snapshot_ts` become RFC 3339 with `snapshot_ts_ms`.<br>- Error bodies carry the contract `error_code` names: `invalid_parameter` instead of `invalid_query_params` and `invalid_path_params`, `historical_depth_exceeded` instead of `history_window_exceeded`, and `historical_range_exceeded` instead of `request_range_exceeded`; a malformed cursor that fails to parse answers 400 `invalid_cursor` instead of `invalid_query_params`. With `0xArchive-Version: 2026-10-01`, malformed cursors on trades, liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 `invalid_cursor`. Without the header, the first six route families treat a malformed cursor as no cursor and return the first page; order flow answers 400 `invalid_query_params`. Malformed trade time inputs answer 400 `invalid_time_range` with the header and 400 `invalid_query_params` without it.<br><br>The response echoes the selected version in its own `0xArchive-Version` header.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseCoinFreshness0XArchiveLighterOnRobinhoodChainConvenienceApi](xarchive0/models/api_response_coin_freshness0_x_archive_lighter_on_robinhood_chain_convenience_api.py)</code> -- Data freshness for the coin

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetRhLighterFreshnessErrorBody](xarchive0/errors/get_rh_lighter_freshness_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[ErrorResponse](xarchive0/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_rh_lighter_price_history(symbol: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, interval: Interval0XArchiveHyperliquidBreadthApiOrStr | None = None, limit: int | None = 100, cursor: str | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponsePriceSnapshotArray0XArchiveLighterOnRobinhoodChainConvenienceApi</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get Lighter on Robinhood Chain mark and oracle price history. Lightweight projection of open interest data returning only price fields, from August 22, 2026 18:43 UTC.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.lighter_on_robinhood_chain_convenience.get_rh_lighter_price_history(
        "BTC", x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponsePriceSnapshotArray0XArchiveLighterOnRobinhoodChainConvenienceApi
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRhLighterPriceHistoryErrorBody
```

**Async**

```python
try:
    response = await async_client.lighter_on_robinhood_chain_convenience.get_rh_lighter_price_history(
        "BTC", x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponsePriceSnapshotArray0XArchiveLighterOnRobinhoodChainConvenienceApi
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRhLighterPriceHistoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Perpetual market symbol on Lighter on Robinhood Chain (uppercase, e.g. BTC). Spot pairs have no open interest, funding, or liquidations. |
| <code>start</code> | <code>[TimeInput](xarchive0/models/unions/time_input.py) \| [TimeInputDict](xarchive0/models/unions/time_input.py) \| None</code> | Start timestamp. Accepts Unix milliseconds or an RFC 3339 UTC string such as `2026-01-01T00:00:00Z`.<br>**Default**: <code>None</code> |
| <code>end</code> | <code>[TimeInput](xarchive0/models/unions/time_input.py) \| [TimeInputDict](xarchive0/models/unions/time_input.py) \| None</code> | End timestamp. Accepts Unix milliseconds or an RFC 3339 UTC string such as `2026-01-01T00:00:00Z`.<br>**Default**: <code>None</code> |
| <code>interval</code> | <code>[Interval0XArchiveHyperliquidBreadthApiOrStr](xarchive0/models/enums/interval0_x_archive_hyperliquid_breadth_api.py) \| None</code> | Aggregation interval<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of results (default: 100, max: 1000)<br>**Default**: <code>100</code> |
| <code>cursor</code> | <code>str \| None</code> | Opaque pagination cursor: pass `meta.next_cursor` from the previous page unchanged, with the same filters. Omit it for the first page.<br>**Default**: <code>None</code> |
| <code>x_archive_version0</code> | <code>[XArchiveVersion0OrStr](xarchive0/models/enums/x_archive_version0.py) \| None</code> | Selects the 2026-10 response contract. Send `2026-10-01`; any dated version on or after it selects the same shapes. Without the header every response keeps its existing shape. With it:<br><br>- The data quality routes, `/v1/status/coverage` and `/v1/symbols` answer the standard `{success, data, meta}` envelope.<br>- Record times that are integer milliseconds by default become RFC 3339 UTC strings with millisecond precision, and the integer moves to a `*_ms` field: L4 resting-order `timestamp` (`timestamp_ms`), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood Chain liquidations and liquidation volume. Levels and trigger-levels `snapshot_ts` become RFC 3339 with `snapshot_ts_ms`.<br>- Error bodies carry the contract `error_code` names: `invalid_parameter` instead of `invalid_query_params` and `invalid_path_params`, `historical_depth_exceeded` instead of `history_window_exceeded`, and `historical_range_exceeded` instead of `request_range_exceeded`; a malformed cursor that fails to parse answers 400 `invalid_cursor` instead of `invalid_query_params`. With `0xArchive-Version: 2026-10-01`, malformed cursors on trades, liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 `invalid_cursor`. Without the header, the first six route families treat a malformed cursor as no cursor and return the first page; order flow answers 400 `invalid_query_params`. Malformed trade time inputs answer 400 `invalid_time_range` with the header and 400 `invalid_query_params` without it.<br><br>The response echoes the selected version in its own `0xArchive-Version` header.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponsePriceSnapshotArray0XArchiveLighterOnRobinhoodChainConvenienceApi](xarchive0/models/api_response_price_snapshot_array0_x_archive_lighter_on_robinhood_chain_convenience_api.py)</code> -- Price history data

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetRhLighterPriceHistoryErrorBody](xarchive0/errors/get_rh_lighter_price_history_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429 | <code>[ErrorResponse](xarchive0/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_rh_lighter_summary(symbol: str, *, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseCoinSummary0XArchiveLighterOnRobinhoodChainConvenienceApi</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a combined Lighter on Robinhood Chain market summary including price, funding, and open interest in a single call.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.lighter_on_robinhood_chain_convenience.get_rh_lighter_summary(
        "BTC", x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseCoinSummary0XArchiveLighterOnRobinhoodChainConvenienceApi
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRhLighterSummaryErrorBody
```

**Async**

```python
try:
    response = await async_client.lighter_on_robinhood_chain_convenience.get_rh_lighter_summary(
        "BTC", x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseCoinSummary0XArchiveLighterOnRobinhoodChainConvenienceApi
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRhLighterSummaryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Market symbol on Lighter on Robinhood Chain. Perpetuals use the uppercase base symbol (BTC); spot pairs are dashed and USDG-quoted (AAPL-USDG). List markets with GET /v1/rh-lighter/instruments. |
| <code>x_archive_version0</code> | <code>[XArchiveVersion0OrStr](xarchive0/models/enums/x_archive_version0.py) \| None</code> | Selects the 2026-10 response contract. Send `2026-10-01`; any dated version on or after it selects the same shapes. Without the header every response keeps its existing shape. With it:<br><br>- The data quality routes, `/v1/status/coverage` and `/v1/symbols` answer the standard `{success, data, meta}` envelope.<br>- Record times that are integer milliseconds by default become RFC 3339 UTC strings with millisecond precision, and the integer moves to a `*_ms` field: L4 resting-order `timestamp` (`timestamp_ms`), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood Chain liquidations and liquidation volume. Levels and trigger-levels `snapshot_ts` become RFC 3339 with `snapshot_ts_ms`.<br>- Error bodies carry the contract `error_code` names: `invalid_parameter` instead of `invalid_query_params` and `invalid_path_params`, `historical_depth_exceeded` instead of `history_window_exceeded`, and `historical_range_exceeded` instead of `request_range_exceeded`; a malformed cursor that fails to parse answers 400 `invalid_cursor` instead of `invalid_query_params`. With `0xArchive-Version: 2026-10-01`, malformed cursors on trades, liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 `invalid_cursor`. Without the header, the first six route families treat a malformed cursor as no cursor and return the first page; order flow answers 400 `invalid_query_params`. Malformed trade time inputs answer 400 `invalid_time_range` with the header and 400 `invalid_query_params` without it.<br><br>The response echoes the selected version in its own `0xArchive-Version` header.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseCoinSummary0XArchiveLighterOnRobinhoodChainConvenienceApi](xarchive0/models/api_response_coin_summary0_x_archive_lighter_on_robinhood_chain_convenience_api.py)</code> -- Market summary for the coin

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetRhLighterSummaryErrorBody](xarchive0/errors/get_rh_lighter_summary_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[ErrorResponse](xarchive0/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## LighterOnRobinhoodChainFunding

> Source: [LighterOnRobinhoodChainFunding](xarchive0/apis/lighter_on_robinhood_chain_funding.py)

<details>
<summary><code>def get_current_rh_lighter_funding(symbol: str, *, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseFundingRate0XArchiveLighterOnRobinhoodChainFundingApi</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get the latest Lighter on Robinhood Chain funding rate for a perpetual market. `funding_rate` is a fractional, non-annualized decimal, not percentage points.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.lighter_on_robinhood_chain_funding.get_current_rh_lighter_funding(
        "BTC", x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseFundingRate0XArchiveLighterOnRobinhoodChainFundingApi
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCurrentRhLighterFundingErrorBody
```

**Async**

```python
try:
    response = await async_client.lighter_on_robinhood_chain_funding.get_current_rh_lighter_funding(
        "BTC", x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseFundingRate0XArchiveLighterOnRobinhoodChainFundingApi
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCurrentRhLighterFundingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Perpetual market symbol on Lighter on Robinhood Chain (uppercase, e.g. BTC). Spot pairs have no open interest, funding, or liquidations. |
| <code>x_archive_version0</code> | <code>[XArchiveVersion0OrStr](xarchive0/models/enums/x_archive_version0.py) \| None</code> | Selects the 2026-10 response contract. Send `2026-10-01`; any dated version on or after it selects the same shapes. Without the header every response keeps its existing shape. With it:<br><br>- The data quality routes, `/v1/status/coverage` and `/v1/symbols` answer the standard `{success, data, meta}` envelope.<br>- Record times that are integer milliseconds by default become RFC 3339 UTC strings with millisecond precision, and the integer moves to a `*_ms` field: L4 resting-order `timestamp` (`timestamp_ms`), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood Chain liquidations and liquidation volume. Levels and trigger-levels `snapshot_ts` become RFC 3339 with `snapshot_ts_ms`.<br>- Error bodies carry the contract `error_code` names: `invalid_parameter` instead of `invalid_query_params` and `invalid_path_params`, `historical_depth_exceeded` instead of `history_window_exceeded`, and `historical_range_exceeded` instead of `request_range_exceeded`; a malformed cursor that fails to parse answers 400 `invalid_cursor` instead of `invalid_query_params`. With `0xArchive-Version: 2026-10-01`, malformed cursors on trades, liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 `invalid_cursor`. Without the header, the first six route families treat a malformed cursor as no cursor and return the first page; order flow answers 400 `invalid_query_params`. Malformed trade time inputs answer 400 `invalid_time_range` with the header and 400 `invalid_query_params` without it.<br><br>The response echoes the selected version in its own `0xArchive-Version` header.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseFundingRate0XArchiveLighterOnRobinhoodChainFundingApi](xarchive0/models/api_response_funding_rate0_x_archive_lighter_on_robinhood_chain_funding_api.py)</code> -- Current funding rate

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetCurrentRhLighterFundingErrorBody](xarchive0/errors/get_current_rh_lighter_funding_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 404, 429 | <code>[ErrorResponse](xarchive0/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_rh_lighter_funding_history(symbol: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, cursor: str | None = None, limit: int | None = 100, interval: Interval0XArchiveHyperliquidBreadthApiOrStr | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseFundingRateArray0XArchiveLighterOnRobinhoodChainFundingApi</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get historical Lighter on Robinhood Chain funding rates for a perpetual market. `funding_rate` is a fractional, non-annualized decimal, not percentage points. Data available from August 22, 2026 18:43 UTC.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.lighter_on_robinhood_chain_funding.get_rh_lighter_funding_history(
        "BTC", x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseFundingRateArray0XArchiveLighterOnRobinhoodChainFundingApi
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRhLighterFundingHistoryErrorBody
```

**Async**

```python
try:
    response = await async_client.lighter_on_robinhood_chain_funding.get_rh_lighter_funding_history(
        "BTC", x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseFundingRateArray0XArchiveLighterOnRobinhoodChainFundingApi
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRhLighterFundingHistoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Perpetual market symbol on Lighter on Robinhood Chain (uppercase, e.g. BTC). Spot pairs have no open interest, funding, or liquidations. |
| <code>start</code> | <code>[TimeInput](xarchive0/models/unions/time_input.py) \| [TimeInputDict](xarchive0/models/unions/time_input.py) \| None</code> | Start timestamp. Defaults to 24h ago. Accepts Unix milliseconds or an RFC 3339 UTC string such as `2026-01-01T00:00:00Z`.<br>**Default**: <code>None</code> |
| <code>end</code> | <code>[TimeInput](xarchive0/models/unions/time_input.py) \| [TimeInputDict](xarchive0/models/unions/time_input.py) \| None</code> | End timestamp. Defaults to now. Accepts Unix milliseconds or an RFC 3339 UTC string such as `2026-01-01T00:00:00Z`.<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>str \| None</code> | Opaque pagination cursor: pass `meta.next_cursor` from the previous page unchanged, with the same filters. Omit it for the first page.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of results (default: 100, max: 1000)<br>**Default**: <code>100</code> |
| <code>interval</code> | <code>[Interval0XArchiveHyperliquidBreadthApiOrStr](xarchive0/models/enums/interval0_x_archive_hyperliquid_breadth_api.py) \| None</code> | Aggregation interval. When omitted, returns raw ~10 sec updates.<br>**Default**: <code>None</code> |
| <code>x_archive_version0</code> | <code>[XArchiveVersion0OrStr](xarchive0/models/enums/x_archive_version0.py) \| None</code> | Selects the 2026-10 response contract. Send `2026-10-01`; any dated version on or after it selects the same shapes. Without the header every response keeps its existing shape. With it:<br><br>- The data quality routes, `/v1/status/coverage` and `/v1/symbols` answer the standard `{success, data, meta}` envelope.<br>- Record times that are integer milliseconds by default become RFC 3339 UTC strings with millisecond precision, and the integer moves to a `*_ms` field: L4 resting-order `timestamp` (`timestamp_ms`), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood Chain liquidations and liquidation volume. Levels and trigger-levels `snapshot_ts` become RFC 3339 with `snapshot_ts_ms`.<br>- Error bodies carry the contract `error_code` names: `invalid_parameter` instead of `invalid_query_params` and `invalid_path_params`, `historical_depth_exceeded` instead of `history_window_exceeded`, and `historical_range_exceeded` instead of `request_range_exceeded`; a malformed cursor that fails to parse answers 400 `invalid_cursor` instead of `invalid_query_params`. With `0xArchive-Version: 2026-10-01`, malformed cursors on trades, liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 `invalid_cursor`. Without the header, the first six route families treat a malformed cursor as no cursor and return the first page; order flow answers 400 `invalid_query_params`. Malformed trade time inputs answer 400 `invalid_time_range` with the header and 400 `invalid_query_params` without it.<br><br>The response echoes the selected version in its own `0xArchive-Version` header.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseFundingRateArray0XArchiveLighterOnRobinhoodChainFundingApi](xarchive0/models/api_response_funding_rate_array0_x_archive_lighter_on_robinhood_chain_funding_api.py)</code> -- Funding rate history

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetRhLighterFundingHistoryErrorBody](xarchive0/errors/get_rh_lighter_funding_history_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429 | <code>[ErrorResponse](xarchive0/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## LighterOnRobinhoodChainInstruments

> Source: [LighterOnRobinhoodChainInstruments](xarchive0/apis/lighter_on_robinhood_chain_instruments.py)

<details>
<summary><code>def get_rh_lighter_instrument(symbol: str, *, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseLighterInstrument0XArchiveLighterOnRobinhoodChainInstrumentsApi</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get the specification of one Lighter on Robinhood Chain market. Returns a `LighterInstrument` object with fees, market ID, and minimum order amounts.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.lighter_on_robinhood_chain_instruments.get_rh_lighter_instrument(
        "BTC", x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseLighterInstrument0XArchiveLighterOnRobinhoodChainInstrumentsApi
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRhLighterInstrumentErrorBody
```

**Async**

```python
try:
    response = await async_client.lighter_on_robinhood_chain_instruments.get_rh_lighter_instrument(
        "BTC", x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseLighterInstrument0XArchiveLighterOnRobinhoodChainInstrumentsApi
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRhLighterInstrumentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Market symbol on Lighter on Robinhood Chain. Perpetuals use the uppercase base symbol (BTC); spot pairs are dashed and USDG-quoted (AAPL-USDG). List markets with GET /v1/rh-lighter/instruments. |
| <code>x_archive_version0</code> | <code>[XArchiveVersion0OrStr](xarchive0/models/enums/x_archive_version0.py) \| None</code> | Selects the 2026-10 response contract. Send `2026-10-01`; any dated version on or after it selects the same shapes. Without the header every response keeps its existing shape. With it:<br><br>- The data quality routes, `/v1/status/coverage` and `/v1/symbols` answer the standard `{success, data, meta}` envelope.<br>- Record times that are integer milliseconds by default become RFC 3339 UTC strings with millisecond precision, and the integer moves to a `*_ms` field: L4 resting-order `timestamp` (`timestamp_ms`), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood Chain liquidations and liquidation volume. Levels and trigger-levels `snapshot_ts` become RFC 3339 with `snapshot_ts_ms`.<br>- Error bodies carry the contract `error_code` names: `invalid_parameter` instead of `invalid_query_params` and `invalid_path_params`, `historical_depth_exceeded` instead of `history_window_exceeded`, and `historical_range_exceeded` instead of `request_range_exceeded`; a malformed cursor that fails to parse answers 400 `invalid_cursor` instead of `invalid_query_params`. With `0xArchive-Version: 2026-10-01`, malformed cursors on trades, liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 `invalid_cursor`. Without the header, the first six route families treat a malformed cursor as no cursor and return the first page; order flow answers 400 `invalid_query_params`. Malformed trade time inputs answer 400 `invalid_time_range` with the header and 400 `invalid_query_params` without it.<br><br>The response echoes the selected version in its own `0xArchive-Version` header.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseLighterInstrument0XArchiveLighterOnRobinhoodChainInstrumentsApi](xarchive0/models/api_response_lighter_instrument0_x_archive_lighter_on_robinhood_chain_instruments_api.py)</code> -- Lighter instrument details

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetRhLighterInstrumentErrorBody](xarchive0/errors/get_rh_lighter_instrument_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 404, 429 | <code>[ErrorResponse](xarchive0/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_rh_lighter_instruments(*, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseLighterInstrumentArray0XArchiveLighterOnRobinhoodChainInstrumentsApi</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List every Lighter on Robinhood Chain market with its specification: 84 USDG-quoted markets, 57 perpetuals (`market_type: perp`, uppercase symbols such as BTC) and 27 spot pairs (`market_type: spot`, dashed symbols such as AAPL-USDG). Returns `LighterInstrument` objects with fees, market IDs, and minimum order amounts. Symbols can match Lighter mainnet symbols but name different markets.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.lighter_on_robinhood_chain_instruments.list_rh_lighter_instruments(
        x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseLighterInstrumentArray0XArchiveLighterOnRobinhoodChainInstrumentsApi
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListRhLighterInstrumentsErrorBody
```

**Async**

```python
try:
    response = await async_client.lighter_on_robinhood_chain_instruments.list_rh_lighter_instruments(
        x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseLighterInstrumentArray0XArchiveLighterOnRobinhoodChainInstrumentsApi
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListRhLighterInstrumentsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_archive_version0</code> | <code>[XArchiveVersion0OrStr](xarchive0/models/enums/x_archive_version0.py) \| None</code> | Selects the 2026-10 response contract. Send `2026-10-01`; any dated version on or after it selects the same shapes. Without the header every response keeps its existing shape. With it:<br><br>- The data quality routes, `/v1/status/coverage` and `/v1/symbols` answer the standard `{success, data, meta}` envelope.<br>- Record times that are integer milliseconds by default become RFC 3339 UTC strings with millisecond precision, and the integer moves to a `*_ms` field: L4 resting-order `timestamp` (`timestamp_ms`), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood Chain liquidations and liquidation volume. Levels and trigger-levels `snapshot_ts` become RFC 3339 with `snapshot_ts_ms`.<br>- Error bodies carry the contract `error_code` names: `invalid_parameter` instead of `invalid_query_params` and `invalid_path_params`, `historical_depth_exceeded` instead of `history_window_exceeded`, and `historical_range_exceeded` instead of `request_range_exceeded`; a malformed cursor that fails to parse answers 400 `invalid_cursor` instead of `invalid_query_params`. With `0xArchive-Version: 2026-10-01`, malformed cursors on trades, liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 `invalid_cursor`. Without the header, the first six route families treat a malformed cursor as no cursor and return the first page; order flow answers 400 `invalid_query_params`. Malformed trade time inputs answer 400 `invalid_time_range` with the header and 400 `invalid_query_params` without it.<br><br>The response echoes the selected version in its own `0xArchive-Version` header.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseLighterInstrumentArray0XArchiveLighterOnRobinhoodChainInstrumentsApi](xarchive0/models/api_response_lighter_instrument_array0_x_archive_lighter_on_robinhood_chain_instruments_api.py)</code> -- List of Lighter instruments

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[ListRhLighterInstrumentsErrorBody](xarchive0/errors/list_rh_lighter_instruments_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 429 | <code>[ErrorResponse](xarchive0/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## LighterOnRobinhoodChainLiquidations

> Source: [LighterOnRobinhoodChainLiquidations](xarchive0/apis/lighter_on_robinhood_chain_liquidations.py)

<details>
<summary><code>def get_rh_lighter_liquidation_volume(symbol: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, cursor: str | None = None, limit: int | None = 100, interval: Interval0XArchiveHyperliquidBreadthApiOrStr | None = Interval0XArchiveHyperliquidBreadthApi._1H, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseLighterLiquidationVolumeArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get aggregated Lighter on Robinhood Chain liquidation volume in time-bucketed intervals, from June 26, 2026 20:10:26 UTC. Volume before live capture began on August 22, 2026 comes from rows backfilled from the venue's finalized export. Long/short classification follows Lighter liquidation trade semantics. Explicit endpoint cost is 3 credits per request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.lighter_on_robinhood_chain_liquidations.get_rh_lighter_liquidation_volume(
        "BTC", x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseLighterLiquidationVolumeArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRhLighterLiquidationVolumeErrorBody
```

**Async**

```python
try:
    response = await async_client.lighter_on_robinhood_chain_liquidations.get_rh_lighter_liquidation_volume(
        "BTC", x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseLighterLiquidationVolumeArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRhLighterLiquidationVolumeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Perpetual market symbol on Lighter on Robinhood Chain (uppercase, e.g. BTC). Spot pairs have no open interest, funding, or liquidations. |
| <code>start</code> | <code>[TimeInput](xarchive0/models/unions/time_input.py) \| [TimeInputDict](xarchive0/models/unions/time_input.py) \| None</code> | Start timestamp. Defaults depend on the route family. Accepts Unix milliseconds or an RFC 3339 UTC string such as `2026-01-01T00:00:00Z`.<br>**Default**: <code>None</code> |
| <code>end</code> | <code>[TimeInput](xarchive0/models/unions/time_input.py) \| [TimeInputDict](xarchive0/models/unions/time_input.py) \| None</code> | End timestamp. Defaults to now. Accepts Unix milliseconds or an RFC 3339 UTC string such as `2026-01-01T00:00:00Z`.<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>str \| None</code> | Opaque pagination cursor: pass `meta.next_cursor` from the previous page unchanged, with the same filters. Omit it for the first page.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of results (default: 100, max: 1000)<br>**Default**: <code>100</code> |
| <code>interval</code> | <code>[Interval0XArchiveHyperliquidBreadthApiOrStr](xarchive0/models/enums/interval0_x_archive_hyperliquid_breadth_api.py) \| None</code> | Aggregation interval. Defaults to 1h.<br>**Default**: <code>Interval0XArchiveHyperliquidBreadthApi._1H</code> |
| <code>x_archive_version0</code> | <code>[XArchiveVersion0OrStr](xarchive0/models/enums/x_archive_version0.py) \| None</code> | Selects the 2026-10 response contract. Send `2026-10-01`; any dated version on or after it selects the same shapes. Without the header every response keeps its existing shape. With it:<br><br>- The data quality routes, `/v1/status/coverage` and `/v1/symbols` answer the standard `{success, data, meta}` envelope.<br>- Record times that are integer milliseconds by default become RFC 3339 UTC strings with millisecond precision, and the integer moves to a `*_ms` field: L4 resting-order `timestamp` (`timestamp_ms`), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood Chain liquidations and liquidation volume. Levels and trigger-levels `snapshot_ts` become RFC 3339 with `snapshot_ts_ms`.<br>- Error bodies carry the contract `error_code` names: `invalid_parameter` instead of `invalid_query_params` and `invalid_path_params`, `historical_depth_exceeded` instead of `history_window_exceeded`, and `historical_range_exceeded` instead of `request_range_exceeded`; a malformed cursor that fails to parse answers 400 `invalid_cursor` instead of `invalid_query_params`. With `0xArchive-Version: 2026-10-01`, malformed cursors on trades, liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 `invalid_cursor`. Without the header, the first six route families treat a malformed cursor as no cursor and return the first page; order flow answers 400 `invalid_query_params`. Malformed trade time inputs answer 400 `invalid_time_range` with the header and 400 `invalid_query_params` without it.<br><br>The response echoes the selected version in its own `0xArchive-Version` header.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseLighterLiquidationVolumeArray](xarchive0/models/api_response_lighter_liquidation_volume_array.py)</code> -- Lighter liquidation volume buckets

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetRhLighterLiquidationVolumeErrorBody](xarchive0/errors/get_rh_lighter_liquidation_volume_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429 | <code>[ErrorResponse](xarchive0/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_rh_lighter_liquidations(symbol: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, cursor: str | None = None, limit: int | None = 100, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseLighterLiquidationArray0XArchiveLighterOnRobinhoodChainLiquidationsApi</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get Lighter on Robinhood Chain liquidation events in a bounded time range using cursor pagination. Served from June 26, 2026 20:10:26 UTC. Rows from before live capture began on August 22, 2026 carry `source: "bucket"` and an empty `raw_json`, and live-captured rows carry `source: "ws"` and the venue's raw JSON. The earlier rows were backfilled from the venue's finalized export. Explicit endpoint cost is 3 credits per request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.lighter_on_robinhood_chain_liquidations.get_rh_lighter_liquidations(
        "BTC", x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseLighterLiquidationArray0XArchiveLighterOnRobinhoodChainLiquidationsApi
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRhLighterLiquidationsErrorBody
```

**Async**

```python
try:
    response = await async_client.lighter_on_robinhood_chain_liquidations.get_rh_lighter_liquidations(
        "BTC", x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseLighterLiquidationArray0XArchiveLighterOnRobinhoodChainLiquidationsApi
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRhLighterLiquidationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Perpetual market symbol on Lighter on Robinhood Chain (uppercase, e.g. BTC). Spot pairs have no open interest, funding, or liquidations. |
| <code>start</code> | <code>[TimeInput](xarchive0/models/unions/time_input.py) \| [TimeInputDict](xarchive0/models/unions/time_input.py) \| None</code> | Start timestamp. Defaults depend on the route family. Accepts Unix milliseconds or an RFC 3339 UTC string such as `2026-01-01T00:00:00Z`.<br>**Default**: <code>None</code> |
| <code>end</code> | <code>[TimeInput](xarchive0/models/unions/time_input.py) \| [TimeInputDict](xarchive0/models/unions/time_input.py) \| None</code> | End timestamp. Defaults to now. Accepts Unix milliseconds or an RFC 3339 UTC string such as `2026-01-01T00:00:00Z`.<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>str \| None</code> | Opaque pagination cursor: pass `meta.next_cursor` from the previous page unchanged, with the same filters. Omit it for the first page.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of results (default: 100, max: 1000)<br>**Default**: <code>100</code> |
| <code>x_archive_version0</code> | <code>[XArchiveVersion0OrStr](xarchive0/models/enums/x_archive_version0.py) \| None</code> | Selects the 2026-10 response contract. Send `2026-10-01`; any dated version on or after it selects the same shapes. Without the header every response keeps its existing shape. With it:<br><br>- The data quality routes, `/v1/status/coverage` and `/v1/symbols` answer the standard `{success, data, meta}` envelope.<br>- Record times that are integer milliseconds by default become RFC 3339 UTC strings with millisecond precision, and the integer moves to a `*_ms` field: L4 resting-order `timestamp` (`timestamp_ms`), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood Chain liquidations and liquidation volume. Levels and trigger-levels `snapshot_ts` become RFC 3339 with `snapshot_ts_ms`.<br>- Error bodies carry the contract `error_code` names: `invalid_parameter` instead of `invalid_query_params` and `invalid_path_params`, `historical_depth_exceeded` instead of `history_window_exceeded`, and `historical_range_exceeded` instead of `request_range_exceeded`; a malformed cursor that fails to parse answers 400 `invalid_cursor` instead of `invalid_query_params`. With `0xArchive-Version: 2026-10-01`, malformed cursors on trades, liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 `invalid_cursor`. Without the header, the first six route families treat a malformed cursor as no cursor and return the first page; order flow answers 400 `invalid_query_params`. Malformed trade time inputs answer 400 `invalid_time_range` with the header and 400 `invalid_query_params` without it.<br><br>The response echoes the selected version in its own `0xArchive-Version` header.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseLighterLiquidationArray0XArchiveLighterOnRobinhoodChainLiquidationsApi](xarchive0/models/api_response_lighter_liquidation_array0_x_archive_lighter_on_robinhood_chain_liquidations_api.py)</code> -- Lighter liquidation events

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetRhLighterLiquidationsErrorBody](xarchive0/errors/get_rh_lighter_liquidations_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429 | <code>[ErrorResponse](xarchive0/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## LighterOnRobinhoodChainOpenInterest

> Source: [LighterOnRobinhoodChainOpenInterest](xarchive0/apis/lighter_on_robinhood_chain_open_interest.py)

<details>
<summary><code>def get_current_rh_lighter_open_interest(symbol: str, *, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseOpenInterest0XArchiveLighterOnRobinhoodChainOpenInterestApi</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get the latest Lighter on Robinhood Chain open interest value for a perpetual market.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.lighter_on_robinhood_chain_open_interest.get_current_rh_lighter_open_interest(
        "BTC", x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseOpenInterest0XArchiveLighterOnRobinhoodChainOpenInterestApi
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCurrentRhLighterOpenInterestErrorBody
```

**Async**

```python
try:
    response = await async_client.lighter_on_robinhood_chain_open_interest.get_current_rh_lighter_open_interest(
        "BTC", x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseOpenInterest0XArchiveLighterOnRobinhoodChainOpenInterestApi
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCurrentRhLighterOpenInterestErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Perpetual market symbol on Lighter on Robinhood Chain (uppercase, e.g. BTC). Spot pairs have no open interest, funding, or liquidations. |
| <code>x_archive_version0</code> | <code>[XArchiveVersion0OrStr](xarchive0/models/enums/x_archive_version0.py) \| None</code> | Selects the 2026-10 response contract. Send `2026-10-01`; any dated version on or after it selects the same shapes. Without the header every response keeps its existing shape. With it:<br><br>- The data quality routes, `/v1/status/coverage` and `/v1/symbols` answer the standard `{success, data, meta}` envelope.<br>- Record times that are integer milliseconds by default become RFC 3339 UTC strings with millisecond precision, and the integer moves to a `*_ms` field: L4 resting-order `timestamp` (`timestamp_ms`), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood Chain liquidations and liquidation volume. Levels and trigger-levels `snapshot_ts` become RFC 3339 with `snapshot_ts_ms`.<br>- Error bodies carry the contract `error_code` names: `invalid_parameter` instead of `invalid_query_params` and `invalid_path_params`, `historical_depth_exceeded` instead of `history_window_exceeded`, and `historical_range_exceeded` instead of `request_range_exceeded`; a malformed cursor that fails to parse answers 400 `invalid_cursor` instead of `invalid_query_params`. With `0xArchive-Version: 2026-10-01`, malformed cursors on trades, liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 `invalid_cursor`. Without the header, the first six route families treat a malformed cursor as no cursor and return the first page; order flow answers 400 `invalid_query_params`. Malformed trade time inputs answer 400 `invalid_time_range` with the header and 400 `invalid_query_params` without it.<br><br>The response echoes the selected version in its own `0xArchive-Version` header.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseOpenInterest0XArchiveLighterOnRobinhoodChainOpenInterestApi](xarchive0/models/api_response_open_interest0_x_archive_lighter_on_robinhood_chain_open_interest_api.py)</code> -- Current open interest

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetCurrentRhLighterOpenInterestErrorBody](xarchive0/errors/get_current_rh_lighter_open_interest_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 404, 429 | <code>[ErrorResponse](xarchive0/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_rh_lighter_open_interest(symbol: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, cursor: str | None = None, limit: int | None = 100, interval: Interval0XArchiveHyperliquidBreadthApiOrStr | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseOpenInterestArray0XArchiveLighterOnRobinhoodChainOpenInterestApi</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get historical Lighter on Robinhood Chain open interest for a perpetual market. Data available from August 22, 2026 18:43 UTC.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.lighter_on_robinhood_chain_open_interest.get_rh_lighter_open_interest(
        "BTC", x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseOpenInterestArray0XArchiveLighterOnRobinhoodChainOpenInterestApi
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRhLighterOpenInterestErrorBody
```

**Async**

```python
try:
    response = await async_client.lighter_on_robinhood_chain_open_interest.get_rh_lighter_open_interest(
        "BTC", x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseOpenInterestArray0XArchiveLighterOnRobinhoodChainOpenInterestApi
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRhLighterOpenInterestErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Perpetual market symbol on Lighter on Robinhood Chain (uppercase, e.g. BTC). Spot pairs have no open interest, funding, or liquidations. |
| <code>start</code> | <code>[TimeInput](xarchive0/models/unions/time_input.py) \| [TimeInputDict](xarchive0/models/unions/time_input.py) \| None</code> | Start timestamp. Defaults to 24h ago. Accepts Unix milliseconds or an RFC 3339 UTC string such as `2026-01-01T00:00:00Z`.<br>**Default**: <code>None</code> |
| <code>end</code> | <code>[TimeInput](xarchive0/models/unions/time_input.py) \| [TimeInputDict](xarchive0/models/unions/time_input.py) \| None</code> | End timestamp. Defaults to now. Accepts Unix milliseconds or an RFC 3339 UTC string such as `2026-01-01T00:00:00Z`.<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>str \| None</code> | Opaque pagination cursor: pass `meta.next_cursor` from the previous page unchanged, with the same filters. Omit it for the first page.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of results (default: 100, max: 1000)<br>**Default**: <code>100</code> |
| <code>interval</code> | <code>[Interval0XArchiveHyperliquidBreadthApiOrStr](xarchive0/models/enums/interval0_x_archive_hyperliquid_breadth_api.py) \| None</code> | Aggregation interval. When omitted, returns raw ~10 sec updates.<br>**Default**: <code>None</code> |
| <code>x_archive_version0</code> | <code>[XArchiveVersion0OrStr](xarchive0/models/enums/x_archive_version0.py) \| None</code> | Selects the 2026-10 response contract. Send `2026-10-01`; any dated version on or after it selects the same shapes. Without the header every response keeps its existing shape. With it:<br><br>- The data quality routes, `/v1/status/coverage` and `/v1/symbols` answer the standard `{success, data, meta}` envelope.<br>- Record times that are integer milliseconds by default become RFC 3339 UTC strings with millisecond precision, and the integer moves to a `*_ms` field: L4 resting-order `timestamp` (`timestamp_ms`), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood Chain liquidations and liquidation volume. Levels and trigger-levels `snapshot_ts` become RFC 3339 with `snapshot_ts_ms`.<br>- Error bodies carry the contract `error_code` names: `invalid_parameter` instead of `invalid_query_params` and `invalid_path_params`, `historical_depth_exceeded` instead of `history_window_exceeded`, and `historical_range_exceeded` instead of `request_range_exceeded`; a malformed cursor that fails to parse answers 400 `invalid_cursor` instead of `invalid_query_params`. With `0xArchive-Version: 2026-10-01`, malformed cursors on trades, liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 `invalid_cursor`. Without the header, the first six route families treat a malformed cursor as no cursor and return the first page; order flow answers 400 `invalid_query_params`. Malformed trade time inputs answer 400 `invalid_time_range` with the header and 400 `invalid_query_params` without it.<br><br>The response echoes the selected version in its own `0xArchive-Version` header.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseOpenInterestArray0XArchiveLighterOnRobinhoodChainOpenInterestApi](xarchive0/models/api_response_open_interest_array0_x_archive_lighter_on_robinhood_chain_open_interest_api.py)</code> -- Open interest data

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetRhLighterOpenInterestErrorBody](xarchive0/errors/get_rh_lighter_open_interest_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429 | <code>[ErrorResponse](xarchive0/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## LighterOnRobinhoodChainOrderBook

> Source: [LighterOnRobinhoodChainOrderBook](xarchive0/apis/lighter_on_robinhood_chain_order_book.py)

<details>
<summary><code>def get_rh_lighter_orderbook(symbol: str, *, timestamp: TimeInput | TimeInputDict | None = None, depth: int | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseOrderBook0XArchiveLighterOnRobinhoodChainOrderBookApi</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get the latest Lighter on Robinhood Chain L2 order book, or the book at a specific timestamp. Returns price, size, and order count at each level. Served from August 22, 2026 18:43 UTC.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.lighter_on_robinhood_chain_order_book.get_rh_lighter_orderbook(
        "BTC", timestamp=1788000000000, depth=20, x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseOrderBook0XArchiveLighterOnRobinhoodChainOrderBookApi
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRhLighterOrderbookErrorBody
```

**Async**

```python
try:
    response = await async_client.lighter_on_robinhood_chain_order_book.get_rh_lighter_orderbook(
        "BTC", timestamp=1788000000000, depth=20, x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseOrderBook0XArchiveLighterOnRobinhoodChainOrderBookApi
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRhLighterOrderbookErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Market symbol on Lighter on Robinhood Chain. Perpetuals use the uppercase base symbol (BTC); spot pairs are dashed and USDG-quoted (AAPL-USDG). List markets with GET /v1/rh-lighter/instruments. |
| <code>timestamp</code> | <code>[TimeInput](xarchive0/models/unions/time_input.py) \| [TimeInputDict](xarchive0/models/unions/time_input.py) \| None</code> | Instant to read. If not provided, returns latest snapshot. Accepts Unix milliseconds or an RFC 3339 UTC string such as `2026-01-01T00:00:00Z`.<br>**Default**: <code>None</code> |
| <code>depth</code> | <code>int \| None</code> | Requested price levels per side. The Lighter native L2 route includes all served levels.<br>**Default**: <code>None</code> |
| <code>x_archive_version0</code> | <code>[XArchiveVersion0OrStr](xarchive0/models/enums/x_archive_version0.py) \| None</code> | Selects the 2026-10 response contract. Send `2026-10-01`; any dated version on or after it selects the same shapes. Without the header every response keeps its existing shape. With it:<br><br>- The data quality routes, `/v1/status/coverage` and `/v1/symbols` answer the standard `{success, data, meta}` envelope.<br>- Record times that are integer milliseconds by default become RFC 3339 UTC strings with millisecond precision, and the integer moves to a `*_ms` field: L4 resting-order `timestamp` (`timestamp_ms`), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood Chain liquidations and liquidation volume. Levels and trigger-levels `snapshot_ts` become RFC 3339 with `snapshot_ts_ms`.<br>- Error bodies carry the contract `error_code` names: `invalid_parameter` instead of `invalid_query_params` and `invalid_path_params`, `historical_depth_exceeded` instead of `history_window_exceeded`, and `historical_range_exceeded` instead of `request_range_exceeded`; a malformed cursor that fails to parse answers 400 `invalid_cursor` instead of `invalid_query_params`. With `0xArchive-Version: 2026-10-01`, malformed cursors on trades, liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 `invalid_cursor`. Without the header, the first six route families treat a malformed cursor as no cursor and return the first page; order flow answers 400 `invalid_query_params`. Malformed trade time inputs answer 400 `invalid_time_range` with the header and 400 `invalid_query_params` without it.<br><br>The response echoes the selected version in its own `0xArchive-Version` header.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseOrderBook0XArchiveLighterOnRobinhoodChainOrderBookApi](xarchive0/models/api_response_order_book0_x_archive_lighter_on_robinhood_chain_order_book_api.py)</code> -- Order book snapshot

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetRhLighterOrderbookErrorBody](xarchive0/errors/get_rh_lighter_orderbook_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 429 | <code>[ErrorResponse](xarchive0/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_rh_lighter_orderbook_history(symbol: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, cursor: str | None = None, cursor_seq: int | None = None, limit: int | None = 100, depth: int | None = None, granularity: Granularity0XArchiveLighterL3OrderBookApiOrStr | None = Granularity0XArchiveLighterL3OrderBookApi.CHECKPOINT, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseOrderBookArray0XArchiveLighterOnRobinhoodChainOrderBookApi</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get historical Lighter on Robinhood Chain L2 order book snapshots within a time range with configurable resolution. History starts August 22, 2026 18:43 UTC at every granularity. Use the `granularity` parameter to control data resolution.

**Tick-Level Data:**
When `granularity=tick`, the response format changes. Instead of returning snapshots in the `data` array, it returns:
- `checkpoint`: Full orderbook state at the start of the time range
- `deltas`: Array of incremental changes to apply to the checkpoint

This is the most efficient format for reconstructing high-frequency orderbook states. Use the SDK's `OrderBookReconstructor` class for client-side reconstruction.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.lighter_on_robinhood_chain_order_book.get_rh_lighter_orderbook_history(
        "BTC", x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseOrderBookArray0XArchiveLighterOnRobinhoodChainOrderBookApi
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRhLighterOrderbookHistoryErrorBody
```

**Async**

```python
try:
    response = await async_client.lighter_on_robinhood_chain_order_book.get_rh_lighter_orderbook_history(
        "BTC", x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseOrderBookArray0XArchiveLighterOnRobinhoodChainOrderBookApi
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRhLighterOrderbookHistoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Market symbol on Lighter on Robinhood Chain. Perpetuals use the uppercase base symbol (BTC); spot pairs are dashed and USDG-quoted (AAPL-USDG). List markets with GET /v1/rh-lighter/instruments. |
| <code>start</code> | <code>[TimeInput](xarchive0/models/unions/time_input.py) \| [TimeInputDict](xarchive0/models/unions/time_input.py) \| None</code> | Start timestamp. Defaults to 24h ago. Accepts Unix milliseconds or an RFC 3339 UTC string such as `2026-01-01T00:00:00Z`.<br>**Default**: <code>None</code> |
| <code>end</code> | <code>[TimeInput](xarchive0/models/unions/time_input.py) \| [TimeInputDict](xarchive0/models/unions/time_input.py) \| None</code> | End timestamp. Defaults to now. Accepts Unix milliseconds or an RFC 3339 UTC string such as `2026-01-01T00:00:00Z`.<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>str \| None</code> | Opaque pagination cursor: pass `meta.next_cursor` from the previous page unchanged, with the same filters. Omit it for the first page.<br>**Default**: <code>None</code> |
| <code>cursor_seq</code> | <code>int \| None</code> | `granularity=tick` only: the `data.next_cursor_seq` of the previous page, sent with `cursor`. Many deltas share a millisecond, so tick paging needs both. Ignored at other granularities.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of results (default: 100, max: 1000)<br>**Default**: <code>100</code> |
| <code>depth</code> | <code>int \| None</code> | Requested price levels per side. The Lighter native L2 route includes all served levels.<br>**Default**: <code>None</code> |
| <code>granularity</code> | <code>[Granularity0XArchiveLighterL3OrderBookApiOrStr](xarchive0/models/enums/granularity0_x_archive_lighter_l3_order_book_api.py) \| None</code> | Data resolution: checkpoint (1min, default), 30s, 10s, 1s, tick. History starts August 22, 2026 18:43 UTC at every granularity. Billed per row returned (about 1 credit per 1,000 rows, minimum 1 credit per request). Higher resolutions return more rows. **Note:** When granularity=tick, the response format changes to return `checkpoint` and `deltas` instead of a `data` array. `60s` and `1m` are accepted for `checkpoint`, and `delta` and `deltas` for `tick`. An unrecognised value is currently served as `checkpoint`.<br>**Default**: <code>Granularity0XArchiveLighterL3OrderBookApi.CHECKPOINT</code> |
| <code>x_archive_version0</code> | <code>[XArchiveVersion0OrStr](xarchive0/models/enums/x_archive_version0.py) \| None</code> | Selects the 2026-10 response contract. Send `2026-10-01`; any dated version on or after it selects the same shapes. Without the header every response keeps its existing shape. With it:<br><br>- The data quality routes, `/v1/status/coverage` and `/v1/symbols` answer the standard `{success, data, meta}` envelope.<br>- Record times that are integer milliseconds by default become RFC 3339 UTC strings with millisecond precision, and the integer moves to a `*_ms` field: L4 resting-order `timestamp` (`timestamp_ms`), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood Chain liquidations and liquidation volume. Levels and trigger-levels `snapshot_ts` become RFC 3339 with `snapshot_ts_ms`.<br>- Error bodies carry the contract `error_code` names: `invalid_parameter` instead of `invalid_query_params` and `invalid_path_params`, `historical_depth_exceeded` instead of `history_window_exceeded`, and `historical_range_exceeded` instead of `request_range_exceeded`; a malformed cursor that fails to parse answers 400 `invalid_cursor` instead of `invalid_query_params`. With `0xArchive-Version: 2026-10-01`, malformed cursors on trades, liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 `invalid_cursor`. Without the header, the first six route families treat a malformed cursor as no cursor and return the first page; order flow answers 400 `invalid_query_params`. Malformed trade time inputs answer 400 `invalid_time_range` with the header and 400 `invalid_query_params` without it.<br><br>The response echoes the selected version in its own `0xArchive-Version` header.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseOrderBookArray0XArchiveLighterOnRobinhoodChainOrderBookApi](xarchive0/models/api_response_order_book_array0_x_archive_lighter_on_robinhood_chain_order_book_api.py)</code> -- List of order book snapshots

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetRhLighterOrderbookHistoryErrorBody](xarchive0/errors/get_rh_lighter_orderbook_history_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429 | <code>[ErrorResponse](xarchive0/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## LighterOnRobinhoodChainPositions

> Source: [LighterOnRobinhoodChainPositions](xarchive0/apis/lighter_on_robinhood_chain_positions.py)

<details>
<summary><code>def get_rh_lighter_account_position_changes(account_index: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, symbol: str | None = None, limit: int | None = 500, cursor: str | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponsePositionChangeArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Position change log of one account in `[start, end)`: every trade, liquidation, deleverage, or settlement leg with the position before and after, in timestamp order. `end` is clamped to `meta.built_through`. A window too large to answer in time returns an error asking for a narrower one. The change log and hourly history start June 26, 2026; live snapshots refresh every 2 minutes. Values are in USDG. Rows past the trade finalization watermark are preliminary (`finalized: false`). Billed at 1 credit per 1,000 rows returned, minimum 1 credit per request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.lighter_on_robinhood_chain_positions.get_rh_lighter_account_position_changes(
        "513030", x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponsePositionChangeArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRhLighterAccountPositionChangesErrorBody
```

**Async**

```python
try:
    response = await async_client.lighter_on_robinhood_chain_positions.get_rh_lighter_account_position_changes(
        "513030", x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponsePositionChangeArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRhLighterAccountPositionChangesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_index</code> | <code>str</code> | Lighter account index (an integer). Resolve an L1 address on Lighter mainnet with GET /v1/lighter/accounts?l1_address=0x... |
| <code>start</code> | <code>[TimeInput](xarchive0/models/unions/time_input.py) \| [TimeInputDict](xarchive0/models/unions/time_input.py) \| None</code> | Inclusive start. Defaults to 24 hours before `end`. Accepts Unix milliseconds or an RFC 3339 UTC string such as `2026-01-01T00:00:00Z`.<br>**Default**: <code>None</code> |
| <code>end</code> | <code>[TimeInput](xarchive0/models/unions/time_input.py) \| [TimeInputDict](xarchive0/models/unions/time_input.py) \| None</code> | Exclusive end. Defaults to now. Accepts Unix milliseconds or an RFC 3339 UTC string such as `2026-01-01T00:00:00Z`.<br>**Default**: <code>None</code> |
| <code>symbol</code> | <code>str \| None</code> | Only this perpetual (e.g. BTC). Pass it exactly as the instruments route lists it, in uppercase.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum rows per page (default 500, max 5000).<br>**Default**: <code>500</code> |
| <code>cursor</code> | <code>str \| None</code> | Opaque pagination cursor: pass `meta.next_cursor` from the previous page unchanged, with the same filters. Omit it for the first page. Keep every other parameter unchanged.<br>**Default**: <code>None</code> |
| <code>x_archive_version0</code> | <code>[XArchiveVersion0OrStr](xarchive0/models/enums/x_archive_version0.py) \| None</code> | Selects the 2026-10 response contract. Send `2026-10-01`; any dated version on or after it selects the same shapes. Without the header every response keeps its existing shape. With it:<br><br>- The data quality routes, `/v1/status/coverage` and `/v1/symbols` answer the standard `{success, data, meta}` envelope.<br>- Record times that are integer milliseconds by default become RFC 3339 UTC strings with millisecond precision, and the integer moves to a `*_ms` field: L4 resting-order `timestamp` (`timestamp_ms`), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood Chain liquidations and liquidation volume. Levels and trigger-levels `snapshot_ts` become RFC 3339 with `snapshot_ts_ms`.<br>- Error bodies carry the contract `error_code` names: `invalid_parameter` instead of `invalid_query_params` and `invalid_path_params`, `historical_depth_exceeded` instead of `history_window_exceeded`, and `historical_range_exceeded` instead of `request_range_exceeded`; a malformed cursor that fails to parse answers 400 `invalid_cursor` instead of `invalid_query_params`. With `0xArchive-Version: 2026-10-01`, malformed cursors on trades, liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 `invalid_cursor`. Without the header, the first six route families treat a malformed cursor as no cursor and return the first page; order flow answers 400 `invalid_query_params`. Malformed trade time inputs answer 400 `invalid_time_range` with the header and 400 `invalid_query_params` without it.<br><br>The response echoes the selected version in its own `0xArchive-Version` header.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponsePositionChangeArray](xarchive0/models/api_response_position_change_array.py)</code> -- Get Lighter on Robinhood Chain account position changes

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetRhLighterAccountPositionChangesErrorBody](xarchive0/errors/get_rh_lighter_account_position_changes_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 429, 503 | <code>[ErrorResponse](xarchive0/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_rh_lighter_account_positions(account_index: str, *, timestamp: TimeInput | TimeInputDict | None = None, symbol: str | None = None, limit: int | None = 500, cursor: str | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseWalletPositions</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Open positions of one account: the latest live snapshot, or the state at `timestamp`. The first page of a snapshot read without `symbol` also returns the account's position aggregates. An empty result reports `account_seen`. The change log and hourly history start June 26, 2026; live snapshots refresh every 2 minutes. Values are in USDG. Rows past the trade finalization watermark are preliminary (`finalized: false`). Billed at 1 credit per 1,000 rows returned, minimum 1 credit per request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.lighter_on_robinhood_chain_positions.get_rh_lighter_account_positions(
        "513030", x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseWalletPositions
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRhLighterAccountPositionsErrorBody
```

**Async**

```python
try:
    response = await async_client.lighter_on_robinhood_chain_positions.get_rh_lighter_account_positions(
        "513030", x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseWalletPositions
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRhLighterAccountPositionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_index</code> | <code>str</code> | Lighter account index (an integer). Resolve an L1 address on Lighter mainnet with GET /v1/lighter/accounts?l1_address=0x... |
| <code>timestamp</code> | <code>[TimeInput](xarchive0/models/unions/time_input.py) \| [TimeInputDict](xarchive0/models/unions/time_input.py) \| None</code> | As-of instant: the state after every event before it. An exact hour with a committed snapshot serves that snapshot; any other instant is reconstructed (`meta.source: reconstructed`) and clamped to `meta.built_through`. Omit for the latest live snapshot. Accepts Unix milliseconds or an RFC 3339 UTC string such as `2026-01-01T00:00:00Z`.<br>**Default**: <code>None</code> |
| <code>symbol</code> | <code>str \| None</code> | Only this perpetual (e.g. BTC). Pass it exactly as the instruments route lists it, in uppercase.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum rows per page (default 500, max 5000).<br>**Default**: <code>500</code> |
| <code>cursor</code> | <code>str \| None</code> | Opaque pagination cursor: pass `meta.next_cursor` from the previous page unchanged, with the same filters. Omit it for the first page. Keep every other parameter unchanged.<br>**Default**: <code>None</code> |
| <code>x_archive_version0</code> | <code>[XArchiveVersion0OrStr](xarchive0/models/enums/x_archive_version0.py) \| None</code> | Selects the 2026-10 response contract. Send `2026-10-01`; any dated version on or after it selects the same shapes. Without the header every response keeps its existing shape. With it:<br><br>- The data quality routes, `/v1/status/coverage` and `/v1/symbols` answer the standard `{success, data, meta}` envelope.<br>- Record times that are integer milliseconds by default become RFC 3339 UTC strings with millisecond precision, and the integer moves to a `*_ms` field: L4 resting-order `timestamp` (`timestamp_ms`), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood Chain liquidations and liquidation volume. Levels and trigger-levels `snapshot_ts` become RFC 3339 with `snapshot_ts_ms`.<br>- Error bodies carry the contract `error_code` names: `invalid_parameter` instead of `invalid_query_params` and `invalid_path_params`, `historical_depth_exceeded` instead of `history_window_exceeded`, and `historical_range_exceeded` instead of `request_range_exceeded`; a malformed cursor that fails to parse answers 400 `invalid_cursor` instead of `invalid_query_params`. With `0xArchive-Version: 2026-10-01`, malformed cursors on trades, liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 `invalid_cursor`. Without the header, the first six route families treat a malformed cursor as no cursor and return the first page; order flow answers 400 `invalid_query_params`. Malformed trade time inputs answer 400 `invalid_time_range` with the header and 400 `invalid_query_params` without it.<br><br>The response echoes the selected version in its own `0xArchive-Version` header.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseWalletPositions](xarchive0/models/api_response_wallet_positions.py)</code> -- Get Lighter on Robinhood Chain account positions

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetRhLighterAccountPositionsErrorBody](xarchive0/errors/get_rh_lighter_account_positions_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 429, 503 | <code>[ErrorResponse](xarchive0/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_rh_lighter_account_positions_history(account_index: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, symbol: str | None = None, limit: int | None = 500, cursor: str | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponsePositionArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Hourly position rows of one account in `[start, end)`, one row per open position per committed hour, each with `snapshot_ts`. The change log and hourly history start June 26, 2026; live snapshots refresh every 2 minutes. Values are in USDG. Rows past the trade finalization watermark are preliminary (`finalized: false`). Billed at 1 credit per 1,000 rows returned, minimum 1 credit per request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.lighter_on_robinhood_chain_positions.get_rh_lighter_account_positions_history(
        "513030", x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponsePositionArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRhLighterAccountPositionsHistoryErrorBody
```

**Async**

```python
try:
    response = await async_client.lighter_on_robinhood_chain_positions.get_rh_lighter_account_positions_history(
        "513030", x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponsePositionArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRhLighterAccountPositionsHistoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_index</code> | <code>str</code> | Lighter account index (an integer). Resolve an L1 address on Lighter mainnet with GET /v1/lighter/accounts?l1_address=0x... |
| <code>start</code> | <code>[TimeInput](xarchive0/models/unions/time_input.py) \| [TimeInputDict](xarchive0/models/unions/time_input.py) \| None</code> | Inclusive start. Defaults to 24 hours before `end`. Accepts Unix milliseconds or an RFC 3339 UTC string such as `2026-01-01T00:00:00Z`.<br>**Default**: <code>None</code> |
| <code>end</code> | <code>[TimeInput](xarchive0/models/unions/time_input.py) \| [TimeInputDict](xarchive0/models/unions/time_input.py) \| None</code> | Exclusive end. Defaults to now. Accepts Unix milliseconds or an RFC 3339 UTC string such as `2026-01-01T00:00:00Z`.<br>**Default**: <code>None</code> |
| <code>symbol</code> | <code>str \| None</code> | Only this perpetual (e.g. BTC). Pass it exactly as the instruments route lists it, in uppercase.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum rows per page (default 500, max 5000).<br>**Default**: <code>500</code> |
| <code>cursor</code> | <code>str \| None</code> | Opaque pagination cursor: pass `meta.next_cursor` from the previous page unchanged, with the same filters. Omit it for the first page. Keep every other parameter unchanged.<br>**Default**: <code>None</code> |
| <code>x_archive_version0</code> | <code>[XArchiveVersion0OrStr](xarchive0/models/enums/x_archive_version0.py) \| None</code> | Selects the 2026-10 response contract. Send `2026-10-01`; any dated version on or after it selects the same shapes. Without the header every response keeps its existing shape. With it:<br><br>- The data quality routes, `/v1/status/coverage` and `/v1/symbols` answer the standard `{success, data, meta}` envelope.<br>- Record times that are integer milliseconds by default become RFC 3339 UTC strings with millisecond precision, and the integer moves to a `*_ms` field: L4 resting-order `timestamp` (`timestamp_ms`), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood Chain liquidations and liquidation volume. Levels and trigger-levels `snapshot_ts` become RFC 3339 with `snapshot_ts_ms`.<br>- Error bodies carry the contract `error_code` names: `invalid_parameter` instead of `invalid_query_params` and `invalid_path_params`, `historical_depth_exceeded` instead of `history_window_exceeded`, and `historical_range_exceeded` instead of `request_range_exceeded`; a malformed cursor that fails to parse answers 400 `invalid_cursor` instead of `invalid_query_params`. With `0xArchive-Version: 2026-10-01`, malformed cursors on trades, liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 `invalid_cursor`. Without the header, the first six route families treat a malformed cursor as no cursor and return the first page; order flow answers 400 `invalid_query_params`. Malformed trade time inputs answer 400 `invalid_time_range` with the header and 400 `invalid_query_params` without it.<br><br>The response echoes the selected version in its own `0xArchive-Version` header.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponsePositionArray](xarchive0/models/api_response_position_array.py)</code> -- Get Lighter on Robinhood Chain account position history

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetRhLighterAccountPositionsHistoryErrorBody](xarchive0/errors/get_rh_lighter_account_positions_history_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 429, 503 | <code>[ErrorResponse](xarchive0/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_rh_lighter_account_summary(account_index: str, *, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseAccountSummaryArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Position aggregates of one account at the latest live snapshot: totals, long and short value, and the number of open positions. Lighter returns position aggregates only, not balances. Billed at 1 credit per request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.lighter_on_robinhood_chain_positions.get_rh_lighter_account_summary(
        "513030", x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseAccountSummaryArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRhLighterAccountSummaryErrorBody
```

**Async**

```python
try:
    response = await async_client.lighter_on_robinhood_chain_positions.get_rh_lighter_account_summary(
        "513030", x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseAccountSummaryArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRhLighterAccountSummaryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_index</code> | <code>str</code> | Lighter account index (an integer). Resolve an L1 address on Lighter mainnet with GET /v1/lighter/accounts?l1_address=0x... |
| <code>x_archive_version0</code> | <code>[XArchiveVersion0OrStr](xarchive0/models/enums/x_archive_version0.py) \| None</code> | Selects the 2026-10 response contract. Send `2026-10-01`; any dated version on or after it selects the same shapes. Without the header every response keeps its existing shape. With it:<br><br>- The data quality routes, `/v1/status/coverage` and `/v1/symbols` answer the standard `{success, data, meta}` envelope.<br>- Record times that are integer milliseconds by default become RFC 3339 UTC strings with millisecond precision, and the integer moves to a `*_ms` field: L4 resting-order `timestamp` (`timestamp_ms`), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood Chain liquidations and liquidation volume. Levels and trigger-levels `snapshot_ts` become RFC 3339 with `snapshot_ts_ms`.<br>- Error bodies carry the contract `error_code` names: `invalid_parameter` instead of `invalid_query_params` and `invalid_path_params`, `historical_depth_exceeded` instead of `history_window_exceeded`, and `historical_range_exceeded` instead of `request_range_exceeded`; a malformed cursor that fails to parse answers 400 `invalid_cursor` instead of `invalid_query_params`. With `0xArchive-Version: 2026-10-01`, malformed cursors on trades, liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 `invalid_cursor`. Without the header, the first six route families treat a malformed cursor as no cursor and return the first page; order flow answers 400 `invalid_query_params`. Malformed trade time inputs answer 400 `invalid_time_range` with the header and 400 `invalid_query_params` without it.<br><br>The response echoes the selected version in its own `0xArchive-Version` header.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseAccountSummaryArray](xarchive0/models/api_response_account_summary_array.py)</code> -- Get Lighter on Robinhood Chain account summary

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetRhLighterAccountSummaryErrorBody](xarchive0/errors/get_rh_lighter_account_summary_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429, 503 | <code>[ErrorResponse](xarchive0/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_rh_lighter_account_summary_history(account_index: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, limit: int | None = 500, cursor: str | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseAccountSummaryArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Hourly position aggregates of one account in `[start, end)`, one point per committed hour (hours with no open position read as zeros). Takes no `symbol` or `dex` filter. Billed at 1 credit per request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.lighter_on_robinhood_chain_positions.get_rh_lighter_account_summary_history(
        "513030", x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseAccountSummaryArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRhLighterAccountSummaryHistoryErrorBody
```

**Async**

```python
try:
    response = await async_client.lighter_on_robinhood_chain_positions.get_rh_lighter_account_summary_history(
        "513030", x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseAccountSummaryArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRhLighterAccountSummaryHistoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_index</code> | <code>str</code> | Lighter account index (an integer). Resolve an L1 address on Lighter mainnet with GET /v1/lighter/accounts?l1_address=0x... |
| <code>start</code> | <code>[TimeInput](xarchive0/models/unions/time_input.py) \| [TimeInputDict](xarchive0/models/unions/time_input.py) \| None</code> | Inclusive start. Defaults to 24 hours before `end`. Accepts Unix milliseconds or an RFC 3339 UTC string such as `2026-01-01T00:00:00Z`.<br>**Default**: <code>None</code> |
| <code>end</code> | <code>[TimeInput](xarchive0/models/unions/time_input.py) \| [TimeInputDict](xarchive0/models/unions/time_input.py) \| None</code> | Exclusive end. Defaults to now. Accepts Unix milliseconds or an RFC 3339 UTC string such as `2026-01-01T00:00:00Z`.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum rows per page (default 500, max 5000).<br>**Default**: <code>500</code> |
| <code>cursor</code> | <code>str \| None</code> | Opaque pagination cursor: pass `meta.next_cursor` from the previous page unchanged, with the same filters. Omit it for the first page. Keep every other parameter unchanged.<br>**Default**: <code>None</code> |
| <code>x_archive_version0</code> | <code>[XArchiveVersion0OrStr](xarchive0/models/enums/x_archive_version0.py) \| None</code> | Selects the 2026-10 response contract. Send `2026-10-01`; any dated version on or after it selects the same shapes. Without the header every response keeps its existing shape. With it:<br><br>- The data quality routes, `/v1/status/coverage` and `/v1/symbols` answer the standard `{success, data, meta}` envelope.<br>- Record times that are integer milliseconds by default become RFC 3339 UTC strings with millisecond precision, and the integer moves to a `*_ms` field: L4 resting-order `timestamp` (`timestamp_ms`), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood Chain liquidations and liquidation volume. Levels and trigger-levels `snapshot_ts` become RFC 3339 with `snapshot_ts_ms`.<br>- Error bodies carry the contract `error_code` names: `invalid_parameter` instead of `invalid_query_params` and `invalid_path_params`, `historical_depth_exceeded` instead of `history_window_exceeded`, and `historical_range_exceeded` instead of `request_range_exceeded`; a malformed cursor that fails to parse answers 400 `invalid_cursor` instead of `invalid_query_params`. With `0xArchive-Version: 2026-10-01`, malformed cursors on trades, liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 `invalid_cursor`. Without the header, the first six route families treat a malformed cursor as no cursor and return the first page; order flow answers 400 `invalid_query_params`. Malformed trade time inputs answer 400 `invalid_time_range` with the header and 400 `invalid_query_params` without it.<br><br>The response echoes the selected version in its own `0xArchive-Version` header.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseAccountSummaryArray](xarchive0/models/api_response_account_summary_array.py)</code> -- Get Lighter on Robinhood Chain account summary history

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetRhLighterAccountSummaryHistoryErrorBody](xarchive0/errors/get_rh_lighter_account_summary_history_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429, 503 | <code>[ErrorResponse](xarchive0/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_rh_lighter_all_positions(*, hour: int | None = None, include_system: bool | None = False, limit: int | None = 1000, cursor: str | None = None, format_: FormatOrStr | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseMarketPositionArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Every open position across all markets at one committed hourly snapshot (default: the latest), for bulk loading. Each row carries `snapshot_ts`. System accounts are excluded unless `include_system=true`. Billed at 1 credit per 1,000 rows returned, minimum 1 credit per request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.lighter_on_robinhood_chain_positions.get_rh_lighter_all_positions(
        hour=1789999200000, x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseMarketPositionArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRhLighterAllPositionsErrorBody
```

**Async**

```python
try:
    response = await async_client.lighter_on_robinhood_chain_positions.get_rh_lighter_all_positions(
        hour=1789999200000, x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseMarketPositionArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRhLighterAllPositionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>hour</code> | <code>int \| None</code> | Committed hourly snapshot to read, as an exact UTC hour in Unix milliseconds. Defaults to the latest committed hour.<br>**Default**: <code>None</code> |
| <code>include_system</code> | <code>bool \| None</code> | Include settlement, insurance, and other system accounts (excluded by default).<br>**Default**: <code>False</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum rows per page (default 1000; max 2000 as JSON, 50,000 as Arrow).<br>**Default**: <code>1000</code> |
| <code>cursor</code> | <code>str \| None</code> | Opaque pagination cursor: pass `meta.next_cursor` from the previous page unchanged, with the same filters. Omit it for the first page. Keep every other parameter unchanged.<br>**Default**: <code>None</code> |
| <code>format_</code> | <code>[FormatOrStr](xarchive0/models/enums/format.py) \| None</code> | `arrow` returns an Apache Arrow IPC stream (`application/vnd.apache.arrow.stream`) with up to 50,000 rows per page and the page metadata in the `x-count`, `x-next-cursor`, and `x-schema-version: positions.v1` headers, where Arrow output is enabled for this route; otherwise the response is JSON. Sending `Accept: application/vnd.apache.arrow.stream` has the same effect.<br>**Default**: <code>None</code> |
| <code>x_archive_version0</code> | <code>[XArchiveVersion0OrStr](xarchive0/models/enums/x_archive_version0.py) \| None</code> | Selects the 2026-10 response contract. Send `2026-10-01`; any dated version on or after it selects the same shapes. Without the header every response keeps its existing shape. With it:<br><br>- The data quality routes, `/v1/status/coverage` and `/v1/symbols` answer the standard `{success, data, meta}` envelope.<br>- Record times that are integer milliseconds by default become RFC 3339 UTC strings with millisecond precision, and the integer moves to a `*_ms` field: L4 resting-order `timestamp` (`timestamp_ms`), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood Chain liquidations and liquidation volume. Levels and trigger-levels `snapshot_ts` become RFC 3339 with `snapshot_ts_ms`.<br>- Error bodies carry the contract `error_code` names: `invalid_parameter` instead of `invalid_query_params` and `invalid_path_params`, `historical_depth_exceeded` instead of `history_window_exceeded`, and `historical_range_exceeded` instead of `request_range_exceeded`; a malformed cursor that fails to parse answers 400 `invalid_cursor` instead of `invalid_query_params`. With `0xArchive-Version: 2026-10-01`, malformed cursors on trades, liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 `invalid_cursor`. Without the header, the first six route families treat a malformed cursor as no cursor and return the first page; order flow answers 400 `invalid_query_params`. Malformed trade time inputs answer 400 `invalid_time_range` with the header and 400 `invalid_query_params` without it.<br><br>The response echoes the selected version in its own `0xArchive-Version` header.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseMarketPositionArray](xarchive0/models/api_response_market_position_array.py)</code> -- Get all Lighter on Robinhood Chain positions

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetRhLighterAllPositionsErrorBody](xarchive0/errors/get_rh_lighter_all_positions_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 409, 429, 503 | <code>[ErrorResponse](xarchive0/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_rh_lighter_market_positions(symbol: str, *, hour: int | None = None, side: Side2OrStr | None = None, min_value: float | None = None, include_system: bool | None = False, limit: int | None = 100, cursor: str | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseMarketPositionArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Every open position in one market at the latest live snapshot, or at the committed hourly snapshot `hour`, sorted by position value, largest first. The first page carries `meta.totals` over the whole filtered set. System accounts are excluded unless `include_system=true`. Billed at 1 credit per 1,000 rows returned, minimum 1 credit per request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.lighter_on_robinhood_chain_positions.get_rh_lighter_market_positions(
        "BTC", hour=1789999200000, x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseMarketPositionArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRhLighterMarketPositionsErrorBody
```

**Async**

```python
try:
    response = await async_client.lighter_on_robinhood_chain_positions.get_rh_lighter_market_positions(
        "BTC", hour=1789999200000, x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseMarketPositionArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRhLighterMarketPositionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Perpetual symbol on Lighter on Robinhood Chain (e.g. BTC). Spot pairs have no positions. Pass it exactly as the instruments route lists it, in uppercase. |
| <code>hour</code> | <code>int \| None</code> | Committed hourly snapshot to read, as an exact UTC hour in Unix milliseconds. Echoed as `meta.snapshot_ts`. Defaults to the latest live snapshot.<br>**Default**: <code>None</code> |
| <code>side</code> | <code>[Side2OrStr](xarchive0/models/enums/side2.py) \| None</code> | Only long or only short positions.<br>**Default**: <code>None</code> |
| <code>min_value</code> | <code>float \| None</code> | Only positions worth at least this much in USD.<br>**Default**: <code>None</code> |
| <code>include_system</code> | <code>bool \| None</code> | Include settlement, insurance, and other system accounts (excluded by default).<br>**Default**: <code>False</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum rows per page (default 100, max 2000).<br>**Default**: <code>100</code> |
| <code>cursor</code> | <code>str \| None</code> | Opaque pagination cursor: pass `meta.next_cursor` from the previous page unchanged, with the same filters. Omit it for the first page. Keep every other parameter unchanged.<br>**Default**: <code>None</code> |
| <code>x_archive_version0</code> | <code>[XArchiveVersion0OrStr](xarchive0/models/enums/x_archive_version0.py) \| None</code> | Selects the 2026-10 response contract. Send `2026-10-01`; any dated version on or after it selects the same shapes. Without the header every response keeps its existing shape. With it:<br><br>- The data quality routes, `/v1/status/coverage` and `/v1/symbols` answer the standard `{success, data, meta}` envelope.<br>- Record times that are integer milliseconds by default become RFC 3339 UTC strings with millisecond precision, and the integer moves to a `*_ms` field: L4 resting-order `timestamp` (`timestamp_ms`), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood Chain liquidations and liquidation volume. Levels and trigger-levels `snapshot_ts` become RFC 3339 with `snapshot_ts_ms`.<br>- Error bodies carry the contract `error_code` names: `invalid_parameter` instead of `invalid_query_params` and `invalid_path_params`, `historical_depth_exceeded` instead of `history_window_exceeded`, and `historical_range_exceeded` instead of `request_range_exceeded`; a malformed cursor that fails to parse answers 400 `invalid_cursor` instead of `invalid_query_params`. With `0xArchive-Version: 2026-10-01`, malformed cursors on trades, liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 `invalid_cursor`. Without the header, the first six route families treat a malformed cursor as no cursor and return the first page; order flow answers 400 `invalid_query_params`. Malformed trade time inputs answer 400 `invalid_time_range` with the header and 400 `invalid_query_params` without it.<br><br>The response echoes the selected version in its own `0xArchive-Version` header.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseMarketPositionArray](xarchive0/models/api_response_market_position_array.py)</code> -- Get Lighter on Robinhood Chain market positions

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetRhLighterMarketPositionsErrorBody](xarchive0/errors/get_rh_lighter_market_positions_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 409, 429, 503 | <code>[ErrorResponse](xarchive0/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_rh_lighter_market_positions_summary(symbol: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, include_system: bool | None = False, limit: int | None = 100, cursor: str | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseMarketPositionsSummaryArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Long and short counts, sizes, values, average entries, and top-10 concentration for one market. Without `start` and `end`, one point at the latest live snapshot; with them, one point per committed hour in `[start, end)`, at most 168 hours per page. Billed at 1 credit per 1,000 rows returned, minimum 1 credit per request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.lighter_on_robinhood_chain_positions.get_rh_lighter_market_positions_summary(
        "BTC", x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseMarketPositionsSummaryArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRhLighterMarketPositionsSummaryErrorBody
```

**Async**

```python
try:
    response = await async_client.lighter_on_robinhood_chain_positions.get_rh_lighter_market_positions_summary(
        "BTC", x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseMarketPositionsSummaryArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRhLighterMarketPositionsSummaryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Perpetual symbol on Lighter on Robinhood Chain (e.g. BTC). Spot pairs have no positions. Pass it exactly as the instruments route lists it, in uppercase. |
| <code>start</code> | <code>[TimeInput](xarchive0/models/unions/time_input.py) \| [TimeInputDict](xarchive0/models/unions/time_input.py) \| None</code> | Inclusive start. Defaults to 24 hours before `end`. Accepts Unix milliseconds or an RFC 3339 UTC string such as `2026-01-01T00:00:00Z`.<br>**Default**: <code>None</code> |
| <code>end</code> | <code>[TimeInput](xarchive0/models/unions/time_input.py) \| [TimeInputDict](xarchive0/models/unions/time_input.py) \| None</code> | Exclusive end. Defaults to now. Accepts Unix milliseconds or an RFC 3339 UTC string such as `2026-01-01T00:00:00Z`.<br>**Default**: <code>None</code> |
| <code>include_system</code> | <code>bool \| None</code> | Include settlement, insurance, and other system accounts (excluded by default).<br>**Default**: <code>False</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum rows per page (default 100, max 2000).<br>**Default**: <code>100</code> |
| <code>cursor</code> | <code>str \| None</code> | Opaque pagination cursor: pass `meta.next_cursor` from the previous page unchanged, with the same filters. Omit it for the first page. Keep every other parameter unchanged.<br>**Default**: <code>None</code> |
| <code>x_archive_version0</code> | <code>[XArchiveVersion0OrStr](xarchive0/models/enums/x_archive_version0.py) \| None</code> | Selects the 2026-10 response contract. Send `2026-10-01`; any dated version on or after it selects the same shapes. Without the header every response keeps its existing shape. With it:<br><br>- The data quality routes, `/v1/status/coverage` and `/v1/symbols` answer the standard `{success, data, meta}` envelope.<br>- Record times that are integer milliseconds by default become RFC 3339 UTC strings with millisecond precision, and the integer moves to a `*_ms` field: L4 resting-order `timestamp` (`timestamp_ms`), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood Chain liquidations and liquidation volume. Levels and trigger-levels `snapshot_ts` become RFC 3339 with `snapshot_ts_ms`.<br>- Error bodies carry the contract `error_code` names: `invalid_parameter` instead of `invalid_query_params` and `invalid_path_params`, `historical_depth_exceeded` instead of `history_window_exceeded`, and `historical_range_exceeded` instead of `request_range_exceeded`; a malformed cursor that fails to parse answers 400 `invalid_cursor` instead of `invalid_query_params`. With `0xArchive-Version: 2026-10-01`, malformed cursors on trades, liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 `invalid_cursor`. Without the header, the first six route families treat a malformed cursor as no cursor and return the first page; order flow answers 400 `invalid_query_params`. Malformed trade time inputs answer 400 `invalid_time_range` with the header and 400 `invalid_query_params` without it.<br><br>The response echoes the selected version in its own `0xArchive-Version` header.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseMarketPositionsSummaryArray](xarchive0/models/api_response_market_positions_summary_array.py)</code> -- Get Lighter on Robinhood Chain market positions summary

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetRhLighterMarketPositionsSummaryErrorBody](xarchive0/errors/get_rh_lighter_market_positions_summary_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 404, 429, 503 | <code>[ErrorResponse](xarchive0/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## LighterOnRobinhoodChainTrades

> Source: [LighterOnRobinhoodChainTrades](xarchive0/apis/lighter_on_robinhood_chain_trades.py)

<details>
<summary><code>def get_rh_lighter_recent_trades(symbol: str, *, limit: int | None = 100, side: Side10XArchiveLighterOnRobinhoodChainTradesApiOrStr | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseLighterTradeArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get the most recent Lighter on Robinhood Chain trades, ordered by timestamp descending. Includes preliminary real-time rows (`source: "ws"`) past `meta.finalized_through`; `meta.preliminary_row_count` reports how many rows in the page are not final yet.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.lighter_on_robinhood_chain_trades.get_rh_lighter_recent_trades(
        "BTC", x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseLighterTradeArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRhLighterRecentTradesErrorBody
```

**Async**

```python
try:
    response = await async_client.lighter_on_robinhood_chain_trades.get_rh_lighter_recent_trades(
        "BTC", x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseLighterTradeArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRhLighterRecentTradesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Market symbol on Lighter on Robinhood Chain. Perpetuals use the uppercase base symbol (BTC); spot pairs are dashed and USDG-quoted (AAPL-USDG). List markets with GET /v1/rh-lighter/instruments. |
| <code>limit</code> | <code>int \| None</code> | Maximum number of trades (default: 100, max: 50000).<br>**Default**: <code>100</code> |
| <code>side</code> | <code>[Side10XArchiveLighterOnRobinhoodChainTradesApiOrStr](xarchive0/models/enums/side10_x_archive_lighter_on_robinhood_chain_trades_api.py) \| None</code> | Keep one side of the tape: `buy` or `sell` (case-insensitive). Omit it for both. The filter runs before paging, so a full page still holds `limit` matching trades and the cursor pages the filtered tape. Any other value answers 400 `invalid_parameter` with `param` and `valid_values`.<br>**Default**: <code>None</code> |
| <code>x_archive_version0</code> | <code>[XArchiveVersion0OrStr](xarchive0/models/enums/x_archive_version0.py) \| None</code> | Selects the 2026-10 response contract. Send `2026-10-01`; any dated version on or after it selects the same shapes. Without the header every response keeps its existing shape. With it:<br><br>- The data quality routes, `/v1/status/coverage` and `/v1/symbols` answer the standard `{success, data, meta}` envelope.<br>- Record times that are integer milliseconds by default become RFC 3339 UTC strings with millisecond precision, and the integer moves to a `*_ms` field: L4 resting-order `timestamp` (`timestamp_ms`), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood Chain liquidations and liquidation volume. Levels and trigger-levels `snapshot_ts` become RFC 3339 with `snapshot_ts_ms`.<br>- Error bodies carry the contract `error_code` names: `invalid_parameter` instead of `invalid_query_params` and `invalid_path_params`, `historical_depth_exceeded` instead of `history_window_exceeded`, and `historical_range_exceeded` instead of `request_range_exceeded`; a malformed cursor that fails to parse answers 400 `invalid_cursor` instead of `invalid_query_params`. With `0xArchive-Version: 2026-10-01`, malformed cursors on trades, liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 `invalid_cursor`. Without the header, the first six route families treat a malformed cursor as no cursor and return the first page; order flow answers 400 `invalid_query_params`. Malformed trade time inputs answer 400 `invalid_time_range` with the header and 400 `invalid_query_params` without it.<br><br>The response echoes the selected version in its own `0xArchive-Version` header.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseLighterTradeArray](xarchive0/models/api_response_lighter_trade_array.py)</code> -- List of recent trades

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetRhLighterRecentTradesErrorBody](xarchive0/errors/get_rh_lighter_recent_trades_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[ErrorResponse](xarchive0/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_rh_lighter_trades(symbol: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, side: Side10XArchiveLighterOnRobinhoodChainTradesApiOrStr | None = None, cursor: str | None = None, limit: int | None = 100, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseLighterTradeArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get canonical Lighter on Robinhood Chain trades (two fill rows per trade, one per account) within a time range. Served from the venue launch on June 26, 2026 20:10:26 UTC. History is canonical only: `end` is clamped to `meta.finalized_through`, about a day behind real time, and `meta.requested_end` plus `meta.clamped_to` report a clamp. Use `/recent` for the preliminary tier.

**Pagination:** Use the `cursor` parameter with the value from the previous response's `next_cursor` for efficient pagination.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.lighter_on_robinhood_chain_trades.get_rh_lighter_trades(
        "BTC", x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseLighterTradeArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRhLighterTradesErrorBody
```

**Async**

```python
try:
    response = await async_client.lighter_on_robinhood_chain_trades.get_rh_lighter_trades(
        "BTC", x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseLighterTradeArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRhLighterTradesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>symbol</code> | <code>str</code> | Market symbol on Lighter on Robinhood Chain. Perpetuals use the uppercase base symbol (BTC); spot pairs are dashed and USDG-quoted (AAPL-USDG). List markets with GET /v1/rh-lighter/instruments. |
| <code>start</code> | <code>[TimeInput](xarchive0/models/unions/time_input.py) \| [TimeInputDict](xarchive0/models/unions/time_input.py) \| None</code> | Start timestamp. Defaults to 24h ago. Accepts Unix milliseconds or an RFC 3339 UTC string such as `2026-01-01T00:00:00Z`.<br>**Default**: <code>None</code> |
| <code>end</code> | <code>[TimeInput](xarchive0/models/unions/time_input.py) \| [TimeInputDict](xarchive0/models/unions/time_input.py) \| None</code> | End timestamp. Defaults to now. Accepts Unix milliseconds or an RFC 3339 UTC string such as `2026-01-01T00:00:00Z`.<br>**Default**: <code>None</code> |
| <code>side</code> | <code>[Side10XArchiveLighterOnRobinhoodChainTradesApiOrStr](xarchive0/models/enums/side10_x_archive_lighter_on_robinhood_chain_trades_api.py) \| None</code> | Keep one side of the tape: `buy` or `sell` (case-insensitive). Omit it for both. The filter runs before paging, so a full page still holds `limit` matching trades and the cursor pages the filtered tape. Any other value answers 400 `invalid_parameter` with `param` and `valid_values`.<br>**Default**: <code>None</code> |
| <code>cursor</code> | <code>str \| None</code> | Opaque pagination cursor: pass `meta.next_cursor` from the previous page unchanged, with the same filters. Omit it for the first page.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of trades (default: 100, max: 50000).<br>**Default**: <code>100</code> |
| <code>x_archive_version0</code> | <code>[XArchiveVersion0OrStr](xarchive0/models/enums/x_archive_version0.py) \| None</code> | Selects the 2026-10 response contract. Send `2026-10-01`; any dated version on or after it selects the same shapes. Without the header every response keeps its existing shape. With it:<br><br>- The data quality routes, `/v1/status/coverage` and `/v1/symbols` answer the standard `{success, data, meta}` envelope.<br>- Record times that are integer milliseconds by default become RFC 3339 UTC strings with millisecond precision, and the integer moves to a `*_ms` field: L4 resting-order `timestamp` (`timestamp_ms`), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood Chain liquidations and liquidation volume. Levels and trigger-levels `snapshot_ts` become RFC 3339 with `snapshot_ts_ms`.<br>- Error bodies carry the contract `error_code` names: `invalid_parameter` instead of `invalid_query_params` and `invalid_path_params`, `historical_depth_exceeded` instead of `history_window_exceeded`, and `historical_range_exceeded` instead of `request_range_exceeded`; a malformed cursor that fails to parse answers 400 `invalid_cursor` instead of `invalid_query_params`. With `0xArchive-Version: 2026-10-01`, malformed cursors on trades, liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 `invalid_cursor`. Without the header, the first six route families treat a malformed cursor as no cursor and return the first page; order flow answers 400 `invalid_query_params`. Malformed trade time inputs answer 400 `invalid_time_range` with the header and 400 `invalid_query_params` without it.<br><br>The response echoes the selected version in its own `0xArchive-Version` header.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseLighterTradeArray](xarchive0/models/api_response_lighter_trade_array.py)</code> -- List of trades with cursor for next page

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetRhLighterTradesErrorBody](xarchive0/errors/get_rh_lighter_trades_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429 | <code>[ErrorResponse](xarchive0/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## System

> Source: [System](xarchive0/apis/system.py)

<details>
<summary><code>def get_public_coverage_status(*, request_options: RequestOptionsOrDict | None = None) -> CoverageResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get the public coverage summary used by status and discovery surfaces. Response is cached by the API for five minutes. This no-auth public utility route reuses the data-quality coverage shape and is not a legacy alias.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.system.get_public_coverage_status()
    # TODO: Handle 'response' of type CoverageResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetPublicCoverageStatusErrorBody
```

**Async**

```python
try:
    response = await async_client.system.get_public_coverage_status()
    # TODO: Handle 'response' of type CoverageResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetPublicCoverageStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CoverageResponse](xarchive0/models/coverage_response.py)</code> -- Public coverage status

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetPublicCoverageStatusErrorBody](xarchive0/errors/get_public_coverage_status_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_public_stats(*, request_options: RequestOptionsOrDict | None = None) -> StatsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get lightweight public statistics used by website/product surfaces. This is a no-auth public utility route, not a legacy alias.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.system.get_public_stats()
    # TODO: Handle 'response' of type StatsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetPublicStatsErrorBody
```

**Async**

```python
try:
    response = await async_client.system.get_public_stats()
    # TODO: Handle 'response' of type StatsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetPublicStatsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[StatsResponse](xarchive0/models/stats_response.py)</code> -- Public statistics

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetPublicStatsErrorBody](xarchive0/errors/get_public_stats_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def health_check(*, request_options: RequestOptionsOrDict | None = None) -> HealthResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Check API health status. No authentication required.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.system.health_check()
    # TODO: Handle 'response' of type HealthResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    response = await async_client.system.health_check()
    # TODO: Handle 'response' of type HealthResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[HealthResponse](xarchive0/models/health_response.py)</code> -- API is healthy

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[RawError](xarchive0/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_symbols(*, request_options: RequestOptionsOrDict | None = None) -> SymbolsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List the public market symbol universe across supported 0xArchive venue families. This no-auth feed powers website discovery and can be used before choosing a venue-specific route. It is a public utility route, not a legacy alias.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.system.list_symbols()
    # TODO: Handle 'response' of type SymbolsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListSymbolsErrorBody
```

**Async**

```python
try:
    response = await async_client.system.list_symbols()
    # TODO: Handle 'response' of type SymbolsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListSymbolsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[SymbolsResponse](xarchive0/models/symbols_response.py)</code> -- Public symbol universe

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[ListSymbolsErrorBody](xarchive0/errors/list_symbols_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Web3Authentication

> Source: [Web3Authentication](xarchive0/apis/web3_authentication.py)

<details>
<summary><code>def web3_challenge(body: Web3ChallengeRequest | Web3ChallengeRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> Web3ChallengeResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a single-use SIWE (Sign-In with Ethereum) challenge message for existing-wallet sign-in, wallet key management, or paid x402 access. The nonce expires after 10 minutes. A challenge does not create a Free account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.web3_authentication.web3_challenge(Web3ChallengeRequest(address="some example string"))
    # TODO: Handle 'response' of type Web3ChallengeResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type Web3ChallengeErrorBody
```

**Async**

```python
try:
    response = await async_client.web3_authentication.web3_challenge(
        Web3ChallengeRequest(address="some example string")
    )
    # TODO: Handle 'response' of type Web3ChallengeResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type Web3ChallengeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[Web3ChallengeRequest](xarchive0/models/web3_challenge_request.py) \| [Web3ChallengeRequestDict](xarchive0/models/web3_challenge_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[Web3ChallengeResponse](xarchive0/models/web3_challenge_response.py)</code> -- SIWE challenge message

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[Web3ChallengeErrorBody](xarchive0/errors/web3_challenge_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def web3_list_keys(body: Web3KeysRequest | Web3KeysRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> Web3KeysResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List all API keys belonging to the authenticated wallet. Requires a fresh SIWE challenge signed with `personal_sign` (EIP-191).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.web3_authentication.web3_list_keys(
        Web3KeysRequest(message="some example string", signature="some example string")
    )
    # TODO: Handle 'response' of type Web3KeysResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type Web3ListKeysErrorBody
```

**Async**

```python
try:
    response = await async_client.web3_authentication.web3_list_keys(
        Web3KeysRequest(message="some example string", signature="some example string")
    )
    # TODO: Handle 'response' of type Web3KeysResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type Web3ListKeysErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[Web3KeysRequest](xarchive0/models/web3_keys_request.py) \| [Web3KeysRequestDict](xarchive0/models/web3_keys_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[Web3KeysResponse](xarchive0/models/web3_keys_response.py)</code> -- List of API keys

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[Web3ListKeysErrorBody](xarchive0/errors/web3_list_keys_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def web3_revoke_key(body: Web3RevokeRequest | Web3RevokeRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> Web3RevokeResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Revoke a specific API key by its ID. Requires a fresh SIWE challenge signed with `personal_sign` (EIP-191).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.web3_authentication.web3_revoke_key(
        Web3RevokeRequest(
            message="some example string",
            signature="some example string",
            key_id=UUID("00000000-0000-0000-0000-000000000000"),
        ),
    )
    # TODO: Handle 'response' of type Web3RevokeResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type Web3RevokeKeyErrorBody
```

**Async**

```python
try:
    response = await async_client.web3_authentication.web3_revoke_key(
        Web3RevokeRequest(
            message="some example string",
            signature="some example string",
            key_id=UUID("00000000-0000-0000-0000-000000000000"),
        ),
    )
    # TODO: Handle 'response' of type Web3RevokeResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type Web3RevokeKeyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[Web3RevokeRequest](xarchive0/models/web3_revoke_request.py) \| [Web3RevokeRequestDict](xarchive0/models/web3_revoke_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[Web3RevokeResponse](xarchive0/models/web3_revoke_response.py)</code> -- Key revoked successfully

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[Web3RevokeKeyErrorBody](xarchive0/errors/web3_revoke_key_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 404, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def web3_signup(*, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Compatibility tombstone for the retired wallet-only Free signup flow. This endpoint never creates an account or API key and always returns HTTP 410 with `wallet_free_signup_retired`. Create a standard Free account at https://0xarchive.io/signup, or use `/v1/web3/subscribe` for paid wallet access.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.web3_authentication.web3_signup()
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type Web3SignupErrorBody
```

**Async**

```python
try:
    await async_client.web3_authentication.web3_signup()
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type Web3SignupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[Web3SignupErrorBody](xarchive0/errors/web3_signup_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 410 | <code>[Web3ErrorResponse](xarchive0/models/web3_error_response.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def web3_subscribe(body: Web3SubscribeRequest | Web3SubscribeRequestDict, *, payment_signature: str | None = None, request_options: RequestOptionsOrDict | None = None) -> Web3SubscribeResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

x402-protected endpoint for purchasing 30-day Build or Pro access with USDC on Base. Unknown wallets receive an account and API key only after successful payment settlement. Existing disabled wallets are rejected before facilitator verification or settlement.

**Flow:**
1. POST with `{ "tier": "build" }` (no payment header) → Server returns 402 with payment details (amount, pay_to address, network)
2. Sign an EIP-712 `TransferWithAuthorization` (EIP-3009) on USDC Base for the specified amount
3. Build x402 v2 payment payload, base64-encode it, and retry with `payment-signature` header
4. Server verifies and settles payment via the facilitator → grants access → returns API key

No API key required. Payment establishes paid wallet access.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.web3_authentication.web3_subscribe(Web3SubscribeRequest(tier=Tier.BUILD))
    # TODO: Handle 'response' of type Web3SubscribeResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type Web3SubscribeErrorBody
```

**Async**

```python
try:
    response = await async_client.web3_authentication.web3_subscribe(Web3SubscribeRequest(tier=Tier.BUILD))
    # TODO: Handle 'response' of type Web3SubscribeResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type Web3SubscribeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[Web3SubscribeRequest](xarchive0/models/web3_subscribe_request.py) \| [Web3SubscribeRequestDict](xarchive0/models/web3_subscribe_request.py)</code> | The request body. |
| <code>payment_signature</code> | <code>str \| None</code> | Base64-encoded x402 v2 payment payload containing the EIP-3009 signed USDC transfer authorization. Omit on first request to receive payment details.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[Web3SubscribeResponse](xarchive0/models/web3_subscribe_response.py)</code> -- Subscription created successfully (returned when valid payment-signature header is provided)

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[Web3SubscribeErrorBody](xarchive0/errors/web3_subscribe_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 402 | <code>[V1Web3Subscribe402Error1](xarchive0/models/v1_web3_subscribe402_error1.py)</code> |
| 403 | <code>[Web3ErrorResponse](xarchive0/models/web3_error_response.py)</code> |
| 429 | <code>[Error](xarchive0/models/error.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def web3_verify(body: Web3VerifyRequest | Web3VerifyRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> Web3AuthResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Verify a signed SIWE message for an existing active wallet account, consume the single-use nonce, and set auth cookies for browser/session flows. Unknown wallets receive HTTP 403 with `wallet_account_required`; verification never creates a Free account. Standard Free signup is available at https://0xarchive.io/signup and paid wallet access at `/v1/web3/subscribe`.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.web3_authentication.web3_verify(
        Web3VerifyRequest(message="some example string", signature="some example string")
    )
    # TODO: Handle 'response' of type Web3AuthResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type Web3VerifyErrorBody
```

**Async**

```python
try:
    response = await async_client.web3_authentication.web3_verify(
        Web3VerifyRequest(message="some example string", signature="some example string")
    )
    # TODO: Handle 'response' of type Web3AuthResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type Web3VerifyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[Web3VerifyRequest](xarchive0/models/web3_verify_request.py) \| [Web3VerifyRequestDict](xarchive0/models/web3_verify_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[Web3AuthResponse](xarchive0/models/web3_auth_response.py)</code> -- SIWE verification succeeded and session cookies were set.

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[Web3VerifyErrorBody](xarchive0/errors/web3_verify_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[Error](xarchive0/models/error.py)</code> |
| 403 | <code>[Web3ErrorResponse](xarchive0/models/web3_error_response.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## WebhooksCatalogAndLimits

> Source: [WebhooksCatalogAndLimits](xarchive0/apis/webhooks_catalog_and_limits.py)

<details>
<summary><code>def get_webhook_limits(*, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseWebhookLimits</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

What this plan allows for webhooks and what is currently in use: endpoints, subscriptions, watched wallets, today's delivery budget and how many subscriptions are paused. Free has no webhook delivery, so `included` is false and every cap is zero. Build allows 1 endpoint, 8 subscriptions, 2 watched wallets and 5,000 deliveries a day; Pro allows 4, 40, 15 and 50,000; Scale allows 12, 200, 50 and 500,000; Enterprise allows 100, 2,000, 250 and deliveries without a daily ceiling. The estimate and the dry-run stay available on every plan, so `preview_included` is always true. The delivery budget resets on its own and a paused subscription does not, which is why the paused count is reported here next to it. Authenticate with an API key or a signed-in dashboard session. Costs no credits.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.webhooks_catalog_and_limits.get_webhook_limits(x_archive_version0=XArchiveVersion0._2026_10_01)
    # TODO: Handle 'response' of type ApiResponseWebhookLimits
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetWebhookLimitsErrorBody
```

**Async**

```python
try:
    response = await async_client.webhooks_catalog_and_limits.get_webhook_limits(
        x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseWebhookLimits
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetWebhookLimitsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_archive_version0</code> | <code>[XArchiveVersion0OrStr](xarchive0/models/enums/x_archive_version0.py) \| None</code> | Selects the 2026-10 response contract. Send `2026-10-01`; any dated version on or after it selects the same shapes. Without the header every response keeps its existing shape. With it:<br><br>- The data quality routes, `/v1/status/coverage` and `/v1/symbols` answer the standard `{success, data, meta}` envelope.<br>- Record times that are integer milliseconds by default become RFC 3339 UTC strings with millisecond precision, and the integer moves to a `*_ms` field: L4 resting-order `timestamp` (`timestamp_ms`), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood Chain liquidations and liquidation volume. Levels and trigger-levels `snapshot_ts` become RFC 3339 with `snapshot_ts_ms`.<br>- Error bodies carry the contract `error_code` names: `invalid_parameter` instead of `invalid_query_params` and `invalid_path_params`, `historical_depth_exceeded` instead of `history_window_exceeded`, and `historical_range_exceeded` instead of `request_range_exceeded`; a malformed cursor that fails to parse answers 400 `invalid_cursor` instead of `invalid_query_params`. With `0xArchive-Version: 2026-10-01`, malformed cursors on trades, liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 `invalid_cursor`. Without the header, the first six route families treat a malformed cursor as no cursor and return the first page; order flow answers 400 `invalid_query_params`. Malformed trade time inputs answer 400 `invalid_time_range` with the header and 400 `invalid_query_params` without it.<br><br>The response echoes the selected version in its own `0xArchive-Version` header.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseWebhookLimits](xarchive0/models/api_response_webhook_limits.py)</code> -- Webhook plan limits and current usage

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[GetWebhookLimitsErrorBody](xarchive0/errors/get_webhook_limits_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 429 | <code>[ErrorResponse](xarchive0/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_webhook_event_types(*, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseWebhookEventTypeArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Return the served event catalog: one declaration per event type, carrying its scope, covered venues, accepted filters, tunable parameters, the metrics conditions may be written against, the operator vocabulary for each metric type, and the smallest occurrence the type reports. Subscriptions are validated against these declarations, so this is the authority on what a configuration may contain. Types marked `live: false` are published but do not yet accept subscriptions. Authenticate with an API key or a signed-in dashboard session. Costs no credits.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.webhooks_catalog_and_limits.list_webhook_event_types(
        x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseWebhookEventTypeArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListWebhookEventTypesErrorBody
```

**Async**

```python
try:
    response = await async_client.webhooks_catalog_and_limits.list_webhook_event_types(
        x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseWebhookEventTypeArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListWebhookEventTypesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_archive_version0</code> | <code>[XArchiveVersion0OrStr](xarchive0/models/enums/x_archive_version0.py) \| None</code> | Selects the 2026-10 response contract. Send `2026-10-01`; any dated version on or after it selects the same shapes. Without the header every response keeps its existing shape. With it:<br><br>- The data quality routes, `/v1/status/coverage` and `/v1/symbols` answer the standard `{success, data, meta}` envelope.<br>- Record times that are integer milliseconds by default become RFC 3339 UTC strings with millisecond precision, and the integer moves to a `*_ms` field: L4 resting-order `timestamp` (`timestamp_ms`), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood Chain liquidations and liquidation volume. Levels and trigger-levels `snapshot_ts` become RFC 3339 with `snapshot_ts_ms`.<br>- Error bodies carry the contract `error_code` names: `invalid_parameter` instead of `invalid_query_params` and `invalid_path_params`, `historical_depth_exceeded` instead of `history_window_exceeded`, and `historical_range_exceeded` instead of `request_range_exceeded`; a malformed cursor that fails to parse answers 400 `invalid_cursor` instead of `invalid_query_params`. With `0xArchive-Version: 2026-10-01`, malformed cursors on trades, liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 `invalid_cursor`. Without the header, the first six route families treat a malformed cursor as no cursor and return the first page; order flow answers 400 `invalid_query_params`. Malformed trade time inputs answer 400 `invalid_time_range` with the header and 400 `invalid_query_params` without it.<br><br>The response echoes the selected version in its own `0xArchive-Version` header.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseWebhookEventTypeArray](xarchive0/models/api_response_webhook_event_type_array.py)</code> -- The served webhook event catalog

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[ListWebhookEventTypesErrorBody](xarchive0/errors/list_webhook_event_types_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 429 | <code>[ErrorResponse](xarchive0/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## WebhooksDeliveries

> Source: [WebhooksDeliveries](xarchive0/apis/webhooks_deliveries.py)

<details>
<summary><code>def list_webhook_deliveries(id_: UUID, *, limit: int | None = 50, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseWebhookDeliveryArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The endpoint's delivery log, newest first, with the event payload as sent, the attempt count, the status your receiver returned and the timing of the last attempt. One event and one endpoint share a single record for their whole life, so a repeat delivery rewrites that record rather than adding another. Authenticate with an API key or a signed-in dashboard session. Costs no credits.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.webhooks_deliveries.list_webhook_deliveries(
        UUID("3c1f0a52-8d6b-4f0e-9b1a-6f2c4d8e9a10"), x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseWebhookDeliveryArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListWebhookDeliveriesErrorBody
```

**Async**

```python
try:
    response = await async_client.webhooks_deliveries.list_webhook_deliveries(
        UUID("3c1f0a52-8d6b-4f0e-9b1a-6f2c4d8e9a10"), x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseWebhookDeliveryArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListWebhookDeliveriesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | Endpoint identifier. |
| <code>limit</code> | <code>int \| None</code> | Deliveries to return, newest first. Values outside the range are clamped to it.<br>**Default**: <code>50</code> |
| <code>x_archive_version0</code> | <code>[XArchiveVersion0OrStr](xarchive0/models/enums/x_archive_version0.py) \| None</code> | Selects the 2026-10 response contract. Send `2026-10-01`; any dated version on or after it selects the same shapes. Without the header every response keeps its existing shape. With it:<br><br>- The data quality routes, `/v1/status/coverage` and `/v1/symbols` answer the standard `{success, data, meta}` envelope.<br>- Record times that are integer milliseconds by default become RFC 3339 UTC strings with millisecond precision, and the integer moves to a `*_ms` field: L4 resting-order `timestamp` (`timestamp_ms`), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood Chain liquidations and liquidation volume. Levels and trigger-levels `snapshot_ts` become RFC 3339 with `snapshot_ts_ms`.<br>- Error bodies carry the contract `error_code` names: `invalid_parameter` instead of `invalid_query_params` and `invalid_path_params`, `historical_depth_exceeded` instead of `history_window_exceeded`, and `historical_range_exceeded` instead of `request_range_exceeded`; a malformed cursor that fails to parse answers 400 `invalid_cursor` instead of `invalid_query_params`. With `0xArchive-Version: 2026-10-01`, malformed cursors on trades, liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 `invalid_cursor`. Without the header, the first six route families treat a malformed cursor as no cursor and return the first page; order flow answers 400 `invalid_query_params`. Malformed trade time inputs answer 400 `invalid_time_range` with the header and 400 `invalid_query_params` without it.<br><br>The response echoes the selected version in its own `0xArchive-Version` header.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseWebhookDeliveryArray](xarchive0/models/api_response_webhook_delivery_array.py)</code> -- The endpoint's delivery log

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[ListWebhookDeliveriesErrorBody](xarchive0/errors/list_webhook_deliveries_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[ErrorResponse](xarchive0/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def redeliver_webhook_delivery(id_: UUID, *, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseWebhookRedelivery</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Queue a delivery that has already been attempted for another attempt. The delivery and event identifiers are unchanged, so a receiver that already processed the event can deduplicate on the event identifier. The record is reset in place: the retry window and the attempt counter start again from now, and the previous attempt's status, error and timing are cleared, so the log entry then describes the repeat rather than the original failure. If the delivery's endpoint is switched off the request is refused rather than queued, because nothing would be sent. A repeat delivery is a real signed delivery, so it counts against today's delivery budget, and it is refused on a plan without webhook delivery or once that budget is spent. Authenticate with an API key or a signed-in dashboard session. Costs no credits.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.webhooks_deliveries.redeliver_webhook_delivery(
        UUID("3c1f0a52-8d6b-4f0e-9b1a-6f2c4d8e9a10"), x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseWebhookRedelivery
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RedeliverWebhookDeliveryErrorBody
```

**Async**

```python
try:
    response = await async_client.webhooks_deliveries.redeliver_webhook_delivery(
        UUID("3c1f0a52-8d6b-4f0e-9b1a-6f2c4d8e9a10"), x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseWebhookRedelivery
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RedeliverWebhookDeliveryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | Delivery identifier. |
| <code>x_archive_version0</code> | <code>[XArchiveVersion0OrStr](xarchive0/models/enums/x_archive_version0.py) \| None</code> | Selects the 2026-10 response contract. Send `2026-10-01`; any dated version on or after it selects the same shapes. Without the header every response keeps its existing shape. With it:<br><br>- The data quality routes, `/v1/status/coverage` and `/v1/symbols` answer the standard `{success, data, meta}` envelope.<br>- Record times that are integer milliseconds by default become RFC 3339 UTC strings with millisecond precision, and the integer moves to a `*_ms` field: L4 resting-order `timestamp` (`timestamp_ms`), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood Chain liquidations and liquidation volume. Levels and trigger-levels `snapshot_ts` become RFC 3339 with `snapshot_ts_ms`.<br>- Error bodies carry the contract `error_code` names: `invalid_parameter` instead of `invalid_query_params` and `invalid_path_params`, `historical_depth_exceeded` instead of `history_window_exceeded`, and `historical_range_exceeded` instead of `request_range_exceeded`; a malformed cursor that fails to parse answers 400 `invalid_cursor` instead of `invalid_query_params`. With `0xArchive-Version: 2026-10-01`, malformed cursors on trades, liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 `invalid_cursor`. Without the header, the first six route families treat a malformed cursor as no cursor and return the first page; order flow answers 400 `invalid_query_params`. Malformed trade time inputs answer 400 `invalid_time_range` with the header and 400 `invalid_query_params` without it.<br><br>The response echoes the selected version in its own `0xArchive-Version` header.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseWebhookRedelivery](xarchive0/models/api_response_webhook_redelivery.py)</code> -- The delivery was queued for another attempt

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[RedeliverWebhookDeliveryErrorBody](xarchive0/errors/redeliver_webhook_delivery_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 404, 409, 429 | <code>[ErrorResponse](xarchive0/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## WebhooksEndpoints

> Source: [WebhooksEndpoints](xarchive0/apis/webhooks_endpoints.py)

<details>
<summary><code>def create_webhook_endpoint(body: WebhookEndpointCreateRequest | WebhookEndpointCreateRequestDict, *, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseWebhookEndpointCreated</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Register an HTTPS destination and get its signing secret. The secret is returned in this response and in a rotation, and nowhere else, so store it now. Destinations that resolve to a private or internal address are refused, at creation and again on every delivery. A plan without webhook delivery, or one already at its endpoint cap, is refused with the reason and the way forward. Authenticate with an API key or a signed-in dashboard session. Costs no credits. Deliveries are signed with the secret in the `0xa-signature` header (see the `delivery` callback).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.webhooks_endpoints.create_webhook_endpoint(
        WebhookEndpointCreateRequest(url="https://example.com"), x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseWebhookEndpointCreated
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateWebhookEndpointErrorBody
```

**Async**

```python
try:
    response = await async_client.webhooks_endpoints.create_webhook_endpoint(
        WebhookEndpointCreateRequest(url="https://example.com"), x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseWebhookEndpointCreated
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateWebhookEndpointErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[WebhookEndpointCreateRequest](xarchive0/models/webhook_endpoint_create_request.py) \| [WebhookEndpointCreateRequestDict](xarchive0/models/webhook_endpoint_create_request.py)</code> | The request body. |
| <code>x_archive_version0</code> | <code>[XArchiveVersion0OrStr](xarchive0/models/enums/x_archive_version0.py) \| None</code> | Selects the 2026-10 response contract. Send `2026-10-01`; any dated version on or after it selects the same shapes. Without the header every response keeps its existing shape. With it:<br><br>- The data quality routes, `/v1/status/coverage` and `/v1/symbols` answer the standard `{success, data, meta}` envelope.<br>- Record times that are integer milliseconds by default become RFC 3339 UTC strings with millisecond precision, and the integer moves to a `*_ms` field: L4 resting-order `timestamp` (`timestamp_ms`), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood Chain liquidations and liquidation volume. Levels and trigger-levels `snapshot_ts` become RFC 3339 with `snapshot_ts_ms`.<br>- Error bodies carry the contract `error_code` names: `invalid_parameter` instead of `invalid_query_params` and `invalid_path_params`, `historical_depth_exceeded` instead of `history_window_exceeded`, and `historical_range_exceeded` instead of `request_range_exceeded`; a malformed cursor that fails to parse answers 400 `invalid_cursor` instead of `invalid_query_params`. With `0xArchive-Version: 2026-10-01`, malformed cursors on trades, liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 `invalid_cursor`. Without the header, the first six route families treat a malformed cursor as no cursor and return the first page; order flow answers 400 `invalid_query_params`. Malformed trade time inputs answer 400 `invalid_time_range` with the header and 400 `invalid_query_params` without it.<br><br>The response echoes the selected version in its own `0xArchive-Version` header.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseWebhookEndpointCreated](xarchive0/models/api_response_webhook_endpoint_created.py)</code> -- The new endpoint and its signing secret

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[CreateWebhookEndpointErrorBody](xarchive0/errors/create_webhook_endpoint_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[ErrorResponse](xarchive0/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_webhook_endpoint(id_: UUID, *, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseWebhookAck</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Remove a delivery destination and every subscription pointing at it. Authenticate with an API key or a signed-in dashboard session. Costs no credits.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.webhooks_endpoints.delete_webhook_endpoint(
        UUID("3c1f0a52-8d6b-4f0e-9b1a-6f2c4d8e9a10"), x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseWebhookAck
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteWebhookEndpointErrorBody
```

**Async**

```python
try:
    response = await async_client.webhooks_endpoints.delete_webhook_endpoint(
        UUID("3c1f0a52-8d6b-4f0e-9b1a-6f2c4d8e9a10"), x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseWebhookAck
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteWebhookEndpointErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | Endpoint identifier. |
| <code>x_archive_version0</code> | <code>[XArchiveVersion0OrStr](xarchive0/models/enums/x_archive_version0.py) \| None</code> | Selects the 2026-10 response contract. Send `2026-10-01`; any dated version on or after it selects the same shapes. Without the header every response keeps its existing shape. With it:<br><br>- The data quality routes, `/v1/status/coverage` and `/v1/symbols` answer the standard `{success, data, meta}` envelope.<br>- Record times that are integer milliseconds by default become RFC 3339 UTC strings with millisecond precision, and the integer moves to a `*_ms` field: L4 resting-order `timestamp` (`timestamp_ms`), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood Chain liquidations and liquidation volume. Levels and trigger-levels `snapshot_ts` become RFC 3339 with `snapshot_ts_ms`.<br>- Error bodies carry the contract `error_code` names: `invalid_parameter` instead of `invalid_query_params` and `invalid_path_params`, `historical_depth_exceeded` instead of `history_window_exceeded`, and `historical_range_exceeded` instead of `request_range_exceeded`; a malformed cursor that fails to parse answers 400 `invalid_cursor` instead of `invalid_query_params`. With `0xArchive-Version: 2026-10-01`, malformed cursors on trades, liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 `invalid_cursor`. Without the header, the first six route families treat a malformed cursor as no cursor and return the first page; order flow answers 400 `invalid_query_params`. Malformed trade time inputs answer 400 `invalid_time_range` with the header and 400 `invalid_query_params` without it.<br><br>The response echoes the selected version in its own `0xArchive-Version` header.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseWebhookAck](xarchive0/models/api_response_webhook_ack.py)</code> -- The endpoint was deleted

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[DeleteWebhookEndpointErrorBody](xarchive0/errors/delete_webhook_endpoint_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 404, 429 | <code>[ErrorResponse](xarchive0/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def enable_webhook_endpoint(id_: UUID, *, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseWebhookAck</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Put an endpoint back into service after you switched it off, or after a long run of failed deliveries switched it off for you. Deliveries resume on the next matching event; nothing that happened while it was off is replayed. Authenticate with an API key or a signed-in dashboard session. Costs no credits.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.webhooks_endpoints.enable_webhook_endpoint(
        UUID("3c1f0a52-8d6b-4f0e-9b1a-6f2c4d8e9a10"), x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseWebhookAck
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type EnableWebhookEndpointErrorBody
```

**Async**

```python
try:
    response = await async_client.webhooks_endpoints.enable_webhook_endpoint(
        UUID("3c1f0a52-8d6b-4f0e-9b1a-6f2c4d8e9a10"), x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseWebhookAck
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type EnableWebhookEndpointErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | Endpoint identifier. |
| <code>x_archive_version0</code> | <code>[XArchiveVersion0OrStr](xarchive0/models/enums/x_archive_version0.py) \| None</code> | Selects the 2026-10 response contract. Send `2026-10-01`; any dated version on or after it selects the same shapes. Without the header every response keeps its existing shape. With it:<br><br>- The data quality routes, `/v1/status/coverage` and `/v1/symbols` answer the standard `{success, data, meta}` envelope.<br>- Record times that are integer milliseconds by default become RFC 3339 UTC strings with millisecond precision, and the integer moves to a `*_ms` field: L4 resting-order `timestamp` (`timestamp_ms`), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood Chain liquidations and liquidation volume. Levels and trigger-levels `snapshot_ts` become RFC 3339 with `snapshot_ts_ms`.<br>- Error bodies carry the contract `error_code` names: `invalid_parameter` instead of `invalid_query_params` and `invalid_path_params`, `historical_depth_exceeded` instead of `history_window_exceeded`, and `historical_range_exceeded` instead of `request_range_exceeded`; a malformed cursor that fails to parse answers 400 `invalid_cursor` instead of `invalid_query_params`. With `0xArchive-Version: 2026-10-01`, malformed cursors on trades, liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 `invalid_cursor`. Without the header, the first six route families treat a malformed cursor as no cursor and return the first page; order flow answers 400 `invalid_query_params`. Malformed trade time inputs answer 400 `invalid_time_range` with the header and 400 `invalid_query_params` without it.<br><br>The response echoes the selected version in its own `0xArchive-Version` header.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseWebhookAck](xarchive0/models/api_response_webhook_ack.py)</code> -- The endpoint is active again

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[EnableWebhookEndpointErrorBody](xarchive0/errors/enable_webhook_endpoint_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 404, 429 | <code>[ErrorResponse](xarchive0/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_webhook_endpoints(*, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseWebhookEndpointArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Your delivery destinations, oldest first. The signing secret is never returned here: it is shown once when an endpoint is created and again when it is rotated. Authenticate with an API key or a signed-in dashboard session. Costs no credits.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.webhooks_endpoints.list_webhook_endpoints(x_archive_version0=XArchiveVersion0._2026_10_01)
    # TODO: Handle 'response' of type ApiResponseWebhookEndpointArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListWebhookEndpointsErrorBody
```

**Async**

```python
try:
    response = await async_client.webhooks_endpoints.list_webhook_endpoints(
        x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseWebhookEndpointArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListWebhookEndpointsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_archive_version0</code> | <code>[XArchiveVersion0OrStr](xarchive0/models/enums/x_archive_version0.py) \| None</code> | Selects the 2026-10 response contract. Send `2026-10-01`; any dated version on or after it selects the same shapes. Without the header every response keeps its existing shape. With it:<br><br>- The data quality routes, `/v1/status/coverage` and `/v1/symbols` answer the standard `{success, data, meta}` envelope.<br>- Record times that are integer milliseconds by default become RFC 3339 UTC strings with millisecond precision, and the integer moves to a `*_ms` field: L4 resting-order `timestamp` (`timestamp_ms`), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood Chain liquidations and liquidation volume. Levels and trigger-levels `snapshot_ts` become RFC 3339 with `snapshot_ts_ms`.<br>- Error bodies carry the contract `error_code` names: `invalid_parameter` instead of `invalid_query_params` and `invalid_path_params`, `historical_depth_exceeded` instead of `history_window_exceeded`, and `historical_range_exceeded` instead of `request_range_exceeded`; a malformed cursor that fails to parse answers 400 `invalid_cursor` instead of `invalid_query_params`. With `0xArchive-Version: 2026-10-01`, malformed cursors on trades, liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 `invalid_cursor`. Without the header, the first six route families treat a malformed cursor as no cursor and return the first page; order flow answers 400 `invalid_query_params`. Malformed trade time inputs answer 400 `invalid_time_range` with the header and 400 `invalid_query_params` without it.<br><br>The response echoes the selected version in its own `0xArchive-Version` header.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseWebhookEndpointArray](xarchive0/models/api_response_webhook_endpoint_array.py)</code> -- Your webhook delivery endpoints

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[ListWebhookEndpointsErrorBody](xarchive0/errors/list_webhook_endpoints_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 429 | <code>[ErrorResponse](xarchive0/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def rotate_webhook_endpoint_secret(id_: UUID, *, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseWebhookEndpointSecret</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Issue a new signing secret for the endpoint and return it. The previous secret keeps verifying for 24 hours, so a receiver can accept both while it rolls over. This and endpoint creation are the only responses that carry a secret. Authenticate with an API key or a signed-in dashboard session. Costs no credits.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.webhooks_endpoints.rotate_webhook_endpoint_secret(
        UUID("3c1f0a52-8d6b-4f0e-9b1a-6f2c4d8e9a10"), x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseWebhookEndpointSecret
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RotateWebhookEndpointSecretErrorBody
```

**Async**

```python
try:
    response = await async_client.webhooks_endpoints.rotate_webhook_endpoint_secret(
        UUID("3c1f0a52-8d6b-4f0e-9b1a-6f2c4d8e9a10"), x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseWebhookEndpointSecret
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RotateWebhookEndpointSecretErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | Endpoint identifier. |
| <code>x_archive_version0</code> | <code>[XArchiveVersion0OrStr](xarchive0/models/enums/x_archive_version0.py) \| None</code> | Selects the 2026-10 response contract. Send `2026-10-01`; any dated version on or after it selects the same shapes. Without the header every response keeps its existing shape. With it:<br><br>- The data quality routes, `/v1/status/coverage` and `/v1/symbols` answer the standard `{success, data, meta}` envelope.<br>- Record times that are integer milliseconds by default become RFC 3339 UTC strings with millisecond precision, and the integer moves to a `*_ms` field: L4 resting-order `timestamp` (`timestamp_ms`), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood Chain liquidations and liquidation volume. Levels and trigger-levels `snapshot_ts` become RFC 3339 with `snapshot_ts_ms`.<br>- Error bodies carry the contract `error_code` names: `invalid_parameter` instead of `invalid_query_params` and `invalid_path_params`, `historical_depth_exceeded` instead of `history_window_exceeded`, and `historical_range_exceeded` instead of `request_range_exceeded`; a malformed cursor that fails to parse answers 400 `invalid_cursor` instead of `invalid_query_params`. With `0xArchive-Version: 2026-10-01`, malformed cursors on trades, liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 `invalid_cursor`. Without the header, the first six route families treat a malformed cursor as no cursor and return the first page; order flow answers 400 `invalid_query_params`. Malformed trade time inputs answer 400 `invalid_time_range` with the header and 400 `invalid_query_params` without it.<br><br>The response echoes the selected version in its own `0xArchive-Version` header.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseWebhookEndpointSecret](xarchive0/models/api_response_webhook_endpoint_secret.py)</code> -- The new signing secret

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[RotateWebhookEndpointSecretErrorBody](xarchive0/errors/rotate_webhook_endpoint_secret_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 404, 429 | <code>[ErrorResponse](xarchive0/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def test_webhook_endpoint(id_: UUID, *, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseWebhookDeliveryQueued</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Queue a `webhook.test` event to the endpoint so you can confirm your receiver and your signature verification work end to end. The delivery appears in the endpoint's delivery log like any other. It is a real signed delivery, so it is priced like one: it counts against today's delivery budget, and it is refused on a plan without webhook delivery or once that budget is spent. A refusal here never pauses a subscription. Authenticate with an API key or a signed-in dashboard session. Costs no credits.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.webhooks_endpoints.test_webhook_endpoint(
        UUID("3c1f0a52-8d6b-4f0e-9b1a-6f2c4d8e9a10"), x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseWebhookDeliveryQueued
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TestWebhookEndpointErrorBody
```

**Async**

```python
try:
    response = await async_client.webhooks_endpoints.test_webhook_endpoint(
        UUID("3c1f0a52-8d6b-4f0e-9b1a-6f2c4d8e9a10"), x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseWebhookDeliveryQueued
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TestWebhookEndpointErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | Endpoint identifier. |
| <code>x_archive_version0</code> | <code>[XArchiveVersion0OrStr](xarchive0/models/enums/x_archive_version0.py) \| None</code> | Selects the 2026-10 response contract. Send `2026-10-01`; any dated version on or after it selects the same shapes. Without the header every response keeps its existing shape. With it:<br><br>- The data quality routes, `/v1/status/coverage` and `/v1/symbols` answer the standard `{success, data, meta}` envelope.<br>- Record times that are integer milliseconds by default become RFC 3339 UTC strings with millisecond precision, and the integer moves to a `*_ms` field: L4 resting-order `timestamp` (`timestamp_ms`), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood Chain liquidations and liquidation volume. Levels and trigger-levels `snapshot_ts` become RFC 3339 with `snapshot_ts_ms`.<br>- Error bodies carry the contract `error_code` names: `invalid_parameter` instead of `invalid_query_params` and `invalid_path_params`, `historical_depth_exceeded` instead of `history_window_exceeded`, and `historical_range_exceeded` instead of `request_range_exceeded`; a malformed cursor that fails to parse answers 400 `invalid_cursor` instead of `invalid_query_params`. With `0xArchive-Version: 2026-10-01`, malformed cursors on trades, liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 `invalid_cursor`. Without the header, the first six route families treat a malformed cursor as no cursor and return the first page; order flow answers 400 `invalid_query_params`. Malformed trade time inputs answer 400 `invalid_time_range` with the header and 400 `invalid_query_params` without it.<br><br>The response echoes the selected version in its own `0xArchive-Version` header.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseWebhookDeliveryQueued](xarchive0/models/api_response_webhook_delivery_queued.py)</code> -- The test delivery was queued

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[TestWebhookEndpointErrorBody](xarchive0/errors/test_webhook_endpoint_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 404, 409, 429 | <code>[ErrorResponse](xarchive0/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## WebhooksPreviews

> Source: [WebhooksPreviews](xarchive0/apis/webhooks_previews.py)

<details>
<summary><code>def dry_run_webhook_subscription(body: WebhookDryRunRequest | WebhookDryRunRequestDict, *, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseWebhookDryRun</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Which occurrences in the last `lookback_s` seconds would this configuration have delivered? The configuration is validated and normalised exactly as a create, then evaluated against recent history. Nothing is stored and no delivery is sent. Available for `account.fill`, `account.transfer` and `market.liquidation`; another type is refused with the list of the ones that work. An address scoped type needs at least one watched wallet to report on. Authenticate with an API key or a signed-in dashboard session. Available on every plan, including Free, and metered like the market data it returns. At most six estimates and dry-runs a minute per account, shared between the two.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.webhooks_previews.dry_run_webhook_subscription(
        WebhookDryRunRequest(event_type="some example string"), x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseWebhookDryRun
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DryRunWebhookSubscriptionErrorBody
```

**Async**

```python
try:
    response = await async_client.webhooks_previews.dry_run_webhook_subscription(
        WebhookDryRunRequest(event_type="some example string"), x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseWebhookDryRun
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DryRunWebhookSubscriptionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[WebhookDryRunRequest](xarchive0/models/webhook_dry_run_request.py) \| [WebhookDryRunRequestDict](xarchive0/models/webhook_dry_run_request.py)</code> | The request body. |
| <code>x_archive_version0</code> | <code>[XArchiveVersion0OrStr](xarchive0/models/enums/x_archive_version0.py) \| None</code> | Selects the 2026-10 response contract. Send `2026-10-01`; any dated version on or after it selects the same shapes. Without the header every response keeps its existing shape. With it:<br><br>- The data quality routes, `/v1/status/coverage` and `/v1/symbols` answer the standard `{success, data, meta}` envelope.<br>- Record times that are integer milliseconds by default become RFC 3339 UTC strings with millisecond precision, and the integer moves to a `*_ms` field: L4 resting-order `timestamp` (`timestamp_ms`), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood Chain liquidations and liquidation volume. Levels and trigger-levels `snapshot_ts` become RFC 3339 with `snapshot_ts_ms`.<br>- Error bodies carry the contract `error_code` names: `invalid_parameter` instead of `invalid_query_params` and `invalid_path_params`, `historical_depth_exceeded` instead of `history_window_exceeded`, and `historical_range_exceeded` instead of `request_range_exceeded`; a malformed cursor that fails to parse answers 400 `invalid_cursor` instead of `invalid_query_params`. With `0xArchive-Version: 2026-10-01`, malformed cursors on trades, liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 `invalid_cursor`. Without the header, the first six route families treat a malformed cursor as no cursor and return the first page; order flow answers 400 `invalid_query_params`. Malformed trade time inputs answer 400 `invalid_time_range` with the header and 400 `invalid_query_params` without it.<br><br>The response echoes the selected version in its own `0xArchive-Version` header.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseWebhookDryRun](xarchive0/models/api_response_webhook_dry_run.py)</code> -- Occurrences the configuration would have delivered

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[DryRunWebhookSubscriptionErrorBody](xarchive0/errors/dry_run_webhook_subscription_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429, 503, 504 | <code>[ErrorResponse](xarchive0/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def estimate_webhook_subscription(body: WebhookEstimateRequest | WebhookEstimateRequestDict, *, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseWebhookEstimate</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

How often would this configuration have fired over the last `lookback_days`? Returns the total, a count per day of the window, the median and busiest day, the distribution of the event's primary metric, a ladder of what the daily rate would be at other thresholds, and a sample of real matches, so a threshold can be chosen against history rather than guessed. The configuration is validated and normalised exactly as a create. Nothing is stored and no delivery is sent. Available for `account.fill`, `account.transfer`, `account.liquidated`, `market.liquidation`, `market.pga_payment`, `hip4.settlement`, `market.liquidation_burst`, `market.oi_delta`, `oracle.jump` and `market.funding_flip`; another type is refused with the list of the ones that work. An address scoped type needs at least one watched wallet to report on. Authenticate with an API key or a signed-in dashboard session. Available on every plan, including Free, and metered like the market data it returns. At most six estimates and dry-runs a minute per account, shared between the two.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.webhooks_previews.estimate_webhook_subscription(
        WebhookEstimateRequest(event_type="some example string"), x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseWebhookEstimate
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type EstimateWebhookSubscriptionErrorBody
```

**Async**

```python
try:
    response = await async_client.webhooks_previews.estimate_webhook_subscription(
        WebhookEstimateRequest(event_type="some example string"), x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseWebhookEstimate
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type EstimateWebhookSubscriptionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[WebhookEstimateRequest](xarchive0/models/webhook_estimate_request.py) \| [WebhookEstimateRequestDict](xarchive0/models/webhook_estimate_request.py)</code> | The request body. |
| <code>x_archive_version0</code> | <code>[XArchiveVersion0OrStr](xarchive0/models/enums/x_archive_version0.py) \| None</code> | Selects the 2026-10 response contract. Send `2026-10-01`; any dated version on or after it selects the same shapes. Without the header every response keeps its existing shape. With it:<br><br>- The data quality routes, `/v1/status/coverage` and `/v1/symbols` answer the standard `{success, data, meta}` envelope.<br>- Record times that are integer milliseconds by default become RFC 3339 UTC strings with millisecond precision, and the integer moves to a `*_ms` field: L4 resting-order `timestamp` (`timestamp_ms`), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood Chain liquidations and liquidation volume. Levels and trigger-levels `snapshot_ts` become RFC 3339 with `snapshot_ts_ms`.<br>- Error bodies carry the contract `error_code` names: `invalid_parameter` instead of `invalid_query_params` and `invalid_path_params`, `historical_depth_exceeded` instead of `history_window_exceeded`, and `historical_range_exceeded` instead of `request_range_exceeded`; a malformed cursor that fails to parse answers 400 `invalid_cursor` instead of `invalid_query_params`. With `0xArchive-Version: 2026-10-01`, malformed cursors on trades, liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 `invalid_cursor`. Without the header, the first six route families treat a malformed cursor as no cursor and return the first page; order flow answers 400 `invalid_query_params`. Malformed trade time inputs answer 400 `invalid_time_range` with the header and 400 `invalid_query_params` without it.<br><br>The response echoes the selected version in its own `0xArchive-Version` header.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseWebhookEstimate](xarchive0/models/api_response_webhook_estimate.py)</code> -- How often the configuration would have fired

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[EstimateWebhookSubscriptionErrorBody](xarchive0/errors/estimate_webhook_subscription_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429, 503 | <code>[ErrorResponse](xarchive0/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## WebhooksSubscriptions

> Source: [WebhooksSubscriptions](xarchive0/apis/webhooks_subscriptions.py)

<details>
<summary><code>def create_webhook_subscription(body: WebhookSubscriptionCreateRequest | WebhookSubscriptionCreateRequestDict, *, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseWebhookSubscription</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Subscribe an endpoint to an event type. The configuration is checked against the event type's catalog declaration before anything is stored, so an unknown key, an undeclared parameter, an out of range value or a condition on a metric the event does not carry is refused rather than quietly dropped. The endpoint must be one of yours. Addresses used in the configuration must already be on your watched list. A plan without webhook delivery, or one already at its subscription cap, is refused with the reason and the way forward. Authenticate with an API key or a signed-in dashboard session. Costs no credits.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.webhooks_subscriptions.create_webhook_subscription(
        WebhookSubscriptionCreateRequest(
            endpoint_id=UUID("00000000-0000-0000-0000-000000000000"), event_type="some example string"
        ),
        x_archive_version0=XArchiveVersion0._2026_10_01,
    )
    # TODO: Handle 'response' of type ApiResponseWebhookSubscription
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateWebhookSubscriptionErrorBody
```

**Async**

```python
try:
    response = await async_client.webhooks_subscriptions.create_webhook_subscription(
        WebhookSubscriptionCreateRequest(
            endpoint_id=UUID("00000000-0000-0000-0000-000000000000"), event_type="some example string"
        ),
        x_archive_version0=XArchiveVersion0._2026_10_01,
    )
    # TODO: Handle 'response' of type ApiResponseWebhookSubscription
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateWebhookSubscriptionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[WebhookSubscriptionCreateRequest](xarchive0/models/webhook_subscription_create_request.py) \| [WebhookSubscriptionCreateRequestDict](xarchive0/models/webhook_subscription_create_request.py)</code> | The request body. |
| <code>x_archive_version0</code> | <code>[XArchiveVersion0OrStr](xarchive0/models/enums/x_archive_version0.py) \| None</code> | Selects the 2026-10 response contract. Send `2026-10-01`; any dated version on or after it selects the same shapes. Without the header every response keeps its existing shape. With it:<br><br>- The data quality routes, `/v1/status/coverage` and `/v1/symbols` answer the standard `{success, data, meta}` envelope.<br>- Record times that are integer milliseconds by default become RFC 3339 UTC strings with millisecond precision, and the integer moves to a `*_ms` field: L4 resting-order `timestamp` (`timestamp_ms`), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood Chain liquidations and liquidation volume. Levels and trigger-levels `snapshot_ts` become RFC 3339 with `snapshot_ts_ms`.<br>- Error bodies carry the contract `error_code` names: `invalid_parameter` instead of `invalid_query_params` and `invalid_path_params`, `historical_depth_exceeded` instead of `history_window_exceeded`, and `historical_range_exceeded` instead of `request_range_exceeded`; a malformed cursor that fails to parse answers 400 `invalid_cursor` instead of `invalid_query_params`. With `0xArchive-Version: 2026-10-01`, malformed cursors on trades, liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 `invalid_cursor`. Without the header, the first six route families treat a malformed cursor as no cursor and return the first page; order flow answers 400 `invalid_query_params`. Malformed trade time inputs answer 400 `invalid_time_range` with the header and 400 `invalid_query_params` without it.<br><br>The response echoes the selected version in its own `0xArchive-Version` header.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseWebhookSubscription](xarchive0/models/api_response_webhook_subscription.py)</code> -- The new subscription

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[CreateWebhookSubscriptionErrorBody](xarchive0/errors/create_webhook_subscription_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 404, 429 | <code>[ErrorResponse](xarchive0/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_webhook_subscription(id_: UUID, *, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseWebhookAck</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Remove a rule. Its endpoint and any other rule pointing at it are untouched. Authenticate with an API key or a signed-in dashboard session. Costs no credits.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.webhooks_subscriptions.delete_webhook_subscription(
        UUID("3c1f0a52-8d6b-4f0e-9b1a-6f2c4d8e9a10"), x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseWebhookAck
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteWebhookSubscriptionErrorBody
```

**Async**

```python
try:
    response = await async_client.webhooks_subscriptions.delete_webhook_subscription(
        UUID("3c1f0a52-8d6b-4f0e-9b1a-6f2c4d8e9a10"), x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseWebhookAck
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteWebhookSubscriptionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | Subscription identifier. |
| <code>x_archive_version0</code> | <code>[XArchiveVersion0OrStr](xarchive0/models/enums/x_archive_version0.py) \| None</code> | Selects the 2026-10 response contract. Send `2026-10-01`; any dated version on or after it selects the same shapes. Without the header every response keeps its existing shape. With it:<br><br>- The data quality routes, `/v1/status/coverage` and `/v1/symbols` answer the standard `{success, data, meta}` envelope.<br>- Record times that are integer milliseconds by default become RFC 3339 UTC strings with millisecond precision, and the integer moves to a `*_ms` field: L4 resting-order `timestamp` (`timestamp_ms`), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood Chain liquidations and liquidation volume. Levels and trigger-levels `snapshot_ts` become RFC 3339 with `snapshot_ts_ms`.<br>- Error bodies carry the contract `error_code` names: `invalid_parameter` instead of `invalid_query_params` and `invalid_path_params`, `historical_depth_exceeded` instead of `history_window_exceeded`, and `historical_range_exceeded` instead of `request_range_exceeded`; a malformed cursor that fails to parse answers 400 `invalid_cursor` instead of `invalid_query_params`. With `0xArchive-Version: 2026-10-01`, malformed cursors on trades, liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 `invalid_cursor`. Without the header, the first six route families treat a malformed cursor as no cursor and return the first page; order flow answers 400 `invalid_query_params`. Malformed trade time inputs answer 400 `invalid_time_range` with the header and 400 `invalid_query_params` without it.<br><br>The response echoes the selected version in its own `0xArchive-Version` header.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseWebhookAck](xarchive0/models/api_response_webhook_ack.py)</code> -- The subscription was deleted

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[DeleteWebhookSubscriptionErrorBody](xarchive0/errors/delete_webhook_subscription_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 404, 429 | <code>[ErrorResponse](xarchive0/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_webhook_subscriptions(*, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseWebhookSubscriptionArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Your rules across every endpoint, with their configuration and their pause state. A paused rule also carries `pause_message`, which says why it is paused and what clears it. Authenticate with an API key or a signed-in dashboard session. Costs no credits.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.webhooks_subscriptions.list_webhook_subscriptions(x_archive_version0=XArchiveVersion0._2026_10_01)
    # TODO: Handle 'response' of type ApiResponseWebhookSubscriptionArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListWebhookSubscriptionsErrorBody
```

**Async**

```python
try:
    response = await async_client.webhooks_subscriptions.list_webhook_subscriptions(
        x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseWebhookSubscriptionArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListWebhookSubscriptionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_archive_version0</code> | <code>[XArchiveVersion0OrStr](xarchive0/models/enums/x_archive_version0.py) \| None</code> | Selects the 2026-10 response contract. Send `2026-10-01`; any dated version on or after it selects the same shapes. Without the header every response keeps its existing shape. With it:<br><br>- The data quality routes, `/v1/status/coverage` and `/v1/symbols` answer the standard `{success, data, meta}` envelope.<br>- Record times that are integer milliseconds by default become RFC 3339 UTC strings with millisecond precision, and the integer moves to a `*_ms` field: L4 resting-order `timestamp` (`timestamp_ms`), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood Chain liquidations and liquidation volume. Levels and trigger-levels `snapshot_ts` become RFC 3339 with `snapshot_ts_ms`.<br>- Error bodies carry the contract `error_code` names: `invalid_parameter` instead of `invalid_query_params` and `invalid_path_params`, `historical_depth_exceeded` instead of `history_window_exceeded`, and `historical_range_exceeded` instead of `request_range_exceeded`; a malformed cursor that fails to parse answers 400 `invalid_cursor` instead of `invalid_query_params`. With `0xArchive-Version: 2026-10-01`, malformed cursors on trades, liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 `invalid_cursor`. Without the header, the first six route families treat a malformed cursor as no cursor and return the first page; order flow answers 400 `invalid_query_params`. Malformed trade time inputs answer 400 `invalid_time_range` with the header and 400 `invalid_query_params` without it.<br><br>The response echoes the selected version in its own `0xArchive-Version` header.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseWebhookSubscriptionArray](xarchive0/models/api_response_webhook_subscription_array.py)</code> -- Your webhook subscriptions

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[ListWebhookSubscriptionsErrorBody](xarchive0/errors/list_webhook_subscriptions_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 429 | <code>[ErrorResponse](xarchive0/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def resume_all_webhook_subscriptions(*, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseWebhookSubscriptionResumeAll</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Put every paused rule on the account back into service in one call. The daily delivery limit is counted per account while the pause is written per rule, so one busy rule can pause all of them; this is how an account comes back without a call per rule. Nothing is buffered while a rule is paused, so the response hands back the window that was missed instead of replaying it. If nothing is paused, nothing changes and the response says so. If resuming would be undone within seconds, because the plan has no webhook delivery or today's budget is already spent, the request is refused with the reason rather than granted and reversed. Authenticate with an API key or a signed-in dashboard session. Costs no credits.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.webhooks_subscriptions.resume_all_webhook_subscriptions(
        x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseWebhookSubscriptionResumeAll
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ResumeAllWebhookSubscriptionsErrorBody
```

**Async**

```python
try:
    response = await async_client.webhooks_subscriptions.resume_all_webhook_subscriptions(
        x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseWebhookSubscriptionResumeAll
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ResumeAllWebhookSubscriptionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_archive_version0</code> | <code>[XArchiveVersion0OrStr](xarchive0/models/enums/x_archive_version0.py) \| None</code> | Selects the 2026-10 response contract. Send `2026-10-01`; any dated version on or after it selects the same shapes. Without the header every response keeps its existing shape. With it:<br><br>- The data quality routes, `/v1/status/coverage` and `/v1/symbols` answer the standard `{success, data, meta}` envelope.<br>- Record times that are integer milliseconds by default become RFC 3339 UTC strings with millisecond precision, and the integer moves to a `*_ms` field: L4 resting-order `timestamp` (`timestamp_ms`), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood Chain liquidations and liquidation volume. Levels and trigger-levels `snapshot_ts` become RFC 3339 with `snapshot_ts_ms`.<br>- Error bodies carry the contract `error_code` names: `invalid_parameter` instead of `invalid_query_params` and `invalid_path_params`, `historical_depth_exceeded` instead of `history_window_exceeded`, and `historical_range_exceeded` instead of `request_range_exceeded`; a malformed cursor that fails to parse answers 400 `invalid_cursor` instead of `invalid_query_params`. With `0xArchive-Version: 2026-10-01`, malformed cursors on trades, liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 `invalid_cursor`. Without the header, the first six route families treat a malformed cursor as no cursor and return the first page; order flow answers 400 `invalid_query_params`. Malformed trade time inputs answer 400 `invalid_time_range` with the header and 400 `invalid_query_params` without it.<br><br>The response echoes the selected version in its own `0xArchive-Version` header.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseWebhookSubscriptionResumeAll](xarchive0/models/api_response_webhook_subscription_resume_all.py)</code> -- The rules that were put back into service, and the window they missed

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[ResumeAllWebhookSubscriptionsErrorBody](xarchive0/errors/resume_all_webhook_subscriptions_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 409, 429 | <code>[ErrorResponse](xarchive0/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def resume_webhook_subscription(id_: UUID, *, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseWebhookSubscriptionResume</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Put one paused rule back into service. Nothing is buffered while a rule is paused, so the response hands back the window that was missed, how much of it was counted and what can be re-read from the REST routes, instead of replaying it. A rule that is already serving is left exactly as it is, with `gap` null. If resuming would be undone within seconds, because the plan has no webhook delivery or today's budget is already spent, the request is refused with the reason rather than granted and reversed. Your own on and off switch is never touched by a resume. Authenticate with an API key or a signed-in dashboard session. Costs no credits.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.webhooks_subscriptions.resume_webhook_subscription(
        UUID("3c1f0a52-8d6b-4f0e-9b1a-6f2c4d8e9a10"), x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseWebhookSubscriptionResume
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ResumeWebhookSubscriptionErrorBody
```

**Async**

```python
try:
    response = await async_client.webhooks_subscriptions.resume_webhook_subscription(
        UUID("3c1f0a52-8d6b-4f0e-9b1a-6f2c4d8e9a10"), x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseWebhookSubscriptionResume
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ResumeWebhookSubscriptionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | Subscription identifier. |
| <code>x_archive_version0</code> | <code>[XArchiveVersion0OrStr](xarchive0/models/enums/x_archive_version0.py) \| None</code> | Selects the 2026-10 response contract. Send `2026-10-01`; any dated version on or after it selects the same shapes. Without the header every response keeps its existing shape. With it:<br><br>- The data quality routes, `/v1/status/coverage` and `/v1/symbols` answer the standard `{success, data, meta}` envelope.<br>- Record times that are integer milliseconds by default become RFC 3339 UTC strings with millisecond precision, and the integer moves to a `*_ms` field: L4 resting-order `timestamp` (`timestamp_ms`), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood Chain liquidations and liquidation volume. Levels and trigger-levels `snapshot_ts` become RFC 3339 with `snapshot_ts_ms`.<br>- Error bodies carry the contract `error_code` names: `invalid_parameter` instead of `invalid_query_params` and `invalid_path_params`, `historical_depth_exceeded` instead of `history_window_exceeded`, and `historical_range_exceeded` instead of `request_range_exceeded`; a malformed cursor that fails to parse answers 400 `invalid_cursor` instead of `invalid_query_params`. With `0xArchive-Version: 2026-10-01`, malformed cursors on trades, liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 `invalid_cursor`. Without the header, the first six route families treat a malformed cursor as no cursor and return the first page; order flow answers 400 `invalid_query_params`. Malformed trade time inputs answer 400 `invalid_time_range` with the header and 400 `invalid_query_params` without it.<br><br>The response echoes the selected version in its own `0xArchive-Version` header.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseWebhookSubscriptionResume](xarchive0/models/api_response_webhook_subscription_resume.py)</code> -- The subscription, and the window it missed

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[ResumeWebhookSubscriptionErrorBody](xarchive0/errors/resume_webhook_subscription_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 404, 409, 429 | <code>[ErrorResponse](xarchive0/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_webhook_subscription(id_: UUID, body: WebhookSubscriptionUpdateRequest | WebhookSubscriptionUpdateRequestDict, *, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseWebhookSubscription</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Edit a rule in place. A configuration you send replaces the stored one and is validated exactly as it was at create; `enabled` switches the rule on or off without touching its configuration. A field you leave out is left alone. Authenticate with an API key or a signed-in dashboard session. Costs no credits.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.webhooks_subscriptions.update_webhook_subscription(
        UUID("3c1f0a52-8d6b-4f0e-9b1a-6f2c4d8e9a10"),
        WebhookSubscriptionUpdateRequest(),
        x_archive_version0=XArchiveVersion0._2026_10_01,
    )
    # TODO: Handle 'response' of type ApiResponseWebhookSubscription
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateWebhookSubscriptionErrorBody
```

**Async**

```python
try:
    response = await async_client.webhooks_subscriptions.update_webhook_subscription(
        UUID("3c1f0a52-8d6b-4f0e-9b1a-6f2c4d8e9a10"),
        WebhookSubscriptionUpdateRequest(),
        x_archive_version0=XArchiveVersion0._2026_10_01,
    )
    # TODO: Handle 'response' of type ApiResponseWebhookSubscription
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateWebhookSubscriptionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | Subscription identifier. |
| <code>body</code> | <code>[WebhookSubscriptionUpdateRequest](xarchive0/models/webhook_subscription_update_request.py) \| [WebhookSubscriptionUpdateRequestDict](xarchive0/models/webhook_subscription_update_request.py)</code> | The request body. |
| <code>x_archive_version0</code> | <code>[XArchiveVersion0OrStr](xarchive0/models/enums/x_archive_version0.py) \| None</code> | Selects the 2026-10 response contract. Send `2026-10-01`; any dated version on or after it selects the same shapes. Without the header every response keeps its existing shape. With it:<br><br>- The data quality routes, `/v1/status/coverage` and `/v1/symbols` answer the standard `{success, data, meta}` envelope.<br>- Record times that are integer milliseconds by default become RFC 3339 UTC strings with millisecond precision, and the integer moves to a `*_ms` field: L4 resting-order `timestamp` (`timestamp_ms`), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood Chain liquidations and liquidation volume. Levels and trigger-levels `snapshot_ts` become RFC 3339 with `snapshot_ts_ms`.<br>- Error bodies carry the contract `error_code` names: `invalid_parameter` instead of `invalid_query_params` and `invalid_path_params`, `historical_depth_exceeded` instead of `history_window_exceeded`, and `historical_range_exceeded` instead of `request_range_exceeded`; a malformed cursor that fails to parse answers 400 `invalid_cursor` instead of `invalid_query_params`. With `0xArchive-Version: 2026-10-01`, malformed cursors on trades, liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 `invalid_cursor`. Without the header, the first six route families treat a malformed cursor as no cursor and return the first page; order flow answers 400 `invalid_query_params`. Malformed trade time inputs answer 400 `invalid_time_range` with the header and 400 `invalid_query_params` without it.<br><br>The response echoes the selected version in its own `0xArchive-Version` header.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseWebhookSubscription](xarchive0/models/api_response_webhook_subscription.py)</code> -- The updated subscription

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[UpdateWebhookSubscriptionErrorBody](xarchive0/errors/update_webhook_subscription_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 404, 429 | <code>[ErrorResponse](xarchive0/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## WebhooksWatchedAddresses

> Source: [WebhooksWatchedAddresses](xarchive0/apis/webhooks_watched_addresses.py)

<details>
<summary><code>def add_webhook_watched_address(body: WebhookWatchedAddressCreateRequest | WebhookWatchedAddressCreateRequestDict, *, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseWebhookWatchedAddress</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Add a wallet so address scoped event types can report on it. Adding a wallet that is already watched changes nothing and does not count against the cap again. Hyperliquid bridge system addresses are refused, because such an address is a counterparty to every bridge movement of its token rather than an account. A plan without webhook delivery, or one already at its watched wallet cap, is refused with the reason and the way forward. Authenticate with an API key or a signed-in dashboard session. Costs no credits.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.webhooks_watched_addresses.add_webhook_watched_address(
        WebhookWatchedAddressCreateRequest(address="some example string"),
        x_archive_version0=XArchiveVersion0._2026_10_01,
    )
    # TODO: Handle 'response' of type ApiResponseWebhookWatchedAddress
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AddWebhookWatchedAddressErrorBody
```

**Async**

```python
try:
    response = await async_client.webhooks_watched_addresses.add_webhook_watched_address(
        WebhookWatchedAddressCreateRequest(address="some example string"),
        x_archive_version0=XArchiveVersion0._2026_10_01,
    )
    # TODO: Handle 'response' of type ApiResponseWebhookWatchedAddress
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AddWebhookWatchedAddressErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[WebhookWatchedAddressCreateRequest](xarchive0/models/webhook_watched_address_create_request.py) \| [WebhookWatchedAddressCreateRequestDict](xarchive0/models/webhook_watched_address_create_request.py)</code> | The request body. |
| <code>x_archive_version0</code> | <code>[XArchiveVersion0OrStr](xarchive0/models/enums/x_archive_version0.py) \| None</code> | Selects the 2026-10 response contract. Send `2026-10-01`; any dated version on or after it selects the same shapes. Without the header every response keeps its existing shape. With it:<br><br>- The data quality routes, `/v1/status/coverage` and `/v1/symbols` answer the standard `{success, data, meta}` envelope.<br>- Record times that are integer milliseconds by default become RFC 3339 UTC strings with millisecond precision, and the integer moves to a `*_ms` field: L4 resting-order `timestamp` (`timestamp_ms`), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood Chain liquidations and liquidation volume. Levels and trigger-levels `snapshot_ts` become RFC 3339 with `snapshot_ts_ms`.<br>- Error bodies carry the contract `error_code` names: `invalid_parameter` instead of `invalid_query_params` and `invalid_path_params`, `historical_depth_exceeded` instead of `history_window_exceeded`, and `historical_range_exceeded` instead of `request_range_exceeded`; a malformed cursor that fails to parse answers 400 `invalid_cursor` instead of `invalid_query_params`. With `0xArchive-Version: 2026-10-01`, malformed cursors on trades, liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 `invalid_cursor`. Without the header, the first six route families treat a malformed cursor as no cursor and return the first page; order flow answers 400 `invalid_query_params`. Malformed trade time inputs answer 400 `invalid_time_range` with the header and 400 `invalid_query_params` without it.<br><br>The response echoes the selected version in its own `0xArchive-Version` header.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseWebhookWatchedAddress](xarchive0/models/api_response_webhook_watched_address.py)</code> -- The watched wallet address

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[AddWebhookWatchedAddressErrorBody](xarchive0/errors/add_webhook_watched_address_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 429 | <code>[ErrorResponse](xarchive0/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_webhook_watched_address(id_: UUID, *, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseWebhookAck</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Stop watching a wallet. Subscriptions that named it keep their stored configuration, so remove the address from those rules too if you no longer want them to reference it. Authenticate with an API key or a signed-in dashboard session. Costs no credits.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.webhooks_watched_addresses.delete_webhook_watched_address(
        UUID("3c1f0a52-8d6b-4f0e-9b1a-6f2c4d8e9a10"), x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseWebhookAck
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteWebhookWatchedAddressErrorBody
```

**Async**

```python
try:
    response = await async_client.webhooks_watched_addresses.delete_webhook_watched_address(
        UUID("3c1f0a52-8d6b-4f0e-9b1a-6f2c4d8e9a10"), x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseWebhookAck
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteWebhookWatchedAddressErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>UUID</code> | Watched address identifier. |
| <code>x_archive_version0</code> | <code>[XArchiveVersion0OrStr](xarchive0/models/enums/x_archive_version0.py) \| None</code> | Selects the 2026-10 response contract. Send `2026-10-01`; any dated version on or after it selects the same shapes. Without the header every response keeps its existing shape. With it:<br><br>- The data quality routes, `/v1/status/coverage` and `/v1/symbols` answer the standard `{success, data, meta}` envelope.<br>- Record times that are integer milliseconds by default become RFC 3339 UTC strings with millisecond precision, and the integer moves to a `*_ms` field: L4 resting-order `timestamp` (`timestamp_ms`), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood Chain liquidations and liquidation volume. Levels and trigger-levels `snapshot_ts` become RFC 3339 with `snapshot_ts_ms`.<br>- Error bodies carry the contract `error_code` names: `invalid_parameter` instead of `invalid_query_params` and `invalid_path_params`, `historical_depth_exceeded` instead of `history_window_exceeded`, and `historical_range_exceeded` instead of `request_range_exceeded`; a malformed cursor that fails to parse answers 400 `invalid_cursor` instead of `invalid_query_params`. With `0xArchive-Version: 2026-10-01`, malformed cursors on trades, liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 `invalid_cursor`. Without the header, the first six route families treat a malformed cursor as no cursor and return the first page; order flow answers 400 `invalid_query_params`. Malformed trade time inputs answer 400 `invalid_time_range` with the header and 400 `invalid_query_params` without it.<br><br>The response echoes the selected version in its own `0xArchive-Version` header.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseWebhookAck](xarchive0/models/api_response_webhook_ack.py)</code> -- The watched wallet address was removed

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[DeleteWebhookWatchedAddressErrorBody](xarchive0/errors/delete_webhook_watched_address_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 404, 429 | <code>[ErrorResponse](xarchive0/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_webhook_watched_addresses(*, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResponseWebhookWatchedAddressArray</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The wallets address scoped event types report on, with the number of wallets this plan allows. Authenticate with an API key or a signed-in dashboard session. Costs no credits.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.webhooks_watched_addresses.list_webhook_watched_addresses(
        x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseWebhookWatchedAddressArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListWebhookWatchedAddressesErrorBody
```

**Async**

```python
try:
    response = await async_client.webhooks_watched_addresses.list_webhook_watched_addresses(
        x_archive_version0=XArchiveVersion0._2026_10_01
    )
    # TODO: Handle 'response' of type ApiResponseWebhookWatchedAddressArray
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListWebhookWatchedAddressesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_archive_version0</code> | <code>[XArchiveVersion0OrStr](xarchive0/models/enums/x_archive_version0.py) \| None</code> | Selects the 2026-10 response contract. Send `2026-10-01`; any dated version on or after it selects the same shapes. Without the header every response keeps its existing shape. With it:<br><br>- The data quality routes, `/v1/status/coverage` and `/v1/symbols` answer the standard `{success, data, meta}` envelope.<br>- Record times that are integer milliseconds by default become RFC 3339 UTC strings with millisecond precision, and the integer moves to a `*_ms` field: L4 resting-order `timestamp` (`timestamp_ms`), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood Chain liquidations and liquidation volume. Levels and trigger-levels `snapshot_ts` become RFC 3339 with `snapshot_ts_ms`.<br>- Error bodies carry the contract `error_code` names: `invalid_parameter` instead of `invalid_query_params` and `invalid_path_params`, `historical_depth_exceeded` instead of `history_window_exceeded`, and `historical_range_exceeded` instead of `request_range_exceeded`; a malformed cursor that fails to parse answers 400 `invalid_cursor` instead of `invalid_query_params`. With `0xArchive-Version: 2026-10-01`, malformed cursors on trades, liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 `invalid_cursor`. Without the header, the first six route families treat a malformed cursor as no cursor and return the first page; order flow answers 400 `invalid_query_params`. Malformed trade time inputs answer 400 `invalid_time_range` with the header and 400 `invalid_query_params` without it.<br><br>The response echoes the selected version in its own `0xArchive-Version` header.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](xarchive0/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ApiResponseWebhookWatchedAddressArray](xarchive0/models/api_response_webhook_watched_address_array.py)</code> -- Your watched wallet addresses

**OnError**: <code>[ApiError](xarchive0/core/exceptions.py)&#91;[ListWebhookWatchedAddressesErrorBody](xarchive0/errors/list_webhook_watched_addresses_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 429 | <code>[ErrorResponse](xarchive0/models/error_response.py)</code> |
| anything unmapped | <code>[RawError](xarchive0/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

