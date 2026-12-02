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
from ..errors.get_hip3_recent_trades_error import GetHip3RecentTradesErrorBody, get_hip3_recent_trades_error_mapper
from ..errors.get_hip3_trades_error import GetHip3TradesErrorBody, get_hip3_trades_error_mapper
from ..models.api_response_trade_array import ApiResponseTradeArray
from ..server.server import Server


class Hip3BuilderPerpsTrades:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = Hip3BuilderPerpsTradesWithRawResponse(client, server, auth)

    def get_hip3_recent_trades(
        self, symbol: str, *, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResponseTradeArray:
        """Get the most recent trades for a HIP-3 Builder Perps coin, ordered by timestamp descending. Coverage is
        symbol-specific; inspect ``/v1/symbols`` ``coverage_by_type.trades`` before relying on availability.

        Args:
            symbol: Trading pair symbol (e.g., km:US500, xyz:XYZ100). HIP-3 symbols are case-sensitive.
            limit: Number of trades to return (default: 100, max: 1000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of recent trades

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_hip3_recent_trades(symbol, limit=limit, request_options=request_options)
        )

    def get_hip3_trades(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponseTradeArray:
        """Get historical trades (fills) for a HIP-3 Builder Perps coin within a time range. Coverage is
        symbol-specific; inspect ``/v1/symbols`` ``coverage_by_type.trades`` before choosing a time range.

        **Pagination:** Use the ``cursor`` parameter with the value from the previous response's ``next_cursor`` for
        efficient pagination.

        Args:
            symbol: Trading pair symbol (e.g., km:US500, xyz:XYZ100). HIP-3 symbols are case-sensitive.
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
            self._with_raw_response.get_hip3_trades(
                symbol, start=start, end=end, cursor=cursor, limit=limit, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> Hip3BuilderPerpsTradesWithRawResponse:
        return self._with_raw_response


class AsyncHip3BuilderPerpsTrades:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncHip3BuilderPerpsTradesWithRawResponse(client, server, auth)

    async def get_hip3_recent_trades(
        self, symbol: str, *, limit: int | None = 100, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResponseTradeArray:
        """Get the most recent trades for a HIP-3 Builder Perps coin, ordered by timestamp descending. Coverage is
        symbol-specific; inspect ``/v1/symbols`` ``coverage_by_type.trades`` before relying on availability.

        Args:
            symbol: Trading pair symbol (e.g., km:US500, xyz:XYZ100). HIP-3 symbols are case-sensitive.
            limit: Number of trades to return (default: 100, max: 1000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of recent trades

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_hip3_recent_trades(symbol, limit=limit, request_options=request_options)
        )

    async def get_hip3_trades(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponseTradeArray:
        """Get historical trades (fills) for a HIP-3 Builder Perps coin within a time range. Coverage is
        symbol-specific; inspect ``/v1/symbols`` ``coverage_by_type.trades`` before choosing a time range.

        **Pagination:** Use the ``cursor`` parameter with the value from the previous response's ``next_cursor`` for
        efficient pagination.

        Args:
            symbol: Trading pair symbol (e.g., km:US500, xyz:XYZ100). HIP-3 symbols are case-sensitive.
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
            await self._with_raw_response.get_hip3_trades(
                symbol, start=start, end=end, cursor=cursor, limit=limit, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncHip3BuilderPerpsTradesWithRawResponse:
        return self._with_raw_response


class Hip3BuilderPerpsTradesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_hip3_recent_trades(
        self, symbol: str, *, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ApiResponseTradeArray, GetHip3RecentTradesErrorBody]:
        """Get the most recent trades for a HIP-3 Builder Perps coin, ordered by timestamp descending. Coverage is
        symbol-specific; inspect ``/v1/symbols`` ``coverage_by_type.trades`` before relying on availability.

        Args:
            symbol: Trading pair symbol (e.g., km:US500, xyz:XYZ100). HIP-3 symbols are case-sensitive.
            limit: Number of trades to return (default: 100, max: 1000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/hip3/trades/{symbol}/recent"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[param[int | None]("limit", limit)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseTradeArray],
            error_mapper=get_hip3_recent_trades_error_mapper,
            request_options=request_options,
        )

    def get_hip3_trades(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseTradeArray, GetHip3TradesErrorBody]:
        """Get historical trades (fills) for a HIP-3 Builder Perps coin within a time range. Coverage is
        symbol-specific; inspect ``/v1/symbols`` ``coverage_by_type.trades`` before choosing a time range.

        **Pagination:** Use the ``cursor`` parameter with the value from the previous response's ``next_cursor`` for
        efficient pagination.

        Args:
            symbol: Trading pair symbol (e.g., km:US500, xyz:XYZ100). HIP-3 symbols are case-sensitive.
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
            url_template=self._server.default("/v1/hyperliquid/hip3/trades/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int | None]("start", start),
                param[int | None]("end", end),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseTradeArray],
            error_mapper=get_hip3_trades_error_mapper,
            request_options=request_options,
        )


class AsyncHip3BuilderPerpsTradesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_hip3_recent_trades(
        self, symbol: str, *, limit: int | None = 100, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ApiResponseTradeArray, GetHip3RecentTradesErrorBody]:
        """Get the most recent trades for a HIP-3 Builder Perps coin, ordered by timestamp descending. Coverage is
        symbol-specific; inspect ``/v1/symbols`` ``coverage_by_type.trades`` before relying on availability.

        Args:
            symbol: Trading pair symbol (e.g., km:US500, xyz:XYZ100). HIP-3 symbols are case-sensitive.
            limit: Number of trades to return (default: 100, max: 1000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/hip3/trades/{symbol}/recent"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[param[int | None]("limit", limit)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseTradeArray],
            error_mapper=get_hip3_recent_trades_error_mapper,
            request_options=request_options,
        )

    async def get_hip3_trades(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseTradeArray, GetHip3TradesErrorBody]:
        """Get historical trades (fills) for a HIP-3 Builder Perps coin within a time range. Coverage is
        symbol-specific; inspect ``/v1/symbols`` ``coverage_by_type.trades`` before choosing a time range.

        **Pagination:** Use the ``cursor`` parameter with the value from the previous response's ``next_cursor`` for
        efficient pagination.

        Args:
            symbol: Trading pair symbol (e.g., km:US500, xyz:XYZ100). HIP-3 symbols are case-sensitive.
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
            url_template=self._server.default("/v1/hyperliquid/hip3/trades/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int | None]("start", start),
                param[int | None]("end", end),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseTradeArray],
            error_mapper=get_hip3_trades_error_mapper,
            request_options=request_options,
        )
