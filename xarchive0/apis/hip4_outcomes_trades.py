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
from ..errors.get_hip4_recent_trades_error import GetHip4RecentTradesErrorBody, get_hip4_recent_trades_error_mapper
from ..errors.get_hip4_trades_error import GetHip4TradesErrorBody, get_hip4_trades_error_mapper
from ..models.api_response_trade_array import ApiResponseTradeArray
from ..server.server import Server


class Hip4OutcomesTrades:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = Hip4OutcomesTradesWithRawResponse(client, server, auth)

    def get_hip4_recent_trades(
        self, symbol: str, *, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResponseTradeArray:
        """Get the most recent trades for a HIP-4 outcome side, ordered by timestamp descending. Data available from May
        2026.

        Args:
            symbol: HIP-4 coin id (e.g., ``0`` for outcome 0 Yes side, ``1`` for No side). The ``#``-prefixed form
                (``#0``, ``#1``) is also accepted.
            limit: Number of trades to return (default: 100, max: 1000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of recent trades

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_hip4_recent_trades(symbol, limit=limit, request_options=request_options)
        )

    def get_hip4_trades(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponseTradeArray:
        """Get historical trades (fills) for a HIP-4 outcome side within a time range. Data available from May 2026.

        **Pagination:** Use the ``cursor`` parameter with the value from the previous response's ``next_cursor`` for
        efficient pagination.

        Args:
            symbol: HIP-4 coin id (e.g., ``0`` for outcome 0 Yes side, ``1`` for No side). The ``#``-prefixed form
                (``#0``, ``#1``) is also accepted.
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
            self._with_raw_response.get_hip4_trades(
                symbol, start=start, end=end, cursor=cursor, limit=limit, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> Hip4OutcomesTradesWithRawResponse:
        return self._with_raw_response


class AsyncHip4OutcomesTrades:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncHip4OutcomesTradesWithRawResponse(client, server, auth)

    async def get_hip4_recent_trades(
        self, symbol: str, *, limit: int | None = 100, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResponseTradeArray:
        """Get the most recent trades for a HIP-4 outcome side, ordered by timestamp descending. Data available from May
        2026.

        Args:
            symbol: HIP-4 coin id (e.g., ``0`` for outcome 0 Yes side, ``1`` for No side). The ``#``-prefixed form
                (``#0``, ``#1``) is also accepted.
            limit: Number of trades to return (default: 100, max: 1000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of recent trades

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_hip4_recent_trades(symbol, limit=limit, request_options=request_options)
        )

    async def get_hip4_trades(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponseTradeArray:
        """Get historical trades (fills) for a HIP-4 outcome side within a time range. Data available from May 2026.

        **Pagination:** Use the ``cursor`` parameter with the value from the previous response's ``next_cursor`` for
        efficient pagination.

        Args:
            symbol: HIP-4 coin id (e.g., ``0`` for outcome 0 Yes side, ``1`` for No side). The ``#``-prefixed form
                (``#0``, ``#1``) is also accepted.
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
            await self._with_raw_response.get_hip4_trades(
                symbol, start=start, end=end, cursor=cursor, limit=limit, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncHip4OutcomesTradesWithRawResponse:
        return self._with_raw_response


class Hip4OutcomesTradesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_hip4_recent_trades(
        self, symbol: str, *, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ApiResponseTradeArray, GetHip4RecentTradesErrorBody]:
        """Get the most recent trades for a HIP-4 outcome side, ordered by timestamp descending. Data available from May
        2026.

        Args:
            symbol: HIP-4 coin id (e.g., ``0`` for outcome 0 Yes side, ``1`` for No side). The ``#``-prefixed form
                (``#0``, ``#1``) is also accepted.
            limit: Number of trades to return (default: 100, max: 1000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/hip4/trades/{symbol}/recent"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[param[int | None]("limit", limit)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseTradeArray],
            error_mapper=get_hip4_recent_trades_error_mapper,
            request_options=request_options,
        )

    def get_hip4_trades(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseTradeArray, GetHip4TradesErrorBody]:
        """Get historical trades (fills) for a HIP-4 outcome side within a time range. Data available from May 2026.

        **Pagination:** Use the ``cursor`` parameter with the value from the previous response's ``next_cursor`` for
        efficient pagination.

        Args:
            symbol: HIP-4 coin id (e.g., ``0`` for outcome 0 Yes side, ``1`` for No side). The ``#``-prefixed form
                (``#0``, ``#1``) is also accepted.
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
            url_template=self._server.default("/v1/hyperliquid/hip4/trades/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int | None]("start", start),
                param[int | None]("end", end),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseTradeArray],
            error_mapper=get_hip4_trades_error_mapper,
            request_options=request_options,
        )


class AsyncHip4OutcomesTradesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_hip4_recent_trades(
        self, symbol: str, *, limit: int | None = 100, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ApiResponseTradeArray, GetHip4RecentTradesErrorBody]:
        """Get the most recent trades for a HIP-4 outcome side, ordered by timestamp descending. Data available from May
        2026.

        Args:
            symbol: HIP-4 coin id (e.g., ``0`` for outcome 0 Yes side, ``1`` for No side). The ``#``-prefixed form
                (``#0``, ``#1``) is also accepted.
            limit: Number of trades to return (default: 100, max: 1000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/hip4/trades/{symbol}/recent"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[param[int | None]("limit", limit)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseTradeArray],
            error_mapper=get_hip4_recent_trades_error_mapper,
            request_options=request_options,
        )

    async def get_hip4_trades(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseTradeArray, GetHip4TradesErrorBody]:
        """Get historical trades (fills) for a HIP-4 outcome side within a time range. Data available from May 2026.

        **Pagination:** Use the ``cursor`` parameter with the value from the previous response's ``next_cursor`` for
        efficient pagination.

        Args:
            symbol: HIP-4 coin id (e.g., ``0`` for outcome 0 Yes side, ``1`` for No side). The ``#``-prefixed form
                (``#0``, ``#1``) is also accepted.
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
            url_template=self._server.default("/v1/hyperliquid/hip4/trades/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int | None]("start", start),
                param[int | None]("end", end),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseTradeArray],
            error_mapper=get_hip4_trades_error_mapper,
            request_options=request_options,
        )
