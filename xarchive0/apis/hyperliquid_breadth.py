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
from ..errors.get_breadth_above_vwap_current_error import (
    GetBreadthAboveVwapCurrentErrorBody,
    get_breadth_above_vwap_current_error_mapper,
)
from ..errors.get_breadth_above_vwap_error import GetBreadthAboveVwapErrorBody, get_breadth_above_vwap_error_mapper
from ..models.api_response_breadth_snapshot0_x_archive_hyperliquid_breadth_api import (
    ApiResponseBreadthSnapshot0XArchiveHyperliquidBreadthApi,
)
from ..models.api_response_breadth_snapshot_array0_x_archive_hyperliquid_breadth_api import (
    ApiResponseBreadthSnapshotArray0XArchiveHyperliquidBreadthApi,
)
from ..models.enums.interval0_x_archive_hyperliquid_breadth_api import Interval0XArchiveHyperliquidBreadthApiOrStr
from ..models.enums.x_archive_version0 import XArchiveVersion0OrStr
from ..models.unions.time_input import TimeInput, TimeInputDict
from ..server.server import Server


class HyperliquidBreadth:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = HyperliquidBreadthWithRawResponse(client, server, auth)

    def get_breadth_above_vwap(
        self,
        *,
        start: TimeInput | TimeInputDict | None = None,
        end: TimeInput | TimeInputDict | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        interval: Interval0XArchiveHyperliquidBreadthApiOrStr | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponseBreadthSnapshotArray0XArchiveHyperliquidBreadthApi:
        """Get historical aggregate Hyperliquid core perpetual breadth snapshots. Each row reports the percentage of
        eligible instruments above their current UTC-session VWAP and its auditable counts. Eligibility excludes
        instruments with no session volume or a last completed candle older than 5 minutes. Coverage reflects
        per-instrument eligibility at the calculation cutoff. ``start`` and ``end`` are Unix timestamps in milliseconds.
        If omitted, ``start`` defaults independently to now minus 24 hours and ``end`` defaults to now; the start
        default is not derived from a supplied ``end``. The optional ``interval`` downsamples by selecting the last
        stored snapshot in each bucket; percentages are never averaged because the denominator can vary. The optional
        ``cursor`` is an epoch-millisecond timestamp from ``meta.next_cursor`` and is exclusive. Validated snapshots are
        stored every minute when the calculation passes its invariants; failed or invalid calculations do not create a
        row. ``calculated_at`` is the UTC cutoff used to calculate each validated snapshot, not a source-freshness
        guarantee. Core history begins 2026-08-24; values before 2026-08-31 13:43 UTC were recomputed from canonical
        settled candles with a point-in-time registry, not synthesized. ``counts.candidates`` is the cumulative
        candidate universe considered at each cutoff, not a fixed inventory and not guaranteed to increase monotonically
        in historical data.

        Args:
            start: Start timestamp. Defaults independently to now minus 24 hours; this default is not derived from a
                supplied ``end``. Accepts Unix milliseconds or an RFC 3339 UTC string such as ``2026-01-01T00:00:00Z``.
            end: End timestamp. Defaults to now. Accepts Unix milliseconds or an RFC 3339 UTC string such as
                ``2026-01-01T00:00:00Z``.
            cursor: Opaque pagination cursor: pass ``meta.next_cursor`` from the previous page unchanged, with the same
                filters. Omit it for the first page.
            limit: Maximum number of snapshots (default: 100, max: 1000).
            interval: Optional aggregation interval. Downsampled intervals select the last stored snapshot in each
                bucket; percentages are never averaged.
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
            Historical Hyperliquid breadth snapshots

        Raises:
            ApiError: Invalid request: a parameter, symbol, interval, cursor or time range failed validation. See
                ``error_code``. Authentication required: the API key is missing or invalid. The request is outside the
                plan's history window or per-request span, or the key is not allowed to make it. Rate limit, concurrency
                limit or monthly credits exceeded. See ``error_code``. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.get_breadth_above_vwap(
                start=start,
                end=end,
                cursor=cursor,
                limit=limit,
                interval=interval,
                x_archive_version0=x_archive_version0,
                request_options=request_options,
            ),
        )

    def get_breadth_above_vwap_current(
        self,
        *,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponseBreadthSnapshot0XArchiveHyperliquidBreadthApi:
        """Get the latest validated aggregate percentage of eligible Hyperliquid core perpetual instruments trading
        above their current UTC-session VWAP. Each instrument contributes one vote; VWAP uses candle quote volume
        divided by base volume and compares the last completed 1-minute candle close. The session resets at 00:00 UTC.
        Instruments with no session volume or a last completed candle older than 5 minutes are excluded. Coverage
        reflects per-instrument eligibility at the calculation cutoff. ``value_pct`` is null when no instruments are
        eligible, never 0. Core perpetual responses always return empty ``namespaces`` maps; this route is
        aggregate-only and does not expose per-symbol VWAPs. Validated snapshots are stored every minute when the
        calculation passes its invariants; failed or invalid calculations do not create a row. ``calculated_at`` is the
        UTC cutoff used to calculate the validated snapshot, not a source-freshness guarantee. Core history begins
        2026-08-24; values before 2026-08-31 13:43 UTC were recomputed from canonical settled candles with a
        point-in-time registry, not synthesized.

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
            Current Hyperliquid breadth snapshot

        Raises:
            ApiError: Authentication required: the API key is missing or invalid. Not found. ``not_found``: the resource
                id is unknown. ``unsupported_for_venue``: the venue does not offer this datatype (``available_on`` names
                where it is served). ``route_not_found``: no route matches the path. Rate limit, concurrency limit or
                monthly credits exceeded. See ``error_code``. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.get_breadth_above_vwap_current(
                x_archive_version0=x_archive_version0, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> HyperliquidBreadthWithRawResponse:
        return self._with_raw_response


class AsyncHyperliquidBreadth:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncHyperliquidBreadthWithRawResponse(client, server, auth)

    async def get_breadth_above_vwap(
        self,
        *,
        start: TimeInput | TimeInputDict | None = None,
        end: TimeInput | TimeInputDict | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        interval: Interval0XArchiveHyperliquidBreadthApiOrStr | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponseBreadthSnapshotArray0XArchiveHyperliquidBreadthApi:
        """Get historical aggregate Hyperliquid core perpetual breadth snapshots. Each row reports the percentage of
        eligible instruments above their current UTC-session VWAP and its auditable counts. Eligibility excludes
        instruments with no session volume or a last completed candle older than 5 minutes. Coverage reflects
        per-instrument eligibility at the calculation cutoff. ``start`` and ``end`` are Unix timestamps in milliseconds.
        If omitted, ``start`` defaults independently to now minus 24 hours and ``end`` defaults to now; the start
        default is not derived from a supplied ``end``. The optional ``interval`` downsamples by selecting the last
        stored snapshot in each bucket; percentages are never averaged because the denominator can vary. The optional
        ``cursor`` is an epoch-millisecond timestamp from ``meta.next_cursor`` and is exclusive. Validated snapshots are
        stored every minute when the calculation passes its invariants; failed or invalid calculations do not create a
        row. ``calculated_at`` is the UTC cutoff used to calculate each validated snapshot, not a source-freshness
        guarantee. Core history begins 2026-08-24; values before 2026-08-31 13:43 UTC were recomputed from canonical
        settled candles with a point-in-time registry, not synthesized. ``counts.candidates`` is the cumulative
        candidate universe considered at each cutoff, not a fixed inventory and not guaranteed to increase monotonically
        in historical data.

        Args:
            start: Start timestamp. Defaults independently to now minus 24 hours; this default is not derived from a
                supplied ``end``. Accepts Unix milliseconds or an RFC 3339 UTC string such as ``2026-01-01T00:00:00Z``.
            end: End timestamp. Defaults to now. Accepts Unix milliseconds or an RFC 3339 UTC string such as
                ``2026-01-01T00:00:00Z``.
            cursor: Opaque pagination cursor: pass ``meta.next_cursor`` from the previous page unchanged, with the same
                filters. Omit it for the first page.
            limit: Maximum number of snapshots (default: 100, max: 1000).
            interval: Optional aggregation interval. Downsampled intervals select the last stored snapshot in each
                bucket; percentages are never averaged.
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
            Historical Hyperliquid breadth snapshots

        Raises:
            ApiError: Invalid request: a parameter, symbol, interval, cursor or time range failed validation. See
                ``error_code``. Authentication required: the API key is missing or invalid. The request is outside the
                plan's history window or per-request span, or the key is not allowed to make it. Rate limit, concurrency
                limit or monthly credits exceeded. See ``error_code``. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_breadth_above_vwap(
                start=start,
                end=end,
                cursor=cursor,
                limit=limit,
                interval=interval,
                x_archive_version0=x_archive_version0,
                request_options=request_options,
            ),
        )

    async def get_breadth_above_vwap_current(
        self,
        *,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponseBreadthSnapshot0XArchiveHyperliquidBreadthApi:
        """Get the latest validated aggregate percentage of eligible Hyperliquid core perpetual instruments trading
        above their current UTC-session VWAP. Each instrument contributes one vote; VWAP uses candle quote volume
        divided by base volume and compares the last completed 1-minute candle close. The session resets at 00:00 UTC.
        Instruments with no session volume or a last completed candle older than 5 minutes are excluded. Coverage
        reflects per-instrument eligibility at the calculation cutoff. ``value_pct`` is null when no instruments are
        eligible, never 0. Core perpetual responses always return empty ``namespaces`` maps; this route is
        aggregate-only and does not expose per-symbol VWAPs. Validated snapshots are stored every minute when the
        calculation passes its invariants; failed or invalid calculations do not create a row. ``calculated_at`` is the
        UTC cutoff used to calculate the validated snapshot, not a source-freshness guarantee. Core history begins
        2026-08-24; values before 2026-08-31 13:43 UTC were recomputed from canonical settled candles with a
        point-in-time registry, not synthesized.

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
            Current Hyperliquid breadth snapshot

        Raises:
            ApiError: Authentication required: the API key is missing or invalid. Not found. ``not_found``: the resource
                id is unknown. ``unsupported_for_venue``: the venue does not offer this datatype (``available_on`` names
                where it is served). ``route_not_found``: no route matches the path. Rate limit, concurrency limit or
                monthly credits exceeded. See ``error_code``. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_breadth_above_vwap_current(
                x_archive_version0=x_archive_version0, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncHyperliquidBreadthWithRawResponse:
        return self._with_raw_response


class HyperliquidBreadthWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_breadth_above_vwap(
        self,
        *,
        start: TimeInput | TimeInputDict | None = None,
        end: TimeInput | TimeInputDict | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        interval: Interval0XArchiveHyperliquidBreadthApiOrStr | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseBreadthSnapshotArray0XArchiveHyperliquidBreadthApi, GetBreadthAboveVwapErrorBody]:
        """Get historical aggregate Hyperliquid core perpetual breadth snapshots. Each row reports the percentage of
        eligible instruments above their current UTC-session VWAP and its auditable counts. Eligibility excludes
        instruments with no session volume or a last completed candle older than 5 minutes. Coverage reflects
        per-instrument eligibility at the calculation cutoff. ``start`` and ``end`` are Unix timestamps in milliseconds.
        If omitted, ``start`` defaults independently to now minus 24 hours and ``end`` defaults to now; the start
        default is not derived from a supplied ``end``. The optional ``interval`` downsamples by selecting the last
        stored snapshot in each bucket; percentages are never averaged because the denominator can vary. The optional
        ``cursor`` is an epoch-millisecond timestamp from ``meta.next_cursor`` and is exclusive. Validated snapshots are
        stored every minute when the calculation passes its invariants; failed or invalid calculations do not create a
        row. ``calculated_at`` is the UTC cutoff used to calculate each validated snapshot, not a source-freshness
        guarantee. Core history begins 2026-08-24; values before 2026-08-31 13:43 UTC were recomputed from canonical
        settled candles with a point-in-time registry, not synthesized. ``counts.candidates`` is the cumulative
        candidate universe considered at each cutoff, not a fixed inventory and not guaranteed to increase monotonically
        in historical data.

        Args:
            start: Start timestamp. Defaults independently to now minus 24 hours; this default is not derived from a
                supplied ``end``. Accepts Unix milliseconds or an RFC 3339 UTC string such as ``2026-01-01T00:00:00Z``.
            end: End timestamp. Defaults to now. Accepts Unix milliseconds or an RFC 3339 UTC string such as
                ``2026-01-01T00:00:00Z``.
            cursor: Opaque pagination cursor: pass ``meta.next_cursor`` from the previous page unchanged, with the same
                filters. Omit it for the first page.
            limit: Maximum number of snapshots (default: 100, max: 1000).
            interval: Optional aggregation interval. Downsampled intervals select the last stored snapshot in each
                bucket; percentages are never averaged.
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
            url_template=self._server.default("/v1/hyperliquid/breadth/above-vwap"),
            query_params=[
                param[TimeInput | TimeInputDict | None]("start", start),
                param[TimeInput | TimeInputDict | None]("end", end),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
                param[Interval0XArchiveHyperliquidBreadthApiOrStr | None]("interval", interval),
            ],
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseBreadthSnapshotArray0XArchiveHyperliquidBreadthApi],
            error_mapper=get_breadth_above_vwap_error_mapper,
            request_options=request_options,
        )

    def get_breadth_above_vwap_current(
        self,
        *,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseBreadthSnapshot0XArchiveHyperliquidBreadthApi, GetBreadthAboveVwapCurrentErrorBody]:
        """Get the latest validated aggregate percentage of eligible Hyperliquid core perpetual instruments trading
        above their current UTC-session VWAP. Each instrument contributes one vote; VWAP uses candle quote volume
        divided by base volume and compares the last completed 1-minute candle close. The session resets at 00:00 UTC.
        Instruments with no session volume or a last completed candle older than 5 minutes are excluded. Coverage
        reflects per-instrument eligibility at the calculation cutoff. ``value_pct`` is null when no instruments are
        eligible, never 0. Core perpetual responses always return empty ``namespaces`` maps; this route is
        aggregate-only and does not expose per-symbol VWAPs. Validated snapshots are stored every minute when the
        calculation passes its invariants; failed or invalid calculations do not create a row. ``calculated_at`` is the
        UTC cutoff used to calculate the validated snapshot, not a source-freshness guarantee. Core history begins
        2026-08-24; values before 2026-08-31 13:43 UTC were recomputed from canonical settled candles with a
        point-in-time registry, not synthesized.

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
            url_template=self._server.default("/v1/hyperliquid/breadth/above-vwap/current"),
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseBreadthSnapshot0XArchiveHyperliquidBreadthApi],
            error_mapper=get_breadth_above_vwap_current_error_mapper,
            request_options=request_options,
        )


class AsyncHyperliquidBreadthWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_breadth_above_vwap(
        self,
        *,
        start: TimeInput | TimeInputDict | None = None,
        end: TimeInput | TimeInputDict | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        interval: Interval0XArchiveHyperliquidBreadthApiOrStr | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseBreadthSnapshotArray0XArchiveHyperliquidBreadthApi, GetBreadthAboveVwapErrorBody]:
        """Get historical aggregate Hyperliquid core perpetual breadth snapshots. Each row reports the percentage of
        eligible instruments above their current UTC-session VWAP and its auditable counts. Eligibility excludes
        instruments with no session volume or a last completed candle older than 5 minutes. Coverage reflects
        per-instrument eligibility at the calculation cutoff. ``start`` and ``end`` are Unix timestamps in milliseconds.
        If omitted, ``start`` defaults independently to now minus 24 hours and ``end`` defaults to now; the start
        default is not derived from a supplied ``end``. The optional ``interval`` downsamples by selecting the last
        stored snapshot in each bucket; percentages are never averaged because the denominator can vary. The optional
        ``cursor`` is an epoch-millisecond timestamp from ``meta.next_cursor`` and is exclusive. Validated snapshots are
        stored every minute when the calculation passes its invariants; failed or invalid calculations do not create a
        row. ``calculated_at`` is the UTC cutoff used to calculate each validated snapshot, not a source-freshness
        guarantee. Core history begins 2026-08-24; values before 2026-08-31 13:43 UTC were recomputed from canonical
        settled candles with a point-in-time registry, not synthesized. ``counts.candidates`` is the cumulative
        candidate universe considered at each cutoff, not a fixed inventory and not guaranteed to increase monotonically
        in historical data.

        Args:
            start: Start timestamp. Defaults independently to now minus 24 hours; this default is not derived from a
                supplied ``end``. Accepts Unix milliseconds or an RFC 3339 UTC string such as ``2026-01-01T00:00:00Z``.
            end: End timestamp. Defaults to now. Accepts Unix milliseconds or an RFC 3339 UTC string such as
                ``2026-01-01T00:00:00Z``.
            cursor: Opaque pagination cursor: pass ``meta.next_cursor`` from the previous page unchanged, with the same
                filters. Omit it for the first page.
            limit: Maximum number of snapshots (default: 100, max: 1000).
            interval: Optional aggregation interval. Downsampled intervals select the last stored snapshot in each
                bucket; percentages are never averaged.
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
            url_template=self._server.default("/v1/hyperliquid/breadth/above-vwap"),
            query_params=[
                param[TimeInput | TimeInputDict | None]("start", start),
                param[TimeInput | TimeInputDict | None]("end", end),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
                param[Interval0XArchiveHyperliquidBreadthApiOrStr | None]("interval", interval),
            ],
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseBreadthSnapshotArray0XArchiveHyperliquidBreadthApi],
            error_mapper=get_breadth_above_vwap_error_mapper,
            request_options=request_options,
        )

    async def get_breadth_above_vwap_current(
        self,
        *,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseBreadthSnapshot0XArchiveHyperliquidBreadthApi, GetBreadthAboveVwapCurrentErrorBody]:
        """Get the latest validated aggregate percentage of eligible Hyperliquid core perpetual instruments trading
        above their current UTC-session VWAP. Each instrument contributes one vote; VWAP uses candle quote volume
        divided by base volume and compares the last completed 1-minute candle close. The session resets at 00:00 UTC.
        Instruments with no session volume or a last completed candle older than 5 minutes are excluded. Coverage
        reflects per-instrument eligibility at the calculation cutoff. ``value_pct`` is null when no instruments are
        eligible, never 0. Core perpetual responses always return empty ``namespaces`` maps; this route is
        aggregate-only and does not expose per-symbol VWAPs. Validated snapshots are stored every minute when the
        calculation passes its invariants; failed or invalid calculations do not create a row. ``calculated_at`` is the
        UTC cutoff used to calculate the validated snapshot, not a source-freshness guarantee. Core history begins
        2026-08-24; values before 2026-08-31 13:43 UTC were recomputed from canonical settled candles with a
        point-in-time registry, not synthesized.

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
            url_template=self._server.default("/v1/hyperliquid/breadth/above-vwap/current"),
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseBreadthSnapshot0XArchiveHyperliquidBreadthApi],
            error_mapper=get_breadth_above_vwap_current_error_mapper,
            request_options=request_options,
        )
