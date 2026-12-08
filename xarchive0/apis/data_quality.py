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
from ..errors.get_positions_freshness_error import GetPositionsFreshnessErrorBody, get_positions_freshness_error_mapper
from ..errors.get_sla_metrics_error import GetSlaMetricsErrorBody, get_sla_metrics_error_mapper
from ..errors.get_symbol_coverage_error import GetSymbolCoverageErrorBody, get_symbol_coverage_error_mapper
from ..errors.list_incidents_error import ListIncidentsErrorBody, list_incidents_error_mapper
from ..models.api_response_positions_freshness_array import ApiResponsePositionsFreshnessArray
from ..models.enums.exchange import ExchangeOrStr
from ..models.enums.status_open import StatusOpenOrStr
from ..models.enums.x_archive_version0 import XArchiveVersion0OrStr
from ..models.unions.v1_data_quality_coverage_response import V1DataQualityCoverageResponse
from ..models.unions.v1_data_quality_coverage_response_get_exchange_coverage import (
    V1DataQualityCoverageResponseGetExchangeCoverage,
)
from ..models.unions.v1_data_quality_coverage_response_get_symbol_coverage import (
    V1DataQualityCoverageResponseGetSymbolCoverage,
)
from ..models.unions.v1_data_quality_incidents_response import V1DataQualityIncidentsResponse
from ..models.unions.v1_data_quality_incidents_response_get_incident import V1DataQualityIncidentsResponseGetIncident
from ..models.unions.v1_data_quality_latency_response import V1DataQualityLatencyResponse
from ..models.unions.v1_data_quality_sla_response import V1DataQualitySlaResponse
from ..models.unions.v1_data_quality_status_response import V1DataQualityStatusResponse
from ..server.server import Server


class DataQuality:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DataQualityWithRawResponse(client, server, auth)

    def get_data_quality_coverage(
        self,
        *,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> V1DataQualityCoverageResponse:
        """Get data coverage summary for supported venue families, including earliest/latest data, record counts, and
        completeness. Note: May take 30-60 seconds on first request (results are cached server-side for 5 minutes).
        Without ``0xArchive-Version`` the body is the route's own object plus ``success`` and ``meta.request_id``; with
        ``0xArchive-Version: 2026-10-01`` it is the standard envelope with that object under ``data``.

        Args:
            x_archive_version0: Selects the 2026-10 response contract. Send ``2026-10-01``; any dated version on or
                after it selects the same shapes. Without the header every response keeps its existing shape. With it: -
                The data quality routes, ``/v1/status/coverage`` and ``/v1/symbols`` answer the standard ``{success,
                data, meta}`` envelope. - Record times that are integer milliseconds by default become RFC 3339 UTC
                strings with millisecond precision, and the integer moves to a ``*_ms`` field: L4 resting-order
                ``timestamp`` (``timestamp_ms``), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood
                Chain liquidations and liquidation volume. Levels and trigger-levels ``snapshot_ts`` become RFC 3339
                with ``snapshot_ts_ms``. - Error bodies carry the contract ``error_code`` names: ``invalid_parameter``
                instead of ``invalid_query_params`` and ``invalid_path_params``, ``historical_depth_exceeded`` instead
                of ``history_window_exceeded``, and ``historical_range_exceeded`` instead of ``request_range_exceeded``;
                a malformed cursor that fails to parse answers 400 ``invalid_cursor`` instead of
                ``invalid_query_params``. With ``0xArchive-Version: 2026-10-01``, malformed cursors on trades,
                liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 ``invalid_cursor``.
                Without the header, the first six route families treat a malformed cursor as no cursor and return the
                first page; order flow answers 400 ``invalid_query_params``. Malformed trade time inputs answer 400
                ``invalid_time_range`` with the header and 400 ``invalid_query_params`` without it. The response echoes
                the selected version in its own ``0xArchive-Version`` header.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Coverage summary

        Raises:
            ApiError: Authentication required: the API key is missing or invalid. ``error`` is ``ErrorResponse |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_data_quality_coverage(
                x_archive_version0=x_archive_version0, request_options=request_options
            ),
        )

    def get_data_quality_status(
        self,
        *,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> V1DataQualityStatusResponse:
        """Get overall system health status including per-exchange and per-data-type status. Without
        ``0xArchive-Version`` the body is the route's own object plus ``success`` and ``meta.request_id``; with
        ``0xArchive-Version: 2026-10-01`` it is the standard envelope with that object under ``data``.

        Args:
            x_archive_version0: Selects the 2026-10 response contract. Send ``2026-10-01``; any dated version on or
                after it selects the same shapes. Without the header every response keeps its existing shape. With it: -
                The data quality routes, ``/v1/status/coverage`` and ``/v1/symbols`` answer the standard ``{success,
                data, meta}`` envelope. - Record times that are integer milliseconds by default become RFC 3339 UTC
                strings with millisecond precision, and the integer moves to a ``*_ms`` field: L4 resting-order
                ``timestamp`` (``timestamp_ms``), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood
                Chain liquidations and liquidation volume. Levels and trigger-levels ``snapshot_ts`` become RFC 3339
                with ``snapshot_ts_ms``. - Error bodies carry the contract ``error_code`` names: ``invalid_parameter``
                instead of ``invalid_query_params`` and ``invalid_path_params``, ``historical_depth_exceeded`` instead
                of ``history_window_exceeded``, and ``historical_range_exceeded`` instead of ``request_range_exceeded``;
                a malformed cursor that fails to parse answers 400 ``invalid_cursor`` instead of
                ``invalid_query_params``. With ``0xArchive-Version: 2026-10-01``, malformed cursors on trades,
                liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 ``invalid_cursor``.
                Without the header, the first six route families treat a malformed cursor as no cursor and return the
                first page; order flow answers 400 ``invalid_query_params``. Malformed trade time inputs answer 400
                ``invalid_time_range`` with the header and 400 ``invalid_query_params`` without it. The response echoes
                the selected version in its own ``0xArchive-Version`` header.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            System status

        Raises:
            ApiError: Authentication required: the API key is missing or invalid. ``error`` is ``ErrorResponse |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_data_quality_status(
                x_archive_version0=x_archive_version0, request_options=request_options
            ),
        )

    def get_exchange_coverage(
        self,
        exchange: ExchangeOrStr,
        *,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> V1DataQualityCoverageResponseGetExchangeCoverage:
        """Get data coverage for a specific exchange. Note: May take 30-60 seconds on first request (results are cached
        server-side for 5 minutes). Without ``0xArchive-Version`` the body is the route's own object plus ``success``
        and ``meta.request_id``; with ``0xArchive-Version: 2026-10-01`` it is the standard envelope with that object
        under ``data``.

        Args:
            exchange: Exchange name
            x_archive_version0: Selects the 2026-10 response contract. Send ``2026-10-01``; any dated version on or
                after it selects the same shapes. Without the header every response keeps its existing shape. With it: -
                The data quality routes, ``/v1/status/coverage`` and ``/v1/symbols`` answer the standard ``{success,
                data, meta}`` envelope. - Record times that are integer milliseconds by default become RFC 3339 UTC
                strings with millisecond precision, and the integer moves to a ``*_ms`` field: L4 resting-order
                ``timestamp`` (``timestamp_ms``), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood
                Chain liquidations and liquidation volume. Levels and trigger-levels ``snapshot_ts`` become RFC 3339
                with ``snapshot_ts_ms``. - Error bodies carry the contract ``error_code`` names: ``invalid_parameter``
                instead of ``invalid_query_params`` and ``invalid_path_params``, ``historical_depth_exceeded`` instead
                of ``history_window_exceeded``, and ``historical_range_exceeded`` instead of ``request_range_exceeded``;
                a malformed cursor that fails to parse answers 400 ``invalid_cursor`` instead of
                ``invalid_query_params``. With ``0xArchive-Version: 2026-10-01``, malformed cursors on trades,
                liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 ``invalid_cursor``.
                Without the header, the first six route families treat a malformed cursor as no cursor and return the
                first page; order flow answers 400 ``invalid_query_params``. Malformed trade time inputs answer 400
                ``invalid_time_range`` with the header and 400 ``invalid_query_params`` without it. The response echoes
                the selected version in its own ``0xArchive-Version`` header.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Exchange coverage

        Raises:
            ApiError: Authentication required: the API key is missing or invalid. Not found. ``not_found``: the resource
                id is unknown. ``unsupported_for_venue``: the venue does not offer this datatype (``available_on`` names
                where it is served). ``route_not_found``: no route matches the path. ``error`` is ``ErrorResponse |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_exchange_coverage(
                exchange, x_archive_version0=x_archive_version0, request_options=request_options
            ),
        )

    def get_incident(
        self,
        id_: str,
        *,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> V1DataQualityIncidentsResponseGetIncident:
        """Get a specific incident by ID. Without ``0xArchive-Version`` the body is the route's own object plus
        ``success`` and ``meta.request_id``; with ``0xArchive-Version: 2026-10-01`` it is the standard envelope with
        that object under ``data``.

        Args:
            id_: Incident ID
            x_archive_version0: Selects the 2026-10 response contract. Send ``2026-10-01``; any dated version on or
                after it selects the same shapes. Without the header every response keeps its existing shape. With it: -
                The data quality routes, ``/v1/status/coverage`` and ``/v1/symbols`` answer the standard ``{success,
                data, meta}`` envelope. - Record times that are integer milliseconds by default become RFC 3339 UTC
                strings with millisecond precision, and the integer moves to a ``*_ms`` field: L4 resting-order
                ``timestamp`` (``timestamp_ms``), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood
                Chain liquidations and liquidation volume. Levels and trigger-levels ``snapshot_ts`` become RFC 3339
                with ``snapshot_ts_ms``. - Error bodies carry the contract ``error_code`` names: ``invalid_parameter``
                instead of ``invalid_query_params`` and ``invalid_path_params``, ``historical_depth_exceeded`` instead
                of ``history_window_exceeded``, and ``historical_range_exceeded`` instead of ``request_range_exceeded``;
                a malformed cursor that fails to parse answers 400 ``invalid_cursor`` instead of
                ``invalid_query_params``. With ``0xArchive-Version: 2026-10-01``, malformed cursors on trades,
                liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 ``invalid_cursor``.
                Without the header, the first six route families treat a malformed cursor as no cursor and return the
                first page; order flow answers 400 ``invalid_query_params``. Malformed trade time inputs answer 400
                ``invalid_time_range`` with the header and 400 ``invalid_query_params`` without it. The response echoes
                the selected version in its own ``0xArchive-Version`` header.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Incident details

        Raises:
            ApiError: Authentication required: the API key is missing or invalid. Not found. ``not_found``: the resource
                id is unknown. ``unsupported_for_venue``: the venue does not offer this datatype (``available_on`` names
                where it is served). ``route_not_found``: no route matches the path. ``error`` is ``ErrorResponse |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_incident(
                id_, x_archive_version0=x_archive_version0, request_options=request_options
            ),
        )

    def get_latency_metrics(
        self,
        *,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> V1DataQualityLatencyResponse:
        """Get current latency metrics for supported venue families including WebSocket, REST API, and data freshness.
        Without ``0xArchive-Version`` the body is the route's own object plus ``success`` and ``meta.request_id``; with
        ``0xArchive-Version: 2026-10-01`` it is the standard envelope with that object under ``data``.

        Args:
            x_archive_version0: Selects the 2026-10 response contract. Send ``2026-10-01``; any dated version on or
                after it selects the same shapes. Without the header every response keeps its existing shape. With it: -
                The data quality routes, ``/v1/status/coverage`` and ``/v1/symbols`` answer the standard ``{success,
                data, meta}`` envelope. - Record times that are integer milliseconds by default become RFC 3339 UTC
                strings with millisecond precision, and the integer moves to a ``*_ms`` field: L4 resting-order
                ``timestamp`` (``timestamp_ms``), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood
                Chain liquidations and liquidation volume. Levels and trigger-levels ``snapshot_ts`` become RFC 3339
                with ``snapshot_ts_ms``. - Error bodies carry the contract ``error_code`` names: ``invalid_parameter``
                instead of ``invalid_query_params`` and ``invalid_path_params``, ``historical_depth_exceeded`` instead
                of ``history_window_exceeded``, and ``historical_range_exceeded`` instead of ``request_range_exceeded``;
                a malformed cursor that fails to parse answers 400 ``invalid_cursor`` instead of
                ``invalid_query_params``. With ``0xArchive-Version: 2026-10-01``, malformed cursors on trades,
                liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 ``invalid_cursor``.
                Without the header, the first six route families treat a malformed cursor as no cursor and return the
                first page; order flow answers 400 ``invalid_query_params``. Malformed trade time inputs answer 400
                ``invalid_time_range`` with the header and 400 ``invalid_query_params`` without it. The response echoes
                the selected version in its own ``0xArchive-Version`` header.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Latency metrics

        Raises:
            ApiError: Authentication required: the API key is missing or invalid. ``error`` is ``ErrorResponse |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_latency_metrics(
                x_archive_version0=x_archive_version0, request_options=request_options
            ),
        )

    def get_positions_freshness(
        self,
        *,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponsePositionsFreshnessArray:
        """Freshness of each account positions product: latest live and hourly snapshots, live age, and how far the
        change log is built and final. Lighter on Robinhood Chain is listed once its positions routes are public.

        Args:
            x_archive_version0: Selects the 2026-10 response contract. Send ``2026-10-01``; any dated version on or
                after it selects the same shapes. Without the header every response keeps its existing shape. With it: -
                The data quality routes, ``/v1/status/coverage`` and ``/v1/symbols`` answer the standard ``{success,
                data, meta}`` envelope. - Record times that are integer milliseconds by default become RFC 3339 UTC
                strings with millisecond precision, and the integer moves to a ``*_ms`` field: L4 resting-order
                ``timestamp`` (``timestamp_ms``), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood
                Chain liquidations and liquidation volume. Levels and trigger-levels ``snapshot_ts`` become RFC 3339
                with ``snapshot_ts_ms``. - Error bodies carry the contract ``error_code`` names: ``invalid_parameter``
                instead of ``invalid_query_params`` and ``invalid_path_params``, ``historical_depth_exceeded`` instead
                of ``history_window_exceeded``, and ``historical_range_exceeded`` instead of ``request_range_exceeded``;
                a malformed cursor that fails to parse answers 400 ``invalid_cursor`` instead of
                ``invalid_query_params``. With ``0xArchive-Version: 2026-10-01``, malformed cursors on trades,
                liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 ``invalid_cursor``.
                Without the header, the first six route families treat a malformed cursor as no cursor and return the
                first page; order flow answers 400 ``invalid_query_params``. Malformed trade time inputs answer 400
                ``invalid_time_range`` with the header and 400 ``invalid_query_params`` without it. The response echoes
                the selected version in its own ``0xArchive-Version`` header.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Positions freshness per product

        Raises:
            ApiError: Authentication required: the API key is missing or invalid. Rate limit, concurrency limit or
                monthly credits exceeded. See ``error_code``. Positions, pagination, or an as-of reconstruction are
                temporarily unavailable (``error_code`` ``positions_unavailable``, ``pagination_unavailable``, or
                ``reconstruction_unavailable``). Retry shortly. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.get_positions_freshness(
                x_archive_version0=x_archive_version0, request_options=request_options
            ),
        )

    def get_sla_metrics(
        self,
        *,
        year: int | None = None,
        month: int | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> V1DataQualitySlaResponse:
        """Get SLA compliance metrics for a specific month including uptime, completeness, and latency targets vs
        actuals. Without ``0xArchive-Version`` the body is the route's own object plus ``success`` and
        ``meta.request_id``; with ``0xArchive-Version: 2026-10-01`` it is the standard envelope with that object under
        ``data``.

        Args:
            year: Year (defaults to current year)
            month: Month 1-12 (defaults to current month)
            x_archive_version0: Selects the 2026-10 response contract. Send ``2026-10-01``; any dated version on or
                after it selects the same shapes. Without the header every response keeps its existing shape. With it: -
                The data quality routes, ``/v1/status/coverage`` and ``/v1/symbols`` answer the standard ``{success,
                data, meta}`` envelope. - Record times that are integer milliseconds by default become RFC 3339 UTC
                strings with millisecond precision, and the integer moves to a ``*_ms`` field: L4 resting-order
                ``timestamp`` (``timestamp_ms``), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood
                Chain liquidations and liquidation volume. Levels and trigger-levels ``snapshot_ts`` become RFC 3339
                with ``snapshot_ts_ms``. - Error bodies carry the contract ``error_code`` names: ``invalid_parameter``
                instead of ``invalid_query_params`` and ``invalid_path_params``, ``historical_depth_exceeded`` instead
                of ``history_window_exceeded``, and ``historical_range_exceeded`` instead of ``request_range_exceeded``;
                a malformed cursor that fails to parse answers 400 ``invalid_cursor`` instead of
                ``invalid_query_params``. With ``0xArchive-Version: 2026-10-01``, malformed cursors on trades,
                liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 ``invalid_cursor``.
                Without the header, the first six route families treat a malformed cursor as no cursor and return the
                first page; order flow answers 400 ``invalid_query_params``. Malformed trade time inputs answer 400
                ``invalid_time_range`` with the header and 400 ``invalid_query_params`` without it. The response echoes
                the selected version in its own ``0xArchive-Version`` header.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            SLA metrics

        Raises:
            ApiError: Authentication required: the API key is missing or invalid. ``error`` is ``ErrorResponse |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_sla_metrics(
                year=year, month=month, x_archive_version0=x_archive_version0, request_options=request_options
            ),
        )

    def get_symbol_coverage(
        self,
        exchange: ExchangeOrStr,
        symbol: str,
        *,
        from_: int | None = None,
        to: int | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> V1DataQualityCoverageResponseGetSymbolCoverage:
        """Get data coverage for a specific symbol on an exchange, including gap detection showing periods where data
        may be missing. Supports optional ``from``/``to`` query params (Unix ms) to bound the gap detection window
        (default: last 30 days). Returns empirical data cadence when sufficient data is available. Historical coverage
        uses hour-level granularity. Note: May take 30-60 seconds on first request (gap detection results are cached
        server-side for 1 hour). Without ``0xArchive-Version`` the body is the route's own object plus ``success`` and
        ``meta.request_id``; with ``0xArchive-Version: 2026-10-01`` it is the standard envelope with that object under
        ``data``.

        Args:
            exchange: Exchange name
            symbol: Symbol name (e.g., BTC, ETH)
            from_: Start of gap detection window (Unix milliseconds). Default: now - 30 days.
            to: End of gap detection window (Unix milliseconds). Default: now.
            x_archive_version0: Selects the 2026-10 response contract. Send ``2026-10-01``; any dated version on or
                after it selects the same shapes. Without the header every response keeps its existing shape. With it: -
                The data quality routes, ``/v1/status/coverage`` and ``/v1/symbols`` answer the standard ``{success,
                data, meta}`` envelope. - Record times that are integer milliseconds by default become RFC 3339 UTC
                strings with millisecond precision, and the integer moves to a ``*_ms`` field: L4 resting-order
                ``timestamp`` (``timestamp_ms``), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood
                Chain liquidations and liquidation volume. Levels and trigger-levels ``snapshot_ts`` become RFC 3339
                with ``snapshot_ts_ms``. - Error bodies carry the contract ``error_code`` names: ``invalid_parameter``
                instead of ``invalid_query_params`` and ``invalid_path_params``, ``historical_depth_exceeded`` instead
                of ``history_window_exceeded``, and ``historical_range_exceeded`` instead of ``request_range_exceeded``;
                a malformed cursor that fails to parse answers 400 ``invalid_cursor`` instead of
                ``invalid_query_params``. With ``0xArchive-Version: 2026-10-01``, malformed cursors on trades,
                liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 ``invalid_cursor``.
                Without the header, the first six route families treat a malformed cursor as no cursor and return the
                first page; order flow answers 400 ``invalid_query_params``. Malformed trade time inputs answer 400
                ``invalid_time_range`` with the header and 400 ``invalid_query_params`` without it. The response echoes
                the selected version in its own ``0xArchive-Version`` header.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Symbol coverage with gaps

        Raises:
            ApiError: Invalid request: a parameter, symbol, interval, cursor or time range failed validation. See
                ``error_code``. Authentication required: the API key is missing or invalid. Not found. ``not_found``:
                the resource id is unknown. ``unsupported_for_venue``: the venue does not offer this datatype
                (``available_on`` names where it is served). ``route_not_found``: no route matches the path. ``error``
                is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.get_symbol_coverage(
                exchange,
                symbol,
                from_=from_,
                to=to,
                x_archive_version0=x_archive_version0,
                request_options=request_options,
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
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> V1DataQualityIncidentsResponse:
        """List data quality incidents with filtering and pagination. Without ``0xArchive-Version`` the body is the
        route's own object plus ``success`` and ``meta.request_id``; with ``0xArchive-Version: 2026-10-01`` it is the
        standard envelope with that object under ``data``.

        Args:
            status: Filter by incident status
            exchange: Filter by exchange
            since: Only show incidents starting after this timestamp (Unix ms)
            limit: Maximum results per page (default: 20, max: 100)
            offset: Pagination offset
            x_archive_version0: Selects the 2026-10 response contract. Send ``2026-10-01``; any dated version on or
                after it selects the same shapes. Without the header every response keeps its existing shape. With it: -
                The data quality routes, ``/v1/status/coverage`` and ``/v1/symbols`` answer the standard ``{success,
                data, meta}`` envelope. - Record times that are integer milliseconds by default become RFC 3339 UTC
                strings with millisecond precision, and the integer moves to a ``*_ms`` field: L4 resting-order
                ``timestamp`` (``timestamp_ms``), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood
                Chain liquidations and liquidation volume. Levels and trigger-levels ``snapshot_ts`` become RFC 3339
                with ``snapshot_ts_ms``. - Error bodies carry the contract ``error_code`` names: ``invalid_parameter``
                instead of ``invalid_query_params`` and ``invalid_path_params``, ``historical_depth_exceeded`` instead
                of ``history_window_exceeded``, and ``historical_range_exceeded`` instead of ``request_range_exceeded``;
                a malformed cursor that fails to parse answers 400 ``invalid_cursor`` instead of
                ``invalid_query_params``. With ``0xArchive-Version: 2026-10-01``, malformed cursors on trades,
                liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 ``invalid_cursor``.
                Without the header, the first six route families treat a malformed cursor as no cursor and return the
                first page; order flow answers 400 ``invalid_query_params``. Malformed trade time inputs answer 400
                ``invalid_time_range`` with the header and 400 ``invalid_query_params`` without it. The response echoes
                the selected version in its own ``0xArchive-Version`` header.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of incidents

        Raises:
            ApiError: Authentication required: the API key is missing or invalid. ``error`` is ``ErrorResponse |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_incidents(
                status=status,
                exchange=exchange,
                since=since,
                limit=limit,
                offset=offset,
                x_archive_version0=x_archive_version0,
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
        self,
        *,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> V1DataQualityCoverageResponse:
        """Get data coverage summary for supported venue families, including earliest/latest data, record counts, and
        completeness. Note: May take 30-60 seconds on first request (results are cached server-side for 5 minutes).
        Without ``0xArchive-Version`` the body is the route's own object plus ``success`` and ``meta.request_id``; with
        ``0xArchive-Version: 2026-10-01`` it is the standard envelope with that object under ``data``.

        Args:
            x_archive_version0: Selects the 2026-10 response contract. Send ``2026-10-01``; any dated version on or
                after it selects the same shapes. Without the header every response keeps its existing shape. With it: -
                The data quality routes, ``/v1/status/coverage`` and ``/v1/symbols`` answer the standard ``{success,
                data, meta}`` envelope. - Record times that are integer milliseconds by default become RFC 3339 UTC
                strings with millisecond precision, and the integer moves to a ``*_ms`` field: L4 resting-order
                ``timestamp`` (``timestamp_ms``), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood
                Chain liquidations and liquidation volume. Levels and trigger-levels ``snapshot_ts`` become RFC 3339
                with ``snapshot_ts_ms``. - Error bodies carry the contract ``error_code`` names: ``invalid_parameter``
                instead of ``invalid_query_params`` and ``invalid_path_params``, ``historical_depth_exceeded`` instead
                of ``history_window_exceeded``, and ``historical_range_exceeded`` instead of ``request_range_exceeded``;
                a malformed cursor that fails to parse answers 400 ``invalid_cursor`` instead of
                ``invalid_query_params``. With ``0xArchive-Version: 2026-10-01``, malformed cursors on trades,
                liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 ``invalid_cursor``.
                Without the header, the first six route families treat a malformed cursor as no cursor and return the
                first page; order flow answers 400 ``invalid_query_params``. Malformed trade time inputs answer 400
                ``invalid_time_range`` with the header and 400 ``invalid_query_params`` without it. The response echoes
                the selected version in its own ``0xArchive-Version`` header.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Coverage summary

        Raises:
            ApiError: Authentication required: the API key is missing or invalid. ``error`` is ``ErrorResponse |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_data_quality_coverage(
                x_archive_version0=x_archive_version0, request_options=request_options
            ),
        )

    async def get_data_quality_status(
        self,
        *,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> V1DataQualityStatusResponse:
        """Get overall system health status including per-exchange and per-data-type status. Without
        ``0xArchive-Version`` the body is the route's own object plus ``success`` and ``meta.request_id``; with
        ``0xArchive-Version: 2026-10-01`` it is the standard envelope with that object under ``data``.

        Args:
            x_archive_version0: Selects the 2026-10 response contract. Send ``2026-10-01``; any dated version on or
                after it selects the same shapes. Without the header every response keeps its existing shape. With it: -
                The data quality routes, ``/v1/status/coverage`` and ``/v1/symbols`` answer the standard ``{success,
                data, meta}`` envelope. - Record times that are integer milliseconds by default become RFC 3339 UTC
                strings with millisecond precision, and the integer moves to a ``*_ms`` field: L4 resting-order
                ``timestamp`` (``timestamp_ms``), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood
                Chain liquidations and liquidation volume. Levels and trigger-levels ``snapshot_ts`` become RFC 3339
                with ``snapshot_ts_ms``. - Error bodies carry the contract ``error_code`` names: ``invalid_parameter``
                instead of ``invalid_query_params`` and ``invalid_path_params``, ``historical_depth_exceeded`` instead
                of ``history_window_exceeded``, and ``historical_range_exceeded`` instead of ``request_range_exceeded``;
                a malformed cursor that fails to parse answers 400 ``invalid_cursor`` instead of
                ``invalid_query_params``. With ``0xArchive-Version: 2026-10-01``, malformed cursors on trades,
                liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 ``invalid_cursor``.
                Without the header, the first six route families treat a malformed cursor as no cursor and return the
                first page; order flow answers 400 ``invalid_query_params``. Malformed trade time inputs answer 400
                ``invalid_time_range`` with the header and 400 ``invalid_query_params`` without it. The response echoes
                the selected version in its own ``0xArchive-Version`` header.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            System status

        Raises:
            ApiError: Authentication required: the API key is missing or invalid. ``error`` is ``ErrorResponse |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_data_quality_status(
                x_archive_version0=x_archive_version0, request_options=request_options
            ),
        )

    async def get_exchange_coverage(
        self,
        exchange: ExchangeOrStr,
        *,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> V1DataQualityCoverageResponseGetExchangeCoverage:
        """Get data coverage for a specific exchange. Note: May take 30-60 seconds on first request (results are cached
        server-side for 5 minutes). Without ``0xArchive-Version`` the body is the route's own object plus ``success``
        and ``meta.request_id``; with ``0xArchive-Version: 2026-10-01`` it is the standard envelope with that object
        under ``data``.

        Args:
            exchange: Exchange name
            x_archive_version0: Selects the 2026-10 response contract. Send ``2026-10-01``; any dated version on or
                after it selects the same shapes. Without the header every response keeps its existing shape. With it: -
                The data quality routes, ``/v1/status/coverage`` and ``/v1/symbols`` answer the standard ``{success,
                data, meta}`` envelope. - Record times that are integer milliseconds by default become RFC 3339 UTC
                strings with millisecond precision, and the integer moves to a ``*_ms`` field: L4 resting-order
                ``timestamp`` (``timestamp_ms``), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood
                Chain liquidations and liquidation volume. Levels and trigger-levels ``snapshot_ts`` become RFC 3339
                with ``snapshot_ts_ms``. - Error bodies carry the contract ``error_code`` names: ``invalid_parameter``
                instead of ``invalid_query_params`` and ``invalid_path_params``, ``historical_depth_exceeded`` instead
                of ``history_window_exceeded``, and ``historical_range_exceeded`` instead of ``request_range_exceeded``;
                a malformed cursor that fails to parse answers 400 ``invalid_cursor`` instead of
                ``invalid_query_params``. With ``0xArchive-Version: 2026-10-01``, malformed cursors on trades,
                liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 ``invalid_cursor``.
                Without the header, the first six route families treat a malformed cursor as no cursor and return the
                first page; order flow answers 400 ``invalid_query_params``. Malformed trade time inputs answer 400
                ``invalid_time_range`` with the header and 400 ``invalid_query_params`` without it. The response echoes
                the selected version in its own ``0xArchive-Version`` header.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Exchange coverage

        Raises:
            ApiError: Authentication required: the API key is missing or invalid. Not found. ``not_found``: the resource
                id is unknown. ``unsupported_for_venue``: the venue does not offer this datatype (``available_on`` names
                where it is served). ``route_not_found``: no route matches the path. ``error`` is ``ErrorResponse |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_exchange_coverage(
                exchange, x_archive_version0=x_archive_version0, request_options=request_options
            ),
        )

    async def get_incident(
        self,
        id_: str,
        *,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> V1DataQualityIncidentsResponseGetIncident:
        """Get a specific incident by ID. Without ``0xArchive-Version`` the body is the route's own object plus
        ``success`` and ``meta.request_id``; with ``0xArchive-Version: 2026-10-01`` it is the standard envelope with
        that object under ``data``.

        Args:
            id_: Incident ID
            x_archive_version0: Selects the 2026-10 response contract. Send ``2026-10-01``; any dated version on or
                after it selects the same shapes. Without the header every response keeps its existing shape. With it: -
                The data quality routes, ``/v1/status/coverage`` and ``/v1/symbols`` answer the standard ``{success,
                data, meta}`` envelope. - Record times that are integer milliseconds by default become RFC 3339 UTC
                strings with millisecond precision, and the integer moves to a ``*_ms`` field: L4 resting-order
                ``timestamp`` (``timestamp_ms``), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood
                Chain liquidations and liquidation volume. Levels and trigger-levels ``snapshot_ts`` become RFC 3339
                with ``snapshot_ts_ms``. - Error bodies carry the contract ``error_code`` names: ``invalid_parameter``
                instead of ``invalid_query_params`` and ``invalid_path_params``, ``historical_depth_exceeded`` instead
                of ``history_window_exceeded``, and ``historical_range_exceeded`` instead of ``request_range_exceeded``;
                a malformed cursor that fails to parse answers 400 ``invalid_cursor`` instead of
                ``invalid_query_params``. With ``0xArchive-Version: 2026-10-01``, malformed cursors on trades,
                liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 ``invalid_cursor``.
                Without the header, the first six route families treat a malformed cursor as no cursor and return the
                first page; order flow answers 400 ``invalid_query_params``. Malformed trade time inputs answer 400
                ``invalid_time_range`` with the header and 400 ``invalid_query_params`` without it. The response echoes
                the selected version in its own ``0xArchive-Version`` header.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Incident details

        Raises:
            ApiError: Authentication required: the API key is missing or invalid. Not found. ``not_found``: the resource
                id is unknown. ``unsupported_for_venue``: the venue does not offer this datatype (``available_on`` names
                where it is served). ``route_not_found``: no route matches the path. ``error`` is ``ErrorResponse |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_incident(
                id_, x_archive_version0=x_archive_version0, request_options=request_options
            ),
        )

    async def get_latency_metrics(
        self,
        *,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> V1DataQualityLatencyResponse:
        """Get current latency metrics for supported venue families including WebSocket, REST API, and data freshness.
        Without ``0xArchive-Version`` the body is the route's own object plus ``success`` and ``meta.request_id``; with
        ``0xArchive-Version: 2026-10-01`` it is the standard envelope with that object under ``data``.

        Args:
            x_archive_version0: Selects the 2026-10 response contract. Send ``2026-10-01``; any dated version on or
                after it selects the same shapes. Without the header every response keeps its existing shape. With it: -
                The data quality routes, ``/v1/status/coverage`` and ``/v1/symbols`` answer the standard ``{success,
                data, meta}`` envelope. - Record times that are integer milliseconds by default become RFC 3339 UTC
                strings with millisecond precision, and the integer moves to a ``*_ms`` field: L4 resting-order
                ``timestamp`` (``timestamp_ms``), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood
                Chain liquidations and liquidation volume. Levels and trigger-levels ``snapshot_ts`` become RFC 3339
                with ``snapshot_ts_ms``. - Error bodies carry the contract ``error_code`` names: ``invalid_parameter``
                instead of ``invalid_query_params`` and ``invalid_path_params``, ``historical_depth_exceeded`` instead
                of ``history_window_exceeded``, and ``historical_range_exceeded`` instead of ``request_range_exceeded``;
                a malformed cursor that fails to parse answers 400 ``invalid_cursor`` instead of
                ``invalid_query_params``. With ``0xArchive-Version: 2026-10-01``, malformed cursors on trades,
                liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 ``invalid_cursor``.
                Without the header, the first six route families treat a malformed cursor as no cursor and return the
                first page; order flow answers 400 ``invalid_query_params``. Malformed trade time inputs answer 400
                ``invalid_time_range`` with the header and 400 ``invalid_query_params`` without it. The response echoes
                the selected version in its own ``0xArchive-Version`` header.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Latency metrics

        Raises:
            ApiError: Authentication required: the API key is missing or invalid. ``error`` is ``ErrorResponse |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_latency_metrics(
                x_archive_version0=x_archive_version0, request_options=request_options
            ),
        )

    async def get_positions_freshness(
        self,
        *,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponsePositionsFreshnessArray:
        """Freshness of each account positions product: latest live and hourly snapshots, live age, and how far the
        change log is built and final. Lighter on Robinhood Chain is listed once its positions routes are public.

        Args:
            x_archive_version0: Selects the 2026-10 response contract. Send ``2026-10-01``; any dated version on or
                after it selects the same shapes. Without the header every response keeps its existing shape. With it: -
                The data quality routes, ``/v1/status/coverage`` and ``/v1/symbols`` answer the standard ``{success,
                data, meta}`` envelope. - Record times that are integer milliseconds by default become RFC 3339 UTC
                strings with millisecond precision, and the integer moves to a ``*_ms`` field: L4 resting-order
                ``timestamp`` (``timestamp_ms``), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood
                Chain liquidations and liquidation volume. Levels and trigger-levels ``snapshot_ts`` become RFC 3339
                with ``snapshot_ts_ms``. - Error bodies carry the contract ``error_code`` names: ``invalid_parameter``
                instead of ``invalid_query_params`` and ``invalid_path_params``, ``historical_depth_exceeded`` instead
                of ``history_window_exceeded``, and ``historical_range_exceeded`` instead of ``request_range_exceeded``;
                a malformed cursor that fails to parse answers 400 ``invalid_cursor`` instead of
                ``invalid_query_params``. With ``0xArchive-Version: 2026-10-01``, malformed cursors on trades,
                liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 ``invalid_cursor``.
                Without the header, the first six route families treat a malformed cursor as no cursor and return the
                first page; order flow answers 400 ``invalid_query_params``. Malformed trade time inputs answer 400
                ``invalid_time_range`` with the header and 400 ``invalid_query_params`` without it. The response echoes
                the selected version in its own ``0xArchive-Version`` header.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Positions freshness per product

        Raises:
            ApiError: Authentication required: the API key is missing or invalid. Rate limit, concurrency limit or
                monthly credits exceeded. See ``error_code``. Positions, pagination, or an as-of reconstruction are
                temporarily unavailable (``error_code`` ``positions_unavailable``, ``pagination_unavailable``, or
                ``reconstruction_unavailable``). Retry shortly. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_positions_freshness(
                x_archive_version0=x_archive_version0, request_options=request_options
            ),
        )

    async def get_sla_metrics(
        self,
        *,
        year: int | None = None,
        month: int | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> V1DataQualitySlaResponse:
        """Get SLA compliance metrics for a specific month including uptime, completeness, and latency targets vs
        actuals. Without ``0xArchive-Version`` the body is the route's own object plus ``success`` and
        ``meta.request_id``; with ``0xArchive-Version: 2026-10-01`` it is the standard envelope with that object under
        ``data``.

        Args:
            year: Year (defaults to current year)
            month: Month 1-12 (defaults to current month)
            x_archive_version0: Selects the 2026-10 response contract. Send ``2026-10-01``; any dated version on or
                after it selects the same shapes. Without the header every response keeps its existing shape. With it: -
                The data quality routes, ``/v1/status/coverage`` and ``/v1/symbols`` answer the standard ``{success,
                data, meta}`` envelope. - Record times that are integer milliseconds by default become RFC 3339 UTC
                strings with millisecond precision, and the integer moves to a ``*_ms`` field: L4 resting-order
                ``timestamp`` (``timestamp_ms``), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood
                Chain liquidations and liquidation volume. Levels and trigger-levels ``snapshot_ts`` become RFC 3339
                with ``snapshot_ts_ms``. - Error bodies carry the contract ``error_code`` names: ``invalid_parameter``
                instead of ``invalid_query_params`` and ``invalid_path_params``, ``historical_depth_exceeded`` instead
                of ``history_window_exceeded``, and ``historical_range_exceeded`` instead of ``request_range_exceeded``;
                a malformed cursor that fails to parse answers 400 ``invalid_cursor`` instead of
                ``invalid_query_params``. With ``0xArchive-Version: 2026-10-01``, malformed cursors on trades,
                liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 ``invalid_cursor``.
                Without the header, the first six route families treat a malformed cursor as no cursor and return the
                first page; order flow answers 400 ``invalid_query_params``. Malformed trade time inputs answer 400
                ``invalid_time_range`` with the header and 400 ``invalid_query_params`` without it. The response echoes
                the selected version in its own ``0xArchive-Version`` header.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            SLA metrics

        Raises:
            ApiError: Authentication required: the API key is missing or invalid. ``error`` is ``ErrorResponse |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_sla_metrics(
                year=year, month=month, x_archive_version0=x_archive_version0, request_options=request_options
            ),
        )

    async def get_symbol_coverage(
        self,
        exchange: ExchangeOrStr,
        symbol: str,
        *,
        from_: int | None = None,
        to: int | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> V1DataQualityCoverageResponseGetSymbolCoverage:
        """Get data coverage for a specific symbol on an exchange, including gap detection showing periods where data
        may be missing. Supports optional ``from``/``to`` query params (Unix ms) to bound the gap detection window
        (default: last 30 days). Returns empirical data cadence when sufficient data is available. Historical coverage
        uses hour-level granularity. Note: May take 30-60 seconds on first request (gap detection results are cached
        server-side for 1 hour). Without ``0xArchive-Version`` the body is the route's own object plus ``success`` and
        ``meta.request_id``; with ``0xArchive-Version: 2026-10-01`` it is the standard envelope with that object under
        ``data``.

        Args:
            exchange: Exchange name
            symbol: Symbol name (e.g., BTC, ETH)
            from_: Start of gap detection window (Unix milliseconds). Default: now - 30 days.
            to: End of gap detection window (Unix milliseconds). Default: now.
            x_archive_version0: Selects the 2026-10 response contract. Send ``2026-10-01``; any dated version on or
                after it selects the same shapes. Without the header every response keeps its existing shape. With it: -
                The data quality routes, ``/v1/status/coverage`` and ``/v1/symbols`` answer the standard ``{success,
                data, meta}`` envelope. - Record times that are integer milliseconds by default become RFC 3339 UTC
                strings with millisecond precision, and the integer moves to a ``*_ms`` field: L4 resting-order
                ``timestamp`` (``timestamp_ms``), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood
                Chain liquidations and liquidation volume. Levels and trigger-levels ``snapshot_ts`` become RFC 3339
                with ``snapshot_ts_ms``. - Error bodies carry the contract ``error_code`` names: ``invalid_parameter``
                instead of ``invalid_query_params`` and ``invalid_path_params``, ``historical_depth_exceeded`` instead
                of ``history_window_exceeded``, and ``historical_range_exceeded`` instead of ``request_range_exceeded``;
                a malformed cursor that fails to parse answers 400 ``invalid_cursor`` instead of
                ``invalid_query_params``. With ``0xArchive-Version: 2026-10-01``, malformed cursors on trades,
                liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 ``invalid_cursor``.
                Without the header, the first six route families treat a malformed cursor as no cursor and return the
                first page; order flow answers 400 ``invalid_query_params``. Malformed trade time inputs answer 400
                ``invalid_time_range`` with the header and 400 ``invalid_query_params`` without it. The response echoes
                the selected version in its own ``0xArchive-Version`` header.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Symbol coverage with gaps

        Raises:
            ApiError: Invalid request: a parameter, symbol, interval, cursor or time range failed validation. See
                ``error_code``. Authentication required: the API key is missing or invalid. Not found. ``not_found``:
                the resource id is unknown. ``unsupported_for_venue``: the venue does not offer this datatype
                (``available_on`` names where it is served). ``route_not_found``: no route matches the path. ``error``
                is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_symbol_coverage(
                exchange,
                symbol,
                from_=from_,
                to=to,
                x_archive_version0=x_archive_version0,
                request_options=request_options,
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
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> V1DataQualityIncidentsResponse:
        """List data quality incidents with filtering and pagination. Without ``0xArchive-Version`` the body is the
        route's own object plus ``success`` and ``meta.request_id``; with ``0xArchive-Version: 2026-10-01`` it is the
        standard envelope with that object under ``data``.

        Args:
            status: Filter by incident status
            exchange: Filter by exchange
            since: Only show incidents starting after this timestamp (Unix ms)
            limit: Maximum results per page (default: 20, max: 100)
            offset: Pagination offset
            x_archive_version0: Selects the 2026-10 response contract. Send ``2026-10-01``; any dated version on or
                after it selects the same shapes. Without the header every response keeps its existing shape. With it: -
                The data quality routes, ``/v1/status/coverage`` and ``/v1/symbols`` answer the standard ``{success,
                data, meta}`` envelope. - Record times that are integer milliseconds by default become RFC 3339 UTC
                strings with millisecond precision, and the integer moves to a ``*_ms`` field: L4 resting-order
                ``timestamp`` (``timestamp_ms``), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood
                Chain liquidations and liquidation volume. Levels and trigger-levels ``snapshot_ts`` become RFC 3339
                with ``snapshot_ts_ms``. - Error bodies carry the contract ``error_code`` names: ``invalid_parameter``
                instead of ``invalid_query_params`` and ``invalid_path_params``, ``historical_depth_exceeded`` instead
                of ``history_window_exceeded``, and ``historical_range_exceeded`` instead of ``request_range_exceeded``;
                a malformed cursor that fails to parse answers 400 ``invalid_cursor`` instead of
                ``invalid_query_params``. With ``0xArchive-Version: 2026-10-01``, malformed cursors on trades,
                liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 ``invalid_cursor``.
                Without the header, the first six route families treat a malformed cursor as no cursor and return the
                first page; order flow answers 400 ``invalid_query_params``. Malformed trade time inputs answer 400
                ``invalid_time_range`` with the header and 400 ``invalid_query_params`` without it. The response echoes
                the selected version in its own ``0xArchive-Version`` header.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of incidents

        Raises:
            ApiError: Authentication required: the API key is missing or invalid. ``error`` is ``ErrorResponse |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_incidents(
                status=status,
                exchange=exchange,
                since=since,
                limit=limit,
                offset=offset,
                x_archive_version0=x_archive_version0,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncDataQualityWithRawResponse:
        return self._with_raw_response


class DataQualityWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_data_quality_coverage(
        self,
        *,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[V1DataQualityCoverageResponse, GetDataQualityCoverageErrorBody]:
        """Get data coverage summary for supported venue families, including earliest/latest data, record counts, and
        completeness. Note: May take 30-60 seconds on first request (results are cached server-side for 5 minutes).
        Without ``0xArchive-Version`` the body is the route's own object plus ``success`` and ``meta.request_id``; with
        ``0xArchive-Version: 2026-10-01`` it is the standard envelope with that object under ``data``.

        Args:
            x_archive_version0: Selects the 2026-10 response contract. Send ``2026-10-01``; any dated version on or
                after it selects the same shapes. Without the header every response keeps its existing shape. With it: -
                The data quality routes, ``/v1/status/coverage`` and ``/v1/symbols`` answer the standard ``{success,
                data, meta}`` envelope. - Record times that are integer milliseconds by default become RFC 3339 UTC
                strings with millisecond precision, and the integer moves to a ``*_ms`` field: L4 resting-order
                ``timestamp`` (``timestamp_ms``), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood
                Chain liquidations and liquidation volume. Levels and trigger-levels ``snapshot_ts`` become RFC 3339
                with ``snapshot_ts_ms``. - Error bodies carry the contract ``error_code`` names: ``invalid_parameter``
                instead of ``invalid_query_params`` and ``invalid_path_params``, ``historical_depth_exceeded`` instead
                of ``history_window_exceeded``, and ``historical_range_exceeded`` instead of ``request_range_exceeded``;
                a malformed cursor that fails to parse answers 400 ``invalid_cursor`` instead of
                ``invalid_query_params``. With ``0xArchive-Version: 2026-10-01``, malformed cursors on trades,
                liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 ``invalid_cursor``.
                Without the header, the first six route families treat a malformed cursor as no cursor and return the
                first page; order flow answers 400 ``invalid_query_params``. Malformed trade time inputs answer 400
                ``invalid_time_range`` with the header and 400 ``invalid_query_params`` without it. The response echoes
                the selected version in its own ``0xArchive-Version`` header.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/data-quality/coverage"),
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[V1DataQualityCoverageResponse],
            error_mapper=get_data_quality_coverage_error_mapper,
            request_options=request_options,
        )

    def get_data_quality_status(
        self,
        *,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[V1DataQualityStatusResponse, GetDataQualityStatusErrorBody]:
        """Get overall system health status including per-exchange and per-data-type status. Without
        ``0xArchive-Version`` the body is the route's own object plus ``success`` and ``meta.request_id``; with
        ``0xArchive-Version: 2026-10-01`` it is the standard envelope with that object under ``data``.

        Args:
            x_archive_version0: Selects the 2026-10 response contract. Send ``2026-10-01``; any dated version on or
                after it selects the same shapes. Without the header every response keeps its existing shape. With it: -
                The data quality routes, ``/v1/status/coverage`` and ``/v1/symbols`` answer the standard ``{success,
                data, meta}`` envelope. - Record times that are integer milliseconds by default become RFC 3339 UTC
                strings with millisecond precision, and the integer moves to a ``*_ms`` field: L4 resting-order
                ``timestamp`` (``timestamp_ms``), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood
                Chain liquidations and liquidation volume. Levels and trigger-levels ``snapshot_ts`` become RFC 3339
                with ``snapshot_ts_ms``. - Error bodies carry the contract ``error_code`` names: ``invalid_parameter``
                instead of ``invalid_query_params`` and ``invalid_path_params``, ``historical_depth_exceeded`` instead
                of ``history_window_exceeded``, and ``historical_range_exceeded`` instead of ``request_range_exceeded``;
                a malformed cursor that fails to parse answers 400 ``invalid_cursor`` instead of
                ``invalid_query_params``. With ``0xArchive-Version: 2026-10-01``, malformed cursors on trades,
                liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 ``invalid_cursor``.
                Without the header, the first six route families treat a malformed cursor as no cursor and return the
                first page; order flow answers 400 ``invalid_query_params``. Malformed trade time inputs answer 400
                ``invalid_time_range`` with the header and 400 ``invalid_query_params`` without it. The response echoes
                the selected version in its own ``0xArchive-Version`` header.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/data-quality/status"),
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[V1DataQualityStatusResponse],
            error_mapper=get_data_quality_status_error_mapper,
            request_options=request_options,
        )

    def get_exchange_coverage(
        self,
        exchange: ExchangeOrStr,
        *,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[V1DataQualityCoverageResponseGetExchangeCoverage, GetExchangeCoverageErrorBody]:
        """Get data coverage for a specific exchange. Note: May take 30-60 seconds on first request (results are cached
        server-side for 5 minutes). Without ``0xArchive-Version`` the body is the route's own object plus ``success``
        and ``meta.request_id``; with ``0xArchive-Version: 2026-10-01`` it is the standard envelope with that object
        under ``data``.

        Args:
            exchange: Exchange name
            x_archive_version0: Selects the 2026-10 response contract. Send ``2026-10-01``; any dated version on or
                after it selects the same shapes. Without the header every response keeps its existing shape. With it: -
                The data quality routes, ``/v1/status/coverage`` and ``/v1/symbols`` answer the standard ``{success,
                data, meta}`` envelope. - Record times that are integer milliseconds by default become RFC 3339 UTC
                strings with millisecond precision, and the integer moves to a ``*_ms`` field: L4 resting-order
                ``timestamp`` (``timestamp_ms``), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood
                Chain liquidations and liquidation volume. Levels and trigger-levels ``snapshot_ts`` become RFC 3339
                with ``snapshot_ts_ms``. - Error bodies carry the contract ``error_code`` names: ``invalid_parameter``
                instead of ``invalid_query_params`` and ``invalid_path_params``, ``historical_depth_exceeded`` instead
                of ``history_window_exceeded``, and ``historical_range_exceeded`` instead of ``request_range_exceeded``;
                a malformed cursor that fails to parse answers 400 ``invalid_cursor`` instead of
                ``invalid_query_params``. With ``0xArchive-Version: 2026-10-01``, malformed cursors on trades,
                liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 ``invalid_cursor``.
                Without the header, the first six route families treat a malformed cursor as no cursor and return the
                first page; order flow answers 400 ``invalid_query_params``. Malformed trade time inputs answer 400
                ``invalid_time_range`` with the header and 400 ``invalid_query_params`` without it. The response echoes
                the selected version in its own ``0xArchive-Version`` header.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/data-quality/coverage/{exchange}"),
            path_params=[param[ExchangeOrStr]("exchange", exchange)],
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[V1DataQualityCoverageResponseGetExchangeCoverage],
            error_mapper=get_exchange_coverage_error_mapper,
            request_options=request_options,
        )

    def get_incident(
        self,
        id_: str,
        *,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[V1DataQualityIncidentsResponseGetIncident, GetIncidentErrorBody]:
        """Get a specific incident by ID. Without ``0xArchive-Version`` the body is the route's own object plus
        ``success`` and ``meta.request_id``; with ``0xArchive-Version: 2026-10-01`` it is the standard envelope with
        that object under ``data``.

        Args:
            id_: Incident ID
            x_archive_version0: Selects the 2026-10 response contract. Send ``2026-10-01``; any dated version on or
                after it selects the same shapes. Without the header every response keeps its existing shape. With it: -
                The data quality routes, ``/v1/status/coverage`` and ``/v1/symbols`` answer the standard ``{success,
                data, meta}`` envelope. - Record times that are integer milliseconds by default become RFC 3339 UTC
                strings with millisecond precision, and the integer moves to a ``*_ms`` field: L4 resting-order
                ``timestamp`` (``timestamp_ms``), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood
                Chain liquidations and liquidation volume. Levels and trigger-levels ``snapshot_ts`` become RFC 3339
                with ``snapshot_ts_ms``. - Error bodies carry the contract ``error_code`` names: ``invalid_parameter``
                instead of ``invalid_query_params`` and ``invalid_path_params``, ``historical_depth_exceeded`` instead
                of ``history_window_exceeded``, and ``historical_range_exceeded`` instead of ``request_range_exceeded``;
                a malformed cursor that fails to parse answers 400 ``invalid_cursor`` instead of
                ``invalid_query_params``. With ``0xArchive-Version: 2026-10-01``, malformed cursors on trades,
                liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 ``invalid_cursor``.
                Without the header, the first six route families treat a malformed cursor as no cursor and return the
                first page; order flow answers 400 ``invalid_query_params``. Malformed trade time inputs answer 400
                ``invalid_time_range`` with the header and 400 ``invalid_query_params`` without it. The response echoes
                the selected version in its own ``0xArchive-Version`` header.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/data-quality/incidents/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[V1DataQualityIncidentsResponseGetIncident],
            error_mapper=get_incident_error_mapper,
            request_options=request_options,
        )

    def get_latency_metrics(
        self,
        *,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[V1DataQualityLatencyResponse, GetLatencyMetricsErrorBody]:
        """Get current latency metrics for supported venue families including WebSocket, REST API, and data freshness.
        Without ``0xArchive-Version`` the body is the route's own object plus ``success`` and ``meta.request_id``; with
        ``0xArchive-Version: 2026-10-01`` it is the standard envelope with that object under ``data``.

        Args:
            x_archive_version0: Selects the 2026-10 response contract. Send ``2026-10-01``; any dated version on or
                after it selects the same shapes. Without the header every response keeps its existing shape. With it: -
                The data quality routes, ``/v1/status/coverage`` and ``/v1/symbols`` answer the standard ``{success,
                data, meta}`` envelope. - Record times that are integer milliseconds by default become RFC 3339 UTC
                strings with millisecond precision, and the integer moves to a ``*_ms`` field: L4 resting-order
                ``timestamp`` (``timestamp_ms``), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood
                Chain liquidations and liquidation volume. Levels and trigger-levels ``snapshot_ts`` become RFC 3339
                with ``snapshot_ts_ms``. - Error bodies carry the contract ``error_code`` names: ``invalid_parameter``
                instead of ``invalid_query_params`` and ``invalid_path_params``, ``historical_depth_exceeded`` instead
                of ``history_window_exceeded``, and ``historical_range_exceeded`` instead of ``request_range_exceeded``;
                a malformed cursor that fails to parse answers 400 ``invalid_cursor`` instead of
                ``invalid_query_params``. With ``0xArchive-Version: 2026-10-01``, malformed cursors on trades,
                liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 ``invalid_cursor``.
                Without the header, the first six route families treat a malformed cursor as no cursor and return the
                first page; order flow answers 400 ``invalid_query_params``. Malformed trade time inputs answer 400
                ``invalid_time_range`` with the header and 400 ``invalid_query_params`` without it. The response echoes
                the selected version in its own ``0xArchive-Version`` header.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/data-quality/latency"),
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[V1DataQualityLatencyResponse],
            error_mapper=get_latency_metrics_error_mapper,
            request_options=request_options,
        )

    def get_positions_freshness(
        self,
        *,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponsePositionsFreshnessArray, GetPositionsFreshnessErrorBody]:
        """Freshness of each account positions product: latest live and hourly snapshots, live age, and how far the
        change log is built and final. Lighter on Robinhood Chain is listed once its positions routes are public.

        Args:
            x_archive_version0: Selects the 2026-10 response contract. Send ``2026-10-01``; any dated version on or
                after it selects the same shapes. Without the header every response keeps its existing shape. With it: -
                The data quality routes, ``/v1/status/coverage`` and ``/v1/symbols`` answer the standard ``{success,
                data, meta}`` envelope. - Record times that are integer milliseconds by default become RFC 3339 UTC
                strings with millisecond precision, and the integer moves to a ``*_ms`` field: L4 resting-order
                ``timestamp`` (``timestamp_ms``), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood
                Chain liquidations and liquidation volume. Levels and trigger-levels ``snapshot_ts`` become RFC 3339
                with ``snapshot_ts_ms``. - Error bodies carry the contract ``error_code`` names: ``invalid_parameter``
                instead of ``invalid_query_params`` and ``invalid_path_params``, ``historical_depth_exceeded`` instead
                of ``history_window_exceeded``, and ``historical_range_exceeded`` instead of ``request_range_exceeded``;
                a malformed cursor that fails to parse answers 400 ``invalid_cursor`` instead of
                ``invalid_query_params``. With ``0xArchive-Version: 2026-10-01``, malformed cursors on trades,
                liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 ``invalid_cursor``.
                Without the header, the first six route families treat a malformed cursor as no cursor and return the
                first page; order flow answers 400 ``invalid_query_params``. Malformed trade time inputs answer 400
                ``invalid_time_range`` with the header and 400 ``invalid_query_params`` without it. The response echoes
                the selected version in its own ``0xArchive-Version`` header.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/data-quality/positions"),
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponsePositionsFreshnessArray],
            error_mapper=get_positions_freshness_error_mapper,
            request_options=request_options,
        )

    def get_sla_metrics(
        self,
        *,
        year: int | None = None,
        month: int | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[V1DataQualitySlaResponse, GetSlaMetricsErrorBody]:
        """Get SLA compliance metrics for a specific month including uptime, completeness, and latency targets vs
        actuals. Without ``0xArchive-Version`` the body is the route's own object plus ``success`` and
        ``meta.request_id``; with ``0xArchive-Version: 2026-10-01`` it is the standard envelope with that object under
        ``data``.

        Args:
            year: Year (defaults to current year)
            month: Month 1-12 (defaults to current month)
            x_archive_version0: Selects the 2026-10 response contract. Send ``2026-10-01``; any dated version on or
                after it selects the same shapes. Without the header every response keeps its existing shape. With it: -
                The data quality routes, ``/v1/status/coverage`` and ``/v1/symbols`` answer the standard ``{success,
                data, meta}`` envelope. - Record times that are integer milliseconds by default become RFC 3339 UTC
                strings with millisecond precision, and the integer moves to a ``*_ms`` field: L4 resting-order
                ``timestamp`` (``timestamp_ms``), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood
                Chain liquidations and liquidation volume. Levels and trigger-levels ``snapshot_ts`` become RFC 3339
                with ``snapshot_ts_ms``. - Error bodies carry the contract ``error_code`` names: ``invalid_parameter``
                instead of ``invalid_query_params`` and ``invalid_path_params``, ``historical_depth_exceeded`` instead
                of ``history_window_exceeded``, and ``historical_range_exceeded`` instead of ``request_range_exceeded``;
                a malformed cursor that fails to parse answers 400 ``invalid_cursor`` instead of
                ``invalid_query_params``. With ``0xArchive-Version: 2026-10-01``, malformed cursors on trades,
                liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 ``invalid_cursor``.
                Without the header, the first six route families treat a malformed cursor as no cursor and return the
                first page; order flow answers 400 ``invalid_query_params``. Malformed trade time inputs answer 400
                ``invalid_time_range`` with the header and 400 ``invalid_query_params`` without it. The response echoes
                the selected version in its own ``0xArchive-Version`` header.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/data-quality/sla"),
            query_params=[param[int | None]("year", year), param[int | None]("month", month)],
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[V1DataQualitySlaResponse],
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
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[V1DataQualityCoverageResponseGetSymbolCoverage, GetSymbolCoverageErrorBody]:
        """Get data coverage for a specific symbol on an exchange, including gap detection showing periods where data
        may be missing. Supports optional ``from``/``to`` query params (Unix ms) to bound the gap detection window
        (default: last 30 days). Returns empirical data cadence when sufficient data is available. Historical coverage
        uses hour-level granularity. Note: May take 30-60 seconds on first request (gap detection results are cached
        server-side for 1 hour). Without ``0xArchive-Version`` the body is the route's own object plus ``success`` and
        ``meta.request_id``; with ``0xArchive-Version: 2026-10-01`` it is the standard envelope with that object under
        ``data``.

        Args:
            exchange: Exchange name
            symbol: Symbol name (e.g., BTC, ETH)
            from_: Start of gap detection window (Unix milliseconds). Default: now - 30 days.
            to: End of gap detection window (Unix milliseconds). Default: now.
            x_archive_version0: Selects the 2026-10 response contract. Send ``2026-10-01``; any dated version on or
                after it selects the same shapes. Without the header every response keeps its existing shape. With it: -
                The data quality routes, ``/v1/status/coverage`` and ``/v1/symbols`` answer the standard ``{success,
                data, meta}`` envelope. - Record times that are integer milliseconds by default become RFC 3339 UTC
                strings with millisecond precision, and the integer moves to a ``*_ms`` field: L4 resting-order
                ``timestamp`` (``timestamp_ms``), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood
                Chain liquidations and liquidation volume. Levels and trigger-levels ``snapshot_ts`` become RFC 3339
                with ``snapshot_ts_ms``. - Error bodies carry the contract ``error_code`` names: ``invalid_parameter``
                instead of ``invalid_query_params`` and ``invalid_path_params``, ``historical_depth_exceeded`` instead
                of ``history_window_exceeded``, and ``historical_range_exceeded`` instead of ``request_range_exceeded``;
                a malformed cursor that fails to parse answers 400 ``invalid_cursor`` instead of
                ``invalid_query_params``. With ``0xArchive-Version: 2026-10-01``, malformed cursors on trades,
                liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 ``invalid_cursor``.
                Without the header, the first six route families treat a malformed cursor as no cursor and return the
                first page; order flow answers 400 ``invalid_query_params``. Malformed trade time inputs answer 400
                ``invalid_time_range`` with the header and 400 ``invalid_query_params`` without it. The response echoes
                the selected version in its own ``0xArchive-Version`` header.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/data-quality/coverage/{exchange}/{symbol}"),
            path_params=[param[ExchangeOrStr]("exchange", exchange), param[str]("symbol", symbol)],
            query_params=[param[int | None]("from", from_), param[int | None]("to", to)],
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[V1DataQualityCoverageResponseGetSymbolCoverage],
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
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[V1DataQualityIncidentsResponse, ListIncidentsErrorBody]:
        """List data quality incidents with filtering and pagination. Without ``0xArchive-Version`` the body is the
        route's own object plus ``success`` and ``meta.request_id``; with ``0xArchive-Version: 2026-10-01`` it is the
        standard envelope with that object under ``data``.

        Args:
            status: Filter by incident status
            exchange: Filter by exchange
            since: Only show incidents starting after this timestamp (Unix ms)
            limit: Maximum results per page (default: 20, max: 100)
            offset: Pagination offset
            x_archive_version0: Selects the 2026-10 response contract. Send ``2026-10-01``; any dated version on or
                after it selects the same shapes. Without the header every response keeps its existing shape. With it: -
                The data quality routes, ``/v1/status/coverage`` and ``/v1/symbols`` answer the standard ``{success,
                data, meta}`` envelope. - Record times that are integer milliseconds by default become RFC 3339 UTC
                strings with millisecond precision, and the integer moves to a ``*_ms`` field: L4 resting-order
                ``timestamp`` (``timestamp_ms``), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood
                Chain liquidations and liquidation volume. Levels and trigger-levels ``snapshot_ts`` become RFC 3339
                with ``snapshot_ts_ms``. - Error bodies carry the contract ``error_code`` names: ``invalid_parameter``
                instead of ``invalid_query_params`` and ``invalid_path_params``, ``historical_depth_exceeded`` instead
                of ``history_window_exceeded``, and ``historical_range_exceeded`` instead of ``request_range_exceeded``;
                a malformed cursor that fails to parse answers 400 ``invalid_cursor`` instead of
                ``invalid_query_params``. With ``0xArchive-Version: 2026-10-01``, malformed cursors on trades,
                liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 ``invalid_cursor``.
                Without the header, the first six route families treat a malformed cursor as no cursor and return the
                first page; order flow answers 400 ``invalid_query_params``. Malformed trade time inputs answer 400
                ``invalid_time_range`` with the header and 400 ``invalid_query_params`` without it. The response echoes
                the selected version in its own ``0xArchive-Version`` header.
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
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[V1DataQualityIncidentsResponse],
            error_mapper=list_incidents_error_mapper,
            request_options=request_options,
        )


class AsyncDataQualityWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_data_quality_coverage(
        self,
        *,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[V1DataQualityCoverageResponse, GetDataQualityCoverageErrorBody]:
        """Get data coverage summary for supported venue families, including earliest/latest data, record counts, and
        completeness. Note: May take 30-60 seconds on first request (results are cached server-side for 5 minutes).
        Without ``0xArchive-Version`` the body is the route's own object plus ``success`` and ``meta.request_id``; with
        ``0xArchive-Version: 2026-10-01`` it is the standard envelope with that object under ``data``.

        Args:
            x_archive_version0: Selects the 2026-10 response contract. Send ``2026-10-01``; any dated version on or
                after it selects the same shapes. Without the header every response keeps its existing shape. With it: -
                The data quality routes, ``/v1/status/coverage`` and ``/v1/symbols`` answer the standard ``{success,
                data, meta}`` envelope. - Record times that are integer milliseconds by default become RFC 3339 UTC
                strings with millisecond precision, and the integer moves to a ``*_ms`` field: L4 resting-order
                ``timestamp`` (``timestamp_ms``), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood
                Chain liquidations and liquidation volume. Levels and trigger-levels ``snapshot_ts`` become RFC 3339
                with ``snapshot_ts_ms``. - Error bodies carry the contract ``error_code`` names: ``invalid_parameter``
                instead of ``invalid_query_params`` and ``invalid_path_params``, ``historical_depth_exceeded`` instead
                of ``history_window_exceeded``, and ``historical_range_exceeded`` instead of ``request_range_exceeded``;
                a malformed cursor that fails to parse answers 400 ``invalid_cursor`` instead of
                ``invalid_query_params``. With ``0xArchive-Version: 2026-10-01``, malformed cursors on trades,
                liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 ``invalid_cursor``.
                Without the header, the first six route families treat a malformed cursor as no cursor and return the
                first page; order flow answers 400 ``invalid_query_params``. Malformed trade time inputs answer 400
                ``invalid_time_range`` with the header and 400 ``invalid_query_params`` without it. The response echoes
                the selected version in its own ``0xArchive-Version`` header.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/data-quality/coverage"),
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[V1DataQualityCoverageResponse],
            error_mapper=get_data_quality_coverage_error_mapper,
            request_options=request_options,
        )

    async def get_data_quality_status(
        self,
        *,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[V1DataQualityStatusResponse, GetDataQualityStatusErrorBody]:
        """Get overall system health status including per-exchange and per-data-type status. Without
        ``0xArchive-Version`` the body is the route's own object plus ``success`` and ``meta.request_id``; with
        ``0xArchive-Version: 2026-10-01`` it is the standard envelope with that object under ``data``.

        Args:
            x_archive_version0: Selects the 2026-10 response contract. Send ``2026-10-01``; any dated version on or
                after it selects the same shapes. Without the header every response keeps its existing shape. With it: -
                The data quality routes, ``/v1/status/coverage`` and ``/v1/symbols`` answer the standard ``{success,
                data, meta}`` envelope. - Record times that are integer milliseconds by default become RFC 3339 UTC
                strings with millisecond precision, and the integer moves to a ``*_ms`` field: L4 resting-order
                ``timestamp`` (``timestamp_ms``), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood
                Chain liquidations and liquidation volume. Levels and trigger-levels ``snapshot_ts`` become RFC 3339
                with ``snapshot_ts_ms``. - Error bodies carry the contract ``error_code`` names: ``invalid_parameter``
                instead of ``invalid_query_params`` and ``invalid_path_params``, ``historical_depth_exceeded`` instead
                of ``history_window_exceeded``, and ``historical_range_exceeded`` instead of ``request_range_exceeded``;
                a malformed cursor that fails to parse answers 400 ``invalid_cursor`` instead of
                ``invalid_query_params``. With ``0xArchive-Version: 2026-10-01``, malformed cursors on trades,
                liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 ``invalid_cursor``.
                Without the header, the first six route families treat a malformed cursor as no cursor and return the
                first page; order flow answers 400 ``invalid_query_params``. Malformed trade time inputs answer 400
                ``invalid_time_range`` with the header and 400 ``invalid_query_params`` without it. The response echoes
                the selected version in its own ``0xArchive-Version`` header.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/data-quality/status"),
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[V1DataQualityStatusResponse],
            error_mapper=get_data_quality_status_error_mapper,
            request_options=request_options,
        )

    async def get_exchange_coverage(
        self,
        exchange: ExchangeOrStr,
        *,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[V1DataQualityCoverageResponseGetExchangeCoverage, GetExchangeCoverageErrorBody]:
        """Get data coverage for a specific exchange. Note: May take 30-60 seconds on first request (results are cached
        server-side for 5 minutes). Without ``0xArchive-Version`` the body is the route's own object plus ``success``
        and ``meta.request_id``; with ``0xArchive-Version: 2026-10-01`` it is the standard envelope with that object
        under ``data``.

        Args:
            exchange: Exchange name
            x_archive_version0: Selects the 2026-10 response contract. Send ``2026-10-01``; any dated version on or
                after it selects the same shapes. Without the header every response keeps its existing shape. With it: -
                The data quality routes, ``/v1/status/coverage`` and ``/v1/symbols`` answer the standard ``{success,
                data, meta}`` envelope. - Record times that are integer milliseconds by default become RFC 3339 UTC
                strings with millisecond precision, and the integer moves to a ``*_ms`` field: L4 resting-order
                ``timestamp`` (``timestamp_ms``), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood
                Chain liquidations and liquidation volume. Levels and trigger-levels ``snapshot_ts`` become RFC 3339
                with ``snapshot_ts_ms``. - Error bodies carry the contract ``error_code`` names: ``invalid_parameter``
                instead of ``invalid_query_params`` and ``invalid_path_params``, ``historical_depth_exceeded`` instead
                of ``history_window_exceeded``, and ``historical_range_exceeded`` instead of ``request_range_exceeded``;
                a malformed cursor that fails to parse answers 400 ``invalid_cursor`` instead of
                ``invalid_query_params``. With ``0xArchive-Version: 2026-10-01``, malformed cursors on trades,
                liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 ``invalid_cursor``.
                Without the header, the first six route families treat a malformed cursor as no cursor and return the
                first page; order flow answers 400 ``invalid_query_params``. Malformed trade time inputs answer 400
                ``invalid_time_range`` with the header and 400 ``invalid_query_params`` without it. The response echoes
                the selected version in its own ``0xArchive-Version`` header.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/data-quality/coverage/{exchange}"),
            path_params=[param[ExchangeOrStr]("exchange", exchange)],
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[V1DataQualityCoverageResponseGetExchangeCoverage],
            error_mapper=get_exchange_coverage_error_mapper,
            request_options=request_options,
        )

    async def get_incident(
        self,
        id_: str,
        *,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[V1DataQualityIncidentsResponseGetIncident, GetIncidentErrorBody]:
        """Get a specific incident by ID. Without ``0xArchive-Version`` the body is the route's own object plus
        ``success`` and ``meta.request_id``; with ``0xArchive-Version: 2026-10-01`` it is the standard envelope with
        that object under ``data``.

        Args:
            id_: Incident ID
            x_archive_version0: Selects the 2026-10 response contract. Send ``2026-10-01``; any dated version on or
                after it selects the same shapes. Without the header every response keeps its existing shape. With it: -
                The data quality routes, ``/v1/status/coverage`` and ``/v1/symbols`` answer the standard ``{success,
                data, meta}`` envelope. - Record times that are integer milliseconds by default become RFC 3339 UTC
                strings with millisecond precision, and the integer moves to a ``*_ms`` field: L4 resting-order
                ``timestamp`` (``timestamp_ms``), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood
                Chain liquidations and liquidation volume. Levels and trigger-levels ``snapshot_ts`` become RFC 3339
                with ``snapshot_ts_ms``. - Error bodies carry the contract ``error_code`` names: ``invalid_parameter``
                instead of ``invalid_query_params`` and ``invalid_path_params``, ``historical_depth_exceeded`` instead
                of ``history_window_exceeded``, and ``historical_range_exceeded`` instead of ``request_range_exceeded``;
                a malformed cursor that fails to parse answers 400 ``invalid_cursor`` instead of
                ``invalid_query_params``. With ``0xArchive-Version: 2026-10-01``, malformed cursors on trades,
                liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 ``invalid_cursor``.
                Without the header, the first six route families treat a malformed cursor as no cursor and return the
                first page; order flow answers 400 ``invalid_query_params``. Malformed trade time inputs answer 400
                ``invalid_time_range`` with the header and 400 ``invalid_query_params`` without it. The response echoes
                the selected version in its own ``0xArchive-Version`` header.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/data-quality/incidents/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[V1DataQualityIncidentsResponseGetIncident],
            error_mapper=get_incident_error_mapper,
            request_options=request_options,
        )

    async def get_latency_metrics(
        self,
        *,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[V1DataQualityLatencyResponse, GetLatencyMetricsErrorBody]:
        """Get current latency metrics for supported venue families including WebSocket, REST API, and data freshness.
        Without ``0xArchive-Version`` the body is the route's own object plus ``success`` and ``meta.request_id``; with
        ``0xArchive-Version: 2026-10-01`` it is the standard envelope with that object under ``data``.

        Args:
            x_archive_version0: Selects the 2026-10 response contract. Send ``2026-10-01``; any dated version on or
                after it selects the same shapes. Without the header every response keeps its existing shape. With it: -
                The data quality routes, ``/v1/status/coverage`` and ``/v1/symbols`` answer the standard ``{success,
                data, meta}`` envelope. - Record times that are integer milliseconds by default become RFC 3339 UTC
                strings with millisecond precision, and the integer moves to a ``*_ms`` field: L4 resting-order
                ``timestamp`` (``timestamp_ms``), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood
                Chain liquidations and liquidation volume. Levels and trigger-levels ``snapshot_ts`` become RFC 3339
                with ``snapshot_ts_ms``. - Error bodies carry the contract ``error_code`` names: ``invalid_parameter``
                instead of ``invalid_query_params`` and ``invalid_path_params``, ``historical_depth_exceeded`` instead
                of ``history_window_exceeded``, and ``historical_range_exceeded`` instead of ``request_range_exceeded``;
                a malformed cursor that fails to parse answers 400 ``invalid_cursor`` instead of
                ``invalid_query_params``. With ``0xArchive-Version: 2026-10-01``, malformed cursors on trades,
                liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 ``invalid_cursor``.
                Without the header, the first six route families treat a malformed cursor as no cursor and return the
                first page; order flow answers 400 ``invalid_query_params``. Malformed trade time inputs answer 400
                ``invalid_time_range`` with the header and 400 ``invalid_query_params`` without it. The response echoes
                the selected version in its own ``0xArchive-Version`` header.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/data-quality/latency"),
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[V1DataQualityLatencyResponse],
            error_mapper=get_latency_metrics_error_mapper,
            request_options=request_options,
        )

    async def get_positions_freshness(
        self,
        *,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponsePositionsFreshnessArray, GetPositionsFreshnessErrorBody]:
        """Freshness of each account positions product: latest live and hourly snapshots, live age, and how far the
        change log is built and final. Lighter on Robinhood Chain is listed once its positions routes are public.

        Args:
            x_archive_version0: Selects the 2026-10 response contract. Send ``2026-10-01``; any dated version on or
                after it selects the same shapes. Without the header every response keeps its existing shape. With it: -
                The data quality routes, ``/v1/status/coverage`` and ``/v1/symbols`` answer the standard ``{success,
                data, meta}`` envelope. - Record times that are integer milliseconds by default become RFC 3339 UTC
                strings with millisecond precision, and the integer moves to a ``*_ms`` field: L4 resting-order
                ``timestamp`` (``timestamp_ms``), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood
                Chain liquidations and liquidation volume. Levels and trigger-levels ``snapshot_ts`` become RFC 3339
                with ``snapshot_ts_ms``. - Error bodies carry the contract ``error_code`` names: ``invalid_parameter``
                instead of ``invalid_query_params`` and ``invalid_path_params``, ``historical_depth_exceeded`` instead
                of ``history_window_exceeded``, and ``historical_range_exceeded`` instead of ``request_range_exceeded``;
                a malformed cursor that fails to parse answers 400 ``invalid_cursor`` instead of
                ``invalid_query_params``. With ``0xArchive-Version: 2026-10-01``, malformed cursors on trades,
                liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 ``invalid_cursor``.
                Without the header, the first six route families treat a malformed cursor as no cursor and return the
                first page; order flow answers 400 ``invalid_query_params``. Malformed trade time inputs answer 400
                ``invalid_time_range`` with the header and 400 ``invalid_query_params`` without it. The response echoes
                the selected version in its own ``0xArchive-Version`` header.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/data-quality/positions"),
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponsePositionsFreshnessArray],
            error_mapper=get_positions_freshness_error_mapper,
            request_options=request_options,
        )

    async def get_sla_metrics(
        self,
        *,
        year: int | None = None,
        month: int | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[V1DataQualitySlaResponse, GetSlaMetricsErrorBody]:
        """Get SLA compliance metrics for a specific month including uptime, completeness, and latency targets vs
        actuals. Without ``0xArchive-Version`` the body is the route's own object plus ``success`` and
        ``meta.request_id``; with ``0xArchive-Version: 2026-10-01`` it is the standard envelope with that object under
        ``data``.

        Args:
            year: Year (defaults to current year)
            month: Month 1-12 (defaults to current month)
            x_archive_version0: Selects the 2026-10 response contract. Send ``2026-10-01``; any dated version on or
                after it selects the same shapes. Without the header every response keeps its existing shape. With it: -
                The data quality routes, ``/v1/status/coverage`` and ``/v1/symbols`` answer the standard ``{success,
                data, meta}`` envelope. - Record times that are integer milliseconds by default become RFC 3339 UTC
                strings with millisecond precision, and the integer moves to a ``*_ms`` field: L4 resting-order
                ``timestamp`` (``timestamp_ms``), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood
                Chain liquidations and liquidation volume. Levels and trigger-levels ``snapshot_ts`` become RFC 3339
                with ``snapshot_ts_ms``. - Error bodies carry the contract ``error_code`` names: ``invalid_parameter``
                instead of ``invalid_query_params`` and ``invalid_path_params``, ``historical_depth_exceeded`` instead
                of ``history_window_exceeded``, and ``historical_range_exceeded`` instead of ``request_range_exceeded``;
                a malformed cursor that fails to parse answers 400 ``invalid_cursor`` instead of
                ``invalid_query_params``. With ``0xArchive-Version: 2026-10-01``, malformed cursors on trades,
                liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 ``invalid_cursor``.
                Without the header, the first six route families treat a malformed cursor as no cursor and return the
                first page; order flow answers 400 ``invalid_query_params``. Malformed trade time inputs answer 400
                ``invalid_time_range`` with the header and 400 ``invalid_query_params`` without it. The response echoes
                the selected version in its own ``0xArchive-Version`` header.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/data-quality/sla"),
            query_params=[param[int | None]("year", year), param[int | None]("month", month)],
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[V1DataQualitySlaResponse],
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
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[V1DataQualityCoverageResponseGetSymbolCoverage, GetSymbolCoverageErrorBody]:
        """Get data coverage for a specific symbol on an exchange, including gap detection showing periods where data
        may be missing. Supports optional ``from``/``to`` query params (Unix ms) to bound the gap detection window
        (default: last 30 days). Returns empirical data cadence when sufficient data is available. Historical coverage
        uses hour-level granularity. Note: May take 30-60 seconds on first request (gap detection results are cached
        server-side for 1 hour). Without ``0xArchive-Version`` the body is the route's own object plus ``success`` and
        ``meta.request_id``; with ``0xArchive-Version: 2026-10-01`` it is the standard envelope with that object under
        ``data``.

        Args:
            exchange: Exchange name
            symbol: Symbol name (e.g., BTC, ETH)
            from_: Start of gap detection window (Unix milliseconds). Default: now - 30 days.
            to: End of gap detection window (Unix milliseconds). Default: now.
            x_archive_version0: Selects the 2026-10 response contract. Send ``2026-10-01``; any dated version on or
                after it selects the same shapes. Without the header every response keeps its existing shape. With it: -
                The data quality routes, ``/v1/status/coverage`` and ``/v1/symbols`` answer the standard ``{success,
                data, meta}`` envelope. - Record times that are integer milliseconds by default become RFC 3339 UTC
                strings with millisecond precision, and the integer moves to a ``*_ms`` field: L4 resting-order
                ``timestamp`` (``timestamp_ms``), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood
                Chain liquidations and liquidation volume. Levels and trigger-levels ``snapshot_ts`` become RFC 3339
                with ``snapshot_ts_ms``. - Error bodies carry the contract ``error_code`` names: ``invalid_parameter``
                instead of ``invalid_query_params`` and ``invalid_path_params``, ``historical_depth_exceeded`` instead
                of ``history_window_exceeded``, and ``historical_range_exceeded`` instead of ``request_range_exceeded``;
                a malformed cursor that fails to parse answers 400 ``invalid_cursor`` instead of
                ``invalid_query_params``. With ``0xArchive-Version: 2026-10-01``, malformed cursors on trades,
                liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 ``invalid_cursor``.
                Without the header, the first six route families treat a malformed cursor as no cursor and return the
                first page; order flow answers 400 ``invalid_query_params``. Malformed trade time inputs answer 400
                ``invalid_time_range`` with the header and 400 ``invalid_query_params`` without it. The response echoes
                the selected version in its own ``0xArchive-Version`` header.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/data-quality/coverage/{exchange}/{symbol}"),
            path_params=[param[ExchangeOrStr]("exchange", exchange), param[str]("symbol", symbol)],
            query_params=[param[int | None]("from", from_), param[int | None]("to", to)],
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[V1DataQualityCoverageResponseGetSymbolCoverage],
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
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[V1DataQualityIncidentsResponse, ListIncidentsErrorBody]:
        """List data quality incidents with filtering and pagination. Without ``0xArchive-Version`` the body is the
        route's own object plus ``success`` and ``meta.request_id``; with ``0xArchive-Version: 2026-10-01`` it is the
        standard envelope with that object under ``data``.

        Args:
            status: Filter by incident status
            exchange: Filter by exchange
            since: Only show incidents starting after this timestamp (Unix ms)
            limit: Maximum results per page (default: 20, max: 100)
            offset: Pagination offset
            x_archive_version0: Selects the 2026-10 response contract. Send ``2026-10-01``; any dated version on or
                after it selects the same shapes. Without the header every response keeps its existing shape. With it: -
                The data quality routes, ``/v1/status/coverage`` and ``/v1/symbols`` answer the standard ``{success,
                data, meta}`` envelope. - Record times that are integer milliseconds by default become RFC 3339 UTC
                strings with millisecond precision, and the integer moves to a ``*_ms`` field: L4 resting-order
                ``timestamp`` (``timestamp_ms``), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood
                Chain liquidations and liquidation volume. Levels and trigger-levels ``snapshot_ts`` become RFC 3339
                with ``snapshot_ts_ms``. - Error bodies carry the contract ``error_code`` names: ``invalid_parameter``
                instead of ``invalid_query_params`` and ``invalid_path_params``, ``historical_depth_exceeded`` instead
                of ``history_window_exceeded``, and ``historical_range_exceeded`` instead of ``request_range_exceeded``;
                a malformed cursor that fails to parse answers 400 ``invalid_cursor`` instead of
                ``invalid_query_params``. With ``0xArchive-Version: 2026-10-01``, malformed cursors on trades,
                liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 ``invalid_cursor``.
                Without the header, the first six route families treat a malformed cursor as no cursor and return the
                first page; order flow answers 400 ``invalid_query_params``. Malformed trade time inputs answer 400
                ``invalid_time_range`` with the header and 400 ``invalid_query_params`` without it. The response echoes
                the selected version in its own ``0xArchive-Version`` header.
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
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[V1DataQualityIncidentsResponse],
            error_mapper=list_incidents_error_mapper,
            request_options=request_options,
        )
