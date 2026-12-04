from __future__ import annotations

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_decoder,
    param,
    unwrap,
)
from ..errors.get_data_quality_coverage_error import (
    GetDataQualityCoverageErrorBody,
    get_data_quality_coverage_error_mapper,
)
from ..errors.get_data_quality_status_error import GetDataQualityStatusErrorBody, get_data_quality_status_error_mapper
from ..errors.get_exchange_coverage_error import GetExchangeCoverageErrorBody, get_exchange_coverage_error_mapper
from ..errors.get_incident_error import GetIncidentErrorBody, get_incident_error_mapper
from ..errors.get_latency_metrics_error import GetLatencyMetricsErrorBody, get_latency_metrics_error_mapper
from ..errors.get_sla_metrics_error import GetSlaMetricsErrorBody, get_sla_metrics_error_mapper
from ..errors.get_symbol_coverage_error import GetSymbolCoverageErrorBody, get_symbol_coverage_error_mapper
from ..errors.list_incidents_error import ListIncidentsErrorBody, list_incidents_error_mapper
from ..models.coverage_response import CoverageResponse
from ..models.enums.exchange import ExchangeOrStr
from ..models.enums.status_open import StatusOpenOrStr
from ..models.exchange_coverage_response import ExchangeCoverageResponse
from ..models.incident import Incident
from ..models.incidents_response import IncidentsResponse
from ..models.latency_response import LatencyResponse
from ..models.sla_response import SlaResponse
from ..models.status_response import StatusResponse
from ..models.symbol_coverage_response import SymbolCoverageResponse
from ..server.server import Server


class DataQuality:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DataQualityWithRawResponse(client, server, auth)

    def get_data_quality_coverage(self, *, request_options: RequestOptionsOrDict | None = None) -> CoverageResponse:
        """Get data coverage summary for supported venue families, including earliest/latest data, record counts, and
        completeness. Note: May take 30-60 seconds on first request (results are cached server-side for 5 minutes).

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Coverage summary

        Raises:
            ApiError: Authentication required ``error`` is ``Error | RawError``."""
        return unwrap(self._with_raw_response.get_data_quality_coverage(request_options=request_options))

    def get_data_quality_status(self, *, request_options: RequestOptionsOrDict | None = None) -> StatusResponse:
        """Get overall system health status including per-exchange and per-data-type status.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            System status

        Raises:
            ApiError: Authentication required ``error`` is ``Error | RawError``."""
        return unwrap(self._with_raw_response.get_data_quality_status(request_options=request_options))

    def get_exchange_coverage(
        self, exchange: ExchangeOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ExchangeCoverageResponse:
        """Get data coverage for a specific exchange. Note: May take 30-60 seconds on first request (results are cached
        server-side for 5 minutes).

        Args:
            exchange: Exchange name
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Exchange coverage

        Raises:
            ApiError: Authentication required Resource not found ``error`` is ``Error | RawError``."""
        return unwrap(self._with_raw_response.get_exchange_coverage(exchange, request_options=request_options))

    def get_incident(self, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> Incident:
        """Get a specific incident by ID.

        Args:
            id_: Incident ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Incident details

        Raises:
            ApiError: Authentication required Resource not found ``error`` is ``Error | RawError``."""
        return unwrap(self._with_raw_response.get_incident(id_, request_options=request_options))

    def get_latency_metrics(self, *, request_options: RequestOptionsOrDict | None = None) -> LatencyResponse:
        """Get current latency metrics for supported venue families including WebSocket, REST API, and data freshness.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Latency metrics

        Raises:
            ApiError: Authentication required ``error`` is ``Error | RawError``."""
        return unwrap(self._with_raw_response.get_latency_metrics(request_options=request_options))

    def get_sla_metrics(
        self, *, year: int | None = None, month: int | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> SlaResponse:
        """Get SLA compliance metrics for a specific month including uptime, completeness, and latency targets vs
        actuals.

        Args:
            year: Year (defaults to current year)
            month: Month 1-12 (defaults to current month)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            SLA metrics

        Raises:
            ApiError: Authentication required ``error`` is ``Error | RawError``."""
        return unwrap(self._with_raw_response.get_sla_metrics(year=year, month=month, request_options=request_options))

    def get_symbol_coverage(
        self,
        exchange: ExchangeOrStr,
        symbol: str,
        *,
        from_: int | None = None,
        to: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SymbolCoverageResponse:
        """Get data coverage for a specific symbol on an exchange, including gap detection showing periods where data
        may be missing. Supports optional ``from``/``to`` query params (Unix ms) to bound the gap detection window
        (default: last 30 days). Returns empirical data cadence when sufficient data is available. Historical coverage
        uses hour-level granularity. Note: May take 30-60 seconds on first request (gap detection results are cached
        server-side for 1 hour).

        Args:
            exchange: Exchange name
            symbol: Symbol name (e.g., BTC, ETH)
            from_: Start of gap detection window (Unix milliseconds). Default: now - 30 days.
            to: End of gap detection window (Unix milliseconds). Default: now.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Symbol coverage with gaps

        Raises:
            ApiError: Invalid request Authentication required Resource not found ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_symbol_coverage(
                exchange, symbol, from_=from_, to=to, request_options=request_options
            ),
        )

    def list_incidents(
        self,
        *,
        status: StatusOpenOrStr | None = None,
        exchange: str | None = None,
        since: int | None = None,
        limit: int | None = 20,
        offset: int | None = 0,
        request_options: RequestOptionsOrDict | None = None,
    ) -> IncidentsResponse:
        """List data quality incidents with filtering and pagination.

        Args:
            status: Filter by incident status
            exchange: Filter by exchange
            since: Only show incidents starting after this timestamp (Unix ms)
            limit: Maximum results per page (default: 20, max: 100)
            offset: Pagination offset
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of incidents

        Raises:
            ApiError: Authentication required ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.list_incidents(
                status=status,
                exchange=exchange,
                since=since,
                limit=limit,
                offset=offset,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> DataQualityWithRawResponse:
        return self._with_raw_response


class AsyncDataQuality:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDataQualityWithRawResponse(client, server, auth)

    async def get_data_quality_coverage(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> CoverageResponse:
        """Get data coverage summary for supported venue families, including earliest/latest data, record counts, and
        completeness. Note: May take 30-60 seconds on first request (results are cached server-side for 5 minutes).

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Coverage summary

        Raises:
            ApiError: Authentication required ``error`` is ``Error | RawError``."""
        return unwrap(await self._with_raw_response.get_data_quality_coverage(request_options=request_options))

    async def get_data_quality_status(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> StatusResponse:
        """Get overall system health status including per-exchange and per-data-type status.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            System status

        Raises:
            ApiError: Authentication required ``error`` is ``Error | RawError``."""
        return unwrap(await self._with_raw_response.get_data_quality_status(request_options=request_options))

    async def get_exchange_coverage(
        self, exchange: ExchangeOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ExchangeCoverageResponse:
        """Get data coverage for a specific exchange. Note: May take 30-60 seconds on first request (results are cached
        server-side for 5 minutes).

        Args:
            exchange: Exchange name
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Exchange coverage

        Raises:
            ApiError: Authentication required Resource not found ``error`` is ``Error | RawError``."""
        return unwrap(await self._with_raw_response.get_exchange_coverage(exchange, request_options=request_options))

    async def get_incident(self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None) -> Incident:
        """Get a specific incident by ID.

        Args:
            id_: Incident ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Incident details

        Raises:
            ApiError: Authentication required Resource not found ``error`` is ``Error | RawError``."""
        return unwrap(await self._with_raw_response.get_incident(id_, request_options=request_options))

    async def get_latency_metrics(self, *, request_options: AsyncRequestOptionsOrDict | None = None) -> LatencyResponse:
        """Get current latency metrics for supported venue families including WebSocket, REST API, and data freshness.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Latency metrics

        Raises:
            ApiError: Authentication required ``error`` is ``Error | RawError``."""
        return unwrap(await self._with_raw_response.get_latency_metrics(request_options=request_options))

    async def get_sla_metrics(
        self,
        *,
        year: int | None = None,
        month: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SlaResponse:
        """Get SLA compliance metrics for a specific month including uptime, completeness, and latency targets vs
        actuals.

        Args:
            year: Year (defaults to current year)
            month: Month 1-12 (defaults to current month)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            SLA metrics

        Raises:
            ApiError: Authentication required ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_sla_metrics(year=year, month=month, request_options=request_options)
        )

    async def get_symbol_coverage(
        self,
        exchange: ExchangeOrStr,
        symbol: str,
        *,
        from_: int | None = None,
        to: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SymbolCoverageResponse:
        """Get data coverage for a specific symbol on an exchange, including gap detection showing periods where data
        may be missing. Supports optional ``from``/``to`` query params (Unix ms) to bound the gap detection window
        (default: last 30 days). Returns empirical data cadence when sufficient data is available. Historical coverage
        uses hour-level granularity. Note: May take 30-60 seconds on first request (gap detection results are cached
        server-side for 1 hour).

        Args:
            exchange: Exchange name
            symbol: Symbol name (e.g., BTC, ETH)
            from_: Start of gap detection window (Unix milliseconds). Default: now - 30 days.
            to: End of gap detection window (Unix milliseconds). Default: now.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Symbol coverage with gaps

        Raises:
            ApiError: Invalid request Authentication required Resource not found ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_symbol_coverage(
                exchange, symbol, from_=from_, to=to, request_options=request_options
            ),
        )

    async def list_incidents(
        self,
        *,
        status: StatusOpenOrStr | None = None,
        exchange: str | None = None,
        since: int | None = None,
        limit: int | None = 20,
        offset: int | None = 0,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> IncidentsResponse:
        """List data quality incidents with filtering and pagination.

        Args:
            status: Filter by incident status
            exchange: Filter by exchange
            since: Only show incidents starting after this timestamp (Unix ms)
            limit: Maximum results per page (default: 20, max: 100)
            offset: Pagination offset
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of incidents

        Raises:
            ApiError: Authentication required ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.list_incidents(
                status=status,
                exchange=exchange,
                since=since,
                limit=limit,
                offset=offset,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncDataQualityWithRawResponse:
        return self._with_raw_response


class DataQualityWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_data_quality_coverage(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[CoverageResponse, GetDataQualityCoverageErrorBody]:
        """Get data coverage summary for supported venue families, including earliest/latest data, record counts, and
        completeness. Note: May take 30-60 seconds on first request (results are cached server-side for 5 minutes).

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/data-quality/coverage"),
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[CoverageResponse],
            error_mapper=get_data_quality_coverage_error_mapper,
            request_options=request_options,
        )

    def get_data_quality_status(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[StatusResponse, GetDataQualityStatusErrorBody]:
        """Get overall system health status including per-exchange and per-data-type status.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/data-quality/status"),
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[StatusResponse],
            error_mapper=get_data_quality_status_error_mapper,
            request_options=request_options,
        )

    def get_exchange_coverage(
        self, exchange: ExchangeOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ExchangeCoverageResponse, GetExchangeCoverageErrorBody]:
        """Get data coverage for a specific exchange. Note: May take 30-60 seconds on first request (results are cached
        server-side for 5 minutes).

        Args:
            exchange: Exchange name
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/data-quality/coverage/{exchange}"),
            path_params=[param[ExchangeOrStr]("exchange", exchange)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ExchangeCoverageResponse],
            error_mapper=get_exchange_coverage_error_mapper,
            request_options=request_options,
        )

    def get_incident(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Incident, GetIncidentErrorBody]:
        """Get a specific incident by ID.

        Args:
            id_: Incident ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/data-quality/incidents/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[Incident],
            error_mapper=get_incident_error_mapper,
            request_options=request_options,
        )

    def get_latency_metrics(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[LatencyResponse, GetLatencyMetricsErrorBody]:
        """Get current latency metrics for supported venue families including WebSocket, REST API, and data freshness.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/data-quality/latency"),
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[LatencyResponse],
            error_mapper=get_latency_metrics_error_mapper,
            request_options=request_options,
        )

    def get_sla_metrics(
        self, *, year: int | None = None, month: int | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[SlaResponse, GetSlaMetricsErrorBody]:
        """Get SLA compliance metrics for a specific month including uptime, completeness, and latency targets vs
        actuals.

        Args:
            year: Year (defaults to current year)
            month: Month 1-12 (defaults to current month)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/data-quality/sla"),
            query_params=[param[int | None]("year", year), param[int | None]("month", month)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[SlaResponse],
            error_mapper=get_sla_metrics_error_mapper,
            request_options=request_options,
        )

    def get_symbol_coverage(
        self,
        exchange: ExchangeOrStr,
        symbol: str,
        *,
        from_: int | None = None,
        to: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SymbolCoverageResponse, GetSymbolCoverageErrorBody]:
        """Get data coverage for a specific symbol on an exchange, including gap detection showing periods where data
        may be missing. Supports optional ``from``/``to`` query params (Unix ms) to bound the gap detection window
        (default: last 30 days). Returns empirical data cadence when sufficient data is available. Historical coverage
        uses hour-level granularity. Note: May take 30-60 seconds on first request (gap detection results are cached
        server-side for 1 hour).

        Args:
            exchange: Exchange name
            symbol: Symbol name (e.g., BTC, ETH)
            from_: Start of gap detection window (Unix milliseconds). Default: now - 30 days.
            to: End of gap detection window (Unix milliseconds). Default: now.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/data-quality/coverage/{exchange}/{symbol}"),
            path_params=[param[ExchangeOrStr]("exchange", exchange), param[str]("symbol", symbol)],
            query_params=[param[int | None]("from", from_), param[int | None]("to", to)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[SymbolCoverageResponse],
            error_mapper=get_symbol_coverage_error_mapper,
            request_options=request_options,
        )

    def list_incidents(
        self,
        *,
        status: StatusOpenOrStr | None = None,
        exchange: str | None = None,
        since: int | None = None,
        limit: int | None = 20,
        offset: int | None = 0,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[IncidentsResponse, ListIncidentsErrorBody]:
        """List data quality incidents with filtering and pagination.

        Args:
            status: Filter by incident status
            exchange: Filter by exchange
            since: Only show incidents starting after this timestamp (Unix ms)
            limit: Maximum results per page (default: 20, max: 100)
            offset: Pagination offset
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/data-quality/incidents"),
            query_params=[
                param[StatusOpenOrStr | None]("status", status),
                param[str | None]("exchange", exchange),
                param[int | None]("since", since),
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[IncidentsResponse],
            error_mapper=list_incidents_error_mapper,
            request_options=request_options,
        )


class AsyncDataQualityWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_data_quality_coverage(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[CoverageResponse, GetDataQualityCoverageErrorBody]:
        """Get data coverage summary for supported venue families, including earliest/latest data, record counts, and
        completeness. Note: May take 30-60 seconds on first request (results are cached server-side for 5 minutes).

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/data-quality/coverage"),
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[CoverageResponse],
            error_mapper=get_data_quality_coverage_error_mapper,
            request_options=request_options,
        )

    async def get_data_quality_status(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[StatusResponse, GetDataQualityStatusErrorBody]:
        """Get overall system health status including per-exchange and per-data-type status.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/data-quality/status"),
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[StatusResponse],
            error_mapper=get_data_quality_status_error_mapper,
            request_options=request_options,
        )

    async def get_exchange_coverage(
        self, exchange: ExchangeOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ExchangeCoverageResponse, GetExchangeCoverageErrorBody]:
        """Get data coverage for a specific exchange. Note: May take 30-60 seconds on first request (results are cached
        server-side for 5 minutes).

        Args:
            exchange: Exchange name
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/data-quality/coverage/{exchange}"),
            path_params=[param[ExchangeOrStr]("exchange", exchange)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ExchangeCoverageResponse],
            error_mapper=get_exchange_coverage_error_mapper,
            request_options=request_options,
        )

    async def get_incident(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Incident, GetIncidentErrorBody]:
        """Get a specific incident by ID.

        Args:
            id_: Incident ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/data-quality/incidents/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[Incident],
            error_mapper=get_incident_error_mapper,
            request_options=request_options,
        )

    async def get_latency_metrics(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[LatencyResponse, GetLatencyMetricsErrorBody]:
        """Get current latency metrics for supported venue families including WebSocket, REST API, and data freshness.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/data-quality/latency"),
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[LatencyResponse],
            error_mapper=get_latency_metrics_error_mapper,
            request_options=request_options,
        )

    async def get_sla_metrics(
        self,
        *,
        year: int | None = None,
        month: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SlaResponse, GetSlaMetricsErrorBody]:
        """Get SLA compliance metrics for a specific month including uptime, completeness, and latency targets vs
        actuals.

        Args:
            year: Year (defaults to current year)
            month: Month 1-12 (defaults to current month)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/data-quality/sla"),
            query_params=[param[int | None]("year", year), param[int | None]("month", month)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[SlaResponse],
            error_mapper=get_sla_metrics_error_mapper,
            request_options=request_options,
        )

    async def get_symbol_coverage(
        self,
        exchange: ExchangeOrStr,
        symbol: str,
        *,
        from_: int | None = None,
        to: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SymbolCoverageResponse, GetSymbolCoverageErrorBody]:
        """Get data coverage for a specific symbol on an exchange, including gap detection showing periods where data
        may be missing. Supports optional ``from``/``to`` query params (Unix ms) to bound the gap detection window
        (default: last 30 days). Returns empirical data cadence when sufficient data is available. Historical coverage
        uses hour-level granularity. Note: May take 30-60 seconds on first request (gap detection results are cached
        server-side for 1 hour).

        Args:
            exchange: Exchange name
            symbol: Symbol name (e.g., BTC, ETH)
            from_: Start of gap detection window (Unix milliseconds). Default: now - 30 days.
            to: End of gap detection window (Unix milliseconds). Default: now.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/data-quality/coverage/{exchange}/{symbol}"),
            path_params=[param[ExchangeOrStr]("exchange", exchange), param[str]("symbol", symbol)],
            query_params=[param[int | None]("from", from_), param[int | None]("to", to)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[SymbolCoverageResponse],
            error_mapper=get_symbol_coverage_error_mapper,
            request_options=request_options,
        )

    async def list_incidents(
        self,
        *,
        status: StatusOpenOrStr | None = None,
        exchange: str | None = None,
        since: int | None = None,
        limit: int | None = 20,
        offset: int | None = 0,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[IncidentsResponse, ListIncidentsErrorBody]:
        """List data quality incidents with filtering and pagination.

        Args:
            status: Filter by incident status
            exchange: Filter by exchange
            since: Only show incidents starting after this timestamp (Unix ms)
            limit: Maximum results per page (default: 20, max: 100)
            offset: Pagination offset
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/data-quality/incidents"),
            query_params=[
                param[StatusOpenOrStr | None]("status", status),
                param[str | None]("exchange", exchange),
                param[int | None]("since", since),
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[IncidentsResponse],
            error_mapper=list_incidents_error_mapper,
            request_options=request_options,
        )
