from __future__ import annotations

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    Date,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_decoder,
    param,
    unwrap,
)
from ..errors.classify_hyperliquid_wallets_error import (
    ClassifyHyperliquidWalletsErrorBody,
    classify_hyperliquid_wallets_error_mapper,
)
from ..errors.get_hyperliquid_wallet_profile_error import (
    GetHyperliquidWalletProfileErrorBody,
    get_hyperliquid_wallet_profile_error_mapper,
)
from ..models.api_response_wallet_classify_data import ApiResponseWalletClassifyData
from ..models.api_response_wallet_profile import ApiResponseWalletProfile
from ..models.enums.order import Order, OrderOrStr
from ..models.enums.sort import Sort, SortOrStr
from ..models.enums.x_archive_version0 import XArchiveVersion0OrStr
from ..server.server import Server


class HyperliquidWallets:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = HyperliquidWalletsWithRawResponse(client, server, auth)

    def classify_hyperliquid_wallets(
        self,
        *,
        min_orders: int | None = 100,
        min_volume_usd: float | None = 0.0,
        sort: SortOrStr | None = Sort.TOTAL_ORDERS,
        order: OrderOrStr | None = Order.DESC,
        limit: int | None = 100,
        offset: int | None = 0,
        uses_twap: bool | None = None,
        uses_priority_gas: bool | None = None,
        min_cancel_rate: float | None = None,
        max_cancel_rate: float | None = None,
        date: Date | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponseWalletClassifyData:
        """Return precomputed daily behavioral metrics for active Hyperliquid wallets with filtering, sorting, and
        pagination. Explicit endpoint cost is 10 credits per request, with row-based metering applied to returned wallet
        count where enabled.

        Args:
            min_orders: Minimum order count. Default 100.
            min_volume_usd: Minimum fill volume in USD.
            sort: Metric to sort by.
            order: Sort order.
            limit: Maximum wallets to return (default: 100, max: 1000).
            offset: Pagination offset. Capped at 100000.
            uses_twap: Filter wallets by TWAP usage.
            uses_priority_gas: Filter wallets by priority-gas usage.
            min_cancel_rate: Minimum cancel rate, from 0.0 to 1.0.
            max_cancel_rate: Maximum cancel rate, from 0.0 to 1.0.
            date: Daily snapshot date (YYYY-MM-DD). Defaults to yesterday.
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
            Wallet classification results

        Raises:
            ApiError: Invalid request: a parameter, symbol, interval, cursor or time range failed validation. See
                ``error_code``. Authentication required: the API key is missing or invalid. Rate limit, concurrency
                limit or monthly credits exceeded. See ``error_code``. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.classify_hyperliquid_wallets(
                min_orders=min_orders,
                min_volume_usd=min_volume_usd,
                sort=sort,
                order=order,
                limit=limit,
                offset=offset,
                uses_twap=uses_twap,
                uses_priority_gas=uses_priority_gas,
                min_cancel_rate=min_cancel_rate,
                max_cancel_rate=max_cancel_rate,
                date=date,
                x_archive_version0=x_archive_version0,
                request_options=request_options,
            ),
        )

    def get_hyperliquid_wallet_profile(
        self,
        address: str,
        *,
        coin: str | None = None,
        hours: int | None = 24,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponseWalletProfile:
        """Behavioral metrics for one wallet on Hyperliquid perpetuals over the last ``hours``: order mix (cancel, fill,
        IOC, post-only, TP/SL, and trigger ratios), order sizes, cancel speed, fill volume and maker share, fees,
        realized PnL, liquidations, and TWAP, client order ID, priority gas, and builder usage. Without ``coin``,
        metrics come from daily aggregates: every UTC day that overlaps the window counts in full, and
        ``unique_coins_traded`` and ``unique_fill_coins`` are the largest single-day counts. With ``coin``, the window
        is exact.

        Args:
            address: Wallet address: 0x followed by 40 hex characters (case-insensitive).
            coin: Limit the metrics to one perpetual market (case-insensitive, e.g., BTC). Omit for all markets.
            hours: Lookback window in hours, from 1 to 168 (7 days). Larger values are capped at 168.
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
            Wallet behavioral metrics

        Raises:
            ApiError: Invalid request: a parameter, symbol, interval, cursor or time range failed validation. See
                ``error_code``. Authentication required: the API key is missing or invalid. The request is outside the
                plan's history window or per-request span, or the key is not allowed to make it. Without ``coin``: the
                wallet placed no orders in the window. Rate limit, concurrency limit or monthly credits exceeded. See
                ``error_code``. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.get_hyperliquid_wallet_profile(
                address, coin=coin, hours=hours, x_archive_version0=x_archive_version0, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> HyperliquidWalletsWithRawResponse:
        return self._with_raw_response


class AsyncHyperliquidWallets:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncHyperliquidWalletsWithRawResponse(client, server, auth)

    async def classify_hyperliquid_wallets(
        self,
        *,
        min_orders: int | None = 100,
        min_volume_usd: float | None = 0.0,
        sort: SortOrStr | None = Sort.TOTAL_ORDERS,
        order: OrderOrStr | None = Order.DESC,
        limit: int | None = 100,
        offset: int | None = 0,
        uses_twap: bool | None = None,
        uses_priority_gas: bool | None = None,
        min_cancel_rate: float | None = None,
        max_cancel_rate: float | None = None,
        date: Date | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponseWalletClassifyData:
        """Return precomputed daily behavioral metrics for active Hyperliquid wallets with filtering, sorting, and
        pagination. Explicit endpoint cost is 10 credits per request, with row-based metering applied to returned wallet
        count where enabled.

        Args:
            min_orders: Minimum order count. Default 100.
            min_volume_usd: Minimum fill volume in USD.
            sort: Metric to sort by.
            order: Sort order.
            limit: Maximum wallets to return (default: 100, max: 1000).
            offset: Pagination offset. Capped at 100000.
            uses_twap: Filter wallets by TWAP usage.
            uses_priority_gas: Filter wallets by priority-gas usage.
            min_cancel_rate: Minimum cancel rate, from 0.0 to 1.0.
            max_cancel_rate: Maximum cancel rate, from 0.0 to 1.0.
            date: Daily snapshot date (YYYY-MM-DD). Defaults to yesterday.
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
            Wallet classification results

        Raises:
            ApiError: Invalid request: a parameter, symbol, interval, cursor or time range failed validation. See
                ``error_code``. Authentication required: the API key is missing or invalid. Rate limit, concurrency
                limit or monthly credits exceeded. See ``error_code``. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.classify_hyperliquid_wallets(
                min_orders=min_orders,
                min_volume_usd=min_volume_usd,
                sort=sort,
                order=order,
                limit=limit,
                offset=offset,
                uses_twap=uses_twap,
                uses_priority_gas=uses_priority_gas,
                min_cancel_rate=min_cancel_rate,
                max_cancel_rate=max_cancel_rate,
                date=date,
                x_archive_version0=x_archive_version0,
                request_options=request_options,
            ),
        )

    async def get_hyperliquid_wallet_profile(
        self,
        address: str,
        *,
        coin: str | None = None,
        hours: int | None = 24,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponseWalletProfile:
        """Behavioral metrics for one wallet on Hyperliquid perpetuals over the last ``hours``: order mix (cancel, fill,
        IOC, post-only, TP/SL, and trigger ratios), order sizes, cancel speed, fill volume and maker share, fees,
        realized PnL, liquidations, and TWAP, client order ID, priority gas, and builder usage. Without ``coin``,
        metrics come from daily aggregates: every UTC day that overlaps the window counts in full, and
        ``unique_coins_traded`` and ``unique_fill_coins`` are the largest single-day counts. With ``coin``, the window
        is exact.

        Args:
            address: Wallet address: 0x followed by 40 hex characters (case-insensitive).
            coin: Limit the metrics to one perpetual market (case-insensitive, e.g., BTC). Omit for all markets.
            hours: Lookback window in hours, from 1 to 168 (7 days). Larger values are capped at 168.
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
            Wallet behavioral metrics

        Raises:
            ApiError: Invalid request: a parameter, symbol, interval, cursor or time range failed validation. See
                ``error_code``. Authentication required: the API key is missing or invalid. The request is outside the
                plan's history window or per-request span, or the key is not allowed to make it. Without ``coin``: the
                wallet placed no orders in the window. Rate limit, concurrency limit or monthly credits exceeded. See
                ``error_code``. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_hyperliquid_wallet_profile(
                address, coin=coin, hours=hours, x_archive_version0=x_archive_version0, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncHyperliquidWalletsWithRawResponse:
        return self._with_raw_response


class HyperliquidWalletsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def classify_hyperliquid_wallets(
        self,
        *,
        min_orders: int | None = 100,
        min_volume_usd: float | None = 0.0,
        sort: SortOrStr | None = Sort.TOTAL_ORDERS,
        order: OrderOrStr | None = Order.DESC,
        limit: int | None = 100,
        offset: int | None = 0,
        uses_twap: bool | None = None,
        uses_priority_gas: bool | None = None,
        min_cancel_rate: float | None = None,
        max_cancel_rate: float | None = None,
        date: Date | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseWalletClassifyData, ClassifyHyperliquidWalletsErrorBody]:
        """Return precomputed daily behavioral metrics for active Hyperliquid wallets with filtering, sorting, and
        pagination. Explicit endpoint cost is 10 credits per request, with row-based metering applied to returned wallet
        count where enabled.

        Args:
            min_orders: Minimum order count. Default 100.
            min_volume_usd: Minimum fill volume in USD.
            sort: Metric to sort by.
            order: Sort order.
            limit: Maximum wallets to return (default: 100, max: 1000).
            offset: Pagination offset. Capped at 100000.
            uses_twap: Filter wallets by TWAP usage.
            uses_priority_gas: Filter wallets by priority-gas usage.
            min_cancel_rate: Minimum cancel rate, from 0.0 to 1.0.
            max_cancel_rate: Maximum cancel rate, from 0.0 to 1.0.
            date: Daily snapshot date (YYYY-MM-DD). Defaults to yesterday.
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
            url_template=self._server.default("/v1/hyperliquid/wallets/classify"),
            query_params=[
                param[int | None]("min_orders", min_orders),
                param[float | None]("min_volume_usd", min_volume_usd),
                param[SortOrStr | None]("sort", sort),
                param[OrderOrStr | None]("order", order),
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
                param[bool | None]("uses_twap", uses_twap),
                param[bool | None]("uses_priority_gas", uses_priority_gas),
                param[float | None]("min_cancel_rate", min_cancel_rate),
                param[float | None]("max_cancel_rate", max_cancel_rate),
                param[Date | None]("date", date),
            ],
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseWalletClassifyData],
            error_mapper=classify_hyperliquid_wallets_error_mapper,
            request_options=request_options,
        )

    def get_hyperliquid_wallet_profile(
        self,
        address: str,
        *,
        coin: str | None = None,
        hours: int | None = 24,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseWalletProfile, GetHyperliquidWalletProfileErrorBody]:
        """Behavioral metrics for one wallet on Hyperliquid perpetuals over the last ``hours``: order mix (cancel, fill,
        IOC, post-only, TP/SL, and trigger ratios), order sizes, cancel speed, fill volume and maker share, fees,
        realized PnL, liquidations, and TWAP, client order ID, priority gas, and builder usage. Without ``coin``,
        metrics come from daily aggregates: every UTC day that overlaps the window counts in full, and
        ``unique_coins_traded`` and ``unique_fill_coins`` are the largest single-day counts. With ``coin``, the window
        is exact.

        Args:
            address: Wallet address: 0x followed by 40 hex characters (case-insensitive).
            coin: Limit the metrics to one perpetual market (case-insensitive, e.g., BTC). Omit for all markets.
            hours: Lookback window in hours, from 1 to 168 (7 days). Larger values are capped at 168.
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
            url_template=self._server.default("/v1/hyperliquid/wallets/{address}/profile"),
            path_params=[param[str]("address", address)],
            query_params=[param[str | None]("coin", coin), param[int | None]("hours", hours)],
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseWalletProfile],
            error_mapper=get_hyperliquid_wallet_profile_error_mapper,
            request_options=request_options,
        )


class AsyncHyperliquidWalletsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def classify_hyperliquid_wallets(
        self,
        *,
        min_orders: int | None = 100,
        min_volume_usd: float | None = 0.0,
        sort: SortOrStr | None = Sort.TOTAL_ORDERS,
        order: OrderOrStr | None = Order.DESC,
        limit: int | None = 100,
        offset: int | None = 0,
        uses_twap: bool | None = None,
        uses_priority_gas: bool | None = None,
        min_cancel_rate: float | None = None,
        max_cancel_rate: float | None = None,
        date: Date | None = None,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseWalletClassifyData, ClassifyHyperliquidWalletsErrorBody]:
        """Return precomputed daily behavioral metrics for active Hyperliquid wallets with filtering, sorting, and
        pagination. Explicit endpoint cost is 10 credits per request, with row-based metering applied to returned wallet
        count where enabled.

        Args:
            min_orders: Minimum order count. Default 100.
            min_volume_usd: Minimum fill volume in USD.
            sort: Metric to sort by.
            order: Sort order.
            limit: Maximum wallets to return (default: 100, max: 1000).
            offset: Pagination offset. Capped at 100000.
            uses_twap: Filter wallets by TWAP usage.
            uses_priority_gas: Filter wallets by priority-gas usage.
            min_cancel_rate: Minimum cancel rate, from 0.0 to 1.0.
            max_cancel_rate: Maximum cancel rate, from 0.0 to 1.0.
            date: Daily snapshot date (YYYY-MM-DD). Defaults to yesterday.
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
            url_template=self._server.default("/v1/hyperliquid/wallets/classify"),
            query_params=[
                param[int | None]("min_orders", min_orders),
                param[float | None]("min_volume_usd", min_volume_usd),
                param[SortOrStr | None]("sort", sort),
                param[OrderOrStr | None]("order", order),
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
                param[bool | None]("uses_twap", uses_twap),
                param[bool | None]("uses_priority_gas", uses_priority_gas),
                param[float | None]("min_cancel_rate", min_cancel_rate),
                param[float | None]("max_cancel_rate", max_cancel_rate),
                param[Date | None]("date", date),
            ],
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseWalletClassifyData],
            error_mapper=classify_hyperliquid_wallets_error_mapper,
            request_options=request_options,
        )

    async def get_hyperliquid_wallet_profile(
        self,
        address: str,
        *,
        coin: str | None = None,
        hours: int | None = 24,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseWalletProfile, GetHyperliquidWalletProfileErrorBody]:
        """Behavioral metrics for one wallet on Hyperliquid perpetuals over the last ``hours``: order mix (cancel, fill,
        IOC, post-only, TP/SL, and trigger ratios), order sizes, cancel speed, fill volume and maker share, fees,
        realized PnL, liquidations, and TWAP, client order ID, priority gas, and builder usage. Without ``coin``,
        metrics come from daily aggregates: every UTC day that overlaps the window counts in full, and
        ``unique_coins_traded`` and ``unique_fill_coins`` are the largest single-day counts. With ``coin``, the window
        is exact.

        Args:
            address: Wallet address: 0x followed by 40 hex characters (case-insensitive).
            coin: Limit the metrics to one perpetual market (case-insensitive, e.g., BTC). Omit for all markets.
            hours: Lookback window in hours, from 1 to 168 (7 days). Larger values are capped at 168.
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
            url_template=self._server.default("/v1/hyperliquid/wallets/{address}/profile"),
            path_params=[param[str]("address", address)],
            query_params=[param[str | None]("coin", coin), param[int | None]("hours", hours)],
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseWalletProfile],
            error_mapper=get_hyperliquid_wallet_profile_error_mapper,
            request_options=request_options,
        )
