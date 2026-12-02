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
from ..errors.get_lighter_freshness_error import GetLighterFreshnessErrorBody, get_lighter_freshness_error_mapper
from ..errors.get_lighter_price_history_error import (
    GetLighterPriceHistoryErrorBody,
    get_lighter_price_history_error_mapper,
)
from ..errors.get_lighter_summary_error import GetLighterSummaryErrorBody, get_lighter_summary_error_mapper
from ..models.api_response_coin_freshness import ApiResponseCoinFreshness
from ..models.api_response_coin_summary import ApiResponseCoinSummary
from ..models.api_response_price_snapshot_array import ApiResponsePriceSnapshotArray
from ..models.enums.interval import IntervalOrStr
from ..server.server import Server


class LighterConvenience:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = LighterConvenienceWithRawResponse(client, server, auth)

    def get_lighter_freshness(
        self, symbol: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResponseCoinFreshness:
        """Check when data was last updated for each data type for a specific Lighter coin.

        Args:
            symbol: Coin symbol (e.g., BTC, ETH)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Data freshness for the coin

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(self._with_raw_response.get_lighter_freshness(symbol, request_options=request_options))

    def get_lighter_price_history(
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
            symbol: Coin symbol (e.g., BTC, ETH)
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
            self._with_raw_response.get_lighter_price_history(
                symbol,
                start=start,
                end=end,
                interval=interval,
                limit=limit,
                cursor=cursor,
                request_options=request_options,
            ),
        )

    def get_lighter_summary(
        self, symbol: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResponseCoinSummary:
        """Get a combined market summary including price, funding, and open interest in a single call.

        Args:
            symbol: Coin symbol (e.g., BTC, ETH)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Market summary for the coin

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(self._with_raw_response.get_lighter_summary(symbol, request_options=request_options))

    @property
    def with_raw_response(self) -> LighterConvenienceWithRawResponse:
        return self._with_raw_response


class AsyncLighterConvenience:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncLighterConvenienceWithRawResponse(client, server, auth)

    async def get_lighter_freshness(
        self, symbol: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResponseCoinFreshness:
        """Check when data was last updated for each data type for a specific Lighter coin.

        Args:
            symbol: Coin symbol (e.g., BTC, ETH)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Data freshness for the coin

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(await self._with_raw_response.get_lighter_freshness(symbol, request_options=request_options))

    async def get_lighter_price_history(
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
            symbol: Coin symbol (e.g., BTC, ETH)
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
            await self._with_raw_response.get_lighter_price_history(
                symbol,
                start=start,
                end=end,
                interval=interval,
                limit=limit,
                cursor=cursor,
                request_options=request_options,
            ),
        )

    async def get_lighter_summary(
        self, symbol: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResponseCoinSummary:
        """Get a combined market summary including price, funding, and open interest in a single call.

        Args:
            symbol: Coin symbol (e.g., BTC, ETH)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Market summary for the coin

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(await self._with_raw_response.get_lighter_summary(symbol, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncLighterConvenienceWithRawResponse:
        return self._with_raw_response


class LighterConvenienceWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_lighter_freshness(
        self, symbol: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ApiResponseCoinFreshness, GetLighterFreshnessErrorBody]:
        """Check when data was last updated for each data type for a specific Lighter coin.

        Args:
            symbol: Coin symbol (e.g., BTC, ETH)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/lighter/freshness/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseCoinFreshness],
            error_mapper=get_lighter_freshness_error_mapper,
            request_options=request_options,
        )

    def get_lighter_price_history(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        interval: IntervalOrStr | None = None,
        limit: int | None = 100,
        cursor: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponsePriceSnapshotArray, GetLighterPriceHistoryErrorBody]:
        """Get mark/oracle price history. Lightweight projection of open interest data returning only price fields.

        Args:
            symbol: Coin symbol (e.g., BTC, ETH)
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
            url_template=self._server.default("/v1/lighter/prices/{symbol}"),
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
            error_mapper=get_lighter_price_history_error_mapper,
            request_options=request_options,
        )

    def get_lighter_summary(
        self, symbol: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ApiResponseCoinSummary, GetLighterSummaryErrorBody]:
        """Get a combined market summary including price, funding, and open interest in a single call.

        Args:
            symbol: Coin symbol (e.g., BTC, ETH)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/lighter/summary/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseCoinSummary],
            error_mapper=get_lighter_summary_error_mapper,
            request_options=request_options,
        )


class AsyncLighterConvenienceWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_lighter_freshness(
        self, symbol: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ApiResponseCoinFreshness, GetLighterFreshnessErrorBody]:
        """Check when data was last updated for each data type for a specific Lighter coin.

        Args:
            symbol: Coin symbol (e.g., BTC, ETH)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/lighter/freshness/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseCoinFreshness],
            error_mapper=get_lighter_freshness_error_mapper,
            request_options=request_options,
        )

    async def get_lighter_price_history(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        interval: IntervalOrStr | None = None,
        limit: int | None = 100,
        cursor: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponsePriceSnapshotArray, GetLighterPriceHistoryErrorBody]:
        """Get mark/oracle price history. Lightweight projection of open interest data returning only price fields.

        Args:
            symbol: Coin symbol (e.g., BTC, ETH)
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
            url_template=self._server.default("/v1/lighter/prices/{symbol}"),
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
            error_mapper=get_lighter_price_history_error_mapper,
            request_options=request_options,
        )

    async def get_lighter_summary(
        self, symbol: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ApiResponseCoinSummary, GetLighterSummaryErrorBody]:
        """Get a combined market summary including price, funding, and open interest in a single call.

        Args:
            symbol: Coin symbol (e.g., BTC, ETH)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/lighter/summary/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseCoinSummary],
            error_mapper=get_lighter_summary_error_mapper,
            request_options=request_options,
        )
