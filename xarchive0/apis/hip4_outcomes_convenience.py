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
from ..errors.get_hip4_freshness_error import GetHip4FreshnessErrorBody, get_hip4_freshness_error_mapper
from ..errors.get_hip4_price_history_error import GetHip4PriceHistoryErrorBody, get_hip4_price_history_error_mapper
from ..errors.get_hip4_summary_error import GetHip4SummaryErrorBody, get_hip4_summary_error_mapper
from ..models.api_response_coin_freshness import ApiResponseCoinFreshness
from ..models.api_response_coin_summary import ApiResponseCoinSummary
from ..models.api_response_price_snapshot_array import ApiResponsePriceSnapshotArray
from ..models.enums.interval import IntervalOrStr
from ..models.enums.x_archive_version0 import XArchiveVersion0OrStr
from ..models.unions.time_input import TimeInput, TimeInputDict
from ..server.server import Server


class Hip4OutcomesConvenience:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = Hip4OutcomesConvenienceWithRawResponse(client, server, auth)

    def get_hip4_freshness(
        self,
        symbol: str,
        *,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponseCoinFreshness:
        """Check when HIP-4 order book, trade, and outcome-side open-interest data was last updated. The shared
        freshness envelope can describe funding and liquidations for other families; those buckets are omitted for HIP-4
        because HIP-4 has no funding dataset or liquidation endpoint.

        Args:
            symbol: HIP-4 coin id (e.g., ``0`` for outcome 0 Yes side, ``1`` for No side). The ``#``-prefixed form
                (``#0``, ``#1``) is also accepted.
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
            Data freshness for the coin

        Raises:
            ApiError: Invalid request: a parameter, symbol, interval, cursor or time range failed validation. See
                ``error_code``. Authentication required: the API key is missing or invalid. Rate limit, concurrency
                limit or monthly credits exceeded. See ``error_code``. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.get_hip4_freshness(
                symbol, x_archive_version0=x_archive_version0, request_options=request_options
            ),
        )

    def get_hip4_price_history(
        self,
        symbol: str,
        *,
        start: TimeInput | TimeInputDict | None = None,
        end: TimeInput | TimeInputDict | None = None,
        interval: IntervalOrStr | None = None,
        limit: int | None = 100,
        cursor: str | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponsePriceSnapshotArray:
        """Get mark/mid price history for a HIP-4 outcome side. Lightweight projection of open interest data. Note:
        ``mark_price`` for HIP-4 outcomes is an implied probability in [0,1], not a USD price; same field name as perps
        because Hyperliquid upstream uses ``markPx`` for both. ``oracle_price`` is omitted for HIP-4 (outcomes have no
        oracle feed).

        Args:
            symbol: HIP-4 coin id (e.g., ``0`` for outcome 0 Yes side, ``1`` for No side). The ``#``-prefixed form
                (``#0``, ``#1``) is also accepted.
            start: Start timestamp. Accepts Unix milliseconds or an RFC 3339 UTC string such as
                ``2026-01-01T00:00:00Z``.
            end: End timestamp. Accepts Unix milliseconds or an RFC 3339 UTC string such as ``2026-01-01T00:00:00Z``.
            interval: Aggregation interval
            limit: Maximum number of results (default: 100, max: 1000)
            cursor: Opaque pagination cursor: pass ``meta.next_cursor`` from the previous page unchanged, with the same
                filters. Omit it for the first page.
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
            Price history data

        Raises:
            ApiError: Invalid request: a parameter, symbol, interval, cursor or time range failed validation. See
                ``error_code``. Authentication required: the API key is missing or invalid. The request is outside the
                plan's history window or per-request span, or the key is not allowed to make it. Rate limit, concurrency
                limit or monthly credits exceeded. See ``error_code``. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.get_hip4_price_history(
                symbol,
                start=start,
                end=end,
                interval=interval,
                limit=limit,
                cursor=cursor,
                x_archive_version0=x_archive_version0,
                request_options=request_options,
            ),
        )

    def get_hip4_summary(
        self,
        symbol: str,
        *,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponseCoinSummary:
        """Get a combined market summary for a HIP-4 outcome side: latest mark price (implied probability in [0,1] for
        HIP-4, NOT USD), mid price, outcome-side open interest, and 24h volume. The shared summary schema retains
        optional funding, premium, oracle-price, and liquidation fields for compatibility across venue families; those
        fields are omitted for HIP-4 because they are not applicable. HIP-4 has no funding dataset or liquidation
        endpoint.

        Args:
            symbol: HIP-4 coin id (e.g., ``0`` for outcome 0 Yes side, ``1`` for No side). The ``#``-prefixed form
                (``#0``, ``#1``) is also accepted.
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
            Market summary for the coin

        Raises:
            ApiError: Invalid request: a parameter, symbol, interval, cursor or time range failed validation. See
                ``error_code``. Authentication required: the API key is missing or invalid. Rate limit, concurrency
                limit or monthly credits exceeded. See ``error_code``. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.get_hip4_summary(
                symbol, x_archive_version0=x_archive_version0, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> Hip4OutcomesConvenienceWithRawResponse:
        return self._with_raw_response


class AsyncHip4OutcomesConvenience:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncHip4OutcomesConvenienceWithRawResponse(client, server, auth)

    async def get_hip4_freshness(
        self,
        symbol: str,
        *,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponseCoinFreshness:
        """Check when HIP-4 order book, trade, and outcome-side open-interest data was last updated. The shared
        freshness envelope can describe funding and liquidations for other families; those buckets are omitted for HIP-4
        because HIP-4 has no funding dataset or liquidation endpoint.

        Args:
            symbol: HIP-4 coin id (e.g., ``0`` for outcome 0 Yes side, ``1`` for No side). The ``#``-prefixed form
                (``#0``, ``#1``) is also accepted.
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
            Data freshness for the coin

        Raises:
            ApiError: Invalid request: a parameter, symbol, interval, cursor or time range failed validation. See
                ``error_code``. Authentication required: the API key is missing or invalid. Rate limit, concurrency
                limit or monthly credits exceeded. See ``error_code``. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_hip4_freshness(
                symbol, x_archive_version0=x_archive_version0, request_options=request_options
            ),
        )

    async def get_hip4_price_history(
        self,
        symbol: str,
        *,
        start: TimeInput | TimeInputDict | None = None,
        end: TimeInput | TimeInputDict | None = None,
        interval: IntervalOrStr | None = None,
        limit: int | None = 100,
        cursor: str | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponsePriceSnapshotArray:
        """Get mark/mid price history for a HIP-4 outcome side. Lightweight projection of open interest data. Note:
        ``mark_price`` for HIP-4 outcomes is an implied probability in [0,1], not a USD price; same field name as perps
        because Hyperliquid upstream uses ``markPx`` for both. ``oracle_price`` is omitted for HIP-4 (outcomes have no
        oracle feed).

        Args:
            symbol: HIP-4 coin id (e.g., ``0`` for outcome 0 Yes side, ``1`` for No side). The ``#``-prefixed form
                (``#0``, ``#1``) is also accepted.
            start: Start timestamp. Accepts Unix milliseconds or an RFC 3339 UTC string such as
                ``2026-01-01T00:00:00Z``.
            end: End timestamp. Accepts Unix milliseconds or an RFC 3339 UTC string such as ``2026-01-01T00:00:00Z``.
            interval: Aggregation interval
            limit: Maximum number of results (default: 100, max: 1000)
            cursor: Opaque pagination cursor: pass ``meta.next_cursor`` from the previous page unchanged, with the same
                filters. Omit it for the first page.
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
            Price history data

        Raises:
            ApiError: Invalid request: a parameter, symbol, interval, cursor or time range failed validation. See
                ``error_code``. Authentication required: the API key is missing or invalid. The request is outside the
                plan's history window or per-request span, or the key is not allowed to make it. Rate limit, concurrency
                limit or monthly credits exceeded. See ``error_code``. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_hip4_price_history(
                symbol,
                start=start,
                end=end,
                interval=interval,
                limit=limit,
                cursor=cursor,
                x_archive_version0=x_archive_version0,
                request_options=request_options,
            ),
        )

    async def get_hip4_summary(
        self,
        symbol: str,
        *,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponseCoinSummary:
        """Get a combined market summary for a HIP-4 outcome side: latest mark price (implied probability in [0,1] for
        HIP-4, NOT USD), mid price, outcome-side open interest, and 24h volume. The shared summary schema retains
        optional funding, premium, oracle-price, and liquidation fields for compatibility across venue families; those
        fields are omitted for HIP-4 because they are not applicable. HIP-4 has no funding dataset or liquidation
        endpoint.

        Args:
            symbol: HIP-4 coin id (e.g., ``0`` for outcome 0 Yes side, ``1`` for No side). The ``#``-prefixed form
                (``#0``, ``#1``) is also accepted.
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
            Market summary for the coin

        Raises:
            ApiError: Invalid request: a parameter, symbol, interval, cursor or time range failed validation. See
                ``error_code``. Authentication required: the API key is missing or invalid. Rate limit, concurrency
                limit or monthly credits exceeded. See ``error_code``. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_hip4_summary(
                symbol, x_archive_version0=x_archive_version0, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncHip4OutcomesConvenienceWithRawResponse:
        return self._with_raw_response


class Hip4OutcomesConvenienceWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_hip4_freshness(
        self,
        symbol: str,
        *,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseCoinFreshness, GetHip4FreshnessErrorBody]:
        """Check when HIP-4 order book, trade, and outcome-side open-interest data was last updated. The shared
        freshness envelope can describe funding and liquidations for other families; those buckets are omitted for HIP-4
        because HIP-4 has no funding dataset or liquidation endpoint.

        Args:
            symbol: HIP-4 coin id (e.g., ``0`` for outcome 0 Yes side, ``1`` for No side). The ``#``-prefixed form
                (``#0``, ``#1``) is also accepted.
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
            url_template=self._server.default("/v1/hyperliquid/hip4/freshness/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseCoinFreshness],
            error_mapper=get_hip4_freshness_error_mapper,
            request_options=request_options,
        )

    def get_hip4_price_history(
        self,
        symbol: str,
        *,
        start: TimeInput | TimeInputDict | None = None,
        end: TimeInput | TimeInputDict | None = None,
        interval: IntervalOrStr | None = None,
        limit: int | None = 100,
        cursor: str | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponsePriceSnapshotArray, GetHip4PriceHistoryErrorBody]:
        """Get mark/mid price history for a HIP-4 outcome side. Lightweight projection of open interest data. Note:
        ``mark_price`` for HIP-4 outcomes is an implied probability in [0,1], not a USD price; same field name as perps
        because Hyperliquid upstream uses ``markPx`` for both. ``oracle_price`` is omitted for HIP-4 (outcomes have no
        oracle feed).

        Args:
            symbol: HIP-4 coin id (e.g., ``0`` for outcome 0 Yes side, ``1`` for No side). The ``#``-prefixed form
                (``#0``, ``#1``) is also accepted.
            start: Start timestamp. Accepts Unix milliseconds or an RFC 3339 UTC string such as
                ``2026-01-01T00:00:00Z``.
            end: End timestamp. Accepts Unix milliseconds or an RFC 3339 UTC string such as ``2026-01-01T00:00:00Z``.
            interval: Aggregation interval
            limit: Maximum number of results (default: 100, max: 1000)
            cursor: Opaque pagination cursor: pass ``meta.next_cursor`` from the previous page unchanged, with the same
                filters. Omit it for the first page.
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
            url_template=self._server.default("/v1/hyperliquid/hip4/prices/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[TimeInput | TimeInputDict | None]("start", start),
                param[TimeInput | TimeInputDict | None]("end", end),
                param[IntervalOrStr | None]("interval", interval),
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
            ],
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponsePriceSnapshotArray],
            error_mapper=get_hip4_price_history_error_mapper,
            request_options=request_options,
        )

    def get_hip4_summary(
        self,
        symbol: str,
        *,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseCoinSummary, GetHip4SummaryErrorBody]:
        """Get a combined market summary for a HIP-4 outcome side: latest mark price (implied probability in [0,1] for
        HIP-4, NOT USD), mid price, outcome-side open interest, and 24h volume. The shared summary schema retains
        optional funding, premium, oracle-price, and liquidation fields for compatibility across venue families; those
        fields are omitted for HIP-4 because they are not applicable. HIP-4 has no funding dataset or liquidation
        endpoint.

        Args:
            symbol: HIP-4 coin id (e.g., ``0`` for outcome 0 Yes side, ``1`` for No side). The ``#``-prefixed form
                (``#0``, ``#1``) is also accepted.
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
            url_template=self._server.default("/v1/hyperliquid/hip4/summary/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseCoinSummary],
            error_mapper=get_hip4_summary_error_mapper,
            request_options=request_options,
        )


class AsyncHip4OutcomesConvenienceWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_hip4_freshness(
        self,
        symbol: str,
        *,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseCoinFreshness, GetHip4FreshnessErrorBody]:
        """Check when HIP-4 order book, trade, and outcome-side open-interest data was last updated. The shared
        freshness envelope can describe funding and liquidations for other families; those buckets are omitted for HIP-4
        because HIP-4 has no funding dataset or liquidation endpoint.

        Args:
            symbol: HIP-4 coin id (e.g., ``0`` for outcome 0 Yes side, ``1`` for No side). The ``#``-prefixed form
                (``#0``, ``#1``) is also accepted.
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
            url_template=self._server.default("/v1/hyperliquid/hip4/freshness/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseCoinFreshness],
            error_mapper=get_hip4_freshness_error_mapper,
            request_options=request_options,
        )

    async def get_hip4_price_history(
        self,
        symbol: str,
        *,
        start: TimeInput | TimeInputDict | None = None,
        end: TimeInput | TimeInputDict | None = None,
        interval: IntervalOrStr | None = None,
        limit: int | None = 100,
        cursor: str | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponsePriceSnapshotArray, GetHip4PriceHistoryErrorBody]:
        """Get mark/mid price history for a HIP-4 outcome side. Lightweight projection of open interest data. Note:
        ``mark_price`` for HIP-4 outcomes is an implied probability in [0,1], not a USD price; same field name as perps
        because Hyperliquid upstream uses ``markPx`` for both. ``oracle_price`` is omitted for HIP-4 (outcomes have no
        oracle feed).

        Args:
            symbol: HIP-4 coin id (e.g., ``0`` for outcome 0 Yes side, ``1`` for No side). The ``#``-prefixed form
                (``#0``, ``#1``) is also accepted.
            start: Start timestamp. Accepts Unix milliseconds or an RFC 3339 UTC string such as
                ``2026-01-01T00:00:00Z``.
            end: End timestamp. Accepts Unix milliseconds or an RFC 3339 UTC string such as ``2026-01-01T00:00:00Z``.
            interval: Aggregation interval
            limit: Maximum number of results (default: 100, max: 1000)
            cursor: Opaque pagination cursor: pass ``meta.next_cursor`` from the previous page unchanged, with the same
                filters. Omit it for the first page.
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
            url_template=self._server.default("/v1/hyperliquid/hip4/prices/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[TimeInput | TimeInputDict | None]("start", start),
                param[TimeInput | TimeInputDict | None]("end", end),
                param[IntervalOrStr | None]("interval", interval),
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
            ],
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponsePriceSnapshotArray],
            error_mapper=get_hip4_price_history_error_mapper,
            request_options=request_options,
        )

    async def get_hip4_summary(
        self,
        symbol: str,
        *,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseCoinSummary, GetHip4SummaryErrorBody]:
        """Get a combined market summary for a HIP-4 outcome side: latest mark price (implied probability in [0,1] for
        HIP-4, NOT USD), mid price, outcome-side open interest, and 24h volume. The shared summary schema retains
        optional funding, premium, oracle-price, and liquidation fields for compatibility across venue families; those
        fields are omitted for HIP-4 because they are not applicable. HIP-4 has no funding dataset or liquidation
        endpoint.

        Args:
            symbol: HIP-4 coin id (e.g., ``0`` for outcome 0 Yes side, ``1`` for No side). The ``#``-prefixed form
                (``#0``, ``#1``) is also accepted.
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
            url_template=self._server.default("/v1/hyperliquid/hip4/summary/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseCoinSummary],
            error_mapper=get_hip4_summary_error_mapper,
            request_options=request_options,
        )
