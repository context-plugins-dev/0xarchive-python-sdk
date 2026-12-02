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
from ..errors.get_current_lighter_funding_error import (
    GetCurrentLighterFundingErrorBody,
    get_current_lighter_funding_error_mapper,
)
from ..errors.get_lighter_funding_history_error import (
    GetLighterFundingHistoryErrorBody,
    get_lighter_funding_history_error_mapper,
)
from ..models.api_response_funding_rate import ApiResponseFundingRate
from ..models.api_response_funding_rate_array import ApiResponseFundingRateArray
from ..models.enums.interval import IntervalOrStr
from ..server.server import Server


class LighterFunding:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = LighterFundingWithRawResponse(client, server, auth)

    def get_current_lighter_funding(
        self, symbol: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResponseFundingRate:
        """Get the latest Lighter funding rate for a coin. ``funding_rate`` is a fractional, non-annualized decimal, not
        percentage points.

        Args:
            symbol: Trading pair symbol (e.g., ETH, BTC)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Current funding rate

        Raises:
            ApiError: Invalid request Authentication required Resource not found Rate limit exceeded ``error`` is
                ``Error | RawError``."""
        return unwrap(self._with_raw_response.get_current_lighter_funding(symbol, request_options=request_options))

    def get_lighter_funding_history(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: int | None = None,
        limit: int | None = 100,
        interval: IntervalOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponseFundingRateArray:
        """Get historical Lighter funding rates. ``funding_rate`` is a fractional, non-annualized decimal, not
        percentage points. Data available from August 2025.

        Args:
            symbol: Trading pair symbol (e.g., ETH, BTC)
            start: Start timestamp in Unix milliseconds. Defaults to 24h ago.
            end: End timestamp in Unix milliseconds. Defaults to now.
            cursor: Cursor for pagination
            limit: Maximum number of results (default: 100, max: 1000)
            interval: Aggregation interval. When omitted, returns raw ~10 sec updates.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Funding rate history

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_lighter_funding_history(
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
    def with_raw_response(self) -> LighterFundingWithRawResponse:
        return self._with_raw_response


class AsyncLighterFunding:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncLighterFundingWithRawResponse(client, server, auth)

    async def get_current_lighter_funding(
        self, symbol: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResponseFundingRate:
        """Get the latest Lighter funding rate for a coin. ``funding_rate`` is a fractional, non-annualized decimal, not
        percentage points.

        Args:
            symbol: Trading pair symbol (e.g., ETH, BTC)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Current funding rate

        Raises:
            ApiError: Invalid request Authentication required Resource not found Rate limit exceeded ``error`` is
                ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_current_lighter_funding(symbol, request_options=request_options)
        )

    async def get_lighter_funding_history(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: int | None = None,
        limit: int | None = 100,
        interval: IntervalOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponseFundingRateArray:
        """Get historical Lighter funding rates. ``funding_rate`` is a fractional, non-annualized decimal, not
        percentage points. Data available from August 2025.

        Args:
            symbol: Trading pair symbol (e.g., ETH, BTC)
            start: Start timestamp in Unix milliseconds. Defaults to 24h ago.
            end: End timestamp in Unix milliseconds. Defaults to now.
            cursor: Cursor for pagination
            limit: Maximum number of results (default: 100, max: 1000)
            interval: Aggregation interval. When omitted, returns raw ~10 sec updates.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Funding rate history

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_lighter_funding_history(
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
    def with_raw_response(self) -> AsyncLighterFundingWithRawResponse:
        return self._with_raw_response


class LighterFundingWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_current_lighter_funding(
        self, symbol: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ApiResponseFundingRate, GetCurrentLighterFundingErrorBody]:
        """Get the latest Lighter funding rate for a coin. ``funding_rate`` is a fractional, non-annualized decimal, not
        percentage points.

        Args:
            symbol: Trading pair symbol (e.g., ETH, BTC)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/lighter/funding/{symbol}/current"),
            path_params=[param[str]("symbol", symbol)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseFundingRate],
            error_mapper=get_current_lighter_funding_error_mapper,
            request_options=request_options,
        )

    def get_lighter_funding_history(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: int | None = None,
        limit: int | None = 100,
        interval: IntervalOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseFundingRateArray, GetLighterFundingHistoryErrorBody]:
        """Get historical Lighter funding rates. ``funding_rate`` is a fractional, non-annualized decimal, not
        percentage points. Data available from August 2025.

        Args:
            symbol: Trading pair symbol (e.g., ETH, BTC)
            start: Start timestamp in Unix milliseconds. Defaults to 24h ago.
            end: End timestamp in Unix milliseconds. Defaults to now.
            cursor: Cursor for pagination
            limit: Maximum number of results (default: 100, max: 1000)
            interval: Aggregation interval. When omitted, returns raw ~10 sec updates.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/lighter/funding/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int | None]("start", start),
                param[int | None]("end", end),
                param[int | None]("cursor", cursor),
                param[int | None]("limit", limit),
                param[IntervalOrStr | None]("interval", interval),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseFundingRateArray],
            error_mapper=get_lighter_funding_history_error_mapper,
            request_options=request_options,
        )


class AsyncLighterFundingWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_current_lighter_funding(
        self, symbol: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ApiResponseFundingRate, GetCurrentLighterFundingErrorBody]:
        """Get the latest Lighter funding rate for a coin. ``funding_rate`` is a fractional, non-annualized decimal, not
        percentage points.

        Args:
            symbol: Trading pair symbol (e.g., ETH, BTC)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/lighter/funding/{symbol}/current"),
            path_params=[param[str]("symbol", symbol)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseFundingRate],
            error_mapper=get_current_lighter_funding_error_mapper,
            request_options=request_options,
        )

    async def get_lighter_funding_history(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: int | None = None,
        limit: int | None = 100,
        interval: IntervalOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseFundingRateArray, GetLighterFundingHistoryErrorBody]:
        """Get historical Lighter funding rates. ``funding_rate`` is a fractional, non-annualized decimal, not
        percentage points. Data available from August 2025.

        Args:
            symbol: Trading pair symbol (e.g., ETH, BTC)
            start: Start timestamp in Unix milliseconds. Defaults to 24h ago.
            end: End timestamp in Unix milliseconds. Defaults to now.
            cursor: Cursor for pagination
            limit: Maximum number of results (default: 100, max: 1000)
            interval: Aggregation interval. When omitted, returns raw ~10 sec updates.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/lighter/funding/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int | None]("start", start),
                param[int | None]("end", end),
                param[int | None]("cursor", cursor),
                param[int | None]("limit", limit),
                param[IntervalOrStr | None]("interval", interval),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseFundingRateArray],
            error_mapper=get_lighter_funding_history_error_mapper,
            request_options=request_options,
        )
