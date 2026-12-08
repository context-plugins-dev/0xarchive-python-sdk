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
from ..errors.get_hip3_all_positions_error import GetHip3AllPositionsErrorBody, get_hip3_all_positions_error_mapper
from ..errors.get_hip3_market_positions_error import (
    GetHip3MarketPositionsErrorBody,
    get_hip3_market_positions_error_mapper,
)
from ..errors.get_hip3_market_positions_summary_error import (
    GetHip3MarketPositionsSummaryErrorBody,
    get_hip3_market_positions_summary_error_mapper,
)
from ..errors.get_hip3_wallet_account_error import GetHip3WalletAccountErrorBody, get_hip3_wallet_account_error_mapper
from ..errors.get_hip3_wallet_account_history_error import (
    GetHip3WalletAccountHistoryErrorBody,
    get_hip3_wallet_account_history_error_mapper,
)
from ..errors.get_hip3_wallet_funding_error import GetHip3WalletFundingErrorBody, get_hip3_wallet_funding_error_mapper
from ..errors.get_hip3_wallet_position_changes_error import (
    GetHip3WalletPositionChangesErrorBody,
    get_hip3_wallet_position_changes_error_mapper,
)
from ..errors.get_hip3_wallet_positions_error import (
    GetHip3WalletPositionsErrorBody,
    get_hip3_wallet_positions_error_mapper,
)
from ..errors.get_hip3_wallet_positions_history_error import (
    GetHip3WalletPositionsHistoryErrorBody,
    get_hip3_wallet_positions_history_error_mapper,
)
from ..models.api_response_account_summary_array import ApiResponseAccountSummaryArray
from ..models.api_response_funding_payment_array import ApiResponseFundingPaymentArray
from ..models.api_response_market_position_array import ApiResponseMarketPositionArray
from ..models.api_response_market_positions_summary_array import ApiResponseMarketPositionsSummaryArray
from ..models.api_response_position_array import ApiResponsePositionArray
from ..models.api_response_position_change_array import ApiResponsePositionChangeArray
from ..models.api_response_wallet_positions import ApiResponseWalletPositions
from ..models.enums.format import FormatOrStr
from ..models.enums.side0_xarchive_hip3_builder_perps_positions_api import (
    Side0XarchiveHip3BuilderPerpsPositionsApiOrStr,
)
from ..models.enums.x_archive_version0 import XArchiveVersion0OrStr
from ..models.unions.time_input import TimeInput, TimeInputDict
from ..server.server import Server


class Hip3BuilderPerpsPositions:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = Hip3BuilderPerpsPositionsWithRawResponse(client, server, auth)

    def get_hip3_all_positions(
        self,
        *,
        hour: int | None = None,
        limit: int | None = 1000,
        cursor: str | None = None,
        format_: FormatOrStr | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponseMarketPositionArray:
        """Every open position across all markets at one committed hourly snapshot (default: the latest), for bulk
        loading. Each row carries ``snapshot_ts``. Billed at 1 credit per 1,000 rows returned, minimum 1 credit per
        request.

        Args:
            hour: Committed hourly snapshot to read, as an exact UTC hour in Unix milliseconds. Defaults to the latest
                committed hour.
            limit: Maximum rows per page (default 1000; max 2000 as JSON, 50,000 as Arrow).
            cursor: Opaque pagination cursor: pass ``meta.next_cursor`` from the previous page unchanged, with the same
                filters. Omit it for the first page. Keep every other parameter unchanged.
            format_: ``arrow`` returns an Apache Arrow IPC stream (``application/vnd.apache.arrow.stream``) with up to
                50,000 rows per page and the page metadata in the ``x-count``, ``x-next-cursor``, and
                ``x-schema-version: positions.v1`` headers, where Arrow output is enabled for this route; otherwise the
                response is JSON. Sending ``Accept: application/vnd.apache.arrow.stream`` has the same effect.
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
            Get all HIP-3 positions

        Raises:
            ApiError: Invalid request: a parameter, symbol, interval, cursor or time range failed validation. See
                ``error_code``. Authentication required: the API key is missing or invalid. The request is outside the
                plan's history window or per-request span, or the key is not allowed to make it. Not found.
                ``not_found``: the resource id is unknown. ``unsupported_for_venue``: the venue does not offer this
                datatype (``available_on`` names where it is served). ``route_not_found``: no route matches the path.
                The snapshot a market cursor was paging has been replaced or has expired (``error_code``
                ``snapshot_advanced``). Restart pagination without a cursor. Rate limit, concurrency limit or monthly
                credits exceeded. See ``error_code``. Positions, pagination, or an as-of reconstruction are temporarily
                unavailable (``error_code`` ``positions_unavailable``, ``pagination_unavailable``, or
                ``reconstruction_unavailable``). Retry shortly. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.get_hip3_all_positions(
                hour=hour,
                limit=limit,
                cursor=cursor,
                format_=format_,
                x_archive_version0=x_archive_version0,
                request_options=request_options,
            ),
        )

    def get_hip3_market_positions(
        self,
        symbol: str,
        *,
        hour: int | None = None,
        side: Side0XarchiveHip3BuilderPerpsPositionsApiOrStr | None = None,
        min_value: float | None = None,
        limit: int | None = 100,
        cursor: str | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponseMarketPositionArray:
        """Every open position in one market at the latest live snapshot, or at the committed hourly snapshot ``hour``,
        sorted by position value, largest first. The first page carries ``meta.totals`` over the whole filtered set.
        Billed at 1 credit per 1,000 rows returned, minimum 1 credit per request.

        Args:
            symbol: HIP-3 symbol in ``dex:COIN`` form (e.g. xyz:TSLA).
            hour: Committed hourly snapshot to read, as an exact UTC hour in Unix milliseconds. Echoed as
                ``meta.snapshot_ts``. Defaults to the latest live snapshot.
            side: Only long or only short positions.
            min_value: Only positions worth at least this much in USD.
            limit: Maximum rows per page (default 100, max 2000).
            cursor: Opaque pagination cursor: pass ``meta.next_cursor`` from the previous page unchanged, with the same
                filters. Omit it for the first page. Keep every other parameter unchanged.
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
            Get HIP-3 market positions

        Raises:
            ApiError: Invalid request: a parameter, symbol, interval, cursor or time range failed validation. See
                ``error_code``. Authentication required: the API key is missing or invalid. The request is outside the
                plan's history window or per-request span, or the key is not allowed to make it. Not found.
                ``not_found``: the resource id is unknown. ``unsupported_for_venue``: the venue does not offer this
                datatype (``available_on`` names where it is served). ``route_not_found``: no route matches the path.
                The snapshot a market cursor was paging has been replaced or has expired (``error_code``
                ``snapshot_advanced``). Restart pagination without a cursor. Rate limit, concurrency limit or monthly
                credits exceeded. See ``error_code``. Positions, pagination, or an as-of reconstruction are temporarily
                unavailable (``error_code`` ``positions_unavailable``, ``pagination_unavailable``, or
                ``reconstruction_unavailable``). Retry shortly. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.get_hip3_market_positions(
                symbol,
                hour=hour,
                side=side,
                min_value=min_value,
                limit=limit,
                cursor=cursor,
                x_archive_version0=x_archive_version0,
                request_options=request_options,
            ),
        )

    def get_hip3_market_positions_summary(
        self,
        symbol: str,
        *,
        start: TimeInput | TimeInputDict | None = None,
        end: TimeInput | TimeInputDict | None = None,
        limit: int | None = 100,
        cursor: str | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponseMarketPositionsSummaryArray:
        """Long and short counts, sizes, values, average entries, and top-10 concentration for one market. Without
        ``start`` and ``end``, one point at the latest live snapshot; with them, one point per committed hour in
        ``[start, end)``, at most 168 hours per page. Billed at 1 credit per 1,000 rows returned, minimum 1 credit per
        request.

        Args:
            symbol: HIP-3 symbol in ``dex:COIN`` form (e.g. xyz:TSLA).
            start: Inclusive start. Defaults to 24 hours before ``end``. Accepts Unix milliseconds or an RFC 3339 UTC
                string such as ``2026-01-01T00:00:00Z``.
            end: Exclusive end. Defaults to now. Accepts Unix milliseconds or an RFC 3339 UTC string such as
                ``2026-01-01T00:00:00Z``.
            limit: Maximum rows per page (default 100, max 2000).
            cursor: Opaque pagination cursor: pass ``meta.next_cursor`` from the previous page unchanged, with the same
                filters. Omit it for the first page. Keep every other parameter unchanged.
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
            Get HIP-3 market positions summary

        Raises:
            ApiError: Invalid request: a parameter, symbol, interval, cursor or time range failed validation. See
                ``error_code``. Authentication required: the API key is missing or invalid. The request is outside the
                plan's history window or per-request span, or the key is not allowed to make it. Not found.
                ``not_found``: the resource id is unknown. ``unsupported_for_venue``: the venue does not offer this
                datatype (``available_on`` names where it is served). ``route_not_found``: no route matches the path.
                Rate limit, concurrency limit or monthly credits exceeded. See ``error_code``. Positions, pagination, or
                an as-of reconstruction are temporarily unavailable (``error_code`` ``positions_unavailable``,
                ``pagination_unavailable``, or ``reconstruction_unavailable``). Retry shortly. ``error`` is
                ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.get_hip3_market_positions_summary(
                symbol,
                start=start,
                end=end,
                limit=limit,
                cursor=cursor,
                x_archive_version0=x_archive_version0,
                request_options=request_options,
            ),
        )

    def get_hip3_wallet_account(
        self,
        address: str,
        *,
        dex: str | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponseAccountSummaryArray:
        """Clearinghouse account summary of one wallet at the latest live snapshot: account value, margin used, and
        position totals. HIP-3 keeps one account per dex: the response has one row per dex, or one row with ``dex``.
        Billed at 1 credit per request.

        Args:
            address: Wallet address: 0x followed by 40 hex characters (case-insensitive).
            dex: Restrict to one HIP-3 dex (for example ``xyz``).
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
            Get HIP-3 wallet account summary

        Raises:
            ApiError: Invalid request: a parameter, symbol, interval, cursor or time range failed validation. See
                ``error_code``. Authentication required: the API key is missing or invalid. Rate limit, concurrency
                limit or monthly credits exceeded. See ``error_code``. Positions, pagination, or an as-of reconstruction
                are temporarily unavailable (``error_code`` ``positions_unavailable``, ``pagination_unavailable``, or
                ``reconstruction_unavailable``). Retry shortly. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.get_hip3_wallet_account(
                address, dex=dex, x_archive_version0=x_archive_version0, request_options=request_options
            ),
        )

    def get_hip3_wallet_account_history(
        self,
        address: str,
        *,
        start: TimeInput | TimeInputDict | None = None,
        end: TimeInput | TimeInputDict | None = None,
        dex: str | None = None,
        limit: int | None = 500,
        cursor: str | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponseAccountSummaryArray:
        """Hourly account summaries of one wallet in ``[start, end)``, each with ``snapshot_ts``. Takes no ``symbol``
        filter. Hourly history starts June 7, 2026 18:00 UTC. Billed at 1 credit per request.

        Args:
            address: Wallet address: 0x followed by 40 hex characters (case-insensitive).
            start: Inclusive start. Defaults to 24 hours before ``end``. Accepts Unix milliseconds or an RFC 3339 UTC
                string such as ``2026-01-01T00:00:00Z``.
            end: Exclusive end. Defaults to now. Accepts Unix milliseconds or an RFC 3339 UTC string such as
                ``2026-01-01T00:00:00Z``.
            dex: Restrict to one HIP-3 dex (for example ``xyz``).
            limit: Maximum rows per page (default 500, max 5000).
            cursor: Opaque pagination cursor: pass ``meta.next_cursor`` from the previous page unchanged, with the same
                filters. Omit it for the first page. Keep every other parameter unchanged.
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
            Get HIP-3 wallet account history

        Raises:
            ApiError: Invalid request: a parameter, symbol, interval, cursor or time range failed validation. See
                ``error_code``. Authentication required: the API key is missing or invalid. The request is outside the
                plan's history window or per-request span, or the key is not allowed to make it. Rate limit, concurrency
                limit or monthly credits exceeded. See ``error_code``. Positions, pagination, or an as-of reconstruction
                are temporarily unavailable (``error_code`` ``positions_unavailable``, ``pagination_unavailable``, or
                ``reconstruction_unavailable``). Retry shortly. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.get_hip3_wallet_account_history(
                address,
                start=start,
                end=end,
                dex=dex,
                limit=limit,
                cursor=cursor,
                x_archive_version0=x_archive_version0,
                request_options=request_options,
            ),
        )

    def get_hip3_wallet_funding(
        self,
        address: str,
        *,
        start: TimeInput | TimeInputDict | None = None,
        end: TimeInput | TimeInputDict | None = None,
        symbol: str | None = None,
        dex: str | None = None,
        limit: int | None = 500,
        cursor: str | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponseFundingPaymentArray:
        """Funding one wallet paid or received in ``[start, end)`` on HIP-3 dex markets: one row per position per hourly
        settlement, ordered by timestamp, then symbol. ``funding_amount`` is the wallet's cash flow in the market's
        collateral: positive when received, negative when paid. One request covers at most 31 days; page through longer
        histories one window at a time. Funding payments start October 13, 2025 13:00 UTC; an empty window before that
        carries ``meta.coverage_from`` and ``meta.notice``. Billed at 1 credit per 1,000 rows returned, minimum 1 credit
        per request.

        Args:
            address: Wallet address: 0x followed by 40 hex characters (case-insensitive).
            start: Inclusive start. Defaults to 24 hours before ``end``. Accepts Unix milliseconds or an RFC 3339 UTC
                string such as ``2026-01-01T00:00:00Z``.
            end: Exclusive end. Defaults to now. At most 31 days after ``start``. Accepts Unix milliseconds or an RFC
                3339 UTC string such as ``2026-01-01T00:00:00Z``.
            symbol: Only this market, in ``dex:COIN`` form (e.g. xyz:TSLA). Must agree with ``dex`` when both are set.
            dex: Restrict to one HIP-3 dex (for example ``xyz``).
            limit: Maximum rows per page (default 500, max 5000).
            cursor: Opaque pagination cursor: pass ``meta.next_cursor`` from the previous page unchanged, with the same
                filters. Omit it for the first page. Keep every other parameter unchanged.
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
            Get HIP-3 wallet funding payments

        Raises:
            ApiError: Invalid request: a parameter, symbol, interval, cursor or time range failed validation. See
                ``error_code``. Authentication required: the API key is missing or invalid. The request is outside the
                plan's history window or per-request span, or the key is not allowed to make it. Not found.
                ``not_found``: the resource id is unknown. ``unsupported_for_venue``: the venue does not offer this
                datatype (``available_on`` names where it is served). ``route_not_found``: no route matches the path.
                Rate limit, concurrency limit or monthly credits exceeded. See ``error_code``. Funding payments or
                pagination are temporarily unavailable (``error_code`` ``positions_unavailable`` or
                ``pagination_unavailable``). Retry shortly. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.get_hip3_wallet_funding(
                address,
                start=start,
                end=end,
                symbol=symbol,
                dex=dex,
                limit=limit,
                cursor=cursor,
                x_archive_version0=x_archive_version0,
                request_options=request_options,
            ),
        )

    def get_hip3_wallet_position_changes(
        self,
        address: str,
        *,
        start: TimeInput | TimeInputDict | None = None,
        end: TimeInput | TimeInputDict | None = None,
        symbol: str | None = None,
        dex: str | None = None,
        limit: int | None = 500,
        cursor: str | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponsePositionChangeArray:
        """Position change log of one wallet in ``[start, end)``: every trade, liquidation, deleverage, or settlement
        leg with the position before and after, in timestamp order. ``end`` is clamped to ``meta.built_through``. A
        window too large to answer in time returns an error asking for a narrower one. The change log starts October 13,
        2025; hourly history starts June 7, 2026 18:00 UTC (later for some dexes); live snapshots refresh every 5
        minutes. Billed at 1 credit per 1,000 rows returned, minimum 1 credit per request.

        Args:
            address: Wallet address: 0x followed by 40 hex characters (case-insensitive).
            start: Inclusive start. Defaults to 24 hours before ``end``. Accepts Unix milliseconds or an RFC 3339 UTC
                string such as ``2026-01-01T00:00:00Z``.
            end: Exclusive end. Defaults to now. Accepts Unix milliseconds or an RFC 3339 UTC string such as
                ``2026-01-01T00:00:00Z``.
            symbol: Only this market, in ``dex:COIN`` form (e.g. xyz:TSLA). Must agree with ``dex`` when both are set.
            dex: Restrict to one HIP-3 dex (for example ``xyz``).
            limit: Maximum rows per page (default 500, max 5000).
            cursor: Opaque pagination cursor: pass ``meta.next_cursor`` from the previous page unchanged, with the same
                filters. Omit it for the first page. Keep every other parameter unchanged.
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
            Get HIP-3 wallet position changes

        Raises:
            ApiError: Invalid request: a parameter, symbol, interval, cursor or time range failed validation. See
                ``error_code``. Authentication required: the API key is missing or invalid. The request is outside the
                plan's history window or per-request span, or the key is not allowed to make it. Not found.
                ``not_found``: the resource id is unknown. ``unsupported_for_venue``: the venue does not offer this
                datatype (``available_on`` names where it is served). ``route_not_found``: no route matches the path.
                Rate limit, concurrency limit or monthly credits exceeded. See ``error_code``. Positions, pagination, or
                an as-of reconstruction are temporarily unavailable (``error_code`` ``positions_unavailable``,
                ``pagination_unavailable``, or ``reconstruction_unavailable``). Retry shortly. ``error`` is
                ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.get_hip3_wallet_position_changes(
                address,
                start=start,
                end=end,
                symbol=symbol,
                dex=dex,
                limit=limit,
                cursor=cursor,
                x_archive_version0=x_archive_version0,
                request_options=request_options,
            ),
        )

    def get_hip3_wallet_positions(
        self,
        address: str,
        *,
        timestamp: TimeInput | TimeInputDict | None = None,
        symbol: str | None = None,
        dex: str | None = None,
        limit: int | None = 500,
        cursor: str | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponseWalletPositions:
        """Open positions of one wallet: the latest live snapshot, or the state at ``timestamp``. Scope to one dex with
        ``dex`` to also get that dex's account summary. An empty result reports ``account_seen``. The change log starts
        October 13, 2025; hourly history starts June 7, 2026 18:00 UTC (later for some dexes); live snapshots refresh
        every 5 minutes. Billed at 1 credit per 1,000 rows returned, minimum 1 credit per request.

        Args:
            address: Wallet address: 0x followed by 40 hex characters (case-insensitive).
            timestamp: As-of instant: the state after every event before it. An exact hour with a committed snapshot
                serves that snapshot; any other instant is reconstructed (``meta.source: reconstructed``) and clamped to
                ``meta.built_through``. Omit for the latest live snapshot. Accepts Unix milliseconds or an RFC 3339 UTC
                string such as ``2026-01-01T00:00:00Z``.
            symbol: Only this market, in ``dex:COIN`` form (e.g. xyz:TSLA). Must agree with ``dex`` when both are set.
            dex: Restrict to one HIP-3 dex (for example ``xyz``).
            limit: Maximum rows per page (default 500, max 5000).
            cursor: Opaque pagination cursor: pass ``meta.next_cursor`` from the previous page unchanged, with the same
                filters. Omit it for the first page. Keep every other parameter unchanged.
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
            Get HIP-3 wallet positions

        Raises:
            ApiError: Invalid request: a parameter, symbol, interval, cursor or time range failed validation. See
                ``error_code``. Authentication required: the API key is missing or invalid. The request is outside the
                plan's history window or per-request span, or the key is not allowed to make it. Not found.
                ``not_found``: the resource id is unknown. ``unsupported_for_venue``: the venue does not offer this
                datatype (``available_on`` names where it is served). ``route_not_found``: no route matches the path.
                Rate limit, concurrency limit or monthly credits exceeded. See ``error_code``. Positions, pagination, or
                an as-of reconstruction are temporarily unavailable (``error_code`` ``positions_unavailable``,
                ``pagination_unavailable``, or ``reconstruction_unavailable``). Retry shortly. ``error`` is
                ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.get_hip3_wallet_positions(
                address,
                timestamp=timestamp,
                symbol=symbol,
                dex=dex,
                limit=limit,
                cursor=cursor,
                x_archive_version0=x_archive_version0,
                request_options=request_options,
            ),
        )

    def get_hip3_wallet_positions_history(
        self,
        address: str,
        *,
        start: TimeInput | TimeInputDict | None = None,
        end: TimeInput | TimeInputDict | None = None,
        symbol: str | None = None,
        dex: str | None = None,
        limit: int | None = 500,
        cursor: str | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponsePositionArray:
        """Hourly position rows of one wallet in ``[start, end)``, one row per open position per committed hour, each
        with ``snapshot_ts``. The change log starts October 13, 2025; hourly history starts June 7, 2026 18:00 UTC
        (later for some dexes); live snapshots refresh every 5 minutes. Billed at 1 credit per 1,000 rows returned,
        minimum 1 credit per request.

        Args:
            address: Wallet address: 0x followed by 40 hex characters (case-insensitive).
            start: Inclusive start. Defaults to 24 hours before ``end``. Accepts Unix milliseconds or an RFC 3339 UTC
                string such as ``2026-01-01T00:00:00Z``.
            end: Exclusive end. Defaults to now. Accepts Unix milliseconds or an RFC 3339 UTC string such as
                ``2026-01-01T00:00:00Z``.
            symbol: Only this market, in ``dex:COIN`` form (e.g. xyz:TSLA). Must agree with ``dex`` when both are set.
            dex: Restrict to one HIP-3 dex (for example ``xyz``).
            limit: Maximum rows per page (default 500, max 5000).
            cursor: Opaque pagination cursor: pass ``meta.next_cursor`` from the previous page unchanged, with the same
                filters. Omit it for the first page. Keep every other parameter unchanged.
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
            Get HIP-3 wallet position history

        Raises:
            ApiError: Invalid request: a parameter, symbol, interval, cursor or time range failed validation. See
                ``error_code``. Authentication required: the API key is missing or invalid. The request is outside the
                plan's history window or per-request span, or the key is not allowed to make it. Not found.
                ``not_found``: the resource id is unknown. ``unsupported_for_venue``: the venue does not offer this
                datatype (``available_on`` names where it is served). ``route_not_found``: no route matches the path.
                Rate limit, concurrency limit or monthly credits exceeded. See ``error_code``. Positions, pagination, or
                an as-of reconstruction are temporarily unavailable (``error_code`` ``positions_unavailable``,
                ``pagination_unavailable``, or ``reconstruction_unavailable``). Retry shortly. ``error`` is
                ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.get_hip3_wallet_positions_history(
                address,
                start=start,
                end=end,
                symbol=symbol,
                dex=dex,
                limit=limit,
                cursor=cursor,
                x_archive_version0=x_archive_version0,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> Hip3BuilderPerpsPositionsWithRawResponse:
        return self._with_raw_response


class AsyncHip3BuilderPerpsPositions:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncHip3BuilderPerpsPositionsWithRawResponse(client, server, auth)

    async def get_hip3_all_positions(
        self,
        *,
        hour: int | None = None,
        limit: int | None = 1000,
        cursor: str | None = None,
        format_: FormatOrStr | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponseMarketPositionArray:
        """Every open position across all markets at one committed hourly snapshot (default: the latest), for bulk
        loading. Each row carries ``snapshot_ts``. Billed at 1 credit per 1,000 rows returned, minimum 1 credit per
        request.

        Args:
            hour: Committed hourly snapshot to read, as an exact UTC hour in Unix milliseconds. Defaults to the latest
                committed hour.
            limit: Maximum rows per page (default 1000; max 2000 as JSON, 50,000 as Arrow).
            cursor: Opaque pagination cursor: pass ``meta.next_cursor`` from the previous page unchanged, with the same
                filters. Omit it for the first page. Keep every other parameter unchanged.
            format_: ``arrow`` returns an Apache Arrow IPC stream (``application/vnd.apache.arrow.stream``) with up to
                50,000 rows per page and the page metadata in the ``x-count``, ``x-next-cursor``, and
                ``x-schema-version: positions.v1`` headers, where Arrow output is enabled for this route; otherwise the
                response is JSON. Sending ``Accept: application/vnd.apache.arrow.stream`` has the same effect.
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
            Get all HIP-3 positions

        Raises:
            ApiError: Invalid request: a parameter, symbol, interval, cursor or time range failed validation. See
                ``error_code``. Authentication required: the API key is missing or invalid. The request is outside the
                plan's history window or per-request span, or the key is not allowed to make it. Not found.
                ``not_found``: the resource id is unknown. ``unsupported_for_venue``: the venue does not offer this
                datatype (``available_on`` names where it is served). ``route_not_found``: no route matches the path.
                The snapshot a market cursor was paging has been replaced or has expired (``error_code``
                ``snapshot_advanced``). Restart pagination without a cursor. Rate limit, concurrency limit or monthly
                credits exceeded. See ``error_code``. Positions, pagination, or an as-of reconstruction are temporarily
                unavailable (``error_code`` ``positions_unavailable``, ``pagination_unavailable``, or
                ``reconstruction_unavailable``). Retry shortly. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_hip3_all_positions(
                hour=hour,
                limit=limit,
                cursor=cursor,
                format_=format_,
                x_archive_version0=x_archive_version0,
                request_options=request_options,
            ),
        )

    async def get_hip3_market_positions(
        self,
        symbol: str,
        *,
        hour: int | None = None,
        side: Side0XarchiveHip3BuilderPerpsPositionsApiOrStr | None = None,
        min_value: float | None = None,
        limit: int | None = 100,
        cursor: str | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponseMarketPositionArray:
        """Every open position in one market at the latest live snapshot, or at the committed hourly snapshot ``hour``,
        sorted by position value, largest first. The first page carries ``meta.totals`` over the whole filtered set.
        Billed at 1 credit per 1,000 rows returned, minimum 1 credit per request.

        Args:
            symbol: HIP-3 symbol in ``dex:COIN`` form (e.g. xyz:TSLA).
            hour: Committed hourly snapshot to read, as an exact UTC hour in Unix milliseconds. Echoed as
                ``meta.snapshot_ts``. Defaults to the latest live snapshot.
            side: Only long or only short positions.
            min_value: Only positions worth at least this much in USD.
            limit: Maximum rows per page (default 100, max 2000).
            cursor: Opaque pagination cursor: pass ``meta.next_cursor`` from the previous page unchanged, with the same
                filters. Omit it for the first page. Keep every other parameter unchanged.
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
            Get HIP-3 market positions

        Raises:
            ApiError: Invalid request: a parameter, symbol, interval, cursor or time range failed validation. See
                ``error_code``. Authentication required: the API key is missing or invalid. The request is outside the
                plan's history window or per-request span, or the key is not allowed to make it. Not found.
                ``not_found``: the resource id is unknown. ``unsupported_for_venue``: the venue does not offer this
                datatype (``available_on`` names where it is served). ``route_not_found``: no route matches the path.
                The snapshot a market cursor was paging has been replaced or has expired (``error_code``
                ``snapshot_advanced``). Restart pagination without a cursor. Rate limit, concurrency limit or monthly
                credits exceeded. See ``error_code``. Positions, pagination, or an as-of reconstruction are temporarily
                unavailable (``error_code`` ``positions_unavailable``, ``pagination_unavailable``, or
                ``reconstruction_unavailable``). Retry shortly. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_hip3_market_positions(
                symbol,
                hour=hour,
                side=side,
                min_value=min_value,
                limit=limit,
                cursor=cursor,
                x_archive_version0=x_archive_version0,
                request_options=request_options,
            ),
        )

    async def get_hip3_market_positions_summary(
        self,
        symbol: str,
        *,
        start: TimeInput | TimeInputDict | None = None,
        end: TimeInput | TimeInputDict | None = None,
        limit: int | None = 100,
        cursor: str | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponseMarketPositionsSummaryArray:
        """Long and short counts, sizes, values, average entries, and top-10 concentration for one market. Without
        ``start`` and ``end``, one point at the latest live snapshot; with them, one point per committed hour in
        ``[start, end)``, at most 168 hours per page. Billed at 1 credit per 1,000 rows returned, minimum 1 credit per
        request.

        Args:
            symbol: HIP-3 symbol in ``dex:COIN`` form (e.g. xyz:TSLA).
            start: Inclusive start. Defaults to 24 hours before ``end``. Accepts Unix milliseconds or an RFC 3339 UTC
                string such as ``2026-01-01T00:00:00Z``.
            end: Exclusive end. Defaults to now. Accepts Unix milliseconds or an RFC 3339 UTC string such as
                ``2026-01-01T00:00:00Z``.
            limit: Maximum rows per page (default 100, max 2000).
            cursor: Opaque pagination cursor: pass ``meta.next_cursor`` from the previous page unchanged, with the same
                filters. Omit it for the first page. Keep every other parameter unchanged.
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
            Get HIP-3 market positions summary

        Raises:
            ApiError: Invalid request: a parameter, symbol, interval, cursor or time range failed validation. See
                ``error_code``. Authentication required: the API key is missing or invalid. The request is outside the
                plan's history window or per-request span, or the key is not allowed to make it. Not found.
                ``not_found``: the resource id is unknown. ``unsupported_for_venue``: the venue does not offer this
                datatype (``available_on`` names where it is served). ``route_not_found``: no route matches the path.
                Rate limit, concurrency limit or monthly credits exceeded. See ``error_code``. Positions, pagination, or
                an as-of reconstruction are temporarily unavailable (``error_code`` ``positions_unavailable``,
                ``pagination_unavailable``, or ``reconstruction_unavailable``). Retry shortly. ``error`` is
                ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_hip3_market_positions_summary(
                symbol,
                start=start,
                end=end,
                limit=limit,
                cursor=cursor,
                x_archive_version0=x_archive_version0,
                request_options=request_options,
            ),
        )

    async def get_hip3_wallet_account(
        self,
        address: str,
        *,
        dex: str | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponseAccountSummaryArray:
        """Clearinghouse account summary of one wallet at the latest live snapshot: account value, margin used, and
        position totals. HIP-3 keeps one account per dex: the response has one row per dex, or one row with ``dex``.
        Billed at 1 credit per request.

        Args:
            address: Wallet address: 0x followed by 40 hex characters (case-insensitive).
            dex: Restrict to one HIP-3 dex (for example ``xyz``).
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
            Get HIP-3 wallet account summary

        Raises:
            ApiError: Invalid request: a parameter, symbol, interval, cursor or time range failed validation. See
                ``error_code``. Authentication required: the API key is missing or invalid. Rate limit, concurrency
                limit or monthly credits exceeded. See ``error_code``. Positions, pagination, or an as-of reconstruction
                are temporarily unavailable (``error_code`` ``positions_unavailable``, ``pagination_unavailable``, or
                ``reconstruction_unavailable``). Retry shortly. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_hip3_wallet_account(
                address, dex=dex, x_archive_version0=x_archive_version0, request_options=request_options
            ),
        )

    async def get_hip3_wallet_account_history(
        self,
        address: str,
        *,
        start: TimeInput | TimeInputDict | None = None,
        end: TimeInput | TimeInputDict | None = None,
        dex: str | None = None,
        limit: int | None = 500,
        cursor: str | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponseAccountSummaryArray:
        """Hourly account summaries of one wallet in ``[start, end)``, each with ``snapshot_ts``. Takes no ``symbol``
        filter. Hourly history starts June 7, 2026 18:00 UTC. Billed at 1 credit per request.

        Args:
            address: Wallet address: 0x followed by 40 hex characters (case-insensitive).
            start: Inclusive start. Defaults to 24 hours before ``end``. Accepts Unix milliseconds or an RFC 3339 UTC
                string such as ``2026-01-01T00:00:00Z``.
            end: Exclusive end. Defaults to now. Accepts Unix milliseconds or an RFC 3339 UTC string such as
                ``2026-01-01T00:00:00Z``.
            dex: Restrict to one HIP-3 dex (for example ``xyz``).
            limit: Maximum rows per page (default 500, max 5000).
            cursor: Opaque pagination cursor: pass ``meta.next_cursor`` from the previous page unchanged, with the same
                filters. Omit it for the first page. Keep every other parameter unchanged.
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
            Get HIP-3 wallet account history

        Raises:
            ApiError: Invalid request: a parameter, symbol, interval, cursor or time range failed validation. See
                ``error_code``. Authentication required: the API key is missing or invalid. The request is outside the
                plan's history window or per-request span, or the key is not allowed to make it. Rate limit, concurrency
                limit or monthly credits exceeded. See ``error_code``. Positions, pagination, or an as-of reconstruction
                are temporarily unavailable (``error_code`` ``positions_unavailable``, ``pagination_unavailable``, or
                ``reconstruction_unavailable``). Retry shortly. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_hip3_wallet_account_history(
                address,
                start=start,
                end=end,
                dex=dex,
                limit=limit,
                cursor=cursor,
                x_archive_version0=x_archive_version0,
                request_options=request_options,
            ),
        )

    async def get_hip3_wallet_funding(
        self,
        address: str,
        *,
        start: TimeInput | TimeInputDict | None = None,
        end: TimeInput | TimeInputDict | None = None,
        symbol: str | None = None,
        dex: str | None = None,
        limit: int | None = 500,
        cursor: str | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponseFundingPaymentArray:
        """Funding one wallet paid or received in ``[start, end)`` on HIP-3 dex markets: one row per position per hourly
        settlement, ordered by timestamp, then symbol. ``funding_amount`` is the wallet's cash flow in the market's
        collateral: positive when received, negative when paid. One request covers at most 31 days; page through longer
        histories one window at a time. Funding payments start October 13, 2025 13:00 UTC; an empty window before that
        carries ``meta.coverage_from`` and ``meta.notice``. Billed at 1 credit per 1,000 rows returned, minimum 1 credit
        per request.

        Args:
            address: Wallet address: 0x followed by 40 hex characters (case-insensitive).
            start: Inclusive start. Defaults to 24 hours before ``end``. Accepts Unix milliseconds or an RFC 3339 UTC
                string such as ``2026-01-01T00:00:00Z``.
            end: Exclusive end. Defaults to now. At most 31 days after ``start``. Accepts Unix milliseconds or an RFC
                3339 UTC string such as ``2026-01-01T00:00:00Z``.
            symbol: Only this market, in ``dex:COIN`` form (e.g. xyz:TSLA). Must agree with ``dex`` when both are set.
            dex: Restrict to one HIP-3 dex (for example ``xyz``).
            limit: Maximum rows per page (default 500, max 5000).
            cursor: Opaque pagination cursor: pass ``meta.next_cursor`` from the previous page unchanged, with the same
                filters. Omit it for the first page. Keep every other parameter unchanged.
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
            Get HIP-3 wallet funding payments

        Raises:
            ApiError: Invalid request: a parameter, symbol, interval, cursor or time range failed validation. See
                ``error_code``. Authentication required: the API key is missing or invalid. The request is outside the
                plan's history window or per-request span, or the key is not allowed to make it. Not found.
                ``not_found``: the resource id is unknown. ``unsupported_for_venue``: the venue does not offer this
                datatype (``available_on`` names where it is served). ``route_not_found``: no route matches the path.
                Rate limit, concurrency limit or monthly credits exceeded. See ``error_code``. Funding payments or
                pagination are temporarily unavailable (``error_code`` ``positions_unavailable`` or
                ``pagination_unavailable``). Retry shortly. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_hip3_wallet_funding(
                address,
                start=start,
                end=end,
                symbol=symbol,
                dex=dex,
                limit=limit,
                cursor=cursor,
                x_archive_version0=x_archive_version0,
                request_options=request_options,
            ),
        )

    async def get_hip3_wallet_position_changes(
        self,
        address: str,
        *,
        start: TimeInput | TimeInputDict | None = None,
        end: TimeInput | TimeInputDict | None = None,
        symbol: str | None = None,
        dex: str | None = None,
        limit: int | None = 500,
        cursor: str | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponsePositionChangeArray:
        """Position change log of one wallet in ``[start, end)``: every trade, liquidation, deleverage, or settlement
        leg with the position before and after, in timestamp order. ``end`` is clamped to ``meta.built_through``. A
        window too large to answer in time returns an error asking for a narrower one. The change log starts October 13,
        2025; hourly history starts June 7, 2026 18:00 UTC (later for some dexes); live snapshots refresh every 5
        minutes. Billed at 1 credit per 1,000 rows returned, minimum 1 credit per request.

        Args:
            address: Wallet address: 0x followed by 40 hex characters (case-insensitive).
            start: Inclusive start. Defaults to 24 hours before ``end``. Accepts Unix milliseconds or an RFC 3339 UTC
                string such as ``2026-01-01T00:00:00Z``.
            end: Exclusive end. Defaults to now. Accepts Unix milliseconds or an RFC 3339 UTC string such as
                ``2026-01-01T00:00:00Z``.
            symbol: Only this market, in ``dex:COIN`` form (e.g. xyz:TSLA). Must agree with ``dex`` when both are set.
            dex: Restrict to one HIP-3 dex (for example ``xyz``).
            limit: Maximum rows per page (default 500, max 5000).
            cursor: Opaque pagination cursor: pass ``meta.next_cursor`` from the previous page unchanged, with the same
                filters. Omit it for the first page. Keep every other parameter unchanged.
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
            Get HIP-3 wallet position changes

        Raises:
            ApiError: Invalid request: a parameter, symbol, interval, cursor or time range failed validation. See
                ``error_code``. Authentication required: the API key is missing or invalid. The request is outside the
                plan's history window or per-request span, or the key is not allowed to make it. Not found.
                ``not_found``: the resource id is unknown. ``unsupported_for_venue``: the venue does not offer this
                datatype (``available_on`` names where it is served). ``route_not_found``: no route matches the path.
                Rate limit, concurrency limit or monthly credits exceeded. See ``error_code``. Positions, pagination, or
                an as-of reconstruction are temporarily unavailable (``error_code`` ``positions_unavailable``,
                ``pagination_unavailable``, or ``reconstruction_unavailable``). Retry shortly. ``error`` is
                ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_hip3_wallet_position_changes(
                address,
                start=start,
                end=end,
                symbol=symbol,
                dex=dex,
                limit=limit,
                cursor=cursor,
                x_archive_version0=x_archive_version0,
                request_options=request_options,
            ),
        )

    async def get_hip3_wallet_positions(
        self,
        address: str,
        *,
        timestamp: TimeInput | TimeInputDict | None = None,
        symbol: str | None = None,
        dex: str | None = None,
        limit: int | None = 500,
        cursor: str | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponseWalletPositions:
        """Open positions of one wallet: the latest live snapshot, or the state at ``timestamp``. Scope to one dex with
        ``dex`` to also get that dex's account summary. An empty result reports ``account_seen``. The change log starts
        October 13, 2025; hourly history starts June 7, 2026 18:00 UTC (later for some dexes); live snapshots refresh
        every 5 minutes. Billed at 1 credit per 1,000 rows returned, minimum 1 credit per request.

        Args:
            address: Wallet address: 0x followed by 40 hex characters (case-insensitive).
            timestamp: As-of instant: the state after every event before it. An exact hour with a committed snapshot
                serves that snapshot; any other instant is reconstructed (``meta.source: reconstructed``) and clamped to
                ``meta.built_through``. Omit for the latest live snapshot. Accepts Unix milliseconds or an RFC 3339 UTC
                string such as ``2026-01-01T00:00:00Z``.
            symbol: Only this market, in ``dex:COIN`` form (e.g. xyz:TSLA). Must agree with ``dex`` when both are set.
            dex: Restrict to one HIP-3 dex (for example ``xyz``).
            limit: Maximum rows per page (default 500, max 5000).
            cursor: Opaque pagination cursor: pass ``meta.next_cursor`` from the previous page unchanged, with the same
                filters. Omit it for the first page. Keep every other parameter unchanged.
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
            Get HIP-3 wallet positions

        Raises:
            ApiError: Invalid request: a parameter, symbol, interval, cursor or time range failed validation. See
                ``error_code``. Authentication required: the API key is missing or invalid. The request is outside the
                plan's history window or per-request span, or the key is not allowed to make it. Not found.
                ``not_found``: the resource id is unknown. ``unsupported_for_venue``: the venue does not offer this
                datatype (``available_on`` names where it is served). ``route_not_found``: no route matches the path.
                Rate limit, concurrency limit or monthly credits exceeded. See ``error_code``. Positions, pagination, or
                an as-of reconstruction are temporarily unavailable (``error_code`` ``positions_unavailable``,
                ``pagination_unavailable``, or ``reconstruction_unavailable``). Retry shortly. ``error`` is
                ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_hip3_wallet_positions(
                address,
                timestamp=timestamp,
                symbol=symbol,
                dex=dex,
                limit=limit,
                cursor=cursor,
                x_archive_version0=x_archive_version0,
                request_options=request_options,
            ),
        )

    async def get_hip3_wallet_positions_history(
        self,
        address: str,
        *,
        start: TimeInput | TimeInputDict | None = None,
        end: TimeInput | TimeInputDict | None = None,
        symbol: str | None = None,
        dex: str | None = None,
        limit: int | None = 500,
        cursor: str | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponsePositionArray:
        """Hourly position rows of one wallet in ``[start, end)``, one row per open position per committed hour, each
        with ``snapshot_ts``. The change log starts October 13, 2025; hourly history starts June 7, 2026 18:00 UTC
        (later for some dexes); live snapshots refresh every 5 minutes. Billed at 1 credit per 1,000 rows returned,
        minimum 1 credit per request.

        Args:
            address: Wallet address: 0x followed by 40 hex characters (case-insensitive).
            start: Inclusive start. Defaults to 24 hours before ``end``. Accepts Unix milliseconds or an RFC 3339 UTC
                string such as ``2026-01-01T00:00:00Z``.
            end: Exclusive end. Defaults to now. Accepts Unix milliseconds or an RFC 3339 UTC string such as
                ``2026-01-01T00:00:00Z``.
            symbol: Only this market, in ``dex:COIN`` form (e.g. xyz:TSLA). Must agree with ``dex`` when both are set.
            dex: Restrict to one HIP-3 dex (for example ``xyz``).
            limit: Maximum rows per page (default 500, max 5000).
            cursor: Opaque pagination cursor: pass ``meta.next_cursor`` from the previous page unchanged, with the same
                filters. Omit it for the first page. Keep every other parameter unchanged.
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
            Get HIP-3 wallet position history

        Raises:
            ApiError: Invalid request: a parameter, symbol, interval, cursor or time range failed validation. See
                ``error_code``. Authentication required: the API key is missing or invalid. The request is outside the
                plan's history window or per-request span, or the key is not allowed to make it. Not found.
                ``not_found``: the resource id is unknown. ``unsupported_for_venue``: the venue does not offer this
                datatype (``available_on`` names where it is served). ``route_not_found``: no route matches the path.
                Rate limit, concurrency limit or monthly credits exceeded. See ``error_code``. Positions, pagination, or
                an as-of reconstruction are temporarily unavailable (``error_code`` ``positions_unavailable``,
                ``pagination_unavailable``, or ``reconstruction_unavailable``). Retry shortly. ``error`` is
                ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_hip3_wallet_positions_history(
                address,
                start=start,
                end=end,
                symbol=symbol,
                dex=dex,
                limit=limit,
                cursor=cursor,
                x_archive_version0=x_archive_version0,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncHip3BuilderPerpsPositionsWithRawResponse:
        return self._with_raw_response


class Hip3BuilderPerpsPositionsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_hip3_all_positions(
        self,
        *,
        hour: int | None = None,
        limit: int | None = 1000,
        cursor: str | None = None,
        format_: FormatOrStr | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseMarketPositionArray, GetHip3AllPositionsErrorBody]:
        """Every open position across all markets at one committed hourly snapshot (default: the latest), for bulk
        loading. Each row carries ``snapshot_ts``. Billed at 1 credit per 1,000 rows returned, minimum 1 credit per
        request.

        Args:
            hour: Committed hourly snapshot to read, as an exact UTC hour in Unix milliseconds. Defaults to the latest
                committed hour.
            limit: Maximum rows per page (default 1000; max 2000 as JSON, 50,000 as Arrow).
            cursor: Opaque pagination cursor: pass ``meta.next_cursor`` from the previous page unchanged, with the same
                filters. Omit it for the first page. Keep every other parameter unchanged.
            format_: ``arrow`` returns an Apache Arrow IPC stream (``application/vnd.apache.arrow.stream``) with up to
                50,000 rows per page and the page metadata in the ``x-count``, ``x-next-cursor``, and
                ``x-schema-version: positions.v1`` headers, where Arrow output is enabled for this route; otherwise the
                response is JSON. Sending ``Accept: application/vnd.apache.arrow.stream`` has the same effect.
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
            url_template=self._server.default("/v1/hyperliquid/hip3/positions"),
            query_params=[
                param[int | None]("hour", hour),
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
                param[FormatOrStr | None]("format", format_),
            ],
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseMarketPositionArray],
            error_mapper=get_hip3_all_positions_error_mapper,
            request_options=request_options,
        )

    def get_hip3_market_positions(
        self,
        symbol: str,
        *,
        hour: int | None = None,
        side: Side0XarchiveHip3BuilderPerpsPositionsApiOrStr | None = None,
        min_value: float | None = None,
        limit: int | None = 100,
        cursor: str | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseMarketPositionArray, GetHip3MarketPositionsErrorBody]:
        """Every open position in one market at the latest live snapshot, or at the committed hourly snapshot ``hour``,
        sorted by position value, largest first. The first page carries ``meta.totals`` over the whole filtered set.
        Billed at 1 credit per 1,000 rows returned, minimum 1 credit per request.

        Args:
            symbol: HIP-3 symbol in ``dex:COIN`` form (e.g. xyz:TSLA).
            hour: Committed hourly snapshot to read, as an exact UTC hour in Unix milliseconds. Echoed as
                ``meta.snapshot_ts``. Defaults to the latest live snapshot.
            side: Only long or only short positions.
            min_value: Only positions worth at least this much in USD.
            limit: Maximum rows per page (default 100, max 2000).
            cursor: Opaque pagination cursor: pass ``meta.next_cursor`` from the previous page unchanged, with the same
                filters. Omit it for the first page. Keep every other parameter unchanged.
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
            url_template=self._server.default("/v1/hyperliquid/hip3/positions/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int | None]("hour", hour),
                param[Side0XarchiveHip3BuilderPerpsPositionsApiOrStr | None]("side", side),
                param[float | None]("min_value", min_value),
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
            ],
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseMarketPositionArray],
            error_mapper=get_hip3_market_positions_error_mapper,
            request_options=request_options,
        )

    def get_hip3_market_positions_summary(
        self,
        symbol: str,
        *,
        start: TimeInput | TimeInputDict | None = None,
        end: TimeInput | TimeInputDict | None = None,
        limit: int | None = 100,
        cursor: str | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseMarketPositionsSummaryArray, GetHip3MarketPositionsSummaryErrorBody]:
        """Long and short counts, sizes, values, average entries, and top-10 concentration for one market. Without
        ``start`` and ``end``, one point at the latest live snapshot; with them, one point per committed hour in
        ``[start, end)``, at most 168 hours per page. Billed at 1 credit per 1,000 rows returned, minimum 1 credit per
        request.

        Args:
            symbol: HIP-3 symbol in ``dex:COIN`` form (e.g. xyz:TSLA).
            start: Inclusive start. Defaults to 24 hours before ``end``. Accepts Unix milliseconds or an RFC 3339 UTC
                string such as ``2026-01-01T00:00:00Z``.
            end: Exclusive end. Defaults to now. Accepts Unix milliseconds or an RFC 3339 UTC string such as
                ``2026-01-01T00:00:00Z``.
            limit: Maximum rows per page (default 100, max 2000).
            cursor: Opaque pagination cursor: pass ``meta.next_cursor`` from the previous page unchanged, with the same
                filters. Omit it for the first page. Keep every other parameter unchanged.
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
            url_template=self._server.default("/v1/hyperliquid/hip3/positions/{symbol}/summary"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[TimeInput | TimeInputDict | None]("start", start),
                param[TimeInput | TimeInputDict | None]("end", end),
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
            ],
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseMarketPositionsSummaryArray],
            error_mapper=get_hip3_market_positions_summary_error_mapper,
            request_options=request_options,
        )

    def get_hip3_wallet_account(
        self,
        address: str,
        *,
        dex: str | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseAccountSummaryArray, GetHip3WalletAccountErrorBody]:
        """Clearinghouse account summary of one wallet at the latest live snapshot: account value, margin used, and
        position totals. HIP-3 keeps one account per dex: the response has one row per dex, or one row with ``dex``.
        Billed at 1 credit per request.

        Args:
            address: Wallet address: 0x followed by 40 hex characters (case-insensitive).
            dex: Restrict to one HIP-3 dex (for example ``xyz``).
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
            url_template=self._server.default("/v1/hyperliquid/hip3/wallets/{address}/account"),
            path_params=[param[str]("address", address)],
            query_params=[param[str | None]("dex", dex)],
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseAccountSummaryArray],
            error_mapper=get_hip3_wallet_account_error_mapper,
            request_options=request_options,
        )

    def get_hip3_wallet_account_history(
        self,
        address: str,
        *,
        start: TimeInput | TimeInputDict | None = None,
        end: TimeInput | TimeInputDict | None = None,
        dex: str | None = None,
        limit: int | None = 500,
        cursor: str | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseAccountSummaryArray, GetHip3WalletAccountHistoryErrorBody]:
        """Hourly account summaries of one wallet in ``[start, end)``, each with ``snapshot_ts``. Takes no ``symbol``
        filter. Hourly history starts June 7, 2026 18:00 UTC. Billed at 1 credit per request.

        Args:
            address: Wallet address: 0x followed by 40 hex characters (case-insensitive).
            start: Inclusive start. Defaults to 24 hours before ``end``. Accepts Unix milliseconds or an RFC 3339 UTC
                string such as ``2026-01-01T00:00:00Z``.
            end: Exclusive end. Defaults to now. Accepts Unix milliseconds or an RFC 3339 UTC string such as
                ``2026-01-01T00:00:00Z``.
            dex: Restrict to one HIP-3 dex (for example ``xyz``).
            limit: Maximum rows per page (default 500, max 5000).
            cursor: Opaque pagination cursor: pass ``meta.next_cursor`` from the previous page unchanged, with the same
                filters. Omit it for the first page. Keep every other parameter unchanged.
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
            url_template=self._server.default("/v1/hyperliquid/hip3/wallets/{address}/account/history"),
            path_params=[param[str]("address", address)],
            query_params=[
                param[TimeInput | TimeInputDict | None]("start", start),
                param[TimeInput | TimeInputDict | None]("end", end),
                param[str | None]("dex", dex),
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
            ],
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseAccountSummaryArray],
            error_mapper=get_hip3_wallet_account_history_error_mapper,
            request_options=request_options,
        )

    def get_hip3_wallet_funding(
        self,
        address: str,
        *,
        start: TimeInput | TimeInputDict | None = None,
        end: TimeInput | TimeInputDict | None = None,
        symbol: str | None = None,
        dex: str | None = None,
        limit: int | None = 500,
        cursor: str | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseFundingPaymentArray, GetHip3WalletFundingErrorBody]:
        """Funding one wallet paid or received in ``[start, end)`` on HIP-3 dex markets: one row per position per hourly
        settlement, ordered by timestamp, then symbol. ``funding_amount`` is the wallet's cash flow in the market's
        collateral: positive when received, negative when paid. One request covers at most 31 days; page through longer
        histories one window at a time. Funding payments start October 13, 2025 13:00 UTC; an empty window before that
        carries ``meta.coverage_from`` and ``meta.notice``. Billed at 1 credit per 1,000 rows returned, minimum 1 credit
        per request.

        Args:
            address: Wallet address: 0x followed by 40 hex characters (case-insensitive).
            start: Inclusive start. Defaults to 24 hours before ``end``. Accepts Unix milliseconds or an RFC 3339 UTC
                string such as ``2026-01-01T00:00:00Z``.
            end: Exclusive end. Defaults to now. At most 31 days after ``start``. Accepts Unix milliseconds or an RFC
                3339 UTC string such as ``2026-01-01T00:00:00Z``.
            symbol: Only this market, in ``dex:COIN`` form (e.g. xyz:TSLA). Must agree with ``dex`` when both are set.
            dex: Restrict to one HIP-3 dex (for example ``xyz``).
            limit: Maximum rows per page (default 500, max 5000).
            cursor: Opaque pagination cursor: pass ``meta.next_cursor`` from the previous page unchanged, with the same
                filters. Omit it for the first page. Keep every other parameter unchanged.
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
            url_template=self._server.default("/v1/hyperliquid/hip3/wallets/{address}/funding"),
            path_params=[param[str]("address", address)],
            query_params=[
                param[TimeInput | TimeInputDict | None]("start", start),
                param[TimeInput | TimeInputDict | None]("end", end),
                param[str | None]("symbol", symbol),
                param[str | None]("dex", dex),
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
            ],
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseFundingPaymentArray],
            error_mapper=get_hip3_wallet_funding_error_mapper,
            request_options=request_options,
        )

    def get_hip3_wallet_position_changes(
        self,
        address: str,
        *,
        start: TimeInput | TimeInputDict | None = None,
        end: TimeInput | TimeInputDict | None = None,
        symbol: str | None = None,
        dex: str | None = None,
        limit: int | None = 500,
        cursor: str | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponsePositionChangeArray, GetHip3WalletPositionChangesErrorBody]:
        """Position change log of one wallet in ``[start, end)``: every trade, liquidation, deleverage, or settlement
        leg with the position before and after, in timestamp order. ``end`` is clamped to ``meta.built_through``. A
        window too large to answer in time returns an error asking for a narrower one. The change log starts October 13,
        2025; hourly history starts June 7, 2026 18:00 UTC (later for some dexes); live snapshots refresh every 5
        minutes. Billed at 1 credit per 1,000 rows returned, minimum 1 credit per request.

        Args:
            address: Wallet address: 0x followed by 40 hex characters (case-insensitive).
            start: Inclusive start. Defaults to 24 hours before ``end``. Accepts Unix milliseconds or an RFC 3339 UTC
                string such as ``2026-01-01T00:00:00Z``.
            end: Exclusive end. Defaults to now. Accepts Unix milliseconds or an RFC 3339 UTC string such as
                ``2026-01-01T00:00:00Z``.
            symbol: Only this market, in ``dex:COIN`` form (e.g. xyz:TSLA). Must agree with ``dex`` when both are set.
            dex: Restrict to one HIP-3 dex (for example ``xyz``).
            limit: Maximum rows per page (default 500, max 5000).
            cursor: Opaque pagination cursor: pass ``meta.next_cursor`` from the previous page unchanged, with the same
                filters. Omit it for the first page. Keep every other parameter unchanged.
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
            url_template=self._server.default("/v1/hyperliquid/hip3/wallets/{address}/positions/changes"),
            path_params=[param[str]("address", address)],
            query_params=[
                param[TimeInput | TimeInputDict | None]("start", start),
                param[TimeInput | TimeInputDict | None]("end", end),
                param[str | None]("symbol", symbol),
                param[str | None]("dex", dex),
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
            ],
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponsePositionChangeArray],
            error_mapper=get_hip3_wallet_position_changes_error_mapper,
            request_options=request_options,
        )

    def get_hip3_wallet_positions(
        self,
        address: str,
        *,
        timestamp: TimeInput | TimeInputDict | None = None,
        symbol: str | None = None,
        dex: str | None = None,
        limit: int | None = 500,
        cursor: str | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseWalletPositions, GetHip3WalletPositionsErrorBody]:
        """Open positions of one wallet: the latest live snapshot, or the state at ``timestamp``. Scope to one dex with
        ``dex`` to also get that dex's account summary. An empty result reports ``account_seen``. The change log starts
        October 13, 2025; hourly history starts June 7, 2026 18:00 UTC (later for some dexes); live snapshots refresh
        every 5 minutes. Billed at 1 credit per 1,000 rows returned, minimum 1 credit per request.

        Args:
            address: Wallet address: 0x followed by 40 hex characters (case-insensitive).
            timestamp: As-of instant: the state after every event before it. An exact hour with a committed snapshot
                serves that snapshot; any other instant is reconstructed (``meta.source: reconstructed``) and clamped to
                ``meta.built_through``. Omit for the latest live snapshot. Accepts Unix milliseconds or an RFC 3339 UTC
                string such as ``2026-01-01T00:00:00Z``.
            symbol: Only this market, in ``dex:COIN`` form (e.g. xyz:TSLA). Must agree with ``dex`` when both are set.
            dex: Restrict to one HIP-3 dex (for example ``xyz``).
            limit: Maximum rows per page (default 500, max 5000).
            cursor: Opaque pagination cursor: pass ``meta.next_cursor`` from the previous page unchanged, with the same
                filters. Omit it for the first page. Keep every other parameter unchanged.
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
            url_template=self._server.default("/v1/hyperliquid/hip3/wallets/{address}/positions"),
            path_params=[param[str]("address", address)],
            query_params=[
                param[TimeInput | TimeInputDict | None]("timestamp", timestamp),
                param[str | None]("symbol", symbol),
                param[str | None]("dex", dex),
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
            ],
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseWalletPositions],
            error_mapper=get_hip3_wallet_positions_error_mapper,
            request_options=request_options,
        )

    def get_hip3_wallet_positions_history(
        self,
        address: str,
        *,
        start: TimeInput | TimeInputDict | None = None,
        end: TimeInput | TimeInputDict | None = None,
        symbol: str | None = None,
        dex: str | None = None,
        limit: int | None = 500,
        cursor: str | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponsePositionArray, GetHip3WalletPositionsHistoryErrorBody]:
        """Hourly position rows of one wallet in ``[start, end)``, one row per open position per committed hour, each
        with ``snapshot_ts``. The change log starts October 13, 2025; hourly history starts June 7, 2026 18:00 UTC
        (later for some dexes); live snapshots refresh every 5 minutes. Billed at 1 credit per 1,000 rows returned,
        minimum 1 credit per request.

        Args:
            address: Wallet address: 0x followed by 40 hex characters (case-insensitive).
            start: Inclusive start. Defaults to 24 hours before ``end``. Accepts Unix milliseconds or an RFC 3339 UTC
                string such as ``2026-01-01T00:00:00Z``.
            end: Exclusive end. Defaults to now. Accepts Unix milliseconds or an RFC 3339 UTC string such as
                ``2026-01-01T00:00:00Z``.
            symbol: Only this market, in ``dex:COIN`` form (e.g. xyz:TSLA). Must agree with ``dex`` when both are set.
            dex: Restrict to one HIP-3 dex (for example ``xyz``).
            limit: Maximum rows per page (default 500, max 5000).
            cursor: Opaque pagination cursor: pass ``meta.next_cursor`` from the previous page unchanged, with the same
                filters. Omit it for the first page. Keep every other parameter unchanged.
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
            url_template=self._server.default("/v1/hyperliquid/hip3/wallets/{address}/positions/history"),
            path_params=[param[str]("address", address)],
            query_params=[
                param[TimeInput | TimeInputDict | None]("start", start),
                param[TimeInput | TimeInputDict | None]("end", end),
                param[str | None]("symbol", symbol),
                param[str | None]("dex", dex),
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
            ],
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponsePositionArray],
            error_mapper=get_hip3_wallet_positions_history_error_mapper,
            request_options=request_options,
        )


class AsyncHip3BuilderPerpsPositionsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_hip3_all_positions(
        self,
        *,
        hour: int | None = None,
        limit: int | None = 1000,
        cursor: str | None = None,
        format_: FormatOrStr | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseMarketPositionArray, GetHip3AllPositionsErrorBody]:
        """Every open position across all markets at one committed hourly snapshot (default: the latest), for bulk
        loading. Each row carries ``snapshot_ts``. Billed at 1 credit per 1,000 rows returned, minimum 1 credit per
        request.

        Args:
            hour: Committed hourly snapshot to read, as an exact UTC hour in Unix milliseconds. Defaults to the latest
                committed hour.
            limit: Maximum rows per page (default 1000; max 2000 as JSON, 50,000 as Arrow).
            cursor: Opaque pagination cursor: pass ``meta.next_cursor`` from the previous page unchanged, with the same
                filters. Omit it for the first page. Keep every other parameter unchanged.
            format_: ``arrow`` returns an Apache Arrow IPC stream (``application/vnd.apache.arrow.stream``) with up to
                50,000 rows per page and the page metadata in the ``x-count``, ``x-next-cursor``, and
                ``x-schema-version: positions.v1`` headers, where Arrow output is enabled for this route; otherwise the
                response is JSON. Sending ``Accept: application/vnd.apache.arrow.stream`` has the same effect.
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
            url_template=self._server.default("/v1/hyperliquid/hip3/positions"),
            query_params=[
                param[int | None]("hour", hour),
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
                param[FormatOrStr | None]("format", format_),
            ],
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseMarketPositionArray],
            error_mapper=get_hip3_all_positions_error_mapper,
            request_options=request_options,
        )

    async def get_hip3_market_positions(
        self,
        symbol: str,
        *,
        hour: int | None = None,
        side: Side0XarchiveHip3BuilderPerpsPositionsApiOrStr | None = None,
        min_value: float | None = None,
        limit: int | None = 100,
        cursor: str | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseMarketPositionArray, GetHip3MarketPositionsErrorBody]:
        """Every open position in one market at the latest live snapshot, or at the committed hourly snapshot ``hour``,
        sorted by position value, largest first. The first page carries ``meta.totals`` over the whole filtered set.
        Billed at 1 credit per 1,000 rows returned, minimum 1 credit per request.

        Args:
            symbol: HIP-3 symbol in ``dex:COIN`` form (e.g. xyz:TSLA).
            hour: Committed hourly snapshot to read, as an exact UTC hour in Unix milliseconds. Echoed as
                ``meta.snapshot_ts``. Defaults to the latest live snapshot.
            side: Only long or only short positions.
            min_value: Only positions worth at least this much in USD.
            limit: Maximum rows per page (default 100, max 2000).
            cursor: Opaque pagination cursor: pass ``meta.next_cursor`` from the previous page unchanged, with the same
                filters. Omit it for the first page. Keep every other parameter unchanged.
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
            url_template=self._server.default("/v1/hyperliquid/hip3/positions/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int | None]("hour", hour),
                param[Side0XarchiveHip3BuilderPerpsPositionsApiOrStr | None]("side", side),
                param[float | None]("min_value", min_value),
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
            ],
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseMarketPositionArray],
            error_mapper=get_hip3_market_positions_error_mapper,
            request_options=request_options,
        )

    async def get_hip3_market_positions_summary(
        self,
        symbol: str,
        *,
        start: TimeInput | TimeInputDict | None = None,
        end: TimeInput | TimeInputDict | None = None,
        limit: int | None = 100,
        cursor: str | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseMarketPositionsSummaryArray, GetHip3MarketPositionsSummaryErrorBody]:
        """Long and short counts, sizes, values, average entries, and top-10 concentration for one market. Without
        ``start`` and ``end``, one point at the latest live snapshot; with them, one point per committed hour in
        ``[start, end)``, at most 168 hours per page. Billed at 1 credit per 1,000 rows returned, minimum 1 credit per
        request.

        Args:
            symbol: HIP-3 symbol in ``dex:COIN`` form (e.g. xyz:TSLA).
            start: Inclusive start. Defaults to 24 hours before ``end``. Accepts Unix milliseconds or an RFC 3339 UTC
                string such as ``2026-01-01T00:00:00Z``.
            end: Exclusive end. Defaults to now. Accepts Unix milliseconds or an RFC 3339 UTC string such as
                ``2026-01-01T00:00:00Z``.
            limit: Maximum rows per page (default 100, max 2000).
            cursor: Opaque pagination cursor: pass ``meta.next_cursor`` from the previous page unchanged, with the same
                filters. Omit it for the first page. Keep every other parameter unchanged.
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
            url_template=self._server.default("/v1/hyperliquid/hip3/positions/{symbol}/summary"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[TimeInput | TimeInputDict | None]("start", start),
                param[TimeInput | TimeInputDict | None]("end", end),
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
            ],
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseMarketPositionsSummaryArray],
            error_mapper=get_hip3_market_positions_summary_error_mapper,
            request_options=request_options,
        )

    async def get_hip3_wallet_account(
        self,
        address: str,
        *,
        dex: str | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseAccountSummaryArray, GetHip3WalletAccountErrorBody]:
        """Clearinghouse account summary of one wallet at the latest live snapshot: account value, margin used, and
        position totals. HIP-3 keeps one account per dex: the response has one row per dex, or one row with ``dex``.
        Billed at 1 credit per request.

        Args:
            address: Wallet address: 0x followed by 40 hex characters (case-insensitive).
            dex: Restrict to one HIP-3 dex (for example ``xyz``).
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
            url_template=self._server.default("/v1/hyperliquid/hip3/wallets/{address}/account"),
            path_params=[param[str]("address", address)],
            query_params=[param[str | None]("dex", dex)],
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseAccountSummaryArray],
            error_mapper=get_hip3_wallet_account_error_mapper,
            request_options=request_options,
        )

    async def get_hip3_wallet_account_history(
        self,
        address: str,
        *,
        start: TimeInput | TimeInputDict | None = None,
        end: TimeInput | TimeInputDict | None = None,
        dex: str | None = None,
        limit: int | None = 500,
        cursor: str | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseAccountSummaryArray, GetHip3WalletAccountHistoryErrorBody]:
        """Hourly account summaries of one wallet in ``[start, end)``, each with ``snapshot_ts``. Takes no ``symbol``
        filter. Hourly history starts June 7, 2026 18:00 UTC. Billed at 1 credit per request.

        Args:
            address: Wallet address: 0x followed by 40 hex characters (case-insensitive).
            start: Inclusive start. Defaults to 24 hours before ``end``. Accepts Unix milliseconds or an RFC 3339 UTC
                string such as ``2026-01-01T00:00:00Z``.
            end: Exclusive end. Defaults to now. Accepts Unix milliseconds or an RFC 3339 UTC string such as
                ``2026-01-01T00:00:00Z``.
            dex: Restrict to one HIP-3 dex (for example ``xyz``).
            limit: Maximum rows per page (default 500, max 5000).
            cursor: Opaque pagination cursor: pass ``meta.next_cursor`` from the previous page unchanged, with the same
                filters. Omit it for the first page. Keep every other parameter unchanged.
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
            url_template=self._server.default("/v1/hyperliquid/hip3/wallets/{address}/account/history"),
            path_params=[param[str]("address", address)],
            query_params=[
                param[TimeInput | TimeInputDict | None]("start", start),
                param[TimeInput | TimeInputDict | None]("end", end),
                param[str | None]("dex", dex),
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
            ],
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseAccountSummaryArray],
            error_mapper=get_hip3_wallet_account_history_error_mapper,
            request_options=request_options,
        )

    async def get_hip3_wallet_funding(
        self,
        address: str,
        *,
        start: TimeInput | TimeInputDict | None = None,
        end: TimeInput | TimeInputDict | None = None,
        symbol: str | None = None,
        dex: str | None = None,
        limit: int | None = 500,
        cursor: str | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseFundingPaymentArray, GetHip3WalletFundingErrorBody]:
        """Funding one wallet paid or received in ``[start, end)`` on HIP-3 dex markets: one row per position per hourly
        settlement, ordered by timestamp, then symbol. ``funding_amount`` is the wallet's cash flow in the market's
        collateral: positive when received, negative when paid. One request covers at most 31 days; page through longer
        histories one window at a time. Funding payments start October 13, 2025 13:00 UTC; an empty window before that
        carries ``meta.coverage_from`` and ``meta.notice``. Billed at 1 credit per 1,000 rows returned, minimum 1 credit
        per request.

        Args:
            address: Wallet address: 0x followed by 40 hex characters (case-insensitive).
            start: Inclusive start. Defaults to 24 hours before ``end``. Accepts Unix milliseconds or an RFC 3339 UTC
                string such as ``2026-01-01T00:00:00Z``.
            end: Exclusive end. Defaults to now. At most 31 days after ``start``. Accepts Unix milliseconds or an RFC
                3339 UTC string such as ``2026-01-01T00:00:00Z``.
            symbol: Only this market, in ``dex:COIN`` form (e.g. xyz:TSLA). Must agree with ``dex`` when both are set.
            dex: Restrict to one HIP-3 dex (for example ``xyz``).
            limit: Maximum rows per page (default 500, max 5000).
            cursor: Opaque pagination cursor: pass ``meta.next_cursor`` from the previous page unchanged, with the same
                filters. Omit it for the first page. Keep every other parameter unchanged.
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
            url_template=self._server.default("/v1/hyperliquid/hip3/wallets/{address}/funding"),
            path_params=[param[str]("address", address)],
            query_params=[
                param[TimeInput | TimeInputDict | None]("start", start),
                param[TimeInput | TimeInputDict | None]("end", end),
                param[str | None]("symbol", symbol),
                param[str | None]("dex", dex),
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
            ],
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseFundingPaymentArray],
            error_mapper=get_hip3_wallet_funding_error_mapper,
            request_options=request_options,
        )

    async def get_hip3_wallet_position_changes(
        self,
        address: str,
        *,
        start: TimeInput | TimeInputDict | None = None,
        end: TimeInput | TimeInputDict | None = None,
        symbol: str | None = None,
        dex: str | None = None,
        limit: int | None = 500,
        cursor: str | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponsePositionChangeArray, GetHip3WalletPositionChangesErrorBody]:
        """Position change log of one wallet in ``[start, end)``: every trade, liquidation, deleverage, or settlement
        leg with the position before and after, in timestamp order. ``end`` is clamped to ``meta.built_through``. A
        window too large to answer in time returns an error asking for a narrower one. The change log starts October 13,
        2025; hourly history starts June 7, 2026 18:00 UTC (later for some dexes); live snapshots refresh every 5
        minutes. Billed at 1 credit per 1,000 rows returned, minimum 1 credit per request.

        Args:
            address: Wallet address: 0x followed by 40 hex characters (case-insensitive).
            start: Inclusive start. Defaults to 24 hours before ``end``. Accepts Unix milliseconds or an RFC 3339 UTC
                string such as ``2026-01-01T00:00:00Z``.
            end: Exclusive end. Defaults to now. Accepts Unix milliseconds or an RFC 3339 UTC string such as
                ``2026-01-01T00:00:00Z``.
            symbol: Only this market, in ``dex:COIN`` form (e.g. xyz:TSLA). Must agree with ``dex`` when both are set.
            dex: Restrict to one HIP-3 dex (for example ``xyz``).
            limit: Maximum rows per page (default 500, max 5000).
            cursor: Opaque pagination cursor: pass ``meta.next_cursor`` from the previous page unchanged, with the same
                filters. Omit it for the first page. Keep every other parameter unchanged.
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
            url_template=self._server.default("/v1/hyperliquid/hip3/wallets/{address}/positions/changes"),
            path_params=[param[str]("address", address)],
            query_params=[
                param[TimeInput | TimeInputDict | None]("start", start),
                param[TimeInput | TimeInputDict | None]("end", end),
                param[str | None]("symbol", symbol),
                param[str | None]("dex", dex),
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
            ],
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponsePositionChangeArray],
            error_mapper=get_hip3_wallet_position_changes_error_mapper,
            request_options=request_options,
        )

    async def get_hip3_wallet_positions(
        self,
        address: str,
        *,
        timestamp: TimeInput | TimeInputDict | None = None,
        symbol: str | None = None,
        dex: str | None = None,
        limit: int | None = 500,
        cursor: str | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseWalletPositions, GetHip3WalletPositionsErrorBody]:
        """Open positions of one wallet: the latest live snapshot, or the state at ``timestamp``. Scope to one dex with
        ``dex`` to also get that dex's account summary. An empty result reports ``account_seen``. The change log starts
        October 13, 2025; hourly history starts June 7, 2026 18:00 UTC (later for some dexes); live snapshots refresh
        every 5 minutes. Billed at 1 credit per 1,000 rows returned, minimum 1 credit per request.

        Args:
            address: Wallet address: 0x followed by 40 hex characters (case-insensitive).
            timestamp: As-of instant: the state after every event before it. An exact hour with a committed snapshot
                serves that snapshot; any other instant is reconstructed (``meta.source: reconstructed``) and clamped to
                ``meta.built_through``. Omit for the latest live snapshot. Accepts Unix milliseconds or an RFC 3339 UTC
                string such as ``2026-01-01T00:00:00Z``.
            symbol: Only this market, in ``dex:COIN`` form (e.g. xyz:TSLA). Must agree with ``dex`` when both are set.
            dex: Restrict to one HIP-3 dex (for example ``xyz``).
            limit: Maximum rows per page (default 500, max 5000).
            cursor: Opaque pagination cursor: pass ``meta.next_cursor`` from the previous page unchanged, with the same
                filters. Omit it for the first page. Keep every other parameter unchanged.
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
            url_template=self._server.default("/v1/hyperliquid/hip3/wallets/{address}/positions"),
            path_params=[param[str]("address", address)],
            query_params=[
                param[TimeInput | TimeInputDict | None]("timestamp", timestamp),
                param[str | None]("symbol", symbol),
                param[str | None]("dex", dex),
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
            ],
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseWalletPositions],
            error_mapper=get_hip3_wallet_positions_error_mapper,
            request_options=request_options,
        )

    async def get_hip3_wallet_positions_history(
        self,
        address: str,
        *,
        start: TimeInput | TimeInputDict | None = None,
        end: TimeInput | TimeInputDict | None = None,
        symbol: str | None = None,
        dex: str | None = None,
        limit: int | None = 500,
        cursor: str | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponsePositionArray, GetHip3WalletPositionsHistoryErrorBody]:
        """Hourly position rows of one wallet in ``[start, end)``, one row per open position per committed hour, each
        with ``snapshot_ts``. The change log starts October 13, 2025; hourly history starts June 7, 2026 18:00 UTC
        (later for some dexes); live snapshots refresh every 5 minutes. Billed at 1 credit per 1,000 rows returned,
        minimum 1 credit per request.

        Args:
            address: Wallet address: 0x followed by 40 hex characters (case-insensitive).
            start: Inclusive start. Defaults to 24 hours before ``end``. Accepts Unix milliseconds or an RFC 3339 UTC
                string such as ``2026-01-01T00:00:00Z``.
            end: Exclusive end. Defaults to now. Accepts Unix milliseconds or an RFC 3339 UTC string such as
                ``2026-01-01T00:00:00Z``.
            symbol: Only this market, in ``dex:COIN`` form (e.g. xyz:TSLA). Must agree with ``dex`` when both are set.
            dex: Restrict to one HIP-3 dex (for example ``xyz``).
            limit: Maximum rows per page (default 500, max 5000).
            cursor: Opaque pagination cursor: pass ``meta.next_cursor`` from the previous page unchanged, with the same
                filters. Omit it for the first page. Keep every other parameter unchanged.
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
            url_template=self._server.default("/v1/hyperliquid/hip3/wallets/{address}/positions/history"),
            path_params=[param[str]("address", address)],
            query_params=[
                param[TimeInput | TimeInputDict | None]("start", start),
                param[TimeInput | TimeInputDict | None]("end", end),
                param[str | None]("symbol", symbol),
                param[str | None]("dex", dex),
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
            ],
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponsePositionArray],
            error_mapper=get_hip3_wallet_positions_history_error_mapper,
            request_options=request_options,
        )
