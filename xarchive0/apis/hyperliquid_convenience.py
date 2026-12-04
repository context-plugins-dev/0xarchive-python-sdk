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
from ..errors.get_hyperliquid_cvd_error import GetHyperliquidCvdErrorBody, get_hyperliquid_cvd_error_mapper
from ..errors.get_hyperliquid_freshness_error import (
    GetHyperliquidFreshnessErrorBody,
    get_hyperliquid_freshness_error_mapper,
)
from ..errors.get_hyperliquid_liquidation_volume_error import (
    GetHyperliquidLiquidationVolumeErrorBody,
    get_hyperliquid_liquidation_volume_error_mapper,
)
from ..errors.get_hyperliquid_price_history_error import (
    GetHyperliquidPriceHistoryErrorBody,
    get_hyperliquid_price_history_error_mapper,
)
from ..errors.get_hyperliquid_summary_error import GetHyperliquidSummaryErrorBody, get_hyperliquid_summary_error_mapper
from ..models.api_response_coin_freshness import ApiResponseCoinFreshness
from ..models.api_response_coin_summary import ApiResponseCoinSummary
from ..models.api_response_cvd_bucket_array import ApiResponseCvdBucketArray
from ..models.api_response_liquidation_volume_array import ApiResponseLiquidationVolumeArray
from ..models.api_response_price_snapshot_array import ApiResponsePriceSnapshotArray
from ..models.enums.interval import IntervalOrStr
from ..models.enums.interval_get_hyperliquid_cvd import IntervalGetHyperliquidCvd, IntervalGetHyperliquidCvdOrStr
from ..server.server import Server


class HyperliquidConvenience:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = HyperliquidConvenienceWithRawResponse(client, server, auth)

    def get_hyperliquid_cvd(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        interval: IntervalGetHyperliquidCvdOrStr | None = IntervalGetHyperliquidCvd._1H,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponseCvdBucketArray:
        """Get hourly cumulative volume delta buckets for a Hyperliquid core symbol. Live responses currently meter this
        route at 1 credit per request. Use ``start``, ``end``, and ``interval`` to bound the returned window.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH)
            start: Start timestamp in Unix milliseconds. Defaults depend on the route family.
            end: End timestamp in Unix milliseconds. Defaults to now.
            interval: Aggregation interval. Supported public buckets are 1h, 4h, 1d, and 1w.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            CVD buckets

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_hyperliquid_cvd(
                symbol, start=start, end=end, interval=interval, request_options=request_options
            ),
        )

    def get_hyperliquid_freshness(
        self, symbol: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResponseCoinFreshness:
        """Check when data was last updated for each data type for a specific coin.

        Args:
            symbol: Coin symbol (e.g., BTC, ETH, SOL)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Data freshness for the coin

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(self._with_raw_response.get_hyperliquid_freshness(symbol, request_options=request_options))

    def get_hyperliquid_liquidation_volume(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        interval: IntervalOrStr | None = None,
        limit: int | None = 100,
        cursor: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponseLiquidationVolumeArray:
        """Get pre-aggregated liquidation volumes in time-bucketed intervals. Returns total, long, and short USD volumes
        with counts.

        Args:
            symbol: Coin symbol (e.g., BTC, ETH, SOL)
            start: Start timestamp in milliseconds
            end: End timestamp in milliseconds
            interval: Aggregation interval
            limit: Maximum number of results (default: 100, max: 1000)
            cursor: Cursor for pagination
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Aggregated liquidation volume data

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_hyperliquid_liquidation_volume(
                symbol,
                start=start,
                end=end,
                interval=interval,
                limit=limit,
                cursor=cursor,
                request_options=request_options,
            ),
        )

    def get_hyperliquid_price_history(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        interval: IntervalOrStr | None = None,
        limit: int | None = 100,
        cursor: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponsePriceSnapshotArray:
        """Get mark/oracle price history. Lightweight projection of open interest data returning only price fields.

        Args:
            symbol: Coin symbol (e.g., BTC, ETH, SOL)
            start: Start timestamp in milliseconds
            end: End timestamp in milliseconds
            interval: Aggregation interval
            limit: Maximum number of results (default: 100, max: 1000)
            cursor: Cursor for pagination
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Price history data

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_hyperliquid_price_history(
                symbol,
                start=start,
                end=end,
                interval=interval,
                limit=limit,
                cursor=cursor,
                request_options=request_options,
            ),
        )

    def get_hyperliquid_summary(
        self, symbol: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResponseCoinSummary:
        """Get a combined market summary including price, funding, OI, volume, and liquidation data in a single call.

        Args:
            symbol: Coin symbol (e.g., BTC, ETH, SOL)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Market summary for the coin

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(self._with_raw_response.get_hyperliquid_summary(symbol, request_options=request_options))

    @property
    def with_raw_response(self) -> HyperliquidConvenienceWithRawResponse:
        return self._with_raw_response


class AsyncHyperliquidConvenience:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncHyperliquidConvenienceWithRawResponse(client, server, auth)

    async def get_hyperliquid_cvd(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        interval: IntervalGetHyperliquidCvdOrStr | None = IntervalGetHyperliquidCvd._1H,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponseCvdBucketArray:
        """Get hourly cumulative volume delta buckets for a Hyperliquid core symbol. Live responses currently meter this
        route at 1 credit per request. Use ``start``, ``end``, and ``interval`` to bound the returned window.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH)
            start: Start timestamp in Unix milliseconds. Defaults depend on the route family.
            end: End timestamp in Unix milliseconds. Defaults to now.
            interval: Aggregation interval. Supported public buckets are 1h, 4h, 1d, and 1w.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            CVD buckets

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_hyperliquid_cvd(
                symbol, start=start, end=end, interval=interval, request_options=request_options
            ),
        )

    async def get_hyperliquid_freshness(
        self, symbol: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResponseCoinFreshness:
        """Check when data was last updated for each data type for a specific coin.

        Args:
            symbol: Coin symbol (e.g., BTC, ETH, SOL)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Data freshness for the coin

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(await self._with_raw_response.get_hyperliquid_freshness(symbol, request_options=request_options))

    async def get_hyperliquid_liquidation_volume(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        interval: IntervalOrStr | None = None,
        limit: int | None = 100,
        cursor: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponseLiquidationVolumeArray:
        """Get pre-aggregated liquidation volumes in time-bucketed intervals. Returns total, long, and short USD volumes
        with counts.

        Args:
            symbol: Coin symbol (e.g., BTC, ETH, SOL)
            start: Start timestamp in milliseconds
            end: End timestamp in milliseconds
            interval: Aggregation interval
            limit: Maximum number of results (default: 100, max: 1000)
            cursor: Cursor for pagination
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Aggregated liquidation volume data

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_hyperliquid_liquidation_volume(
                symbol,
                start=start,
                end=end,
                interval=interval,
                limit=limit,
                cursor=cursor,
                request_options=request_options,
            ),
        )

    async def get_hyperliquid_price_history(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        interval: IntervalOrStr | None = None,
        limit: int | None = 100,
        cursor: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponsePriceSnapshotArray:
        """Get mark/oracle price history. Lightweight projection of open interest data returning only price fields.

        Args:
            symbol: Coin symbol (e.g., BTC, ETH, SOL)
            start: Start timestamp in milliseconds
            end: End timestamp in milliseconds
            interval: Aggregation interval
            limit: Maximum number of results (default: 100, max: 1000)
            cursor: Cursor for pagination
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Price history data

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_hyperliquid_price_history(
                symbol,
                start=start,
                end=end,
                interval=interval,
                limit=limit,
                cursor=cursor,
                request_options=request_options,
            ),
        )

    async def get_hyperliquid_summary(
        self, symbol: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResponseCoinSummary:
        """Get a combined market summary including price, funding, OI, volume, and liquidation data in a single call.

        Args:
            symbol: Coin symbol (e.g., BTC, ETH, SOL)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Market summary for the coin

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(await self._with_raw_response.get_hyperliquid_summary(symbol, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncHyperliquidConvenienceWithRawResponse:
        return self._with_raw_response


class HyperliquidConvenienceWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_hyperliquid_cvd(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        interval: IntervalGetHyperliquidCvdOrStr | None = IntervalGetHyperliquidCvd._1H,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseCvdBucketArray, GetHyperliquidCvdErrorBody]:
        """Get hourly cumulative volume delta buckets for a Hyperliquid core symbol. Live responses currently meter this
        route at 1 credit per request. Use ``start``, ``end``, and ``interval`` to bound the returned window.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH)
            start: Start timestamp in Unix milliseconds. Defaults depend on the route family.
            end: End timestamp in Unix milliseconds. Defaults to now.
            interval: Aggregation interval. Supported public buckets are 1h, 4h, 1d, and 1w.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/cvd/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int | None]("start", start),
                param[int | None]("end", end),
                param[IntervalGetHyperliquidCvdOrStr | None]("interval", interval),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseCvdBucketArray],
            error_mapper=get_hyperliquid_cvd_error_mapper,
            request_options=request_options,
        )

    def get_hyperliquid_freshness(
        self, symbol: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ApiResponseCoinFreshness, GetHyperliquidFreshnessErrorBody]:
        """Check when data was last updated for each data type for a specific coin.

        Args:
            symbol: Coin symbol (e.g., BTC, ETH, SOL)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/freshness/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseCoinFreshness],
            error_mapper=get_hyperliquid_freshness_error_mapper,
            request_options=request_options,
        )

    def get_hyperliquid_liquidation_volume(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        interval: IntervalOrStr | None = None,
        limit: int | None = 100,
        cursor: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseLiquidationVolumeArray, GetHyperliquidLiquidationVolumeErrorBody]:
        """Get pre-aggregated liquidation volumes in time-bucketed intervals. Returns total, long, and short USD volumes
        with counts.

        Args:
            symbol: Coin symbol (e.g., BTC, ETH, SOL)
            start: Start timestamp in milliseconds
            end: End timestamp in milliseconds
            interval: Aggregation interval
            limit: Maximum number of results (default: 100, max: 1000)
            cursor: Cursor for pagination
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/liquidations/{symbol}/volume"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int | None]("start", start),
                param[int | None]("end", end),
                param[IntervalOrStr | None]("interval", interval),
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseLiquidationVolumeArray],
            error_mapper=get_hyperliquid_liquidation_volume_error_mapper,
            request_options=request_options,
        )

    def get_hyperliquid_price_history(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        interval: IntervalOrStr | None = None,
        limit: int | None = 100,
        cursor: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponsePriceSnapshotArray, GetHyperliquidPriceHistoryErrorBody]:
        """Get mark/oracle price history. Lightweight projection of open interest data returning only price fields.

        Args:
            symbol: Coin symbol (e.g., BTC, ETH, SOL)
            start: Start timestamp in milliseconds
            end: End timestamp in milliseconds
            interval: Aggregation interval
            limit: Maximum number of results (default: 100, max: 1000)
            cursor: Cursor for pagination
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/prices/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int | None]("start", start),
                param[int | None]("end", end),
                param[IntervalOrStr | None]("interval", interval),
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponsePriceSnapshotArray],
            error_mapper=get_hyperliquid_price_history_error_mapper,
            request_options=request_options,
        )

    def get_hyperliquid_summary(
        self, symbol: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ApiResponseCoinSummary, GetHyperliquidSummaryErrorBody]:
        """Get a combined market summary including price, funding, OI, volume, and liquidation data in a single call.

        Args:
            symbol: Coin symbol (e.g., BTC, ETH, SOL)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/summary/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseCoinSummary],
            error_mapper=get_hyperliquid_summary_error_mapper,
            request_options=request_options,
        )


class AsyncHyperliquidConvenienceWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_hyperliquid_cvd(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        interval: IntervalGetHyperliquidCvdOrStr | None = IntervalGetHyperliquidCvd._1H,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseCvdBucketArray, GetHyperliquidCvdErrorBody]:
        """Get hourly cumulative volume delta buckets for a Hyperliquid core symbol. Live responses currently meter this
        route at 1 credit per request. Use ``start``, ``end``, and ``interval`` to bound the returned window.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH)
            start: Start timestamp in Unix milliseconds. Defaults depend on the route family.
            end: End timestamp in Unix milliseconds. Defaults to now.
            interval: Aggregation interval. Supported public buckets are 1h, 4h, 1d, and 1w.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/cvd/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int | None]("start", start),
                param[int | None]("end", end),
                param[IntervalGetHyperliquidCvdOrStr | None]("interval", interval),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseCvdBucketArray],
            error_mapper=get_hyperliquid_cvd_error_mapper,
            request_options=request_options,
        )

    async def get_hyperliquid_freshness(
        self, symbol: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ApiResponseCoinFreshness, GetHyperliquidFreshnessErrorBody]:
        """Check when data was last updated for each data type for a specific coin.

        Args:
            symbol: Coin symbol (e.g., BTC, ETH, SOL)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/freshness/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseCoinFreshness],
            error_mapper=get_hyperliquid_freshness_error_mapper,
            request_options=request_options,
        )

    async def get_hyperliquid_liquidation_volume(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        interval: IntervalOrStr | None = None,
        limit: int | None = 100,
        cursor: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseLiquidationVolumeArray, GetHyperliquidLiquidationVolumeErrorBody]:
        """Get pre-aggregated liquidation volumes in time-bucketed intervals. Returns total, long, and short USD volumes
        with counts.

        Args:
            symbol: Coin symbol (e.g., BTC, ETH, SOL)
            start: Start timestamp in milliseconds
            end: End timestamp in milliseconds
            interval: Aggregation interval
            limit: Maximum number of results (default: 100, max: 1000)
            cursor: Cursor for pagination
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/liquidations/{symbol}/volume"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int | None]("start", start),
                param[int | None]("end", end),
                param[IntervalOrStr | None]("interval", interval),
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseLiquidationVolumeArray],
            error_mapper=get_hyperliquid_liquidation_volume_error_mapper,
            request_options=request_options,
        )

    async def get_hyperliquid_price_history(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        interval: IntervalOrStr | None = None,
        limit: int | None = 100,
        cursor: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponsePriceSnapshotArray, GetHyperliquidPriceHistoryErrorBody]:
        """Get mark/oracle price history. Lightweight projection of open interest data returning only price fields.

        Args:
            symbol: Coin symbol (e.g., BTC, ETH, SOL)
            start: Start timestamp in milliseconds
            end: End timestamp in milliseconds
            interval: Aggregation interval
            limit: Maximum number of results (default: 100, max: 1000)
            cursor: Cursor for pagination
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/prices/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int | None]("start", start),
                param[int | None]("end", end),
                param[IntervalOrStr | None]("interval", interval),
                param[int | None]("limit", limit),
                param[str | None]("cursor", cursor),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponsePriceSnapshotArray],
            error_mapper=get_hyperliquid_price_history_error_mapper,
            request_options=request_options,
        )

    async def get_hyperliquid_summary(
        self, symbol: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ApiResponseCoinSummary, GetHyperliquidSummaryErrorBody]:
        """Get a combined market summary including price, funding, OI, volume, and liquidation data in a single call.

        Args:
            symbol: Coin symbol (e.g., BTC, ETH, SOL)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/summary/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseCoinSummary],
            error_mapper=get_hyperliquid_summary_error_mapper,
            request_options=request_options,
        )
