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
from ..errors.get_current_hip3_open_interest_error import (
    GetCurrentHip3OpenInterestErrorBody,
    get_current_hip3_open_interest_error_mapper,
)
from ..errors.get_hip3_open_interest_error import GetHip3OpenInterestErrorBody, get_hip3_open_interest_error_mapper
from ..models.api_response_open_interest import ApiResponseOpenInterest
from ..models.api_response_open_interest_array import ApiResponseOpenInterestArray
from ..models.enums.interval import IntervalOrStr
from ..server.server import Server


class Hip3BuilderPerpsOpenInterest:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = Hip3BuilderPerpsOpenInterestWithRawResponse(client, server, auth)

    def get_current_hip3_open_interest(
        self, symbol: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResponseOpenInterest:
        """Get the latest open interest value for a HIP-3 Builder Perps coin. Availability is symbol-specific; inspect
        ``/v1/symbols`` ``coverage_by_type.oi`` before relying on the route.

        Args:
            symbol: Trading pair symbol (e.g., km:US500, xyz:XYZ100). HIP-3 symbols are case-sensitive.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Current open interest

        Raises:
            ApiError: Invalid request Authentication required Resource not found Rate limit exceeded ``error`` is
                ``Error | RawError``."""
        return unwrap(self._with_raw_response.get_current_hip3_open_interest(symbol, request_options=request_options))

    def get_hip3_open_interest(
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
        """Get historical open interest data for a HIP-3 Builder Perps coin. Coverage is symbol-specific; inspect
        ``/v1/symbols`` ``coverage_by_type.oi`` before choosing a time range.

        Args:
            symbol: Trading pair symbol (e.g., km:US500, xyz:XYZ100). HIP-3 symbols are case-sensitive.
            start: Start timestamp in Unix milliseconds. Defaults to 24h ago.
            end: End timestamp in Unix milliseconds. Defaults to now.
            cursor: Cursor for pagination
            limit: Maximum number of results (default: 100, max: 1000)
            interval: Aggregation interval. When omitted, returns raw ~10 sec updates.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Open interest data

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_hip3_open_interest(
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
    def with_raw_response(self) -> Hip3BuilderPerpsOpenInterestWithRawResponse:
        return self._with_raw_response


class AsyncHip3BuilderPerpsOpenInterest:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncHip3BuilderPerpsOpenInterestWithRawResponse(client, server, auth)

    async def get_current_hip3_open_interest(
        self, symbol: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResponseOpenInterest:
        """Get the latest open interest value for a HIP-3 Builder Perps coin. Availability is symbol-specific; inspect
        ``/v1/symbols`` ``coverage_by_type.oi`` before relying on the route.

        Args:
            symbol: Trading pair symbol (e.g., km:US500, xyz:XYZ100). HIP-3 symbols are case-sensitive.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Current open interest

        Raises:
            ApiError: Invalid request Authentication required Resource not found Rate limit exceeded ``error`` is
                ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_current_hip3_open_interest(symbol, request_options=request_options)
        )

    async def get_hip3_open_interest(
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
        """Get historical open interest data for a HIP-3 Builder Perps coin. Coverage is symbol-specific; inspect
        ``/v1/symbols`` ``coverage_by_type.oi`` before choosing a time range.

        Args:
            symbol: Trading pair symbol (e.g., km:US500, xyz:XYZ100). HIP-3 symbols are case-sensitive.
            start: Start timestamp in Unix milliseconds. Defaults to 24h ago.
            end: End timestamp in Unix milliseconds. Defaults to now.
            cursor: Cursor for pagination
            limit: Maximum number of results (default: 100, max: 1000)
            interval: Aggregation interval. When omitted, returns raw ~10 sec updates.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Open interest data

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_hip3_open_interest(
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
    def with_raw_response(self) -> AsyncHip3BuilderPerpsOpenInterestWithRawResponse:
        return self._with_raw_response


class Hip3BuilderPerpsOpenInterestWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_current_hip3_open_interest(
        self, symbol: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ApiResponseOpenInterest, GetCurrentHip3OpenInterestErrorBody]:
        """Get the latest open interest value for a HIP-3 Builder Perps coin. Availability is symbol-specific; inspect
        ``/v1/symbols`` ``coverage_by_type.oi`` before relying on the route.

        Args:
            symbol: Trading pair symbol (e.g., km:US500, xyz:XYZ100). HIP-3 symbols are case-sensitive.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/hip3/openinterest/{symbol}/current"),
            path_params=[param[str]("symbol", symbol)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseOpenInterest],
            error_mapper=get_current_hip3_open_interest_error_mapper,
            request_options=request_options,
        )

    def get_hip3_open_interest(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: int | None = None,
        limit: int | None = 100,
        interval: IntervalOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseOpenInterestArray, GetHip3OpenInterestErrorBody]:
        """Get historical open interest data for a HIP-3 Builder Perps coin. Coverage is symbol-specific; inspect
        ``/v1/symbols`` ``coverage_by_type.oi`` before choosing a time range.

        Args:
            symbol: Trading pair symbol (e.g., km:US500, xyz:XYZ100). HIP-3 symbols are case-sensitive.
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
            url_template=self._server.default("/v1/hyperliquid/hip3/openinterest/{symbol}"),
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
            error_mapper=get_hip3_open_interest_error_mapper,
            request_options=request_options,
        )


class AsyncHip3BuilderPerpsOpenInterestWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_current_hip3_open_interest(
        self, symbol: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ApiResponseOpenInterest, GetCurrentHip3OpenInterestErrorBody]:
        """Get the latest open interest value for a HIP-3 Builder Perps coin. Availability is symbol-specific; inspect
        ``/v1/symbols`` ``coverage_by_type.oi`` before relying on the route.

        Args:
            symbol: Trading pair symbol (e.g., km:US500, xyz:XYZ100). HIP-3 symbols are case-sensitive.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/hip3/openinterest/{symbol}/current"),
            path_params=[param[str]("symbol", symbol)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseOpenInterest],
            error_mapper=get_current_hip3_open_interest_error_mapper,
            request_options=request_options,
        )

    async def get_hip3_open_interest(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: int | None = None,
        limit: int | None = 100,
        interval: IntervalOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseOpenInterestArray, GetHip3OpenInterestErrorBody]:
        """Get historical open interest data for a HIP-3 Builder Perps coin. Coverage is symbol-specific; inspect
        ``/v1/symbols`` ``coverage_by_type.oi`` before choosing a time range.

        Args:
            symbol: Trading pair symbol (e.g., km:US500, xyz:XYZ100). HIP-3 symbols are case-sensitive.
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
            url_template=self._server.default("/v1/hyperliquid/hip3/openinterest/{symbol}"),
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
            error_mapper=get_hip3_open_interest_error_mapper,
            request_options=request_options,
        )
