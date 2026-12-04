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
from ..errors.get_hip3_cvd_error import GetHip3CvdErrorBody, get_hip3_cvd_error_mapper
from ..errors.get_hip3_freshness_error import GetHip3FreshnessErrorBody, get_hip3_freshness_error_mapper
from ..errors.get_hip3_price_history_error import GetHip3PriceHistoryErrorBody, get_hip3_price_history_error_mapper
from ..errors.get_hip3_summary_error import GetHip3SummaryErrorBody, get_hip3_summary_error_mapper
from ..models.api_response_coin_freshness import ApiResponseCoinFreshness
from ..models.api_response_coin_summary import ApiResponseCoinSummary
from ..models.api_response_cvd_bucket_array import ApiResponseCvdBucketArray
from ..models.api_response_price_snapshot_array import ApiResponsePriceSnapshotArray
from ..models.enums.interval import IntervalOrStr
from ..models.enums.interval_get_hip3_cvd import IntervalGetHip3Cvd, IntervalGetHip3CvdOrStr
from ..server.server import Server


class Hip3BuilderPerpsConvenience:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = Hip3BuilderPerpsConvenienceWithRawResponse(client, server, auth)

    def get_hip3_cvd(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        interval: IntervalGetHip3CvdOrStr | None = IntervalGetHip3Cvd._1H,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponseCvdBucketArray:
        """Get hourly cumulative volume delta buckets for a HIP-3 builder-perp symbol. Live responses currently meter
        this route at 1 credit per request. Preserve the builder prefix and symbol case.

        Args:
            symbol: HIP-3 symbol with builder prefix. Case-sensitive.
            start: Start timestamp in Unix milliseconds. Defaults depend on the route family.
            end: End timestamp in Unix milliseconds. Defaults to now.
            interval: Aggregation interval. Supported public buckets are 1h, 4h, 1d, and 1w.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            HIP-3 CVD buckets

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_hip3_cvd(
                symbol, start=start, end=end, interval=interval, request_options=request_options
            ),
        )

    def get_hip3_freshness(
        self, symbol: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResponseCoinFreshness:
        """Check when data was last updated for each data type for a specific HIP-3 coin. Coin names are case-sensitive.

        Args:
            symbol: HIP-3 symbol (case-sensitive, e.g., km:US500)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Data freshness for the coin

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(self._with_raw_response.get_hip3_freshness(symbol, request_options=request_options))

    def get_hip3_price_history(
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
        """Get mark/oracle/mid price history. Lightweight projection of open interest data. Coin names are
        case-sensitive.

        Args:
            symbol: HIP-3 symbol (case-sensitive, e.g., km:US500)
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
            self._with_raw_response.get_hip3_price_history(
                symbol,
                start=start,
                end=end,
                interval=interval,
                limit=limit,
                cursor=cursor,
                request_options=request_options,
            ),
        )

    def get_hip3_summary(
        self, symbol: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResponseCoinSummary:
        """Get a combined market summary including price, mid price, funding, and open interest in a single call.

        Args:
            symbol: HIP-3 symbol (case-sensitive, e.g., km:US500)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Market summary for the coin

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(self._with_raw_response.get_hip3_summary(symbol, request_options=request_options))

    @property
    def with_raw_response(self) -> Hip3BuilderPerpsConvenienceWithRawResponse:
        return self._with_raw_response


class AsyncHip3BuilderPerpsConvenience:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncHip3BuilderPerpsConvenienceWithRawResponse(client, server, auth)

    async def get_hip3_cvd(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        interval: IntervalGetHip3CvdOrStr | None = IntervalGetHip3Cvd._1H,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponseCvdBucketArray:
        """Get hourly cumulative volume delta buckets for a HIP-3 builder-perp symbol. Live responses currently meter
        this route at 1 credit per request. Preserve the builder prefix and symbol case.

        Args:
            symbol: HIP-3 symbol with builder prefix. Case-sensitive.
            start: Start timestamp in Unix milliseconds. Defaults depend on the route family.
            end: End timestamp in Unix milliseconds. Defaults to now.
            interval: Aggregation interval. Supported public buckets are 1h, 4h, 1d, and 1w.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            HIP-3 CVD buckets

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_hip3_cvd(
                symbol, start=start, end=end, interval=interval, request_options=request_options
            ),
        )

    async def get_hip3_freshness(
        self, symbol: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResponseCoinFreshness:
        """Check when data was last updated for each data type for a specific HIP-3 coin. Coin names are case-sensitive.

        Args:
            symbol: HIP-3 symbol (case-sensitive, e.g., km:US500)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Data freshness for the coin

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(await self._with_raw_response.get_hip3_freshness(symbol, request_options=request_options))

    async def get_hip3_price_history(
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
        """Get mark/oracle/mid price history. Lightweight projection of open interest data. Coin names are
        case-sensitive.

        Args:
            symbol: HIP-3 symbol (case-sensitive, e.g., km:US500)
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
            await self._with_raw_response.get_hip3_price_history(
                symbol,
                start=start,
                end=end,
                interval=interval,
                limit=limit,
                cursor=cursor,
                request_options=request_options,
            ),
        )

    async def get_hip3_summary(
        self, symbol: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResponseCoinSummary:
        """Get a combined market summary including price, mid price, funding, and open interest in a single call.

        Args:
            symbol: HIP-3 symbol (case-sensitive, e.g., km:US500)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Market summary for the coin

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(await self._with_raw_response.get_hip3_summary(symbol, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncHip3BuilderPerpsConvenienceWithRawResponse:
        return self._with_raw_response


class Hip3BuilderPerpsConvenienceWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_hip3_cvd(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        interval: IntervalGetHip3CvdOrStr | None = IntervalGetHip3Cvd._1H,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseCvdBucketArray, GetHip3CvdErrorBody]:
        """Get hourly cumulative volume delta buckets for a HIP-3 builder-perp symbol. Live responses currently meter
        this route at 1 credit per request. Preserve the builder prefix and symbol case.

        Args:
            symbol: HIP-3 symbol with builder prefix. Case-sensitive.
            start: Start timestamp in Unix milliseconds. Defaults depend on the route family.
            end: End timestamp in Unix milliseconds. Defaults to now.
            interval: Aggregation interval. Supported public buckets are 1h, 4h, 1d, and 1w.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/hip3/cvd/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int | None]("start", start),
                param[int | None]("end", end),
                param[IntervalGetHip3CvdOrStr | None]("interval", interval),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseCvdBucketArray],
            error_mapper=get_hip3_cvd_error_mapper,
            request_options=request_options,
        )

    def get_hip3_freshness(
        self, symbol: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ApiResponseCoinFreshness, GetHip3FreshnessErrorBody]:
        """Check when data was last updated for each data type for a specific HIP-3 coin. Coin names are case-sensitive.

        Args:
            symbol: HIP-3 symbol (case-sensitive, e.g., km:US500)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/hip3/freshness/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseCoinFreshness],
            error_mapper=get_hip3_freshness_error_mapper,
            request_options=request_options,
        )

    def get_hip3_price_history(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        interval: IntervalOrStr | None = None,
        limit: int | None = 100,
        cursor: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponsePriceSnapshotArray, GetHip3PriceHistoryErrorBody]:
        """Get mark/oracle/mid price history. Lightweight projection of open interest data. Coin names are
        case-sensitive.

        Args:
            symbol: HIP-3 symbol (case-sensitive, e.g., km:US500)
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
            url_template=self._server.default("/v1/hyperliquid/hip3/prices/{symbol}"),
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
            error_mapper=get_hip3_price_history_error_mapper,
            request_options=request_options,
        )

    def get_hip3_summary(
        self, symbol: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ApiResponseCoinSummary, GetHip3SummaryErrorBody]:
        """Get a combined market summary including price, mid price, funding, and open interest in a single call.

        Args:
            symbol: HIP-3 symbol (case-sensitive, e.g., km:US500)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/hip3/summary/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseCoinSummary],
            error_mapper=get_hip3_summary_error_mapper,
            request_options=request_options,
        )


class AsyncHip3BuilderPerpsConvenienceWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_hip3_cvd(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        interval: IntervalGetHip3CvdOrStr | None = IntervalGetHip3Cvd._1H,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseCvdBucketArray, GetHip3CvdErrorBody]:
        """Get hourly cumulative volume delta buckets for a HIP-3 builder-perp symbol. Live responses currently meter
        this route at 1 credit per request. Preserve the builder prefix and symbol case.

        Args:
            symbol: HIP-3 symbol with builder prefix. Case-sensitive.
            start: Start timestamp in Unix milliseconds. Defaults depend on the route family.
            end: End timestamp in Unix milliseconds. Defaults to now.
            interval: Aggregation interval. Supported public buckets are 1h, 4h, 1d, and 1w.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/hip3/cvd/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int | None]("start", start),
                param[int | None]("end", end),
                param[IntervalGetHip3CvdOrStr | None]("interval", interval),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseCvdBucketArray],
            error_mapper=get_hip3_cvd_error_mapper,
            request_options=request_options,
        )

    async def get_hip3_freshness(
        self, symbol: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ApiResponseCoinFreshness, GetHip3FreshnessErrorBody]:
        """Check when data was last updated for each data type for a specific HIP-3 coin. Coin names are case-sensitive.

        Args:
            symbol: HIP-3 symbol (case-sensitive, e.g., km:US500)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/hip3/freshness/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseCoinFreshness],
            error_mapper=get_hip3_freshness_error_mapper,
            request_options=request_options,
        )

    async def get_hip3_price_history(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        interval: IntervalOrStr | None = None,
        limit: int | None = 100,
        cursor: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponsePriceSnapshotArray, GetHip3PriceHistoryErrorBody]:
        """Get mark/oracle/mid price history. Lightweight projection of open interest data. Coin names are
        case-sensitive.

        Args:
            symbol: HIP-3 symbol (case-sensitive, e.g., km:US500)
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
            url_template=self._server.default("/v1/hyperliquid/hip3/prices/{symbol}"),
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
            error_mapper=get_hip3_price_history_error_mapper,
            request_options=request_options,
        )

    async def get_hip3_summary(
        self, symbol: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ApiResponseCoinSummary, GetHip3SummaryErrorBody]:
        """Get a combined market summary including price, mid price, funding, and open interest in a single call.

        Args:
            symbol: HIP-3 symbol (case-sensitive, e.g., km:US500)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/hip3/summary/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseCoinSummary],
            error_mapper=get_hip3_summary_error_mapper,
            request_options=request_options,
        )
