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
from ..errors.get_hyperliquid_order_flow_error import (
    GetHyperliquidOrderFlowErrorBody,
    get_hyperliquid_order_flow_error_mapper,
)
from ..errors.get_hyperliquid_order_history_error import (
    GetHyperliquidOrderHistoryErrorBody,
    get_hyperliquid_order_history_error_mapper,
)
from ..errors.get_hyperliquid_tpsl_error import GetHyperliquidTpslErrorBody, get_hyperliquid_tpsl_error_mapper
from ..errors.get_hyperliquid_trigger_levels_error import (
    GetHyperliquidTriggerLevelsErrorBody,
    get_hyperliquid_trigger_levels_error_mapper,
)
from ..errors.get_hyperliquid_trigger_levels_history_error import (
    GetHyperliquidTriggerLevelsHistoryErrorBody,
    get_hyperliquid_trigger_levels_history_error_mapper,
)
from ..models.api_response_trigger_levels import ApiResponseTriggerLevels
from ..models.api_response_trigger_levels_history import ApiResponseTriggerLevelsHistory
from ..models.enums.granularity import GranularityOrStr
from ..models.enums.order_type import OrderTypeOrStr
from ..models.enums.side0_x_archive_hip3_liquidations_api import Side0XArchiveHip3LiquidationsApiOrStr
from ..models.enums.status0_x_archive_hip3_builder_perps_orders_api import Status0XArchiveHip3BuilderPerpsOrdersApiOrStr
from ..models.v1_hyperliquid_orders_flow_response import V1HyperliquidOrdersFlowResponse
from ..models.v1_hyperliquid_orders_history_response import V1HyperliquidOrdersHistoryResponse
from ..models.v1_hyperliquid_orders_tpsl_response import V1HyperliquidOrdersTpslResponse
from ..server.server import Server


class HyperliquidOrders:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = HyperliquidOrdersWithRawResponse(client, server, auth)

    def get_hyperliquid_order_flow(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 1000,
        granularity: GranularityOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> V1HyperliquidOrdersFlowResponse:
        """Get per-minute order flow aggregation for a symbol. Shows order placement and cancellation rates over time.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            start: Start timestamp, Unix milliseconds (e.g. 1767225600000)
            end: End timestamp, Unix milliseconds (e.g. 1767225600000)
            cursor: Cursor for pagination (use the value from previous response's ``next_cursor``)
            limit: Maximum number of results (default: 1000, max: 10000)
            granularity: Aggregation granularity
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Order flow aggregation data

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_hyperliquid_order_flow(
                symbol,
                start=start,
                end=end,
                cursor=cursor,
                limit=limit,
                granularity=granularity,
                request_options=request_options,
            ),
        )

    def get_hyperliquid_order_history(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 1000,
        status: Status0XArchiveHip3BuilderPerpsOrdersApiOrStr | None = None,
        order_type: OrderTypeOrStr | None = None,
        triggered: bool | None = None,
        user: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> V1HyperliquidOrdersHistoryResponse:
        """Get order lifecycle events for a symbol. Includes order placements, modifications, fills, cancellations, and
        triggers.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            start: Start timestamp, Unix milliseconds (e.g. 1767225600000)
            end: End timestamp, Unix milliseconds (e.g. 1767225600000)
            cursor: Cursor for pagination (use the value from previous response's ``next_cursor``)
            limit: Maximum number of results (default: 1000, max: 10000)
            status: Filter by order status
            order_type: Filter by order type
            triggered: Filter by whether order was triggered
            user: Filter by user wallet address
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Order lifecycle events

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_hyperliquid_order_history(
                symbol,
                start=start,
                end=end,
                cursor=cursor,
                limit=limit,
                status=status,
                order_type=order_type,
                triggered=triggered,
                user=user,
                request_options=request_options,
            ),
        )

    def get_hyperliquid_tpsl(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 1000,
        user: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> V1HyperliquidOrdersTpslResponse:
        """Get take-profit and stop-loss order events for a symbol. Shows TP/SL placements, triggers, and cancellations.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            start: Start timestamp, Unix milliseconds (e.g. 1767225600000)
            end: End timestamp, Unix milliseconds (e.g. 1767225600000)
            cursor: Cursor for pagination (use the value from previous response's ``next_cursor``)
            limit: Maximum number of results (default: 1000, max: 10000)
            user: Filter by user wallet address
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            TP/SL order events

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_hyperliquid_tpsl(
                symbol, start=start, end=end, cursor=cursor, limit=limit, user=user, request_options=request_options
            ),
        )

    def get_hyperliquid_trigger_levels(
        self,
        symbol: str,
        *,
        range_pct: float | None = 10.0,
        buckets: int | None = 50,
        side: Side0XArchiveHip3LiquidationsApiOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponseTriggerLevels:
        """Currently pending stop-loss and take-profit trigger orders grouped into price buckets near the current
        mid/mark price. These are voluntary trigger orders, not projected forced liquidations; for forced-liquidation
        levels use /liquidations/{symbol}/levels. Current-state map with an as_of freshness timestamp. Historical
        snapshots (15-minute cadence, retained from 2026-07-27) are at the /history variant.

        Args:
            symbol: Trading pair symbol.
            range_pct: Percentage range around the snapshot mid/mark price. Clamped between 1 and 50. Default 10.
            buckets: Number of price buckets. Clamped between 10 and 200. Default 50.
            side: Optional side filter. bid/buy/B keeps the long (or bid) side, ask/sell/A keeps the short (or ask)
                side; the other side is zeroed.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Get Hyperliquid trigger levels

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_hyperliquid_trigger_levels(
                symbol, range_pct=range_pct, buckets=buckets, side=side, request_options=request_options
            ),
        )

    def get_hyperliquid_trigger_levels_history(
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
    ) -> ApiResponseTriggerLevelsHistory:
        """Historical trigger-levels snapshots (15-minute cadence, retained from 2026-07-27), ascending by snapshot_ts.
        Cursor pagination: pass start/end/limit and follow meta.next_cursor as the cursor parameter. summary=true lists
        snapshots cheaply without histograms.

        Args:
            symbol: Trading pair symbol.
            start: Range start, epoch milliseconds inclusive. Default: 24 hours before end.
            end: Range end, epoch milliseconds inclusive. Default: now.
            cursor: Cursor from meta.next_cursor of the previous page (a snapshot_ts in epoch milliseconds, exclusive).
                The page continues strictly after it.
            limit: Snapshots per page. Default 24, maximum 100. When a page is full, meta.next_cursor carries the cursor
                for the next page.
            summary: When true, items contain snapshot_ts, mid price and totals only (no levels array). Cheap way to
                discover which snapshots exist before fetching full histograms.
            range_pct: Percentage range around the snapshot mid/mark price. Clamped between 1 and 50. Default 10.
            buckets: Number of price buckets. Clamped between 10 and 200. Default 50.
            side: Optional side filter. bid/buy/B keeps the long (or bid) side, ask/sell/A keeps the short (or ask)
                side; the other side is zeroed.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Get Hyperliquid trigger levels history

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_hyperliquid_trigger_levels_history(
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

    @property
    def with_raw_response(self) -> HyperliquidOrdersWithRawResponse:
        return self._with_raw_response


class AsyncHyperliquidOrders:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncHyperliquidOrdersWithRawResponse(client, server, auth)

    async def get_hyperliquid_order_flow(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 1000,
        granularity: GranularityOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> V1HyperliquidOrdersFlowResponse:
        """Get per-minute order flow aggregation for a symbol. Shows order placement and cancellation rates over time.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            start: Start timestamp, Unix milliseconds (e.g. 1767225600000)
            end: End timestamp, Unix milliseconds (e.g. 1767225600000)
            cursor: Cursor for pagination (use the value from previous response's ``next_cursor``)
            limit: Maximum number of results (default: 1000, max: 10000)
            granularity: Aggregation granularity
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Order flow aggregation data

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_hyperliquid_order_flow(
                symbol,
                start=start,
                end=end,
                cursor=cursor,
                limit=limit,
                granularity=granularity,
                request_options=request_options,
            ),
        )

    async def get_hyperliquid_order_history(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 1000,
        status: Status0XArchiveHip3BuilderPerpsOrdersApiOrStr | None = None,
        order_type: OrderTypeOrStr | None = None,
        triggered: bool | None = None,
        user: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> V1HyperliquidOrdersHistoryResponse:
        """Get order lifecycle events for a symbol. Includes order placements, modifications, fills, cancellations, and
        triggers.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            start: Start timestamp, Unix milliseconds (e.g. 1767225600000)
            end: End timestamp, Unix milliseconds (e.g. 1767225600000)
            cursor: Cursor for pagination (use the value from previous response's ``next_cursor``)
            limit: Maximum number of results (default: 1000, max: 10000)
            status: Filter by order status
            order_type: Filter by order type
            triggered: Filter by whether order was triggered
            user: Filter by user wallet address
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Order lifecycle events

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_hyperliquid_order_history(
                symbol,
                start=start,
                end=end,
                cursor=cursor,
                limit=limit,
                status=status,
                order_type=order_type,
                triggered=triggered,
                user=user,
                request_options=request_options,
            ),
        )

    async def get_hyperliquid_tpsl(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 1000,
        user: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> V1HyperliquidOrdersTpslResponse:
        """Get take-profit and stop-loss order events for a symbol. Shows TP/SL placements, triggers, and cancellations.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            start: Start timestamp, Unix milliseconds (e.g. 1767225600000)
            end: End timestamp, Unix milliseconds (e.g. 1767225600000)
            cursor: Cursor for pagination (use the value from previous response's ``next_cursor``)
            limit: Maximum number of results (default: 1000, max: 10000)
            user: Filter by user wallet address
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            TP/SL order events

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_hyperliquid_tpsl(
                symbol, start=start, end=end, cursor=cursor, limit=limit, user=user, request_options=request_options
            ),
        )

    async def get_hyperliquid_trigger_levels(
        self,
        symbol: str,
        *,
        range_pct: float | None = 10.0,
        buckets: int | None = 50,
        side: Side0XArchiveHip3LiquidationsApiOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponseTriggerLevels:
        """Currently pending stop-loss and take-profit trigger orders grouped into price buckets near the current
        mid/mark price. These are voluntary trigger orders, not projected forced liquidations; for forced-liquidation
        levels use /liquidations/{symbol}/levels. Current-state map with an as_of freshness timestamp. Historical
        snapshots (15-minute cadence, retained from 2026-07-27) are at the /history variant.

        Args:
            symbol: Trading pair symbol.
            range_pct: Percentage range around the snapshot mid/mark price. Clamped between 1 and 50. Default 10.
            buckets: Number of price buckets. Clamped between 10 and 200. Default 50.
            side: Optional side filter. bid/buy/B keeps the long (or bid) side, ask/sell/A keeps the short (or ask)
                side; the other side is zeroed.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Get Hyperliquid trigger levels

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_hyperliquid_trigger_levels(
                symbol, range_pct=range_pct, buckets=buckets, side=side, request_options=request_options
            ),
        )

    async def get_hyperliquid_trigger_levels_history(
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
    ) -> ApiResponseTriggerLevelsHistory:
        """Historical trigger-levels snapshots (15-minute cadence, retained from 2026-07-27), ascending by snapshot_ts.
        Cursor pagination: pass start/end/limit and follow meta.next_cursor as the cursor parameter. summary=true lists
        snapshots cheaply without histograms.

        Args:
            symbol: Trading pair symbol.
            start: Range start, epoch milliseconds inclusive. Default: 24 hours before end.
            end: Range end, epoch milliseconds inclusive. Default: now.
            cursor: Cursor from meta.next_cursor of the previous page (a snapshot_ts in epoch milliseconds, exclusive).
                The page continues strictly after it.
            limit: Snapshots per page. Default 24, maximum 100. When a page is full, meta.next_cursor carries the cursor
                for the next page.
            summary: When true, items contain snapshot_ts, mid price and totals only (no levels array). Cheap way to
                discover which snapshots exist before fetching full histograms.
            range_pct: Percentage range around the snapshot mid/mark price. Clamped between 1 and 50. Default 10.
            buckets: Number of price buckets. Clamped between 10 and 200. Default 50.
            side: Optional side filter. bid/buy/B keeps the long (or bid) side, ask/sell/A keeps the short (or ask)
                side; the other side is zeroed.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Get Hyperliquid trigger levels history

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_hyperliquid_trigger_levels_history(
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

    @property
    def with_raw_response(self) -> AsyncHyperliquidOrdersWithRawResponse:
        return self._with_raw_response


class HyperliquidOrdersWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_hyperliquid_order_flow(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 1000,
        granularity: GranularityOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[V1HyperliquidOrdersFlowResponse, GetHyperliquidOrderFlowErrorBody]:
        """Get per-minute order flow aggregation for a symbol. Shows order placement and cancellation rates over time.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            start: Start timestamp, Unix milliseconds (e.g. 1767225600000)
            end: End timestamp, Unix milliseconds (e.g. 1767225600000)
            cursor: Cursor for pagination (use the value from previous response's ``next_cursor``)
            limit: Maximum number of results (default: 1000, max: 10000)
            granularity: Aggregation granularity
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/orders/{symbol}/flow"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int | None]("start", start),
                param[int | None]("end", end),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
                param[GranularityOrStr | None]("granularity", granularity),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[V1HyperliquidOrdersFlowResponse],
            error_mapper=get_hyperliquid_order_flow_error_mapper,
            request_options=request_options,
        )

    def get_hyperliquid_order_history(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 1000,
        status: Status0XArchiveHip3BuilderPerpsOrdersApiOrStr | None = None,
        order_type: OrderTypeOrStr | None = None,
        triggered: bool | None = None,
        user: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[V1HyperliquidOrdersHistoryResponse, GetHyperliquidOrderHistoryErrorBody]:
        """Get order lifecycle events for a symbol. Includes order placements, modifications, fills, cancellations, and
        triggers.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            start: Start timestamp, Unix milliseconds (e.g. 1767225600000)
            end: End timestamp, Unix milliseconds (e.g. 1767225600000)
            cursor: Cursor for pagination (use the value from previous response's ``next_cursor``)
            limit: Maximum number of results (default: 1000, max: 10000)
            status: Filter by order status
            order_type: Filter by order type
            triggered: Filter by whether order was triggered
            user: Filter by user wallet address
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/orders/{symbol}/history"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int | None]("start", start),
                param[int | None]("end", end),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
                param[Status0XArchiveHip3BuilderPerpsOrdersApiOrStr | None]("status", status),
                param[OrderTypeOrStr | None]("order_type", order_type),
                param[bool | None]("triggered", triggered),
                param[str | None]("user", user),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[V1HyperliquidOrdersHistoryResponse],
            error_mapper=get_hyperliquid_order_history_error_mapper,
            request_options=request_options,
        )

    def get_hyperliquid_tpsl(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 1000,
        user: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[V1HyperliquidOrdersTpslResponse, GetHyperliquidTpslErrorBody]:
        """Get take-profit and stop-loss order events for a symbol. Shows TP/SL placements, triggers, and cancellations.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            start: Start timestamp, Unix milliseconds (e.g. 1767225600000)
            end: End timestamp, Unix milliseconds (e.g. 1767225600000)
            cursor: Cursor for pagination (use the value from previous response's ``next_cursor``)
            limit: Maximum number of results (default: 1000, max: 10000)
            user: Filter by user wallet address
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/orders/{symbol}/tpsl"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int | None]("start", start),
                param[int | None]("end", end),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
                param[str | None]("user", user),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[V1HyperliquidOrdersTpslResponse],
            error_mapper=get_hyperliquid_tpsl_error_mapper,
            request_options=request_options,
        )

    def get_hyperliquid_trigger_levels(
        self,
        symbol: str,
        *,
        range_pct: float | None = 10.0,
        buckets: int | None = 50,
        side: Side0XArchiveHip3LiquidationsApiOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseTriggerLevels, GetHyperliquidTriggerLevelsErrorBody]:
        """Currently pending stop-loss and take-profit trigger orders grouped into price buckets near the current
        mid/mark price. These are voluntary trigger orders, not projected forced liquidations; for forced-liquidation
        levels use /liquidations/{symbol}/levels. Current-state map with an as_of freshness timestamp. Historical
        snapshots (15-minute cadence, retained from 2026-07-27) are at the /history variant.

        Args:
            symbol: Trading pair symbol.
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
            url_template=self._server.default("/v1/hyperliquid/orders/{symbol}/trigger-levels"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[float | None]("range_pct", range_pct),
                param[int | None]("buckets", buckets),
                param[Side0XArchiveHip3LiquidationsApiOrStr | None]("side", side),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseTriggerLevels],
            error_mapper=get_hyperliquid_trigger_levels_error_mapper,
            request_options=request_options,
        )

    def get_hyperliquid_trigger_levels_history(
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
    ) -> ApiResult[ApiResponseTriggerLevelsHistory, GetHyperliquidTriggerLevelsHistoryErrorBody]:
        """Historical trigger-levels snapshots (15-minute cadence, retained from 2026-07-27), ascending by snapshot_ts.
        Cursor pagination: pass start/end/limit and follow meta.next_cursor as the cursor parameter. summary=true lists
        snapshots cheaply without histograms.

        Args:
            symbol: Trading pair symbol.
            start: Range start, epoch milliseconds inclusive. Default: 24 hours before end.
            end: Range end, epoch milliseconds inclusive. Default: now.
            cursor: Cursor from meta.next_cursor of the previous page (a snapshot_ts in epoch milliseconds, exclusive).
                The page continues strictly after it.
            limit: Snapshots per page. Default 24, maximum 100. When a page is full, meta.next_cursor carries the cursor
                for the next page.
            summary: When true, items contain snapshot_ts, mid price and totals only (no levels array). Cheap way to
                discover which snapshots exist before fetching full histograms.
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
            url_template=self._server.default("/v1/hyperliquid/orders/{symbol}/trigger-levels/history"),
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
            decoder=json_decoder[ApiResponseTriggerLevelsHistory],
            error_mapper=get_hyperliquid_trigger_levels_history_error_mapper,
            request_options=request_options,
        )


class AsyncHyperliquidOrdersWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_hyperliquid_order_flow(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 1000,
        granularity: GranularityOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[V1HyperliquidOrdersFlowResponse, GetHyperliquidOrderFlowErrorBody]:
        """Get per-minute order flow aggregation for a symbol. Shows order placement and cancellation rates over time.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            start: Start timestamp, Unix milliseconds (e.g. 1767225600000)
            end: End timestamp, Unix milliseconds (e.g. 1767225600000)
            cursor: Cursor for pagination (use the value from previous response's ``next_cursor``)
            limit: Maximum number of results (default: 1000, max: 10000)
            granularity: Aggregation granularity
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/orders/{symbol}/flow"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int | None]("start", start),
                param[int | None]("end", end),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
                param[GranularityOrStr | None]("granularity", granularity),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[V1HyperliquidOrdersFlowResponse],
            error_mapper=get_hyperliquid_order_flow_error_mapper,
            request_options=request_options,
        )

    async def get_hyperliquid_order_history(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 1000,
        status: Status0XArchiveHip3BuilderPerpsOrdersApiOrStr | None = None,
        order_type: OrderTypeOrStr | None = None,
        triggered: bool | None = None,
        user: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[V1HyperliquidOrdersHistoryResponse, GetHyperliquidOrderHistoryErrorBody]:
        """Get order lifecycle events for a symbol. Includes order placements, modifications, fills, cancellations, and
        triggers.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            start: Start timestamp, Unix milliseconds (e.g. 1767225600000)
            end: End timestamp, Unix milliseconds (e.g. 1767225600000)
            cursor: Cursor for pagination (use the value from previous response's ``next_cursor``)
            limit: Maximum number of results (default: 1000, max: 10000)
            status: Filter by order status
            order_type: Filter by order type
            triggered: Filter by whether order was triggered
            user: Filter by user wallet address
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/orders/{symbol}/history"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int | None]("start", start),
                param[int | None]("end", end),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
                param[Status0XArchiveHip3BuilderPerpsOrdersApiOrStr | None]("status", status),
                param[OrderTypeOrStr | None]("order_type", order_type),
                param[bool | None]("triggered", triggered),
                param[str | None]("user", user),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[V1HyperliquidOrdersHistoryResponse],
            error_mapper=get_hyperliquid_order_history_error_mapper,
            request_options=request_options,
        )

    async def get_hyperliquid_tpsl(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 1000,
        user: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[V1HyperliquidOrdersTpslResponse, GetHyperliquidTpslErrorBody]:
        """Get take-profit and stop-loss order events for a symbol. Shows TP/SL placements, triggers, and cancellations.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            start: Start timestamp, Unix milliseconds (e.g. 1767225600000)
            end: End timestamp, Unix milliseconds (e.g. 1767225600000)
            cursor: Cursor for pagination (use the value from previous response's ``next_cursor``)
            limit: Maximum number of results (default: 1000, max: 10000)
            user: Filter by user wallet address
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/orders/{symbol}/tpsl"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int | None]("start", start),
                param[int | None]("end", end),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
                param[str | None]("user", user),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[V1HyperliquidOrdersTpslResponse],
            error_mapper=get_hyperliquid_tpsl_error_mapper,
            request_options=request_options,
        )

    async def get_hyperliquid_trigger_levels(
        self,
        symbol: str,
        *,
        range_pct: float | None = 10.0,
        buckets: int | None = 50,
        side: Side0XArchiveHip3LiquidationsApiOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseTriggerLevels, GetHyperliquidTriggerLevelsErrorBody]:
        """Currently pending stop-loss and take-profit trigger orders grouped into price buckets near the current
        mid/mark price. These are voluntary trigger orders, not projected forced liquidations; for forced-liquidation
        levels use /liquidations/{symbol}/levels. Current-state map with an as_of freshness timestamp. Historical
        snapshots (15-minute cadence, retained from 2026-07-27) are at the /history variant.

        Args:
            symbol: Trading pair symbol.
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
            url_template=self._server.default("/v1/hyperliquid/orders/{symbol}/trigger-levels"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[float | None]("range_pct", range_pct),
                param[int | None]("buckets", buckets),
                param[Side0XArchiveHip3LiquidationsApiOrStr | None]("side", side),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseTriggerLevels],
            error_mapper=get_hyperliquid_trigger_levels_error_mapper,
            request_options=request_options,
        )

    async def get_hyperliquid_trigger_levels_history(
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
    ) -> ApiResult[ApiResponseTriggerLevelsHistory, GetHyperliquidTriggerLevelsHistoryErrorBody]:
        """Historical trigger-levels snapshots (15-minute cadence, retained from 2026-07-27), ascending by snapshot_ts.
        Cursor pagination: pass start/end/limit and follow meta.next_cursor as the cursor parameter. summary=true lists
        snapshots cheaply without histograms.

        Args:
            symbol: Trading pair symbol.
            start: Range start, epoch milliseconds inclusive. Default: 24 hours before end.
            end: Range end, epoch milliseconds inclusive. Default: now.
            cursor: Cursor from meta.next_cursor of the previous page (a snapshot_ts in epoch milliseconds, exclusive).
                The page continues strictly after it.
            limit: Snapshots per page. Default 24, maximum 100. When a page is full, meta.next_cursor carries the cursor
                for the next page.
            summary: When true, items contain snapshot_ts, mid price and totals only (no levels array). Cheap way to
                discover which snapshots exist before fetching full histograms.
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
            url_template=self._server.default("/v1/hyperliquid/orders/{symbol}/trigger-levels/history"),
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
            decoder=async_json_decoder[ApiResponseTriggerLevelsHistory],
            error_mapper=get_hyperliquid_trigger_levels_history_error_mapper,
            request_options=request_options,
        )
