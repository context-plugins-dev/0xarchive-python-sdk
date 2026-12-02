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
from ..errors.get_hip3_order_flow_error import GetHip3OrderFlowErrorBody, get_hip3_order_flow_error_mapper
from ..errors.get_hip3_order_history_error import GetHip3OrderHistoryErrorBody, get_hip3_order_history_error_mapper
from ..errors.get_hip3_tpsl_error import GetHip3TpslErrorBody, get_hip3_tpsl_error_mapper
from ..models.enums.granularity import GranularityOrStr
from ..models.enums.order_type import OrderTypeOrStr
from ..models.enums.status0_x_archive_hip3_builder_perps_orders_api import Status0XArchiveHip3BuilderPerpsOrdersApiOrStr
from ..models.v1_hyperliquid_hip3_orders_flow_response import V1HyperliquidHip3OrdersFlowResponse
from ..models.v1_hyperliquid_hip3_orders_history_response import V1HyperliquidHip3OrdersHistoryResponse
from ..models.v1_hyperliquid_hip3_orders_tpsl_response import V1HyperliquidHip3OrdersTpslResponse
from ..server.server import Server


class Hip3BuilderPerpsOrders:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = Hip3BuilderPerpsOrdersWithRawResponse(client, server, auth)

    def get_hip3_order_flow(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 1000,
        granularity: GranularityOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> V1HyperliquidHip3OrdersFlowResponse:
        """Get per-minute order flow aggregation for a HIP-3 symbol. Shows order placement and cancellation rates over
        time.

        Args:
            symbol: HIP-3 symbol (case-sensitive, e.g., hyna:BTC, km:US500)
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
            self._with_raw_response.get_hip3_order_flow(
                symbol,
                start=start,
                end=end,
                cursor=cursor,
                limit=limit,
                granularity=granularity,
                request_options=request_options,
            ),
        )

    def get_hip3_order_history(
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
    ) -> V1HyperliquidHip3OrdersHistoryResponse:
        """Get order lifecycle events for a HIP-3 symbol. Includes order placements, modifications, fills,
        cancellations, and triggers.

        Args:
            symbol: HIP-3 symbol (case-sensitive, e.g., hyna:BTC, km:US500)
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
            self._with_raw_response.get_hip3_order_history(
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

    def get_hip3_tpsl(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 1000,
        user: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> V1HyperliquidHip3OrdersTpslResponse:
        """Get take-profit and stop-loss order events for a HIP-3 symbol. Shows TP/SL placements, triggers, and
        cancellations.

        Args:
            symbol: HIP-3 symbol (case-sensitive, e.g., hyna:BTC, km:US500)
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
            self._with_raw_response.get_hip3_tpsl(
                symbol, start=start, end=end, cursor=cursor, limit=limit, user=user, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> Hip3BuilderPerpsOrdersWithRawResponse:
        return self._with_raw_response


class AsyncHip3BuilderPerpsOrders:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncHip3BuilderPerpsOrdersWithRawResponse(client, server, auth)

    async def get_hip3_order_flow(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 1000,
        granularity: GranularityOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> V1HyperliquidHip3OrdersFlowResponse:
        """Get per-minute order flow aggregation for a HIP-3 symbol. Shows order placement and cancellation rates over
        time.

        Args:
            symbol: HIP-3 symbol (case-sensitive, e.g., hyna:BTC, km:US500)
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
            await self._with_raw_response.get_hip3_order_flow(
                symbol,
                start=start,
                end=end,
                cursor=cursor,
                limit=limit,
                granularity=granularity,
                request_options=request_options,
            ),
        )

    async def get_hip3_order_history(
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
    ) -> V1HyperliquidHip3OrdersHistoryResponse:
        """Get order lifecycle events for a HIP-3 symbol. Includes order placements, modifications, fills,
        cancellations, and triggers.

        Args:
            symbol: HIP-3 symbol (case-sensitive, e.g., hyna:BTC, km:US500)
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
            await self._with_raw_response.get_hip3_order_history(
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

    async def get_hip3_tpsl(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 1000,
        user: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> V1HyperliquidHip3OrdersTpslResponse:
        """Get take-profit and stop-loss order events for a HIP-3 symbol. Shows TP/SL placements, triggers, and
        cancellations.

        Args:
            symbol: HIP-3 symbol (case-sensitive, e.g., hyna:BTC, km:US500)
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
            await self._with_raw_response.get_hip3_tpsl(
                symbol, start=start, end=end, cursor=cursor, limit=limit, user=user, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncHip3BuilderPerpsOrdersWithRawResponse:
        return self._with_raw_response


class Hip3BuilderPerpsOrdersWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_hip3_order_flow(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 1000,
        granularity: GranularityOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[V1HyperliquidHip3OrdersFlowResponse, GetHip3OrderFlowErrorBody]:
        """Get per-minute order flow aggregation for a HIP-3 symbol. Shows order placement and cancellation rates over
        time.

        Args:
            symbol: HIP-3 symbol (case-sensitive, e.g., hyna:BTC, km:US500)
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
            url_template=self._server.default("/v1/hyperliquid/hip3/orders/{symbol}/flow"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int | None]("start", start),
                param[int | None]("end", end),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
                param[GranularityOrStr | None]("granularity", granularity),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[V1HyperliquidHip3OrdersFlowResponse],
            error_mapper=get_hip3_order_flow_error_mapper,
            request_options=request_options,
        )

    def get_hip3_order_history(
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
    ) -> ApiResult[V1HyperliquidHip3OrdersHistoryResponse, GetHip3OrderHistoryErrorBody]:
        """Get order lifecycle events for a HIP-3 symbol. Includes order placements, modifications, fills,
        cancellations, and triggers.

        Args:
            symbol: HIP-3 symbol (case-sensitive, e.g., hyna:BTC, km:US500)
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
            url_template=self._server.default("/v1/hyperliquid/hip3/orders/{symbol}/history"),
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
            decoder=json_decoder[V1HyperliquidHip3OrdersHistoryResponse],
            error_mapper=get_hip3_order_history_error_mapper,
            request_options=request_options,
        )

    def get_hip3_tpsl(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 1000,
        user: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[V1HyperliquidHip3OrdersTpslResponse, GetHip3TpslErrorBody]:
        """Get take-profit and stop-loss order events for a HIP-3 symbol. Shows TP/SL placements, triggers, and
        cancellations.

        Args:
            symbol: HIP-3 symbol (case-sensitive, e.g., hyna:BTC, km:US500)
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
            url_template=self._server.default("/v1/hyperliquid/hip3/orders/{symbol}/tpsl"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int | None]("start", start),
                param[int | None]("end", end),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
                param[str | None]("user", user),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[V1HyperliquidHip3OrdersTpslResponse],
            error_mapper=get_hip3_tpsl_error_mapper,
            request_options=request_options,
        )


class AsyncHip3BuilderPerpsOrdersWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_hip3_order_flow(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 1000,
        granularity: GranularityOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[V1HyperliquidHip3OrdersFlowResponse, GetHip3OrderFlowErrorBody]:
        """Get per-minute order flow aggregation for a HIP-3 symbol. Shows order placement and cancellation rates over
        time.

        Args:
            symbol: HIP-3 symbol (case-sensitive, e.g., hyna:BTC, km:US500)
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
            url_template=self._server.default("/v1/hyperliquid/hip3/orders/{symbol}/flow"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int | None]("start", start),
                param[int | None]("end", end),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
                param[GranularityOrStr | None]("granularity", granularity),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[V1HyperliquidHip3OrdersFlowResponse],
            error_mapper=get_hip3_order_flow_error_mapper,
            request_options=request_options,
        )

    async def get_hip3_order_history(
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
    ) -> ApiResult[V1HyperliquidHip3OrdersHistoryResponse, GetHip3OrderHistoryErrorBody]:
        """Get order lifecycle events for a HIP-3 symbol. Includes order placements, modifications, fills,
        cancellations, and triggers.

        Args:
            symbol: HIP-3 symbol (case-sensitive, e.g., hyna:BTC, km:US500)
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
            url_template=self._server.default("/v1/hyperliquid/hip3/orders/{symbol}/history"),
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
            decoder=async_json_decoder[V1HyperliquidHip3OrdersHistoryResponse],
            error_mapper=get_hip3_order_history_error_mapper,
            request_options=request_options,
        )

    async def get_hip3_tpsl(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 1000,
        user: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[V1HyperliquidHip3OrdersTpslResponse, GetHip3TpslErrorBody]:
        """Get take-profit and stop-loss order events for a HIP-3 symbol. Shows TP/SL placements, triggers, and
        cancellations.

        Args:
            symbol: HIP-3 symbol (case-sensitive, e.g., hyna:BTC, km:US500)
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
            url_template=self._server.default("/v1/hyperliquid/hip3/orders/{symbol}/tpsl"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int | None]("start", start),
                param[int | None]("end", end),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
                param[str | None]("user", user),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[V1HyperliquidHip3OrdersTpslResponse],
            error_mapper=get_hip3_tpsl_error_mapper,
            request_options=request_options,
        )
