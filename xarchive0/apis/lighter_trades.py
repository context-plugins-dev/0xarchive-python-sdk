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
from ..errors.get_lighter_recent_trades_error import (
    GetLighterRecentTradesErrorBody,
    get_lighter_recent_trades_error_mapper,
)
from ..errors.get_lighter_trades_error import GetLighterTradesErrorBody, get_lighter_trades_error_mapper
from ..models.api_response_lighter_trade_array0_x_archive_lighter_trades_api import (
    ApiResponseLighterTradeArray0XArchiveLighterTradesApi,
)
from ..server.server import Server


class LighterTrades:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = LighterTradesWithRawResponse(client, server, auth)

    def get_lighter_recent_trades(
        self, symbol: str, *, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResponseLighterTradeArray0XArchiveLighterTradesApi:
        """Get the most recent trades for a coin, ordered by timestamp descending.

        Args:
            symbol: Trading pair symbol (e.g., ETH, BTC)
            limit: Number of trades to return (default: 100, max: 1000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of recent trades

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_lighter_recent_trades(symbol, limit=limit, request_options=request_options)
        )

    def get_lighter_trades(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponseLighterTradeArray0XArchiveLighterTradesApi:
        """Get historical trades (fills) for a coin within a time range. Served fill history begins August 27, 2025;
        exact starts vary by market.

        **Pagination:** Use the ``cursor`` parameter with the value from the previous response's ``next_cursor`` for
        efficient pagination.

        Args:
            symbol: Trading pair symbol (e.g., ETH, BTC)
            start: Start timestamp in Unix milliseconds. Defaults to 24h ago.
            end: End timestamp in Unix milliseconds. Defaults to now.
            cursor: Cursor for pagination
            limit: Maximum number of results (default: 100, max: 1000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of trades with cursor for next page

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_lighter_trades(
                symbol, start=start, end=end, cursor=cursor, limit=limit, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> LighterTradesWithRawResponse:
        return self._with_raw_response


class AsyncLighterTrades:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncLighterTradesWithRawResponse(client, server, auth)

    async def get_lighter_recent_trades(
        self, symbol: str, *, limit: int | None = 100, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResponseLighterTradeArray0XArchiveLighterTradesApi:
        """Get the most recent trades for a coin, ordered by timestamp descending.

        Args:
            symbol: Trading pair symbol (e.g., ETH, BTC)
            limit: Number of trades to return (default: 100, max: 1000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of recent trades

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_lighter_recent_trades(
                symbol, limit=limit, request_options=request_options
            ),
        )

    async def get_lighter_trades(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponseLighterTradeArray0XArchiveLighterTradesApi:
        """Get historical trades (fills) for a coin within a time range. Served fill history begins August 27, 2025;
        exact starts vary by market.

        **Pagination:** Use the ``cursor`` parameter with the value from the previous response's ``next_cursor`` for
        efficient pagination.

        Args:
            symbol: Trading pair symbol (e.g., ETH, BTC)
            start: Start timestamp in Unix milliseconds. Defaults to 24h ago.
            end: End timestamp in Unix milliseconds. Defaults to now.
            cursor: Cursor for pagination
            limit: Maximum number of results (default: 100, max: 1000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of trades with cursor for next page

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_lighter_trades(
                symbol, start=start, end=end, cursor=cursor, limit=limit, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncLighterTradesWithRawResponse:
        return self._with_raw_response


class LighterTradesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_lighter_recent_trades(
        self, symbol: str, *, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ApiResponseLighterTradeArray0XArchiveLighterTradesApi, GetLighterRecentTradesErrorBody]:
        """Get the most recent trades for a coin, ordered by timestamp descending.

        Args:
            symbol: Trading pair symbol (e.g., ETH, BTC)
            limit: Number of trades to return (default: 100, max: 1000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/lighter/trades/{symbol}/recent"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[param[int | None]("limit", limit)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseLighterTradeArray0XArchiveLighterTradesApi],
            error_mapper=get_lighter_recent_trades_error_mapper,
            request_options=request_options,
        )

    def get_lighter_trades(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseLighterTradeArray0XArchiveLighterTradesApi, GetLighterTradesErrorBody]:
        """Get historical trades (fills) for a coin within a time range. Served fill history begins August 27, 2025;
        exact starts vary by market.

        **Pagination:** Use the ``cursor`` parameter with the value from the previous response's ``next_cursor`` for
        efficient pagination.

        Args:
            symbol: Trading pair symbol (e.g., ETH, BTC)
            start: Start timestamp in Unix milliseconds. Defaults to 24h ago.
            end: End timestamp in Unix milliseconds. Defaults to now.
            cursor: Cursor for pagination
            limit: Maximum number of results (default: 100, max: 1000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/lighter/trades/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int | None]("start", start),
                param[int | None]("end", end),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseLighterTradeArray0XArchiveLighterTradesApi],
            error_mapper=get_lighter_trades_error_mapper,
            request_options=request_options,
        )


class AsyncLighterTradesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_lighter_recent_trades(
        self, symbol: str, *, limit: int | None = 100, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ApiResponseLighterTradeArray0XArchiveLighterTradesApi, GetLighterRecentTradesErrorBody]:
        """Get the most recent trades for a coin, ordered by timestamp descending.

        Args:
            symbol: Trading pair symbol (e.g., ETH, BTC)
            limit: Number of trades to return (default: 100, max: 1000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/lighter/trades/{symbol}/recent"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[param[int | None]("limit", limit)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseLighterTradeArray0XArchiveLighterTradesApi],
            error_mapper=get_lighter_recent_trades_error_mapper,
            request_options=request_options,
        )

    async def get_lighter_trades(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseLighterTradeArray0XArchiveLighterTradesApi, GetLighterTradesErrorBody]:
        """Get historical trades (fills) for a coin within a time range. Served fill history begins August 27, 2025;
        exact starts vary by market.

        **Pagination:** Use the ``cursor`` parameter with the value from the previous response's ``next_cursor`` for
        efficient pagination.

        Args:
            symbol: Trading pair symbol (e.g., ETH, BTC)
            start: Start timestamp in Unix milliseconds. Defaults to 24h ago.
            end: End timestamp in Unix milliseconds. Defaults to now.
            cursor: Cursor for pagination
            limit: Maximum number of results (default: 100, max: 1000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/lighter/trades/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int | None]("start", start),
                param[int | None]("end", end),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseLighterTradeArray0XArchiveLighterTradesApi],
            error_mapper=get_lighter_trades_error_mapper,
            request_options=request_options,
        )
