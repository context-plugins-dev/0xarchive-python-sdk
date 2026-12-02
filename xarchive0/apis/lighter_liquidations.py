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
from ..errors.get_lighter_liquidation_volume_error import (
    GetLighterLiquidationVolumeErrorBody,
    get_lighter_liquidation_volume_error_mapper,
)
from ..errors.get_lighter_liquidations_error import (
    GetLighterLiquidationsErrorBody,
    get_lighter_liquidations_error_mapper,
)
from ..models.api_response_lighter_liquidation_array import ApiResponseLighterLiquidationArray
from ..models.api_response_liquidation_volume_array import ApiResponseLiquidationVolumeArray
from ..models.enums.interval import Interval, IntervalOrStr
from ..server.server import Server


class LighterLiquidations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = LighterLiquidationsWithRawResponse(client, server, auth)

    def get_lighter_liquidation_volume(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        interval: IntervalOrStr | None = Interval._1H,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponseLiquidationVolumeArray:
        """Get aggregated Lighter liquidation volume in time-bucketed intervals. Long/short classification follows
        Lighter liquidation trade semantics. Explicit endpoint cost is 3 credits per request.

        Args:
            symbol: Lighter market symbol.
            start: Start timestamp in Unix milliseconds. Defaults depend on the route family.
            end: End timestamp in Unix milliseconds. Defaults to now.
            cursor: Cursor for pagination. Use the value from the previous response metadata.
            limit: Maximum number of results (default: 100, max: 1000)
            interval: Aggregation interval. Defaults to 1h.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Lighter liquidation volume buckets

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_lighter_liquidation_volume(
                symbol,
                start=start,
                end=end,
                cursor=cursor,
                limit=limit,
                interval=interval,
                request_options=request_options,
            ),
        )

    def get_lighter_liquidations(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponseLighterLiquidationArray:
        """Get Lighter liquidation events in a bounded time range using cursor pagination. Lighter liquidations are
        available only from the start of live capture; no public historical backfill is available before that window.
        Explicit endpoint cost is 3 credits per request.

        Args:
            symbol: Lighter market symbol.
            start: Start timestamp in Unix milliseconds. Defaults depend on the route family.
            end: End timestamp in Unix milliseconds. Defaults to now.
            cursor: Cursor for pagination. Use the value from the previous response metadata.
            limit: Maximum number of results (default: 100, max: 1000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Lighter liquidation events

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_lighter_liquidations(
                symbol, start=start, end=end, cursor=cursor, limit=limit, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> LighterLiquidationsWithRawResponse:
        return self._with_raw_response


class AsyncLighterLiquidations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncLighterLiquidationsWithRawResponse(client, server, auth)

    async def get_lighter_liquidation_volume(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        interval: IntervalOrStr | None = Interval._1H,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponseLiquidationVolumeArray:
        """Get aggregated Lighter liquidation volume in time-bucketed intervals. Long/short classification follows
        Lighter liquidation trade semantics. Explicit endpoint cost is 3 credits per request.

        Args:
            symbol: Lighter market symbol.
            start: Start timestamp in Unix milliseconds. Defaults depend on the route family.
            end: End timestamp in Unix milliseconds. Defaults to now.
            cursor: Cursor for pagination. Use the value from the previous response metadata.
            limit: Maximum number of results (default: 100, max: 1000)
            interval: Aggregation interval. Defaults to 1h.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Lighter liquidation volume buckets

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_lighter_liquidation_volume(
                symbol,
                start=start,
                end=end,
                cursor=cursor,
                limit=limit,
                interval=interval,
                request_options=request_options,
            ),
        )

    async def get_lighter_liquidations(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponseLighterLiquidationArray:
        """Get Lighter liquidation events in a bounded time range using cursor pagination. Lighter liquidations are
        available only from the start of live capture; no public historical backfill is available before that window.
        Explicit endpoint cost is 3 credits per request.

        Args:
            symbol: Lighter market symbol.
            start: Start timestamp in Unix milliseconds. Defaults depend on the route family.
            end: End timestamp in Unix milliseconds. Defaults to now.
            cursor: Cursor for pagination. Use the value from the previous response metadata.
            limit: Maximum number of results (default: 100, max: 1000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Lighter liquidation events

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_lighter_liquidations(
                symbol, start=start, end=end, cursor=cursor, limit=limit, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncLighterLiquidationsWithRawResponse:
        return self._with_raw_response


class LighterLiquidationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_lighter_liquidation_volume(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        interval: IntervalOrStr | None = Interval._1H,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseLiquidationVolumeArray, GetLighterLiquidationVolumeErrorBody]:
        """Get aggregated Lighter liquidation volume in time-bucketed intervals. Long/short classification follows
        Lighter liquidation trade semantics. Explicit endpoint cost is 3 credits per request.

        Args:
            symbol: Lighter market symbol.
            start: Start timestamp in Unix milliseconds. Defaults depend on the route family.
            end: End timestamp in Unix milliseconds. Defaults to now.
            cursor: Cursor for pagination. Use the value from the previous response metadata.
            limit: Maximum number of results (default: 100, max: 1000)
            interval: Aggregation interval. Defaults to 1h.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/lighter/liquidations/{symbol}/volume"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int | None]("start", start),
                param[int | None]("end", end),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
                param[IntervalOrStr | None]("interval", interval),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseLiquidationVolumeArray],
            error_mapper=get_lighter_liquidation_volume_error_mapper,
            request_options=request_options,
        )

    def get_lighter_liquidations(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseLighterLiquidationArray, GetLighterLiquidationsErrorBody]:
        """Get Lighter liquidation events in a bounded time range using cursor pagination. Lighter liquidations are
        available only from the start of live capture; no public historical backfill is available before that window.
        Explicit endpoint cost is 3 credits per request.

        Args:
            symbol: Lighter market symbol.
            start: Start timestamp in Unix milliseconds. Defaults depend on the route family.
            end: End timestamp in Unix milliseconds. Defaults to now.
            cursor: Cursor for pagination. Use the value from the previous response metadata.
            limit: Maximum number of results (default: 100, max: 1000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/lighter/liquidations/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int | None]("start", start),
                param[int | None]("end", end),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseLighterLiquidationArray],
            error_mapper=get_lighter_liquidations_error_mapper,
            request_options=request_options,
        )


class AsyncLighterLiquidationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_lighter_liquidation_volume(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        interval: IntervalOrStr | None = Interval._1H,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseLiquidationVolumeArray, GetLighterLiquidationVolumeErrorBody]:
        """Get aggregated Lighter liquidation volume in time-bucketed intervals. Long/short classification follows
        Lighter liquidation trade semantics. Explicit endpoint cost is 3 credits per request.

        Args:
            symbol: Lighter market symbol.
            start: Start timestamp in Unix milliseconds. Defaults depend on the route family.
            end: End timestamp in Unix milliseconds. Defaults to now.
            cursor: Cursor for pagination. Use the value from the previous response metadata.
            limit: Maximum number of results (default: 100, max: 1000)
            interval: Aggregation interval. Defaults to 1h.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/lighter/liquidations/{symbol}/volume"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int | None]("start", start),
                param[int | None]("end", end),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
                param[IntervalOrStr | None]("interval", interval),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseLiquidationVolumeArray],
            error_mapper=get_lighter_liquidation_volume_error_mapper,
            request_options=request_options,
        )

    async def get_lighter_liquidations(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseLighterLiquidationArray, GetLighterLiquidationsErrorBody]:
        """Get Lighter liquidation events in a bounded time range using cursor pagination. Lighter liquidations are
        available only from the start of live capture; no public historical backfill is available before that window.
        Explicit endpoint cost is 3 credits per request.

        Args:
            symbol: Lighter market symbol.
            start: Start timestamp in Unix milliseconds. Defaults depend on the route family.
            end: End timestamp in Unix milliseconds. Defaults to now.
            cursor: Cursor for pagination. Use the value from the previous response metadata.
            limit: Maximum number of results (default: 100, max: 1000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/lighter/liquidations/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int | None]("start", start),
                param[int | None]("end", end),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseLighterLiquidationArray],
            error_mapper=get_lighter_liquidations_error_mapper,
            request_options=request_options,
        )
