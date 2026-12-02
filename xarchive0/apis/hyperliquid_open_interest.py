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
from ..errors.get_current_hyperliquid_open_interest_error import (
    GetCurrentHyperliquidOpenInterestErrorBody,
    get_current_hyperliquid_open_interest_error_mapper,
)
from ..errors.get_hyperliquid_open_interest_error import (
    GetHyperliquidOpenInterestErrorBody,
    get_hyperliquid_open_interest_error_mapper,
)
from ..models.api_response_open_interest import ApiResponseOpenInterest
from ..models.api_response_open_interest_array import ApiResponseOpenInterestArray
from ..models.enums.interval import IntervalOrStr
from ..server.server import Server


class HyperliquidOpenInterest:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = HyperliquidOpenInterestWithRawResponse(client, server, auth)

    def get_current_hyperliquid_open_interest(
        self, symbol: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResponseOpenInterest:
        """Get the latest open interest value and market context.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Current open interest

        Raises:
            ApiError: Invalid request Authentication required Resource not found Rate limit exceeded ``error`` is
                ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_current_hyperliquid_open_interest(symbol, request_options=request_options)
        )

    def get_hyperliquid_open_interest(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: int | None = None,
        limit: int | None = 100,
        interval: IntervalOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponseOpenInterestArray:
        """Get historical open interest data with associated market context (mark price, oracle price, volume, etc.).
        Data available from May 2023.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            start: Start timestamp in Unix milliseconds. Defaults to 24h ago.
            end: End timestamp in Unix milliseconds. Defaults to now.
            cursor: Cursor for pagination
            limit: Maximum number of results (default: 100, max: 1000)
            interval: Aggregation interval. When omitted, returns raw ~1 min updates.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Open interest data

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_hyperliquid_open_interest(
                symbol,
                start=start,
                end=end,
                cursor=cursor,
                limit=limit,
                interval=interval,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> HyperliquidOpenInterestWithRawResponse:
        return self._with_raw_response


class AsyncHyperliquidOpenInterest:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncHyperliquidOpenInterestWithRawResponse(client, server, auth)

    async def get_current_hyperliquid_open_interest(
        self, symbol: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResponseOpenInterest:
        """Get the latest open interest value and market context.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Current open interest

        Raises:
            ApiError: Invalid request Authentication required Resource not found Rate limit exceeded ``error`` is
                ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_current_hyperliquid_open_interest(symbol, request_options=request_options)
        )

    async def get_hyperliquid_open_interest(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: int | None = None,
        limit: int | None = 100,
        interval: IntervalOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponseOpenInterestArray:
        """Get historical open interest data with associated market context (mark price, oracle price, volume, etc.).
        Data available from May 2023.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            start: Start timestamp in Unix milliseconds. Defaults to 24h ago.
            end: End timestamp in Unix milliseconds. Defaults to now.
            cursor: Cursor for pagination
            limit: Maximum number of results (default: 100, max: 1000)
            interval: Aggregation interval. When omitted, returns raw ~1 min updates.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Open interest data

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_hyperliquid_open_interest(
                symbol,
                start=start,
                end=end,
                cursor=cursor,
                limit=limit,
                interval=interval,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncHyperliquidOpenInterestWithRawResponse:
        return self._with_raw_response


class HyperliquidOpenInterestWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_current_hyperliquid_open_interest(
        self, symbol: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ApiResponseOpenInterest, GetCurrentHyperliquidOpenInterestErrorBody]:
        """Get the latest open interest value and market context.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/openinterest/{symbol}/current"),
            path_params=[param[str]("symbol", symbol)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseOpenInterest],
            error_mapper=get_current_hyperliquid_open_interest_error_mapper,
            request_options=request_options,
        )

    def get_hyperliquid_open_interest(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: int | None = None,
        limit: int | None = 100,
        interval: IntervalOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseOpenInterestArray, GetHyperliquidOpenInterestErrorBody]:
        """Get historical open interest data with associated market context (mark price, oracle price, volume, etc.).
        Data available from May 2023.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            start: Start timestamp in Unix milliseconds. Defaults to 24h ago.
            end: End timestamp in Unix milliseconds. Defaults to now.
            cursor: Cursor for pagination
            limit: Maximum number of results (default: 100, max: 1000)
            interval: Aggregation interval. When omitted, returns raw ~1 min updates.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/openinterest/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int | None]("start", start),
                param[int | None]("end", end),
                param[int | None]("cursor", cursor),
                param[int | None]("limit", limit),
                param[IntervalOrStr | None]("interval", interval),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseOpenInterestArray],
            error_mapper=get_hyperliquid_open_interest_error_mapper,
            request_options=request_options,
        )


class AsyncHyperliquidOpenInterestWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_current_hyperliquid_open_interest(
        self, symbol: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ApiResponseOpenInterest, GetCurrentHyperliquidOpenInterestErrorBody]:
        """Get the latest open interest value and market context.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/openinterest/{symbol}/current"),
            path_params=[param[str]("symbol", symbol)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseOpenInterest],
            error_mapper=get_current_hyperliquid_open_interest_error_mapper,
            request_options=request_options,
        )

    async def get_hyperliquid_open_interest(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: int | None = None,
        limit: int | None = 100,
        interval: IntervalOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseOpenInterestArray, GetHyperliquidOpenInterestErrorBody]:
        """Get historical open interest data with associated market context (mark price, oracle price, volume, etc.).
        Data available from May 2023.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            start: Start timestamp in Unix milliseconds. Defaults to 24h ago.
            end: End timestamp in Unix milliseconds. Defaults to now.
            cursor: Cursor for pagination
            limit: Maximum number of results (default: 100, max: 1000)
            interval: Aggregation interval. When omitted, returns raw ~1 min updates.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/openinterest/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int | None]("start", start),
                param[int | None]("end", end),
                param[int | None]("cursor", cursor),
                param[int | None]("limit", limit),
                param[IntervalOrStr | None]("interval", interval),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseOpenInterestArray],
            error_mapper=get_hyperliquid_open_interest_error_mapper,
            request_options=request_options,
        )
