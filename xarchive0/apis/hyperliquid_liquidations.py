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
from ..errors.get_hyperliquid_liquidation_levels_error import (
    GetHyperliquidLiquidationLevelsErrorBody,
    get_hyperliquid_liquidation_levels_error_mapper,
)
from ..errors.get_hyperliquid_liquidation_levels_history_error import (
    GetHyperliquidLiquidationLevelsHistoryErrorBody,
    get_hyperliquid_liquidation_levels_history_error_mapper,
)
from ..errors.get_hyperliquid_liquidations_by_user_error import (
    GetHyperliquidLiquidationsByUserErrorBody,
    get_hyperliquid_liquidations_by_user_error_mapper,
)
from ..errors.get_hyperliquid_liquidations_error import (
    GetHyperliquidLiquidationsErrorBody,
    get_hyperliquid_liquidations_error_mapper,
)
from ..models.api_response_liquidation_array0_x_archive_hyperliquid_liquidations_api import (
    ApiResponseLiquidationArray0XArchiveHyperliquidLiquidationsApi,
)
from ..models.api_response_liquidation_levels import ApiResponseLiquidationLevels
from ..models.api_response_liquidation_levels_history import ApiResponseLiquidationLevelsHistory
from ..models.enums.side0_x_archive_hip3_liquidations_api import Side0XArchiveHip3LiquidationsApiOrStr
from ..server.server import Server


class HyperliquidLiquidations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = HyperliquidLiquidationsWithRawResponse(client, server, auth)

    def get_hyperliquid_liquidation_levels(
        self,
        symbol: str,
        *,
        range_pct: float | None = 10.0,
        buckets: int | None = 50,
        side: Side0XArchiveHip3LiquidationsApiOrStr | None = None,
        at: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponseLiquidationLevels:
        """Projected forced-liquidation levels computed from clearinghouse positions and margin state, aggregated into
        price buckets around the snapshot mark price. Snapshots are computed roughly every 5 minutes; the response's
        snapshot_ts identifies the snapshot served. Historical snapshots are retained from 2026-07-27: use the at
        parameter for a point-in-time read, or the /history variant to enumerate snapshots with cursor pagination.
        Available on every plan; the endpoint carries a premium per-request credit cost. Note: before 2026-07-23 this
        path served a pending trigger-order map; that data now lives at /orders/{symbol}/trigger-levels.

        Args:
            symbol: Trading pair symbol.
            range_pct: Percentage range around the snapshot mid/mark price. Clamped between 1 and 50. Default 10.
            buckets: Number of price buckets. Clamped between 10 and 200. Default 50.
            side: Optional side filter. bid/buy/B keeps the long (or bid) side, ask/sell/A keeps the short (or ask)
                side; the other side is zeroed.
            at: Point-in-time read: epoch milliseconds (UTC). Serves the newest snapshot at or before this instant. Omit
                for the latest snapshot. History begins 2026-07-27; earlier instants return 404.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Get Hyperliquid liquidation levels

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_hyperliquid_liquidation_levels(
                symbol, range_pct=range_pct, buckets=buckets, side=side, at=at, request_options=request_options
            ),
        )

    def get_hyperliquid_liquidation_levels_history(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 24,
        summary: bool | None = False,
        range_pct: float | None = 10.0,
        buckets: int | None = 50,
        side: Side0XArchiveHip3LiquidationsApiOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponseLiquidationLevelsHistory:
        """Historical liquidation-levels snapshots (about every 5 minutes, retained from 2026-07-27), ascending by
        ``snapshot_ts``. Cursor pagination: pass ``start``/``end``/``limit`` and follow ``meta.next_cursor`` as the
        ``cursor`` parameter. ``summary=true`` omits only ``levels`` while retaining ``snapshot_ts``, ``block_number``,
        ``mid_price``, ``total_long``, ``total_short``, and ``flagged_notional``.

        Args:
            symbol: Trading pair symbol.
            start: Range start, epoch milliseconds inclusive. Default: 24 hours before end.
            end: Range end, epoch milliseconds inclusive. Default: now.
            cursor: Cursor from meta.next_cursor of the previous page (a snapshot_ts in epoch milliseconds, exclusive).
                The page continues strictly after it.
            limit: Snapshots per page. Default 24, maximum 100. When a page is full, meta.next_cursor carries the cursor
                for the next page.
            summary: When true, omits only ``levels`` while retaining ``snapshot_ts``, ``block_number``, ``mid_price``,
                ``total_long``, ``total_short``, and ``flagged_notional``. Cheap way to discover which snapshots exist
                before fetching full histograms.
            range_pct: Percentage range around the snapshot mid/mark price. Clamped between 1 and 50. Default 10.
            buckets: Number of price buckets. Clamped between 10 and 200. Default 50.
            side: Optional side filter. bid/buy/B keeps the long (or bid) side, ask/sell/A keeps the short (or ask)
                side; the other side is zeroed.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Get Hyperliquid liquidation levels history

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_hyperliquid_liquidation_levels_history(
                symbol,
                start=start,
                end=end,
                cursor=cursor,
                limit=limit,
                summary=summary,
                range_pct=range_pct,
                buckets=buckets,
                side=side,
                request_options=request_options,
            ),
        )

    def get_hyperliquid_liquidations(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponseLiquidationArray0XArchiveHyperliquidLiquidationsApi:
        """Get historical liquidation events for a coin. The observed global floor is July 27, 2025; exact starts vary
        by symbol.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH)
            start: Start timestamp in Unix milliseconds. Defaults to 24h ago.
            end: End timestamp in Unix milliseconds. Defaults to now.
            cursor: Cursor for pagination (format: timestamp_tradeId)
            limit: Maximum number of results (default: 100, max: 1000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Liquidation events

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_hyperliquid_liquidations(
                symbol, start=start, end=end, cursor=cursor, limit=limit, request_options=request_options
            ),
        )

    def get_hyperliquid_liquidations_by_user(
        self,
        user: str,
        *,
        start: int | None = None,
        end: int | None = None,
        symbol: str | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponseLiquidationArray0XArchiveHyperliquidLiquidationsApi:
        """Get historical liquidation events for a specific user address. Returns liquidations where the user was the
        liquidated party. The observed global floor is July 27, 2025; exact starts vary by symbol.

        Args:
            user: User wallet address (e.g., 0x...)
            start: Start timestamp in Unix milliseconds. Defaults to 24h ago.
            end: End timestamp in Unix milliseconds. Defaults to now.
            symbol: Optional symbol filter (e.g., BTC, ETH)
            cursor: Cursor for pagination (timestamp in milliseconds)
            limit: Maximum number of results (default: 100, max: 1000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            User liquidation events

        Raises:
            ApiError: Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_hyperliquid_liquidations_by_user(
                user, start=start, end=end, symbol=symbol, cursor=cursor, limit=limit, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> HyperliquidLiquidationsWithRawResponse:
        return self._with_raw_response


class AsyncHyperliquidLiquidations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncHyperliquidLiquidationsWithRawResponse(client, server, auth)

    async def get_hyperliquid_liquidation_levels(
        self,
        symbol: str,
        *,
        range_pct: float | None = 10.0,
        buckets: int | None = 50,
        side: Side0XArchiveHip3LiquidationsApiOrStr | None = None,
        at: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponseLiquidationLevels:
        """Projected forced-liquidation levels computed from clearinghouse positions and margin state, aggregated into
        price buckets around the snapshot mark price. Snapshots are computed roughly every 5 minutes; the response's
        snapshot_ts identifies the snapshot served. Historical snapshots are retained from 2026-07-27: use the at
        parameter for a point-in-time read, or the /history variant to enumerate snapshots with cursor pagination.
        Available on every plan; the endpoint carries a premium per-request credit cost. Note: before 2026-07-23 this
        path served a pending trigger-order map; that data now lives at /orders/{symbol}/trigger-levels.

        Args:
            symbol: Trading pair symbol.
            range_pct: Percentage range around the snapshot mid/mark price. Clamped between 1 and 50. Default 10.
            buckets: Number of price buckets. Clamped between 10 and 200. Default 50.
            side: Optional side filter. bid/buy/B keeps the long (or bid) side, ask/sell/A keeps the short (or ask)
                side; the other side is zeroed.
            at: Point-in-time read: epoch milliseconds (UTC). Serves the newest snapshot at or before this instant. Omit
                for the latest snapshot. History begins 2026-07-27; earlier instants return 404.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Get Hyperliquid liquidation levels

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_hyperliquid_liquidation_levels(
                symbol, range_pct=range_pct, buckets=buckets, side=side, at=at, request_options=request_options
            ),
        )

    async def get_hyperliquid_liquidation_levels_history(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 24,
        summary: bool | None = False,
        range_pct: float | None = 10.0,
        buckets: int | None = 50,
        side: Side0XArchiveHip3LiquidationsApiOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponseLiquidationLevelsHistory:
        """Historical liquidation-levels snapshots (about every 5 minutes, retained from 2026-07-27), ascending by
        ``snapshot_ts``. Cursor pagination: pass ``start``/``end``/``limit`` and follow ``meta.next_cursor`` as the
        ``cursor`` parameter. ``summary=true`` omits only ``levels`` while retaining ``snapshot_ts``, ``block_number``,
        ``mid_price``, ``total_long``, ``total_short``, and ``flagged_notional``.

        Args:
            symbol: Trading pair symbol.
            start: Range start, epoch milliseconds inclusive. Default: 24 hours before end.
            end: Range end, epoch milliseconds inclusive. Default: now.
            cursor: Cursor from meta.next_cursor of the previous page (a snapshot_ts in epoch milliseconds, exclusive).
                The page continues strictly after it.
            limit: Snapshots per page. Default 24, maximum 100. When a page is full, meta.next_cursor carries the cursor
                for the next page.
            summary: When true, omits only ``levels`` while retaining ``snapshot_ts``, ``block_number``, ``mid_price``,
                ``total_long``, ``total_short``, and ``flagged_notional``. Cheap way to discover which snapshots exist
                before fetching full histograms.
            range_pct: Percentage range around the snapshot mid/mark price. Clamped between 1 and 50. Default 10.
            buckets: Number of price buckets. Clamped between 10 and 200. Default 50.
            side: Optional side filter. bid/buy/B keeps the long (or bid) side, ask/sell/A keeps the short (or ask)
                side; the other side is zeroed.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Get Hyperliquid liquidation levels history

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_hyperliquid_liquidation_levels_history(
                symbol,
                start=start,
                end=end,
                cursor=cursor,
                limit=limit,
                summary=summary,
                range_pct=range_pct,
                buckets=buckets,
                side=side,
                request_options=request_options,
            ),
        )

    async def get_hyperliquid_liquidations(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponseLiquidationArray0XArchiveHyperliquidLiquidationsApi:
        """Get historical liquidation events for a coin. The observed global floor is July 27, 2025; exact starts vary
        by symbol.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH)
            start: Start timestamp in Unix milliseconds. Defaults to 24h ago.
            end: End timestamp in Unix milliseconds. Defaults to now.
            cursor: Cursor for pagination (format: timestamp_tradeId)
            limit: Maximum number of results (default: 100, max: 1000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Liquidation events

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_hyperliquid_liquidations(
                symbol, start=start, end=end, cursor=cursor, limit=limit, request_options=request_options
            ),
        )

    async def get_hyperliquid_liquidations_by_user(
        self,
        user: str,
        *,
        start: int | None = None,
        end: int | None = None,
        symbol: str | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponseLiquidationArray0XArchiveHyperliquidLiquidationsApi:
        """Get historical liquidation events for a specific user address. Returns liquidations where the user was the
        liquidated party. The observed global floor is July 27, 2025; exact starts vary by symbol.

        Args:
            user: User wallet address (e.g., 0x...)
            start: Start timestamp in Unix milliseconds. Defaults to 24h ago.
            end: End timestamp in Unix milliseconds. Defaults to now.
            symbol: Optional symbol filter (e.g., BTC, ETH)
            cursor: Cursor for pagination (timestamp in milliseconds)
            limit: Maximum number of results (default: 100, max: 1000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            User liquidation events

        Raises:
            ApiError: Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_hyperliquid_liquidations_by_user(
                user, start=start, end=end, symbol=symbol, cursor=cursor, limit=limit, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncHyperliquidLiquidationsWithRawResponse:
        return self._with_raw_response


class HyperliquidLiquidationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_hyperliquid_liquidation_levels(
        self,
        symbol: str,
        *,
        range_pct: float | None = 10.0,
        buckets: int | None = 50,
        side: Side0XArchiveHip3LiquidationsApiOrStr | None = None,
        at: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseLiquidationLevels, GetHyperliquidLiquidationLevelsErrorBody]:
        """Projected forced-liquidation levels computed from clearinghouse positions and margin state, aggregated into
        price buckets around the snapshot mark price. Snapshots are computed roughly every 5 minutes; the response's
        snapshot_ts identifies the snapshot served. Historical snapshots are retained from 2026-07-27: use the at
        parameter for a point-in-time read, or the /history variant to enumerate snapshots with cursor pagination.
        Available on every plan; the endpoint carries a premium per-request credit cost. Note: before 2026-07-23 this
        path served a pending trigger-order map; that data now lives at /orders/{symbol}/trigger-levels.

        Args:
            symbol: Trading pair symbol.
            range_pct: Percentage range around the snapshot mid/mark price. Clamped between 1 and 50. Default 10.
            buckets: Number of price buckets. Clamped between 10 and 200. Default 50.
            side: Optional side filter. bid/buy/B keeps the long (or bid) side, ask/sell/A keeps the short (or ask)
                side; the other side is zeroed.
            at: Point-in-time read: epoch milliseconds (UTC). Serves the newest snapshot at or before this instant. Omit
                for the latest snapshot. History begins 2026-07-27; earlier instants return 404.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/liquidations/{symbol}/levels"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[float | None]("range_pct", range_pct),
                param[int | None]("buckets", buckets),
                param[Side0XArchiveHip3LiquidationsApiOrStr | None]("side", side),
                param[int | None]("at", at),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseLiquidationLevels],
            error_mapper=get_hyperliquid_liquidation_levels_error_mapper,
            request_options=request_options,
        )

    def get_hyperliquid_liquidation_levels_history(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 24,
        summary: bool | None = False,
        range_pct: float | None = 10.0,
        buckets: int | None = 50,
        side: Side0XArchiveHip3LiquidationsApiOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseLiquidationLevelsHistory, GetHyperliquidLiquidationLevelsHistoryErrorBody]:
        """Historical liquidation-levels snapshots (about every 5 minutes, retained from 2026-07-27), ascending by
        ``snapshot_ts``. Cursor pagination: pass ``start``/``end``/``limit`` and follow ``meta.next_cursor`` as the
        ``cursor`` parameter. ``summary=true`` omits only ``levels`` while retaining ``snapshot_ts``, ``block_number``,
        ``mid_price``, ``total_long``, ``total_short``, and ``flagged_notional``.

        Args:
            symbol: Trading pair symbol.
            start: Range start, epoch milliseconds inclusive. Default: 24 hours before end.
            end: Range end, epoch milliseconds inclusive. Default: now.
            cursor: Cursor from meta.next_cursor of the previous page (a snapshot_ts in epoch milliseconds, exclusive).
                The page continues strictly after it.
            limit: Snapshots per page. Default 24, maximum 100. When a page is full, meta.next_cursor carries the cursor
                for the next page.
            summary: When true, omits only ``levels`` while retaining ``snapshot_ts``, ``block_number``, ``mid_price``,
                ``total_long``, ``total_short``, and ``flagged_notional``. Cheap way to discover which snapshots exist
                before fetching full histograms.
            range_pct: Percentage range around the snapshot mid/mark price. Clamped between 1 and 50. Default 10.
            buckets: Number of price buckets. Clamped between 10 and 200. Default 50.
            side: Optional side filter. bid/buy/B keeps the long (or bid) side, ask/sell/A keeps the short (or ask)
                side; the other side is zeroed.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/liquidations/{symbol}/levels/history"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int | None]("start", start),
                param[int | None]("end", end),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
                param[bool | None]("summary", summary),
                param[float | None]("range_pct", range_pct),
                param[int | None]("buckets", buckets),
                param[Side0XArchiveHip3LiquidationsApiOrStr | None]("side", side),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseLiquidationLevelsHistory],
            error_mapper=get_hyperliquid_liquidation_levels_history_error_mapper,
            request_options=request_options,
        )

    def get_hyperliquid_liquidations(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseLiquidationArray0XArchiveHyperliquidLiquidationsApi, GetHyperliquidLiquidationsErrorBody]:
        """Get historical liquidation events for a coin. The observed global floor is July 27, 2025; exact starts vary
        by symbol.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH)
            start: Start timestamp in Unix milliseconds. Defaults to 24h ago.
            end: End timestamp in Unix milliseconds. Defaults to now.
            cursor: Cursor for pagination (format: timestamp_tradeId)
            limit: Maximum number of results (default: 100, max: 1000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/liquidations/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int | None]("start", start),
                param[int | None]("end", end),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseLiquidationArray0XArchiveHyperliquidLiquidationsApi],
            error_mapper=get_hyperliquid_liquidations_error_mapper,
            request_options=request_options,
        )

    def get_hyperliquid_liquidations_by_user(
        self,
        user: str,
        *,
        start: int | None = None,
        end: int | None = None,
        symbol: str | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        ApiResponseLiquidationArray0XArchiveHyperliquidLiquidationsApi, GetHyperliquidLiquidationsByUserErrorBody
    ]:
        """Get historical liquidation events for a specific user address. Returns liquidations where the user was the
        liquidated party. The observed global floor is July 27, 2025; exact starts vary by symbol.

        Args:
            user: User wallet address (e.g., 0x...)
            start: Start timestamp in Unix milliseconds. Defaults to 24h ago.
            end: End timestamp in Unix milliseconds. Defaults to now.
            symbol: Optional symbol filter (e.g., BTC, ETH)
            cursor: Cursor for pagination (timestamp in milliseconds)
            limit: Maximum number of results (default: 100, max: 1000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/liquidations/user/{user}"),
            path_params=[param[str]("user", user)],
            query_params=[
                param[int | None]("start", start),
                param[int | None]("end", end),
                param[str | None]("symbol", symbol),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseLiquidationArray0XArchiveHyperliquidLiquidationsApi],
            error_mapper=get_hyperliquid_liquidations_by_user_error_mapper,
            request_options=request_options,
        )


class AsyncHyperliquidLiquidationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_hyperliquid_liquidation_levels(
        self,
        symbol: str,
        *,
        range_pct: float | None = 10.0,
        buckets: int | None = 50,
        side: Side0XArchiveHip3LiquidationsApiOrStr | None = None,
        at: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseLiquidationLevels, GetHyperliquidLiquidationLevelsErrorBody]:
        """Projected forced-liquidation levels computed from clearinghouse positions and margin state, aggregated into
        price buckets around the snapshot mark price. Snapshots are computed roughly every 5 minutes; the response's
        snapshot_ts identifies the snapshot served. Historical snapshots are retained from 2026-07-27: use the at
        parameter for a point-in-time read, or the /history variant to enumerate snapshots with cursor pagination.
        Available on every plan; the endpoint carries a premium per-request credit cost. Note: before 2026-07-23 this
        path served a pending trigger-order map; that data now lives at /orders/{symbol}/trigger-levels.

        Args:
            symbol: Trading pair symbol.
            range_pct: Percentage range around the snapshot mid/mark price. Clamped between 1 and 50. Default 10.
            buckets: Number of price buckets. Clamped between 10 and 200. Default 50.
            side: Optional side filter. bid/buy/B keeps the long (or bid) side, ask/sell/A keeps the short (or ask)
                side; the other side is zeroed.
            at: Point-in-time read: epoch milliseconds (UTC). Serves the newest snapshot at or before this instant. Omit
                for the latest snapshot. History begins 2026-07-27; earlier instants return 404.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/liquidations/{symbol}/levels"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[float | None]("range_pct", range_pct),
                param[int | None]("buckets", buckets),
                param[Side0XArchiveHip3LiquidationsApiOrStr | None]("side", side),
                param[int | None]("at", at),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseLiquidationLevels],
            error_mapper=get_hyperliquid_liquidation_levels_error_mapper,
            request_options=request_options,
        )

    async def get_hyperliquid_liquidation_levels_history(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 24,
        summary: bool | None = False,
        range_pct: float | None = 10.0,
        buckets: int | None = 50,
        side: Side0XArchiveHip3LiquidationsApiOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseLiquidationLevelsHistory, GetHyperliquidLiquidationLevelsHistoryErrorBody]:
        """Historical liquidation-levels snapshots (about every 5 minutes, retained from 2026-07-27), ascending by
        ``snapshot_ts``. Cursor pagination: pass ``start``/``end``/``limit`` and follow ``meta.next_cursor`` as the
        ``cursor`` parameter. ``summary=true`` omits only ``levels`` while retaining ``snapshot_ts``, ``block_number``,
        ``mid_price``, ``total_long``, ``total_short``, and ``flagged_notional``.

        Args:
            symbol: Trading pair symbol.
            start: Range start, epoch milliseconds inclusive. Default: 24 hours before end.
            end: Range end, epoch milliseconds inclusive. Default: now.
            cursor: Cursor from meta.next_cursor of the previous page (a snapshot_ts in epoch milliseconds, exclusive).
                The page continues strictly after it.
            limit: Snapshots per page. Default 24, maximum 100. When a page is full, meta.next_cursor carries the cursor
                for the next page.
            summary: When true, omits only ``levels`` while retaining ``snapshot_ts``, ``block_number``, ``mid_price``,
                ``total_long``, ``total_short``, and ``flagged_notional``. Cheap way to discover which snapshots exist
                before fetching full histograms.
            range_pct: Percentage range around the snapshot mid/mark price. Clamped between 1 and 50. Default 10.
            buckets: Number of price buckets. Clamped between 10 and 200. Default 50.
            side: Optional side filter. bid/buy/B keeps the long (or bid) side, ask/sell/A keeps the short (or ask)
                side; the other side is zeroed.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/liquidations/{symbol}/levels/history"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int | None]("start", start),
                param[int | None]("end", end),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
                param[bool | None]("summary", summary),
                param[float | None]("range_pct", range_pct),
                param[int | None]("buckets", buckets),
                param[Side0XArchiveHip3LiquidationsApiOrStr | None]("side", side),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseLiquidationLevelsHistory],
            error_mapper=get_hyperliquid_liquidation_levels_history_error_mapper,
            request_options=request_options,
        )

    async def get_hyperliquid_liquidations(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseLiquidationArray0XArchiveHyperliquidLiquidationsApi, GetHyperliquidLiquidationsErrorBody]:
        """Get historical liquidation events for a coin. The observed global floor is July 27, 2025; exact starts vary
        by symbol.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH)
            start: Start timestamp in Unix milliseconds. Defaults to 24h ago.
            end: End timestamp in Unix milliseconds. Defaults to now.
            cursor: Cursor for pagination (format: timestamp_tradeId)
            limit: Maximum number of results (default: 100, max: 1000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/liquidations/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int | None]("start", start),
                param[int | None]("end", end),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseLiquidationArray0XArchiveHyperliquidLiquidationsApi],
            error_mapper=get_hyperliquid_liquidations_error_mapper,
            request_options=request_options,
        )

    async def get_hyperliquid_liquidations_by_user(
        self,
        user: str,
        *,
        start: int | None = None,
        end: int | None = None,
        symbol: str | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        ApiResponseLiquidationArray0XArchiveHyperliquidLiquidationsApi, GetHyperliquidLiquidationsByUserErrorBody
    ]:
        """Get historical liquidation events for a specific user address. Returns liquidations where the user was the
        liquidated party. The observed global floor is July 27, 2025; exact starts vary by symbol.

        Args:
            user: User wallet address (e.g., 0x...)
            start: Start timestamp in Unix milliseconds. Defaults to 24h ago.
            end: End timestamp in Unix milliseconds. Defaults to now.
            symbol: Optional symbol filter (e.g., BTC, ETH)
            cursor: Cursor for pagination (timestamp in milliseconds)
            limit: Maximum number of results (default: 100, max: 1000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/liquidations/user/{user}"),
            path_params=[param[str]("user", user)],
            query_params=[
                param[int | None]("start", start),
                param[int | None]("end", end),
                param[str | None]("symbol", symbol),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseLiquidationArray0XArchiveHyperliquidLiquidationsApi],
            error_mapper=get_hyperliquid_liquidations_by_user_error_mapper,
            request_options=request_options,
        )
