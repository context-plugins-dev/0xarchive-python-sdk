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
from ..errors.get_breadth_above_ma_current_error import (
    GetBreadthAboveMaCurrentErrorBody,
    get_breadth_above_ma_current_error_mapper,
)
from ..errors.get_breadth_above_ma_error import GetBreadthAboveMaErrorBody, get_breadth_above_ma_error_mapper
from ..errors.get_breadth_above_vwap_current_error import (
    GetBreadthAboveVwapCurrentErrorBody,
    get_breadth_above_vwap_current_error_mapper,
)
from ..errors.get_breadth_above_vwap_error import GetBreadthAboveVwapErrorBody, get_breadth_above_vwap_error_mapper
from ..models.api_response_breadth_snapshot import ApiResponseBreadthSnapshot
from ..models.api_response_breadth_snapshot_array import ApiResponseBreadthSnapshotArray
from ..models.api_response_ma_breadth_reading import ApiResponseMaBreadthReading
from ..models.api_response_ma_breadth_reading_array import ApiResponseMaBreadthReadingArray
from ..models.enums.interval import Interval, IntervalOrStr
from ..models.enums.n_variant_bhuskm import NVariantBhuskmOrInt
from ..models.enums.x_archive_version0 import XArchiveVersion0OrStr
from ..models.unions.time_input import TimeInput, TimeInputDict
from ..server.server import Server


class HyperliquidBreadth:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = HyperliquidBreadthWithRawResponse(client, server, auth)

    def get_breadth_above_ma(
        self,
        n: NVariantBhuskmOrInt,
        *,
        start: TimeInput | TimeInputDict | None = None,
        end: TimeInput | TimeInputDict | None = None,
        interval: IntervalOrStr | None = Interval._1M,
        cursor: str | None = None,
        limit: int | None = 100,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponseMaBreadthReadingArray:
        """Get the share of Hyperliquid core perps above their n-day moving average, bucket by bucket, with the
        quartiles of how far above or below they are. ``n`` is required: 5, 20, 50 or 200. Method ``ma-breadth/1``:
        every perp Hyperliquid core has listed is a candidate from its first one-minute candle on. A candidate's price
        is its last one-minute close before the reading; one with no close in the 24 hours before is excluded as
        ``excluded_stale_price``, which is where a delisted perp is counted. Its average is the mean of its daily closes
        (each UTC day's last one-minute close, carried through a day without one) over the n UTC days before the
        reading's day; a younger perp is excluded as ``excluded_short_history``. ``value_pct`` and ``distance`` are null
        when nothing is eligible, never 0. ``coverage_ratio`` depends on n and falls as perps delist: it is not a
        data-quality measure and is not comparable with breadth above session VWAP. Included with the Build, Pro, Scale
        and Enterprise plans. A key on another plan receives 403 ``forbidden`` naming the dataset, the plans that
        include it and where to upgrade, and is not charged.

        **Coverage:** each n starts on its own date: n = 5 from 2025-03-27, n = 20 from 2025-04-11, n = 50 from
        2025-05-11 and n = 200 from 2025-10-08, each at 00:00 UTC. A window that ends before its n's start is empty with
        ``meta.coverage_from`` and ``meta.notice``; a window that straddles it is served from it.

        **Buckets:** each bucket carries its last reading, as of its end (``calculated_at``); the bucket still forming
        carries the reading as of the newest settled minute, about 4 minutes before now. Percentages are never averaged
        across buckets. Buckets open on UTC epoch boundaries (``1d`` is the UTC day).

        **Pagination:** a page holds up to ``limit`` buckets whose open is in ``[start, end]``, oldest first. Set both
        ``start`` and ``end`` when paging, because the default window moves with the clock, and pass
        ``meta.next_cursor`` back with the other parameters unchanged until ``meta.has_more`` is ``false``. The cursor
        is opaque and is not a ``calculated_at`` value.

        **Finality:** ``is_final`` is true once every candle the reading uses is final; such a reading changes only if
        those candles are rebuilt.

        **Credits:** 1 credit per request.

        Args:
            n: The moving average's length in days. Required; there is no default, because each length answers a
                different question and starts on its own date.
            start: Start of the window, inclusive. Defaults to 24 hours before ``end``, so set it explicitly when
                paging: the default moves with the clock. Accepts Unix milliseconds or an RFC 3339 UTC string such as
                ``2026-01-01T00:00:00Z``.
            end: End of the window, inclusive. Defaults to now. Accepts Unix milliseconds or an RFC 3339 UTC string such
                as ``2026-01-01T00:00:00Z``.
            interval: Bucket width (default: 1m), on UTC epoch boundaries. Each bucket carries its last reading;
                percentages are never averaged.
            cursor: Opaque pagination cursor: pass ``meta.next_cursor`` from the previous page unchanged, with the same
                filters. Omit it for the first page.
            limit: Buckets per page (default: 100, max: 1,000). A larger value is read as 1,000.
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
            Moving-average breadth readings

        Raises:
            ApiError: Invalid request: a parameter, symbol, interval, cursor or time range failed validation. See
                ``error_code``. Authentication required: the API key is missing or invalid. The dataset is not included
                with the key's plan. The body names the datatype, the plans that include it and where to upgrade. A
                refused request is not charged. Rate limit, concurrency limit or monthly credits exceeded. See
                ``error_code``. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.get_breadth_above_ma(
                n,
                start=start,
                end=end,
                interval=interval,
                cursor=cursor,
                limit=limit,
                x_archive_version0=x_archive_version0,
                request_options=request_options,
            ),
        )

    def get_breadth_above_ma_current(
        self,
        n: NVariantBhuskmOrInt,
        *,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponseMaBreadthReading:
        """Get the newest one-minute reading of the share of Hyperliquid core perps above their n-day moving average, as
        of the newest settled minute, about 4 minutes before now. It takes ``n`` only and answers 400
        ``invalid_parameter`` for any window parameter; use the history route for a window. ``n`` is required: 5, 20, 50
        or 200. Method ``ma-breadth/1``: every perp Hyperliquid core has listed is a candidate from its first one-minute
        candle on. A candidate's price is its last one-minute close before the reading; one with no close in the 24
        hours before is excluded as ``excluded_stale_price``, which is where a delisted perp is counted. Its average is
        the mean of its daily closes (each UTC day's last one-minute close, carried through a day without one) over the
        n UTC days before the reading's day; a younger perp is excluded as ``excluded_short_history``. ``value_pct`` and
        ``distance`` are null when nothing is eligible, never 0. ``coverage_ratio`` depends on n and falls as perps
        delist: it is not a data-quality measure and is not comparable with breadth above session VWAP. Included with
        the Build, Pro, Scale and Enterprise plans. A key on another plan receives 403 ``forbidden`` naming the dataset,
        the plans that include it and where to upgrade, and is not charged.

        **Coverage:** each n starts on its own date: n = 5 from 2025-03-27, n = 20 from 2025-04-11, n = 50 from
        2025-05-11 and n = 200 from 2025-10-08, each at 00:00 UTC.

        **Credits:** 1 credit per request.

        Args:
            n: The moving average's length in days. Required; there is no default, because each length answers a
                different question and starts on its own date.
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
            Current moving-average breadth reading

        Raises:
            ApiError: Invalid request: a parameter, symbol, interval, cursor or time range failed validation. See
                ``error_code``. Authentication required: the API key is missing or invalid. The dataset is not included
                with the key's plan. The body names the datatype, the plans that include it and where to upgrade. A
                refused request is not charged. Not found. ``not_found``: the resource id is unknown.
                ``unsupported_for_venue``: the venue does not offer this datatype (``available_on`` names where it is
                served). ``route_not_found``: no route matches the path. Rate limit, concurrency limit or monthly
                credits exceeded. See ``error_code``. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.get_breadth_above_ma_current(
                n, x_archive_version0=x_archive_version0, request_options=request_options
            ),
        )

    def get_breadth_above_vwap(
        self,
        *,
        start: TimeInput | TimeInputDict | None = None,
        end: TimeInput | TimeInputDict | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        interval: IntervalOrStr | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponseBreadthSnapshotArray:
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
    ) -> ApiResponseBreadthSnapshot:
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

    async def get_breadth_above_ma(
        self,
        n: NVariantBhuskmOrInt,
        *,
        start: TimeInput | TimeInputDict | None = None,
        end: TimeInput | TimeInputDict | None = None,
        interval: IntervalOrStr | None = Interval._1M,
        cursor: str | None = None,
        limit: int | None = 100,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponseMaBreadthReadingArray:
        """Get the share of Hyperliquid core perps above their n-day moving average, bucket by bucket, with the
        quartiles of how far above or below they are. ``n`` is required: 5, 20, 50 or 200. Method ``ma-breadth/1``:
        every perp Hyperliquid core has listed is a candidate from its first one-minute candle on. A candidate's price
        is its last one-minute close before the reading; one with no close in the 24 hours before is excluded as
        ``excluded_stale_price``, which is where a delisted perp is counted. Its average is the mean of its daily closes
        (each UTC day's last one-minute close, carried through a day without one) over the n UTC days before the
        reading's day; a younger perp is excluded as ``excluded_short_history``. ``value_pct`` and ``distance`` are null
        when nothing is eligible, never 0. ``coverage_ratio`` depends on n and falls as perps delist: it is not a
        data-quality measure and is not comparable with breadth above session VWAP. Included with the Build, Pro, Scale
        and Enterprise plans. A key on another plan receives 403 ``forbidden`` naming the dataset, the plans that
        include it and where to upgrade, and is not charged.

        **Coverage:** each n starts on its own date: n = 5 from 2025-03-27, n = 20 from 2025-04-11, n = 50 from
        2025-05-11 and n = 200 from 2025-10-08, each at 00:00 UTC. A window that ends before its n's start is empty with
        ``meta.coverage_from`` and ``meta.notice``; a window that straddles it is served from it.

        **Buckets:** each bucket carries its last reading, as of its end (``calculated_at``); the bucket still forming
        carries the reading as of the newest settled minute, about 4 minutes before now. Percentages are never averaged
        across buckets. Buckets open on UTC epoch boundaries (``1d`` is the UTC day).

        **Pagination:** a page holds up to ``limit`` buckets whose open is in ``[start, end]``, oldest first. Set both
        ``start`` and ``end`` when paging, because the default window moves with the clock, and pass
        ``meta.next_cursor`` back with the other parameters unchanged until ``meta.has_more`` is ``false``. The cursor
        is opaque and is not a ``calculated_at`` value.

        **Finality:** ``is_final`` is true once every candle the reading uses is final; such a reading changes only if
        those candles are rebuilt.

        **Credits:** 1 credit per request.

        Args:
            n: The moving average's length in days. Required; there is no default, because each length answers a
                different question and starts on its own date.
            start: Start of the window, inclusive. Defaults to 24 hours before ``end``, so set it explicitly when
                paging: the default moves with the clock. Accepts Unix milliseconds or an RFC 3339 UTC string such as
                ``2026-01-01T00:00:00Z``.
            end: End of the window, inclusive. Defaults to now. Accepts Unix milliseconds or an RFC 3339 UTC string such
                as ``2026-01-01T00:00:00Z``.
            interval: Bucket width (default: 1m), on UTC epoch boundaries. Each bucket carries its last reading;
                percentages are never averaged.
            cursor: Opaque pagination cursor: pass ``meta.next_cursor`` from the previous page unchanged, with the same
                filters. Omit it for the first page.
            limit: Buckets per page (default: 100, max: 1,000). A larger value is read as 1,000.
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
            Moving-average breadth readings

        Raises:
            ApiError: Invalid request: a parameter, symbol, interval, cursor or time range failed validation. See
                ``error_code``. Authentication required: the API key is missing or invalid. The dataset is not included
                with the key's plan. The body names the datatype, the plans that include it and where to upgrade. A
                refused request is not charged. Rate limit, concurrency limit or monthly credits exceeded. See
                ``error_code``. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_breadth_above_ma(
                n,
                start=start,
                end=end,
                interval=interval,
                cursor=cursor,
                limit=limit,
                x_archive_version0=x_archive_version0,
                request_options=request_options,
            ),
        )

    async def get_breadth_above_ma_current(
        self,
        n: NVariantBhuskmOrInt,
        *,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponseMaBreadthReading:
        """Get the newest one-minute reading of the share of Hyperliquid core perps above their n-day moving average, as
        of the newest settled minute, about 4 minutes before now. It takes ``n`` only and answers 400
        ``invalid_parameter`` for any window parameter; use the history route for a window. ``n`` is required: 5, 20, 50
        or 200. Method ``ma-breadth/1``: every perp Hyperliquid core has listed is a candidate from its first one-minute
        candle on. A candidate's price is its last one-minute close before the reading; one with no close in the 24
        hours before is excluded as ``excluded_stale_price``, which is where a delisted perp is counted. Its average is
        the mean of its daily closes (each UTC day's last one-minute close, carried through a day without one) over the
        n UTC days before the reading's day; a younger perp is excluded as ``excluded_short_history``. ``value_pct`` and
        ``distance`` are null when nothing is eligible, never 0. ``coverage_ratio`` depends on n and falls as perps
        delist: it is not a data-quality measure and is not comparable with breadth above session VWAP. Included with
        the Build, Pro, Scale and Enterprise plans. A key on another plan receives 403 ``forbidden`` naming the dataset,
        the plans that include it and where to upgrade, and is not charged.

        **Coverage:** each n starts on its own date: n = 5 from 2025-03-27, n = 20 from 2025-04-11, n = 50 from
        2025-05-11 and n = 200 from 2025-10-08, each at 00:00 UTC.

        **Credits:** 1 credit per request.

        Args:
            n: The moving average's length in days. Required; there is no default, because each length answers a
                different question and starts on its own date.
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
            Current moving-average breadth reading

        Raises:
            ApiError: Invalid request: a parameter, symbol, interval, cursor or time range failed validation. See
                ``error_code``. Authentication required: the API key is missing or invalid. The dataset is not included
                with the key's plan. The body names the datatype, the plans that include it and where to upgrade. A
                refused request is not charged. Not found. ``not_found``: the resource id is unknown.
                ``unsupported_for_venue``: the venue does not offer this datatype (``available_on`` names where it is
                served). ``route_not_found``: no route matches the path. Rate limit, concurrency limit or monthly
                credits exceeded. See ``error_code``. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_breadth_above_ma_current(
                n, x_archive_version0=x_archive_version0, request_options=request_options
            ),
        )

    async def get_breadth_above_vwap(
        self,
        *,
        start: TimeInput | TimeInputDict | None = None,
        end: TimeInput | TimeInputDict | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        interval: IntervalOrStr | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponseBreadthSnapshotArray:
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
    ) -> ApiResponseBreadthSnapshot:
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
    def get_breadth_above_ma(
        self,
        n: NVariantBhuskmOrInt,
        *,
        start: TimeInput | TimeInputDict | None = None,
        end: TimeInput | TimeInputDict | None = None,
        interval: IntervalOrStr | None = Interval._1M,
        cursor: str | None = None,
        limit: int | None = 100,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseMaBreadthReadingArray, GetBreadthAboveMaErrorBody]:
        """Get the share of Hyperliquid core perps above their n-day moving average, bucket by bucket, with the
        quartiles of how far above or below they are. ``n`` is required: 5, 20, 50 or 200. Method ``ma-breadth/1``:
        every perp Hyperliquid core has listed is a candidate from its first one-minute candle on. A candidate's price
        is its last one-minute close before the reading; one with no close in the 24 hours before is excluded as
        ``excluded_stale_price``, which is where a delisted perp is counted. Its average is the mean of its daily closes
        (each UTC day's last one-minute close, carried through a day without one) over the n UTC days before the
        reading's day; a younger perp is excluded as ``excluded_short_history``. ``value_pct`` and ``distance`` are null
        when nothing is eligible, never 0. ``coverage_ratio`` depends on n and falls as perps delist: it is not a
        data-quality measure and is not comparable with breadth above session VWAP. Included with the Build, Pro, Scale
        and Enterprise plans. A key on another plan receives 403 ``forbidden`` naming the dataset, the plans that
        include it and where to upgrade, and is not charged.

        **Coverage:** each n starts on its own date: n = 5 from 2025-03-27, n = 20 from 2025-04-11, n = 50 from
        2025-05-11 and n = 200 from 2025-10-08, each at 00:00 UTC. A window that ends before its n's start is empty with
        ``meta.coverage_from`` and ``meta.notice``; a window that straddles it is served from it.

        **Buckets:** each bucket carries its last reading, as of its end (``calculated_at``); the bucket still forming
        carries the reading as of the newest settled minute, about 4 minutes before now. Percentages are never averaged
        across buckets. Buckets open on UTC epoch boundaries (``1d`` is the UTC day).

        **Pagination:** a page holds up to ``limit`` buckets whose open is in ``[start, end]``, oldest first. Set both
        ``start`` and ``end`` when paging, because the default window moves with the clock, and pass
        ``meta.next_cursor`` back with the other parameters unchanged until ``meta.has_more`` is ``false``. The cursor
        is opaque and is not a ``calculated_at`` value.

        **Finality:** ``is_final`` is true once every candle the reading uses is final; such a reading changes only if
        those candles are rebuilt.

        **Credits:** 1 credit per request.

        Args:
            n: The moving average's length in days. Required; there is no default, because each length answers a
                different question and starts on its own date.
            start: Start of the window, inclusive. Defaults to 24 hours before ``end``, so set it explicitly when
                paging: the default moves with the clock. Accepts Unix milliseconds or an RFC 3339 UTC string such as
                ``2026-01-01T00:00:00Z``.
            end: End of the window, inclusive. Defaults to now. Accepts Unix milliseconds or an RFC 3339 UTC string such
                as ``2026-01-01T00:00:00Z``.
            interval: Bucket width (default: 1m), on UTC epoch boundaries. Each bucket carries its last reading;
                percentages are never averaged.
            cursor: Opaque pagination cursor: pass ``meta.next_cursor`` from the previous page unchanged, with the same
                filters. Omit it for the first page.
            limit: Buckets per page (default: 100, max: 1,000). A larger value is read as 1,000.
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
            url_template=self._server.default("/v1/hyperliquid/breadth/above-ma"),
            query_params=[
                param[NVariantBhuskmOrInt]("n", n),
                param[TimeInput | TimeInputDict | None]("start", start),
                param[TimeInput | TimeInputDict | None]("end", end),
                param[IntervalOrStr | None]("interval", interval),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
            ],
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseMaBreadthReadingArray],
            error_mapper=get_breadth_above_ma_error_mapper,
            request_options=request_options,
        )

    def get_breadth_above_ma_current(
        self,
        n: NVariantBhuskmOrInt,
        *,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseMaBreadthReading, GetBreadthAboveMaCurrentErrorBody]:
        """Get the newest one-minute reading of the share of Hyperliquid core perps above their n-day moving average, as
        of the newest settled minute, about 4 minutes before now. It takes ``n`` only and answers 400
        ``invalid_parameter`` for any window parameter; use the history route for a window. ``n`` is required: 5, 20, 50
        or 200. Method ``ma-breadth/1``: every perp Hyperliquid core has listed is a candidate from its first one-minute
        candle on. A candidate's price is its last one-minute close before the reading; one with no close in the 24
        hours before is excluded as ``excluded_stale_price``, which is where a delisted perp is counted. Its average is
        the mean of its daily closes (each UTC day's last one-minute close, carried through a day without one) over the
        n UTC days before the reading's day; a younger perp is excluded as ``excluded_short_history``. ``value_pct`` and
        ``distance`` are null when nothing is eligible, never 0. ``coverage_ratio`` depends on n and falls as perps
        delist: it is not a data-quality measure and is not comparable with breadth above session VWAP. Included with
        the Build, Pro, Scale and Enterprise plans. A key on another plan receives 403 ``forbidden`` naming the dataset,
        the plans that include it and where to upgrade, and is not charged.

        **Coverage:** each n starts on its own date: n = 5 from 2025-03-27, n = 20 from 2025-04-11, n = 50 from
        2025-05-11 and n = 200 from 2025-10-08, each at 00:00 UTC.

        **Credits:** 1 credit per request.

        Args:
            n: The moving average's length in days. Required; there is no default, because each length answers a
                different question and starts on its own date.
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
            url_template=self._server.default("/v1/hyperliquid/breadth/above-ma/current"),
            query_params=[param[NVariantBhuskmOrInt]("n", n)],
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseMaBreadthReading],
            error_mapper=get_breadth_above_ma_current_error_mapper,
            request_options=request_options,
        )

    def get_breadth_above_vwap(
        self,
        *,
        start: TimeInput | TimeInputDict | None = None,
        end: TimeInput | TimeInputDict | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        interval: IntervalOrStr | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseBreadthSnapshotArray, GetBreadthAboveVwapErrorBody]:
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
                param[IntervalOrStr | None]("interval", interval),
            ],
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseBreadthSnapshotArray],
            error_mapper=get_breadth_above_vwap_error_mapper,
            request_options=request_options,
        )

    def get_breadth_above_vwap_current(
        self,
        *,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseBreadthSnapshot, GetBreadthAboveVwapCurrentErrorBody]:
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
            decoder=json_decoder[ApiResponseBreadthSnapshot],
            error_mapper=get_breadth_above_vwap_current_error_mapper,
            request_options=request_options,
        )


class AsyncHyperliquidBreadthWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_breadth_above_ma(
        self,
        n: NVariantBhuskmOrInt,
        *,
        start: TimeInput | TimeInputDict | None = None,
        end: TimeInput | TimeInputDict | None = None,
        interval: IntervalOrStr | None = Interval._1M,
        cursor: str | None = None,
        limit: int | None = 100,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseMaBreadthReadingArray, GetBreadthAboveMaErrorBody]:
        """Get the share of Hyperliquid core perps above their n-day moving average, bucket by bucket, with the
        quartiles of how far above or below they are. ``n`` is required: 5, 20, 50 or 200. Method ``ma-breadth/1``:
        every perp Hyperliquid core has listed is a candidate from its first one-minute candle on. A candidate's price
        is its last one-minute close before the reading; one with no close in the 24 hours before is excluded as
        ``excluded_stale_price``, which is where a delisted perp is counted. Its average is the mean of its daily closes
        (each UTC day's last one-minute close, carried through a day without one) over the n UTC days before the
        reading's day; a younger perp is excluded as ``excluded_short_history``. ``value_pct`` and ``distance`` are null
        when nothing is eligible, never 0. ``coverage_ratio`` depends on n and falls as perps delist: it is not a
        data-quality measure and is not comparable with breadth above session VWAP. Included with the Build, Pro, Scale
        and Enterprise plans. A key on another plan receives 403 ``forbidden`` naming the dataset, the plans that
        include it and where to upgrade, and is not charged.

        **Coverage:** each n starts on its own date: n = 5 from 2025-03-27, n = 20 from 2025-04-11, n = 50 from
        2025-05-11 and n = 200 from 2025-10-08, each at 00:00 UTC. A window that ends before its n's start is empty with
        ``meta.coverage_from`` and ``meta.notice``; a window that straddles it is served from it.

        **Buckets:** each bucket carries its last reading, as of its end (``calculated_at``); the bucket still forming
        carries the reading as of the newest settled minute, about 4 minutes before now. Percentages are never averaged
        across buckets. Buckets open on UTC epoch boundaries (``1d`` is the UTC day).

        **Pagination:** a page holds up to ``limit`` buckets whose open is in ``[start, end]``, oldest first. Set both
        ``start`` and ``end`` when paging, because the default window moves with the clock, and pass
        ``meta.next_cursor`` back with the other parameters unchanged until ``meta.has_more`` is ``false``. The cursor
        is opaque and is not a ``calculated_at`` value.

        **Finality:** ``is_final`` is true once every candle the reading uses is final; such a reading changes only if
        those candles are rebuilt.

        **Credits:** 1 credit per request.

        Args:
            n: The moving average's length in days. Required; there is no default, because each length answers a
                different question and starts on its own date.
            start: Start of the window, inclusive. Defaults to 24 hours before ``end``, so set it explicitly when
                paging: the default moves with the clock. Accepts Unix milliseconds or an RFC 3339 UTC string such as
                ``2026-01-01T00:00:00Z``.
            end: End of the window, inclusive. Defaults to now. Accepts Unix milliseconds or an RFC 3339 UTC string such
                as ``2026-01-01T00:00:00Z``.
            interval: Bucket width (default: 1m), on UTC epoch boundaries. Each bucket carries its last reading;
                percentages are never averaged.
            cursor: Opaque pagination cursor: pass ``meta.next_cursor`` from the previous page unchanged, with the same
                filters. Omit it for the first page.
            limit: Buckets per page (default: 100, max: 1,000). A larger value is read as 1,000.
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
            url_template=self._server.default("/v1/hyperliquid/breadth/above-ma"),
            query_params=[
                param[NVariantBhuskmOrInt]("n", n),
                param[TimeInput | TimeInputDict | None]("start", start),
                param[TimeInput | TimeInputDict | None]("end", end),
                param[IntervalOrStr | None]("interval", interval),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
            ],
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseMaBreadthReadingArray],
            error_mapper=get_breadth_above_ma_error_mapper,
            request_options=request_options,
        )

    async def get_breadth_above_ma_current(
        self,
        n: NVariantBhuskmOrInt,
        *,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseMaBreadthReading, GetBreadthAboveMaCurrentErrorBody]:
        """Get the newest one-minute reading of the share of Hyperliquid core perps above their n-day moving average, as
        of the newest settled minute, about 4 minutes before now. It takes ``n`` only and answers 400
        ``invalid_parameter`` for any window parameter; use the history route for a window. ``n`` is required: 5, 20, 50
        or 200. Method ``ma-breadth/1``: every perp Hyperliquid core has listed is a candidate from its first one-minute
        candle on. A candidate's price is its last one-minute close before the reading; one with no close in the 24
        hours before is excluded as ``excluded_stale_price``, which is where a delisted perp is counted. Its average is
        the mean of its daily closes (each UTC day's last one-minute close, carried through a day without one) over the
        n UTC days before the reading's day; a younger perp is excluded as ``excluded_short_history``. ``value_pct`` and
        ``distance`` are null when nothing is eligible, never 0. ``coverage_ratio`` depends on n and falls as perps
        delist: it is not a data-quality measure and is not comparable with breadth above session VWAP. Included with
        the Build, Pro, Scale and Enterprise plans. A key on another plan receives 403 ``forbidden`` naming the dataset,
        the plans that include it and where to upgrade, and is not charged.

        **Coverage:** each n starts on its own date: n = 5 from 2025-03-27, n = 20 from 2025-04-11, n = 50 from
        2025-05-11 and n = 200 from 2025-10-08, each at 00:00 UTC.

        **Credits:** 1 credit per request.

        Args:
            n: The moving average's length in days. Required; there is no default, because each length answers a
                different question and starts on its own date.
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
            url_template=self._server.default("/v1/hyperliquid/breadth/above-ma/current"),
            query_params=[param[NVariantBhuskmOrInt]("n", n)],
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseMaBreadthReading],
            error_mapper=get_breadth_above_ma_current_error_mapper,
            request_options=request_options,
        )

    async def get_breadth_above_vwap(
        self,
        *,
        start: TimeInput | TimeInputDict | None = None,
        end: TimeInput | TimeInputDict | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        interval: IntervalOrStr | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseBreadthSnapshotArray, GetBreadthAboveVwapErrorBody]:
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
                param[IntervalOrStr | None]("interval", interval),
            ],
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseBreadthSnapshotArray],
            error_mapper=get_breadth_above_vwap_error_mapper,
            request_options=request_options,
        )

    async def get_breadth_above_vwap_current(
        self,
        *,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseBreadthSnapshot, GetBreadthAboveVwapCurrentErrorBody]:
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
            decoder=async_json_decoder[ApiResponseBreadthSnapshot],
            error_mapper=get_breadth_above_vwap_current_error_mapper,
            request_options=request_options,
        )
