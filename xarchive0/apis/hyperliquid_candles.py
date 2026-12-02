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
from ..errors.get_hyperliquid_candles_error import GetHyperliquidCandlesErrorBody, get_hyperliquid_candles_error_mapper
from ..models.api_response_candle_array import ApiResponseCandleArray
from ..models.enums.interval0_x_archive_hip3_builder_perps_candles_api import (
    Interval0XArchiveHip3BuilderPerpsCandlesApi,
    Interval0XArchiveHip3BuilderPerpsCandlesApiOrStr,
)
from ..server.server import Server


class HyperliquidCandles:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = HyperliquidCandlesWithRawResponse(client, server, auth)

    def get_hyperliquid_candles(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        interval: (
            Interval0XArchiveHip3BuilderPerpsCandlesApiOrStr | None
        ) = Interval0XArchiveHip3BuilderPerpsCandlesApi._1H,
        cursor: str | None = None,
        limit: int | None = 100,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponseCandleArray:
        """Get historical OHLCV candle data. Data available from March 2025.

        **Available Intervals:** 1m, 5m, 15m, 30m, 1h, 4h, 1d, 1w

        **Pagination:** Use the ``cursor`` parameter with the value from the previous response's ``next_cursor`` for
        efficient pagination.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            start: Start timestamp in Unix milliseconds. Defaults to 24h ago.
            end: End timestamp in Unix milliseconds. Defaults to now.
            interval: Candle interval (default: 1h)
            cursor: Cursor for pagination (use the value from previous response's ``next_cursor``)
            limit: Maximum number of results (default: 100, max: 10000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of OHLCV candles with cursor for next page

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_hyperliquid_candles(
                symbol,
                start=start,
                end=end,
                interval=interval,
                cursor=cursor,
                limit=limit,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> HyperliquidCandlesWithRawResponse:
        return self._with_raw_response


class AsyncHyperliquidCandles:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncHyperliquidCandlesWithRawResponse(client, server, auth)

    async def get_hyperliquid_candles(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        interval: (
            Interval0XArchiveHip3BuilderPerpsCandlesApiOrStr | None
        ) = Interval0XArchiveHip3BuilderPerpsCandlesApi._1H,
        cursor: str | None = None,
        limit: int | None = 100,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponseCandleArray:
        """Get historical OHLCV candle data. Data available from March 2025.

        **Available Intervals:** 1m, 5m, 15m, 30m, 1h, 4h, 1d, 1w

        **Pagination:** Use the ``cursor`` parameter with the value from the previous response's ``next_cursor`` for
        efficient pagination.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            start: Start timestamp in Unix milliseconds. Defaults to 24h ago.
            end: End timestamp in Unix milliseconds. Defaults to now.
            interval: Candle interval (default: 1h)
            cursor: Cursor for pagination (use the value from previous response's ``next_cursor``)
            limit: Maximum number of results (default: 100, max: 10000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of OHLCV candles with cursor for next page

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_hyperliquid_candles(
                symbol,
                start=start,
                end=end,
                interval=interval,
                cursor=cursor,
                limit=limit,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncHyperliquidCandlesWithRawResponse:
        return self._with_raw_response


class HyperliquidCandlesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_hyperliquid_candles(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        interval: (
            Interval0XArchiveHip3BuilderPerpsCandlesApiOrStr | None
        ) = Interval0XArchiveHip3BuilderPerpsCandlesApi._1H,
        cursor: str | None = None,
        limit: int | None = 100,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseCandleArray, GetHyperliquidCandlesErrorBody]:
        """Get historical OHLCV candle data. Data available from March 2025.

        **Available Intervals:** 1m, 5m, 15m, 30m, 1h, 4h, 1d, 1w

        **Pagination:** Use the ``cursor`` parameter with the value from the previous response's ``next_cursor`` for
        efficient pagination.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            start: Start timestamp in Unix milliseconds. Defaults to 24h ago.
            end: End timestamp in Unix milliseconds. Defaults to now.
            interval: Candle interval (default: 1h)
            cursor: Cursor for pagination (use the value from previous response's ``next_cursor``)
            limit: Maximum number of results (default: 100, max: 10000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/candles/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int | None]("start", start),
                param[int | None]("end", end),
                param[Interval0XArchiveHip3BuilderPerpsCandlesApiOrStr | None]("interval", interval),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseCandleArray],
            error_mapper=get_hyperliquid_candles_error_mapper,
            request_options=request_options,
        )


class AsyncHyperliquidCandlesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_hyperliquid_candles(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        interval: (
            Interval0XArchiveHip3BuilderPerpsCandlesApiOrStr | None
        ) = Interval0XArchiveHip3BuilderPerpsCandlesApi._1H,
        cursor: str | None = None,
        limit: int | None = 100,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseCandleArray, GetHyperliquidCandlesErrorBody]:
        """Get historical OHLCV candle data. Data available from March 2025.

        **Available Intervals:** 1m, 5m, 15m, 30m, 1h, 4h, 1d, 1w

        **Pagination:** Use the ``cursor`` parameter with the value from the previous response's ``next_cursor`` for
        efficient pagination.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            start: Start timestamp in Unix milliseconds. Defaults to 24h ago.
            end: End timestamp in Unix milliseconds. Defaults to now.
            interval: Candle interval (default: 1h)
            cursor: Cursor for pagination (use the value from previous response's ``next_cursor``)
            limit: Maximum number of results (default: 100, max: 10000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/candles/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int | None]("start", start),
                param[int | None]("end", end),
                param[Interval0XArchiveHip3BuilderPerpsCandlesApiOrStr | None]("interval", interval),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseCandleArray],
            error_mapper=get_hyperliquid_candles_error_mapper,
            request_options=request_options,
        )
