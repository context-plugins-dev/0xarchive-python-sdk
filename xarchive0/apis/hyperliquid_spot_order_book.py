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
from ..errors.get_hyperliquid_spot_orderbook_history_error import (
    GetHyperliquidSpotOrderbookHistoryErrorBody,
    get_hyperliquid_spot_orderbook_history_error_mapper,
)
from ..models.api_response_order_book_array import ApiResponseOrderBookArray
from ..server.server import Server


class HyperliquidSpotOrderBook:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = HyperliquidSpotOrderBookWithRawResponse(client, server, auth)

    def get_hyperliquid_spot_orderbook_history(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        depth: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponseOrderBookArray:
        """Get historical Hyperliquid Spot L2 order book snapshots for a pair. The route is scoped to Spot pair symbols
        such as ``HYPE-USDC``; do not use core perp symbols or HIP identifiers. Explicit endpoint cost is 5 credits per
        request.

        Args:
            symbol: Hyperliquid Spot pair symbol, for example HYPE-USDC.
            start: Start timestamp in Unix milliseconds. Defaults depend on the route family.
            end: End timestamp in Unix milliseconds. Defaults to now.
            cursor: Cursor for pagination. Use the value from the previous response metadata.
            limit: Maximum number of results (default: 100, max: 1000)
            depth: Number of price levels per side.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Spot order book snapshots

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_hyperliquid_spot_orderbook_history(
                symbol, start=start, end=end, cursor=cursor, limit=limit, depth=depth, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> HyperliquidSpotOrderBookWithRawResponse:
        return self._with_raw_response


class AsyncHyperliquidSpotOrderBook:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncHyperliquidSpotOrderBookWithRawResponse(client, server, auth)

    async def get_hyperliquid_spot_orderbook_history(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        depth: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponseOrderBookArray:
        """Get historical Hyperliquid Spot L2 order book snapshots for a pair. The route is scoped to Spot pair symbols
        such as ``HYPE-USDC``; do not use core perp symbols or HIP identifiers. Explicit endpoint cost is 5 credits per
        request.

        Args:
            symbol: Hyperliquid Spot pair symbol, for example HYPE-USDC.
            start: Start timestamp in Unix milliseconds. Defaults depend on the route family.
            end: End timestamp in Unix milliseconds. Defaults to now.
            cursor: Cursor for pagination. Use the value from the previous response metadata.
            limit: Maximum number of results (default: 100, max: 1000)
            depth: Number of price levels per side.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Spot order book snapshots

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_hyperliquid_spot_orderbook_history(
                symbol, start=start, end=end, cursor=cursor, limit=limit, depth=depth, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncHyperliquidSpotOrderBookWithRawResponse:
        return self._with_raw_response


class HyperliquidSpotOrderBookWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_hyperliquid_spot_orderbook_history(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        depth: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseOrderBookArray, GetHyperliquidSpotOrderbookHistoryErrorBody]:
        """Get historical Hyperliquid Spot L2 order book snapshots for a pair. The route is scoped to Spot pair symbols
        such as ``HYPE-USDC``; do not use core perp symbols or HIP identifiers. Explicit endpoint cost is 5 credits per
        request.

        Args:
            symbol: Hyperliquid Spot pair symbol, for example HYPE-USDC.
            start: Start timestamp in Unix milliseconds. Defaults depend on the route family.
            end: End timestamp in Unix milliseconds. Defaults to now.
            cursor: Cursor for pagination. Use the value from the previous response metadata.
            limit: Maximum number of results (default: 100, max: 1000)
            depth: Number of price levels per side.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/spot/orderbook/{symbol}/history"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int | None]("start", start),
                param[int | None]("end", end),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
                param[int | None]("depth", depth),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseOrderBookArray],
            error_mapper=get_hyperliquid_spot_orderbook_history_error_mapper,
            request_options=request_options,
        )


class AsyncHyperliquidSpotOrderBookWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_hyperliquid_spot_orderbook_history(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        depth: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseOrderBookArray, GetHyperliquidSpotOrderbookHistoryErrorBody]:
        """Get historical Hyperliquid Spot L2 order book snapshots for a pair. The route is scoped to Spot pair symbols
        such as ``HYPE-USDC``; do not use core perp symbols or HIP identifiers. Explicit endpoint cost is 5 credits per
        request.

        Args:
            symbol: Hyperliquid Spot pair symbol, for example HYPE-USDC.
            start: Start timestamp in Unix milliseconds. Defaults depend on the route family.
            end: End timestamp in Unix milliseconds. Defaults to now.
            cursor: Cursor for pagination. Use the value from the previous response metadata.
            limit: Maximum number of results (default: 100, max: 1000)
            depth: Number of price levels per side.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/spot/orderbook/{symbol}/history"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int | None]("start", start),
                param[int | None]("end", end),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
                param[int | None]("depth", depth),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseOrderBookArray],
            error_mapper=get_hyperliquid_spot_orderbook_history_error_mapper,
            request_options=request_options,
        )
