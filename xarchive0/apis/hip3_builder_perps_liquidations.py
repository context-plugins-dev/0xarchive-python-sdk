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
from ..errors.get_hip3_liquidation_volume_error import (
    GetHip3LiquidationVolumeErrorBody,
    get_hip3_liquidation_volume_error_mapper,
)
from ..errors.get_hip3_liquidations_error import GetHip3LiquidationsErrorBody, get_hip3_liquidations_error_mapper
from ..models.api_response_liquidation_array import ApiResponseLiquidationArray
from ..models.api_response_liquidation_volume_array import ApiResponseLiquidationVolumeArray
from ..models.enums.interval import Interval, IntervalOrStr
from ..server.server import Server


class Hip3BuilderPerpsLiquidations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = Hip3BuilderPerpsLiquidationsWithRawResponse(client, server, auth)

    def get_hip3_liquidation_volume(
        self,
        symbol: str,
        start: int,
        *,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 1000,
        interval: IntervalOrStr | None = Interval._1H,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponseLiquidationVolumeArray:
        """Get aggregated liquidation-related volume in time-bucketed intervals for a HIP-3 symbol. total_* covers all
        liquidation rows; long_* and short_* are directional-family subtotals and may not sum to total when upstream
        emits unclassified directions. Coverage is symbol-specific; verify the selected market before choosing a time
        range.

        Args:
            symbol: HIP-3 trading pair symbol (e.g., hyna:BTC, km:US500). Case-sensitive.
            start: Start timestamp (Unix milliseconds)
            end: End timestamp (Unix milliseconds). Defaults to now.
            cursor: Pagination cursor (timestamp in milliseconds)
            limit: Maximum buckets to return (1-1000)
            interval: Aggregation interval
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Aggregated liquidation volume data

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_hip3_liquidation_volume(
                symbol, start, end=end, cursor=cursor, limit=limit, interval=interval, request_options=request_options
            ),
        )

    def get_hip3_liquidations(
        self,
        symbol: str,
        start: int,
        *,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 1000,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponseLiquidationArray:
        """Get liquidation-related fills for a HIP-3 symbol. Results can include liquidated-user rows plus
        counterparty/open-side rows. Coverage is symbol-specific; verify the selected market before choosing a time
        range.

        Args:
            symbol: HIP-3 trading pair symbol (e.g., hyna:BTC, km:US500). Case-sensitive.
            start: Start timestamp (Unix milliseconds)
            end: End timestamp (Unix milliseconds). Defaults to now.
            cursor: Pagination cursor (format: {timestamp_ms}_{trade_id})
            limit: Maximum records to return (1-1000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Liquidation events

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_hip3_liquidations(
                symbol, start, end=end, cursor=cursor, limit=limit, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> Hip3BuilderPerpsLiquidationsWithRawResponse:
        return self._with_raw_response


class AsyncHip3BuilderPerpsLiquidations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncHip3BuilderPerpsLiquidationsWithRawResponse(client, server, auth)

    async def get_hip3_liquidation_volume(
        self,
        symbol: str,
        start: int,
        *,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 1000,
        interval: IntervalOrStr | None = Interval._1H,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponseLiquidationVolumeArray:
        """Get aggregated liquidation-related volume in time-bucketed intervals for a HIP-3 symbol. total_* covers all
        liquidation rows; long_* and short_* are directional-family subtotals and may not sum to total when upstream
        emits unclassified directions. Coverage is symbol-specific; verify the selected market before choosing a time
        range.

        Args:
            symbol: HIP-3 trading pair symbol (e.g., hyna:BTC, km:US500). Case-sensitive.
            start: Start timestamp (Unix milliseconds)
            end: End timestamp (Unix milliseconds). Defaults to now.
            cursor: Pagination cursor (timestamp in milliseconds)
            limit: Maximum buckets to return (1-1000)
            interval: Aggregation interval
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Aggregated liquidation volume data

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_hip3_liquidation_volume(
                symbol, start, end=end, cursor=cursor, limit=limit, interval=interval, request_options=request_options
            ),
        )

    async def get_hip3_liquidations(
        self,
        symbol: str,
        start: int,
        *,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 1000,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponseLiquidationArray:
        """Get liquidation-related fills for a HIP-3 symbol. Results can include liquidated-user rows plus
        counterparty/open-side rows. Coverage is symbol-specific; verify the selected market before choosing a time
        range.

        Args:
            symbol: HIP-3 trading pair symbol (e.g., hyna:BTC, km:US500). Case-sensitive.
            start: Start timestamp (Unix milliseconds)
            end: End timestamp (Unix milliseconds). Defaults to now.
            cursor: Pagination cursor (format: {timestamp_ms}_{trade_id})
            limit: Maximum records to return (1-1000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Liquidation events

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_hip3_liquidations(
                symbol, start, end=end, cursor=cursor, limit=limit, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncHip3BuilderPerpsLiquidationsWithRawResponse:
        return self._with_raw_response


class Hip3BuilderPerpsLiquidationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_hip3_liquidation_volume(
        self,
        symbol: str,
        start: int,
        *,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 1000,
        interval: IntervalOrStr | None = Interval._1H,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseLiquidationVolumeArray, GetHip3LiquidationVolumeErrorBody]:
        """Get aggregated liquidation-related volume in time-bucketed intervals for a HIP-3 symbol. total_* covers all
        liquidation rows; long_* and short_* are directional-family subtotals and may not sum to total when upstream
        emits unclassified directions. Coverage is symbol-specific; verify the selected market before choosing a time
        range.

        Args:
            symbol: HIP-3 trading pair symbol (e.g., hyna:BTC, km:US500). Case-sensitive.
            start: Start timestamp (Unix milliseconds)
            end: End timestamp (Unix milliseconds). Defaults to now.
            cursor: Pagination cursor (timestamp in milliseconds)
            limit: Maximum buckets to return (1-1000)
            interval: Aggregation interval
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/hip3/liquidations/{symbol}/volume"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int]("start", start),
                param[int | None]("end", end),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
                param[IntervalOrStr | None]("interval", interval),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseLiquidationVolumeArray],
            error_mapper=get_hip3_liquidation_volume_error_mapper,
            request_options=request_options,
        )

    def get_hip3_liquidations(
        self,
        symbol: str,
        start: int,
        *,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 1000,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseLiquidationArray, GetHip3LiquidationsErrorBody]:
        """Get liquidation-related fills for a HIP-3 symbol. Results can include liquidated-user rows plus
        counterparty/open-side rows. Coverage is symbol-specific; verify the selected market before choosing a time
        range.

        Args:
            symbol: HIP-3 trading pair symbol (e.g., hyna:BTC, km:US500). Case-sensitive.
            start: Start timestamp (Unix milliseconds)
            end: End timestamp (Unix milliseconds). Defaults to now.
            cursor: Pagination cursor (format: {timestamp_ms}_{trade_id})
            limit: Maximum records to return (1-1000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/hip3/liquidations/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int]("start", start),
                param[int | None]("end", end),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseLiquidationArray],
            error_mapper=get_hip3_liquidations_error_mapper,
            request_options=request_options,
        )


class AsyncHip3BuilderPerpsLiquidationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_hip3_liquidation_volume(
        self,
        symbol: str,
        start: int,
        *,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 1000,
        interval: IntervalOrStr | None = Interval._1H,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseLiquidationVolumeArray, GetHip3LiquidationVolumeErrorBody]:
        """Get aggregated liquidation-related volume in time-bucketed intervals for a HIP-3 symbol. total_* covers all
        liquidation rows; long_* and short_* are directional-family subtotals and may not sum to total when upstream
        emits unclassified directions. Coverage is symbol-specific; verify the selected market before choosing a time
        range.

        Args:
            symbol: HIP-3 trading pair symbol (e.g., hyna:BTC, km:US500). Case-sensitive.
            start: Start timestamp (Unix milliseconds)
            end: End timestamp (Unix milliseconds). Defaults to now.
            cursor: Pagination cursor (timestamp in milliseconds)
            limit: Maximum buckets to return (1-1000)
            interval: Aggregation interval
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/hip3/liquidations/{symbol}/volume"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int]("start", start),
                param[int | None]("end", end),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
                param[IntervalOrStr | None]("interval", interval),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseLiquidationVolumeArray],
            error_mapper=get_hip3_liquidation_volume_error_mapper,
            request_options=request_options,
        )

    async def get_hip3_liquidations(
        self,
        symbol: str,
        start: int,
        *,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 1000,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseLiquidationArray, GetHip3LiquidationsErrorBody]:
        """Get liquidation-related fills for a HIP-3 symbol. Results can include liquidated-user rows plus
        counterparty/open-side rows. Coverage is symbol-specific; verify the selected market before choosing a time
        range.

        Args:
            symbol: HIP-3 trading pair symbol (e.g., hyna:BTC, km:US500). Case-sensitive.
            start: Start timestamp (Unix milliseconds)
            end: End timestamp (Unix milliseconds). Defaults to now.
            cursor: Pagination cursor (format: {timestamp_ms}_{trade_id})
            limit: Maximum records to return (1-1000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/hip3/liquidations/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int]("start", start),
                param[int | None]("end", end),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseLiquidationArray],
            error_mapper=get_hip3_liquidations_error_mapper,
            request_options=request_options,
        )
