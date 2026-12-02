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
from ..errors.get_current_funding_error import GetCurrentFundingErrorBody, get_current_funding_error_mapper
from ..errors.get_current_open_interest_error import (
    GetCurrentOpenInterestErrorBody,
    get_current_open_interest_error_mapper,
)
from ..errors.get_funding_history_error import GetFundingHistoryErrorBody, get_funding_history_error_mapper
from ..errors.get_instrument_error import GetInstrumentErrorBody, get_instrument_error_mapper
from ..errors.get_open_interest_error import GetOpenInterestErrorBody, get_open_interest_error_mapper
from ..errors.get_orderbook_error import GetOrderbookErrorBody, get_orderbook_error_mapper
from ..errors.get_orderbook_history_error import GetOrderbookHistoryErrorBody, get_orderbook_history_error_mapper
from ..errors.get_trades_cursor_error import GetTradesCursorErrorBody, get_trades_cursor_error_mapper
from ..errors.get_trades_error import GetTradesErrorBody, get_trades_error_mapper
from ..errors.list_instruments_error import ListInstrumentsErrorBody, list_instruments_error_mapper
from ..models.api_response_funding_rate import ApiResponseFundingRate
from ..models.api_response_funding_rate_array import ApiResponseFundingRateArray
from ..models.api_response_instrument import ApiResponseInstrument
from ..models.api_response_instrument_array import ApiResponseInstrumentArray
from ..models.api_response_open_interest import ApiResponseOpenInterest
from ..models.api_response_open_interest_array import ApiResponseOpenInterestArray
from ..models.api_response_order_book import ApiResponseOrderBook
from ..models.api_response_order_book_array import ApiResponseOrderBookArray
from ..models.api_response_trade_array import ApiResponseTradeArray
from ..server.server import Server


class Legacy:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = LegacyWithRawResponse(client, server, auth)

    def get_current_funding(
        self, symbol: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResponseFundingRate:
        """**Deprecated:** Use ``/v1/hyperliquid/funding/{symbol}/current`` or ``/v1/lighter/funding/{symbol}/current``
        instead.

        Get the latest funding rate for a coin.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Current funding rate

        Raises:
            ApiError: Invalid request Authentication required Resource not found Rate limit exceeded ``error`` is
                ``Error | RawError``."""
        return unwrap(self._with_raw_response.get_current_funding(symbol, request_options=request_options))

    def get_current_open_interest(
        self, symbol: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResponseOpenInterest:
        """**Deprecated:** Use ``/v1/hyperliquid/openinterest/{symbol}/current`` or
        ``/v1/lighter/openinterest/{symbol}/current`` instead.

        Get the latest open interest value and market context.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Current open interest

        Raises:
            ApiError: Invalid request Authentication required Resource not found Rate limit exceeded ``error`` is
                ``Error | RawError``."""
        return unwrap(self._with_raw_response.get_current_open_interest(symbol, request_options=request_options))

    def get_funding_history(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: int | None = None,
        limit: int | None = 100,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponseFundingRateArray:
        """**Deprecated:** Use ``/v1/hyperliquid/funding/{symbol}`` or ``/v1/lighter/funding/{symbol}`` instead.

        Get historical funding rates. Funding is settled every 8 hours on Hyperliquid.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            start: Start timestamp in Unix milliseconds. Defaults to 24h ago.
            end: End timestamp in Unix milliseconds. Defaults to now.
            cursor: Cursor for pagination (timestamp from previous response's ``next_cursor``). If not provided, starts
                from the beginning of the range.
            limit: Maximum number of results (default: 100, max: 1000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Funding rate history

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_funding_history(
                symbol, start=start, end=end, cursor=cursor, limit=limit, request_options=request_options
            ),
        )

    def get_instrument(
        self, symbol: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResponseInstrument:
        """**Deprecated:** Use ``/v1/hyperliquid/instruments/{symbol}`` or ``/v1/lighter/instruments/{symbol}`` instead.

        Get details for a specific trading instrument.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Instrument details

        Raises:
            ApiError: Invalid request Authentication required Resource not found Rate limit exceeded ``error`` is
                ``Error | RawError``."""
        return unwrap(self._with_raw_response.get_instrument(symbol, request_options=request_options))

    def get_open_interest(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: int | None = None,
        limit: int | None = 100,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponseOpenInterestArray:
        """**Deprecated:** Use ``/v1/hyperliquid/openinterest/{symbol}`` or ``/v1/lighter/openinterest/{symbol}``
        instead.

        Get historical open interest data with associated market context (mark price, oracle price, volume, etc.).

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            start: Start timestamp in Unix milliseconds. Defaults to 24h ago.
            end: End timestamp in Unix milliseconds. Defaults to now.
            cursor: Cursor for pagination (timestamp from previous response's ``next_cursor``). If not provided, starts
                from the beginning of the range.
            limit: Maximum number of results (default: 100, max: 1000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Open interest data

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_open_interest(
                symbol, start=start, end=end, cursor=cursor, limit=limit, request_options=request_options
            ),
        )

    def get_orderbook(
        self,
        symbol: str,
        *,
        timestamp: int | None = None,
        depth: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponseOrderBook:
        """**Deprecated:** Use ``/v1/hyperliquid/orderbook/{symbol}`` for the native 20-level Hyperliquid snapshot or
        ``/v1/hyperliquid/orderbook/{symbol}/l2`` for full-depth aggregated L2. Use ``/v1/lighter/orderbook/{symbol}``
        for Lighter.

        Get the latest deprecated compatibility order book snapshot for a coin, or at a specific timestamp. This
        Hyperliquid compatibility route is capped at the native 20 price levels per side.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            timestamp: Unix timestamp in milliseconds. If not provided, returns latest snapshot.
            depth: Requested price levels per side for this deprecated Hyperliquid compatibility route. Native
                Hyperliquid L2 data is capped at 20 levels per side; values above 20 do not return full depth here. Use
                /v1/hyperliquid/orderbook/{symbol}/l2 for full-depth aggregated L2.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Order book snapshot

        Raises:
            ApiError: Invalid request Authentication required Resource not found Rate limit exceeded ``error`` is
                ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_orderbook(
                symbol, timestamp=timestamp, depth=depth, request_options=request_options
            ),
        )

    def get_orderbook_history(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: int | None = None,
        limit: int | None = 100,
        depth: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponseOrderBookArray:
        """**Deprecated:** Use ``/v1/hyperliquid/orderbook/{symbol}/history`` for native 20-level Hyperliquid history or
        ``/v1/hyperliquid/orderbook/{symbol}/l2/history`` for full-depth L2 checkpoint history. Use
        ``/v1/lighter/orderbook/{symbol}/history`` for Lighter.

        Get historical deprecated compatibility order book snapshots within a time range. Historical windows use
        ``start`` and ``end`` Unix-millisecond query parameters. This Hyperliquid compatibility route is capped at 20
        levels per side.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            start: Start timestamp in Unix milliseconds. Defaults to 24h ago.
            end: End timestamp in Unix milliseconds. Defaults to now.
            cursor: Cursor for pagination (timestamp from previous response's ``next_cursor``). If not provided, starts
                from the beginning of the range.
            limit: Maximum number of results (default: 100, max: 1000)
            depth: Requested price levels per side for this deprecated Hyperliquid compatibility route. Native
                Hyperliquid L2 data is capped at 20 levels per side; values above 20 do not return full depth here. Use
                /v1/hyperliquid/orderbook/{symbol}/l2 for full-depth aggregated L2.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of order book snapshots

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_orderbook_history(
                symbol, start=start, end=end, cursor=cursor, limit=limit, depth=depth, request_options=request_options
            ),
        )

    def get_trades(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponseTradeArray:
        """**Deprecated:** Use ``/v1/hyperliquid/trades/{symbol}`` or ``/v1/lighter/trades/{symbol}`` instead.

        Get historical trades (fills) for a coin within a time range. Includes full execution details like fees, PnL,
        and position direction.

        **Pagination:** Use the ``cursor`` parameter with the timestamp from the previous response's ``next_cursor`` for
        efficient pagination through large datasets.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            start: Start timestamp in Unix milliseconds. Defaults to 24h ago.
            end: End timestamp in Unix milliseconds. Defaults to now.
            cursor: **Recommended.** Cursor for pagination (use the value from previous response's ``next_cursor``). The
                cursor is an opaque string that should be passed as-is.
            limit: Maximum number of results (default: 100, max: 1000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of trades with cursor for next page

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_trades(
                symbol, start=start, end=end, cursor=cursor, limit=limit, request_options=request_options
            ),
        )

    def get_trades_cursor(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponseTradeArray:
        """**Deprecated:** Use ``/v1/hyperliquid/trades/{symbol}`` or ``/v1/lighter/trades/{symbol}`` instead.

        Get historical trades using cursor-based pagination. This is the same as ``/v1/trades/{symbol}`` with cursor
        pagination (which is now the default). This endpoint is maintained for backwards compatibility and explicit
        cursor-only usage.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            start: Start timestamp in Unix milliseconds. Defaults to 24h ago.
            end: End timestamp in Unix milliseconds. Defaults to now.
            cursor: Cursor for pagination (use the value from previous response's ``next_cursor``). The cursor is an
                opaque string that should be passed as-is.
            limit: Maximum number of results (default: 100, max: 1000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of trades with cursor for next page

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_trades_cursor(
                symbol, start=start, end=end, cursor=cursor, limit=limit, request_options=request_options
            ),
        )

    def list_instruments(self, *, request_options: RequestOptionsOrDict | None = None) -> ApiResponseInstrumentArray:
        """**Deprecated:** Use ``/v1/hyperliquid/instruments`` or ``/v1/lighter/instruments`` instead.

        Get all available trading instruments with their specifications.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of instruments

        Raises:
            ApiError: Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(self._with_raw_response.list_instruments(request_options=request_options))

    @property
    def with_raw_response(self) -> LegacyWithRawResponse:
        return self._with_raw_response


class AsyncLegacy:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncLegacyWithRawResponse(client, server, auth)

    async def get_current_funding(
        self, symbol: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResponseFundingRate:
        """**Deprecated:** Use ``/v1/hyperliquid/funding/{symbol}/current`` or ``/v1/lighter/funding/{symbol}/current``
        instead.

        Get the latest funding rate for a coin.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Current funding rate

        Raises:
            ApiError: Invalid request Authentication required Resource not found Rate limit exceeded ``error`` is
                ``Error | RawError``."""
        return unwrap(await self._with_raw_response.get_current_funding(symbol, request_options=request_options))

    async def get_current_open_interest(
        self, symbol: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResponseOpenInterest:
        """**Deprecated:** Use ``/v1/hyperliquid/openinterest/{symbol}/current`` or
        ``/v1/lighter/openinterest/{symbol}/current`` instead.

        Get the latest open interest value and market context.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Current open interest

        Raises:
            ApiError: Invalid request Authentication required Resource not found Rate limit exceeded ``error`` is
                ``Error | RawError``."""
        return unwrap(await self._with_raw_response.get_current_open_interest(symbol, request_options=request_options))

    async def get_funding_history(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: int | None = None,
        limit: int | None = 100,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponseFundingRateArray:
        """**Deprecated:** Use ``/v1/hyperliquid/funding/{symbol}`` or ``/v1/lighter/funding/{symbol}`` instead.

        Get historical funding rates. Funding is settled every 8 hours on Hyperliquid.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            start: Start timestamp in Unix milliseconds. Defaults to 24h ago.
            end: End timestamp in Unix milliseconds. Defaults to now.
            cursor: Cursor for pagination (timestamp from previous response's ``next_cursor``). If not provided, starts
                from the beginning of the range.
            limit: Maximum number of results (default: 100, max: 1000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Funding rate history

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_funding_history(
                symbol, start=start, end=end, cursor=cursor, limit=limit, request_options=request_options
            ),
        )

    async def get_instrument(
        self, symbol: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResponseInstrument:
        """**Deprecated:** Use ``/v1/hyperliquid/instruments/{symbol}`` or ``/v1/lighter/instruments/{symbol}`` instead.

        Get details for a specific trading instrument.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Instrument details

        Raises:
            ApiError: Invalid request Authentication required Resource not found Rate limit exceeded ``error`` is
                ``Error | RawError``."""
        return unwrap(await self._with_raw_response.get_instrument(symbol, request_options=request_options))

    async def get_open_interest(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: int | None = None,
        limit: int | None = 100,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponseOpenInterestArray:
        """**Deprecated:** Use ``/v1/hyperliquid/openinterest/{symbol}`` or ``/v1/lighter/openinterest/{symbol}``
        instead.

        Get historical open interest data with associated market context (mark price, oracle price, volume, etc.).

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            start: Start timestamp in Unix milliseconds. Defaults to 24h ago.
            end: End timestamp in Unix milliseconds. Defaults to now.
            cursor: Cursor for pagination (timestamp from previous response's ``next_cursor``). If not provided, starts
                from the beginning of the range.
            limit: Maximum number of results (default: 100, max: 1000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Open interest data

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_open_interest(
                symbol, start=start, end=end, cursor=cursor, limit=limit, request_options=request_options
            ),
        )

    async def get_orderbook(
        self,
        symbol: str,
        *,
        timestamp: int | None = None,
        depth: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponseOrderBook:
        """**Deprecated:** Use ``/v1/hyperliquid/orderbook/{symbol}`` for the native 20-level Hyperliquid snapshot or
        ``/v1/hyperliquid/orderbook/{symbol}/l2`` for full-depth aggregated L2. Use ``/v1/lighter/orderbook/{symbol}``
        for Lighter.

        Get the latest deprecated compatibility order book snapshot for a coin, or at a specific timestamp. This
        Hyperliquid compatibility route is capped at the native 20 price levels per side.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            timestamp: Unix timestamp in milliseconds. If not provided, returns latest snapshot.
            depth: Requested price levels per side for this deprecated Hyperliquid compatibility route. Native
                Hyperliquid L2 data is capped at 20 levels per side; values above 20 do not return full depth here. Use
                /v1/hyperliquid/orderbook/{symbol}/l2 for full-depth aggregated L2.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Order book snapshot

        Raises:
            ApiError: Invalid request Authentication required Resource not found Rate limit exceeded ``error`` is
                ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_orderbook(
                symbol, timestamp=timestamp, depth=depth, request_options=request_options
            ),
        )

    async def get_orderbook_history(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: int | None = None,
        limit: int | None = 100,
        depth: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponseOrderBookArray:
        """**Deprecated:** Use ``/v1/hyperliquid/orderbook/{symbol}/history`` for native 20-level Hyperliquid history or
        ``/v1/hyperliquid/orderbook/{symbol}/l2/history`` for full-depth L2 checkpoint history. Use
        ``/v1/lighter/orderbook/{symbol}/history`` for Lighter.

        Get historical deprecated compatibility order book snapshots within a time range. Historical windows use
        ``start`` and ``end`` Unix-millisecond query parameters. This Hyperliquid compatibility route is capped at 20
        levels per side.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            start: Start timestamp in Unix milliseconds. Defaults to 24h ago.
            end: End timestamp in Unix milliseconds. Defaults to now.
            cursor: Cursor for pagination (timestamp from previous response's ``next_cursor``). If not provided, starts
                from the beginning of the range.
            limit: Maximum number of results (default: 100, max: 1000)
            depth: Requested price levels per side for this deprecated Hyperliquid compatibility route. Native
                Hyperliquid L2 data is capped at 20 levels per side; values above 20 do not return full depth here. Use
                /v1/hyperliquid/orderbook/{symbol}/l2 for full-depth aggregated L2.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of order book snapshots

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_orderbook_history(
                symbol, start=start, end=end, cursor=cursor, limit=limit, depth=depth, request_options=request_options
            ),
        )

    async def get_trades(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponseTradeArray:
        """**Deprecated:** Use ``/v1/hyperliquid/trades/{symbol}`` or ``/v1/lighter/trades/{symbol}`` instead.

        Get historical trades (fills) for a coin within a time range. Includes full execution details like fees, PnL,
        and position direction.

        **Pagination:** Use the ``cursor`` parameter with the timestamp from the previous response's ``next_cursor`` for
        efficient pagination through large datasets.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            start: Start timestamp in Unix milliseconds. Defaults to 24h ago.
            end: End timestamp in Unix milliseconds. Defaults to now.
            cursor: **Recommended.** Cursor for pagination (use the value from previous response's ``next_cursor``). The
                cursor is an opaque string that should be passed as-is.
            limit: Maximum number of results (default: 100, max: 1000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of trades with cursor for next page

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_trades(
                symbol, start=start, end=end, cursor=cursor, limit=limit, request_options=request_options
            ),
        )

    async def get_trades_cursor(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponseTradeArray:
        """**Deprecated:** Use ``/v1/hyperliquid/trades/{symbol}`` or ``/v1/lighter/trades/{symbol}`` instead.

        Get historical trades using cursor-based pagination. This is the same as ``/v1/trades/{symbol}`` with cursor
        pagination (which is now the default). This endpoint is maintained for backwards compatibility and explicit
        cursor-only usage.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            start: Start timestamp in Unix milliseconds. Defaults to 24h ago.
            end: End timestamp in Unix milliseconds. Defaults to now.
            cursor: Cursor for pagination (use the value from previous response's ``next_cursor``). The cursor is an
                opaque string that should be passed as-is.
            limit: Maximum number of results (default: 100, max: 1000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of trades with cursor for next page

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_trades_cursor(
                symbol, start=start, end=end, cursor=cursor, limit=limit, request_options=request_options
            ),
        )

    async def list_instruments(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResponseInstrumentArray:
        """**Deprecated:** Use ``/v1/hyperliquid/instruments`` or ``/v1/lighter/instruments`` instead.

        Get all available trading instruments with their specifications.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of instruments

        Raises:
            ApiError: Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(await self._with_raw_response.list_instruments(request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncLegacyWithRawResponse:
        return self._with_raw_response


class LegacyWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_current_funding(
        self, symbol: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ApiResponseFundingRate, GetCurrentFundingErrorBody]:
        """**Deprecated:** Use ``/v1/hyperliquid/funding/{symbol}/current`` or ``/v1/lighter/funding/{symbol}/current``
        instead.

        Get the latest funding rate for a coin.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/funding/{symbol}/current"),
            path_params=[param[str]("symbol", symbol)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseFundingRate],
            error_mapper=get_current_funding_error_mapper,
            request_options=request_options,
        )

    def get_current_open_interest(
        self, symbol: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ApiResponseOpenInterest, GetCurrentOpenInterestErrorBody]:
        """**Deprecated:** Use ``/v1/hyperliquid/openinterest/{symbol}/current`` or
        ``/v1/lighter/openinterest/{symbol}/current`` instead.

        Get the latest open interest value and market context.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/openinterest/{symbol}/current"),
            path_params=[param[str]("symbol", symbol)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseOpenInterest],
            error_mapper=get_current_open_interest_error_mapper,
            request_options=request_options,
        )

    def get_funding_history(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: int | None = None,
        limit: int | None = 100,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseFundingRateArray, GetFundingHistoryErrorBody]:
        """**Deprecated:** Use ``/v1/hyperliquid/funding/{symbol}`` or ``/v1/lighter/funding/{symbol}`` instead.

        Get historical funding rates. Funding is settled every 8 hours on Hyperliquid.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            start: Start timestamp in Unix milliseconds. Defaults to 24h ago.
            end: End timestamp in Unix milliseconds. Defaults to now.
            cursor: Cursor for pagination (timestamp from previous response's ``next_cursor``). If not provided, starts
                from the beginning of the range.
            limit: Maximum number of results (default: 100, max: 1000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/funding/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int | None]("start", start),
                param[int | None]("end", end),
                param[int | None]("cursor", cursor),
                param[int | None]("limit", limit),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseFundingRateArray],
            error_mapper=get_funding_history_error_mapper,
            request_options=request_options,
        )

    def get_instrument(
        self, symbol: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ApiResponseInstrument, GetInstrumentErrorBody]:
        """**Deprecated:** Use ``/v1/hyperliquid/instruments/{symbol}`` or ``/v1/lighter/instruments/{symbol}`` instead.

        Get details for a specific trading instrument.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/instruments/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseInstrument],
            error_mapper=get_instrument_error_mapper,
            request_options=request_options,
        )

    def get_open_interest(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: int | None = None,
        limit: int | None = 100,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseOpenInterestArray, GetOpenInterestErrorBody]:
        """**Deprecated:** Use ``/v1/hyperliquid/openinterest/{symbol}`` or ``/v1/lighter/openinterest/{symbol}``
        instead.

        Get historical open interest data with associated market context (mark price, oracle price, volume, etc.).

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            start: Start timestamp in Unix milliseconds. Defaults to 24h ago.
            end: End timestamp in Unix milliseconds. Defaults to now.
            cursor: Cursor for pagination (timestamp from previous response's ``next_cursor``). If not provided, starts
                from the beginning of the range.
            limit: Maximum number of results (default: 100, max: 1000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/openinterest/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int | None]("start", start),
                param[int | None]("end", end),
                param[int | None]("cursor", cursor),
                param[int | None]("limit", limit),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseOpenInterestArray],
            error_mapper=get_open_interest_error_mapper,
            request_options=request_options,
        )

    def get_orderbook(
        self,
        symbol: str,
        *,
        timestamp: int | None = None,
        depth: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseOrderBook, GetOrderbookErrorBody]:
        """**Deprecated:** Use ``/v1/hyperliquid/orderbook/{symbol}`` for the native 20-level Hyperliquid snapshot or
        ``/v1/hyperliquid/orderbook/{symbol}/l2`` for full-depth aggregated L2. Use ``/v1/lighter/orderbook/{symbol}``
        for Lighter.

        Get the latest deprecated compatibility order book snapshot for a coin, or at a specific timestamp. This
        Hyperliquid compatibility route is capped at the native 20 price levels per side.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            timestamp: Unix timestamp in milliseconds. If not provided, returns latest snapshot.
            depth: Requested price levels per side for this deprecated Hyperliquid compatibility route. Native
                Hyperliquid L2 data is capped at 20 levels per side; values above 20 do not return full depth here. Use
                /v1/hyperliquid/orderbook/{symbol}/l2 for full-depth aggregated L2.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/orderbook/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[param[int | None]("timestamp", timestamp), param[int | None]("depth", depth)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseOrderBook],
            error_mapper=get_orderbook_error_mapper,
            request_options=request_options,
        )

    def get_orderbook_history(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: int | None = None,
        limit: int | None = 100,
        depth: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseOrderBookArray, GetOrderbookHistoryErrorBody]:
        """**Deprecated:** Use ``/v1/hyperliquid/orderbook/{symbol}/history`` for native 20-level Hyperliquid history or
        ``/v1/hyperliquid/orderbook/{symbol}/l2/history`` for full-depth L2 checkpoint history. Use
        ``/v1/lighter/orderbook/{symbol}/history`` for Lighter.

        Get historical deprecated compatibility order book snapshots within a time range. Historical windows use
        ``start`` and ``end`` Unix-millisecond query parameters. This Hyperliquid compatibility route is capped at 20
        levels per side.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            start: Start timestamp in Unix milliseconds. Defaults to 24h ago.
            end: End timestamp in Unix milliseconds. Defaults to now.
            cursor: Cursor for pagination (timestamp from previous response's ``next_cursor``). If not provided, starts
                from the beginning of the range.
            limit: Maximum number of results (default: 100, max: 1000)
            depth: Requested price levels per side for this deprecated Hyperliquid compatibility route. Native
                Hyperliquid L2 data is capped at 20 levels per side; values above 20 do not return full depth here. Use
                /v1/hyperliquid/orderbook/{symbol}/l2 for full-depth aggregated L2.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/orderbook/{symbol}/history"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int | None]("start", start),
                param[int | None]("end", end),
                param[int | None]("cursor", cursor),
                param[int | None]("limit", limit),
                param[int | None]("depth", depth),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseOrderBookArray],
            error_mapper=get_orderbook_history_error_mapper,
            request_options=request_options,
        )

    def get_trades(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseTradeArray, GetTradesErrorBody]:
        """**Deprecated:** Use ``/v1/hyperliquid/trades/{symbol}`` or ``/v1/lighter/trades/{symbol}`` instead.

        Get historical trades (fills) for a coin within a time range. Includes full execution details like fees, PnL,
        and position direction.

        **Pagination:** Use the ``cursor`` parameter with the timestamp from the previous response's ``next_cursor`` for
        efficient pagination through large datasets.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            start: Start timestamp in Unix milliseconds. Defaults to 24h ago.
            end: End timestamp in Unix milliseconds. Defaults to now.
            cursor: **Recommended.** Cursor for pagination (use the value from previous response's ``next_cursor``). The
                cursor is an opaque string that should be passed as-is.
            limit: Maximum number of results (default: 100, max: 1000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/trades/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int | None]("start", start),
                param[int | None]("end", end),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseTradeArray],
            error_mapper=get_trades_error_mapper,
            request_options=request_options,
        )

    def get_trades_cursor(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseTradeArray, GetTradesCursorErrorBody]:
        """**Deprecated:** Use ``/v1/hyperliquid/trades/{symbol}`` or ``/v1/lighter/trades/{symbol}`` instead.

        Get historical trades using cursor-based pagination. This is the same as ``/v1/trades/{symbol}`` with cursor
        pagination (which is now the default). This endpoint is maintained for backwards compatibility and explicit
        cursor-only usage.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            start: Start timestamp in Unix milliseconds. Defaults to 24h ago.
            end: End timestamp in Unix milliseconds. Defaults to now.
            cursor: Cursor for pagination (use the value from previous response's ``next_cursor``). The cursor is an
                opaque string that should be passed as-is.
            limit: Maximum number of results (default: 100, max: 1000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/trades/{symbol}/cursor"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int | None]("start", start),
                param[int | None]("end", end),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseTradeArray],
            error_mapper=get_trades_cursor_error_mapper,
            request_options=request_options,
        )

    def list_instruments(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ApiResponseInstrumentArray, ListInstrumentsErrorBody]:
        """**Deprecated:** Use ``/v1/hyperliquid/instruments`` or ``/v1/lighter/instruments`` instead.

        Get all available trading instruments with their specifications.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/instruments"),
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseInstrumentArray],
            error_mapper=list_instruments_error_mapper,
            request_options=request_options,
        )


class AsyncLegacyWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_current_funding(
        self, symbol: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ApiResponseFundingRate, GetCurrentFundingErrorBody]:
        """**Deprecated:** Use ``/v1/hyperliquid/funding/{symbol}/current`` or ``/v1/lighter/funding/{symbol}/current``
        instead.

        Get the latest funding rate for a coin.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/funding/{symbol}/current"),
            path_params=[param[str]("symbol", symbol)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseFundingRate],
            error_mapper=get_current_funding_error_mapper,
            request_options=request_options,
        )

    async def get_current_open_interest(
        self, symbol: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ApiResponseOpenInterest, GetCurrentOpenInterestErrorBody]:
        """**Deprecated:** Use ``/v1/hyperliquid/openinterest/{symbol}/current`` or
        ``/v1/lighter/openinterest/{symbol}/current`` instead.

        Get the latest open interest value and market context.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/openinterest/{symbol}/current"),
            path_params=[param[str]("symbol", symbol)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseOpenInterest],
            error_mapper=get_current_open_interest_error_mapper,
            request_options=request_options,
        )

    async def get_funding_history(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: int | None = None,
        limit: int | None = 100,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseFundingRateArray, GetFundingHistoryErrorBody]:
        """**Deprecated:** Use ``/v1/hyperliquid/funding/{symbol}`` or ``/v1/lighter/funding/{symbol}`` instead.

        Get historical funding rates. Funding is settled every 8 hours on Hyperliquid.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            start: Start timestamp in Unix milliseconds. Defaults to 24h ago.
            end: End timestamp in Unix milliseconds. Defaults to now.
            cursor: Cursor for pagination (timestamp from previous response's ``next_cursor``). If not provided, starts
                from the beginning of the range.
            limit: Maximum number of results (default: 100, max: 1000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/funding/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int | None]("start", start),
                param[int | None]("end", end),
                param[int | None]("cursor", cursor),
                param[int | None]("limit", limit),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseFundingRateArray],
            error_mapper=get_funding_history_error_mapper,
            request_options=request_options,
        )

    async def get_instrument(
        self, symbol: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ApiResponseInstrument, GetInstrumentErrorBody]:
        """**Deprecated:** Use ``/v1/hyperliquid/instruments/{symbol}`` or ``/v1/lighter/instruments/{symbol}`` instead.

        Get details for a specific trading instrument.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/instruments/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseInstrument],
            error_mapper=get_instrument_error_mapper,
            request_options=request_options,
        )

    async def get_open_interest(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: int | None = None,
        limit: int | None = 100,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseOpenInterestArray, GetOpenInterestErrorBody]:
        """**Deprecated:** Use ``/v1/hyperliquid/openinterest/{symbol}`` or ``/v1/lighter/openinterest/{symbol}``
        instead.

        Get historical open interest data with associated market context (mark price, oracle price, volume, etc.).

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            start: Start timestamp in Unix milliseconds. Defaults to 24h ago.
            end: End timestamp in Unix milliseconds. Defaults to now.
            cursor: Cursor for pagination (timestamp from previous response's ``next_cursor``). If not provided, starts
                from the beginning of the range.
            limit: Maximum number of results (default: 100, max: 1000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/openinterest/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int | None]("start", start),
                param[int | None]("end", end),
                param[int | None]("cursor", cursor),
                param[int | None]("limit", limit),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseOpenInterestArray],
            error_mapper=get_open_interest_error_mapper,
            request_options=request_options,
        )

    async def get_orderbook(
        self,
        symbol: str,
        *,
        timestamp: int | None = None,
        depth: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseOrderBook, GetOrderbookErrorBody]:
        """**Deprecated:** Use ``/v1/hyperliquid/orderbook/{symbol}`` for the native 20-level Hyperliquid snapshot or
        ``/v1/hyperliquid/orderbook/{symbol}/l2`` for full-depth aggregated L2. Use ``/v1/lighter/orderbook/{symbol}``
        for Lighter.

        Get the latest deprecated compatibility order book snapshot for a coin, or at a specific timestamp. This
        Hyperliquid compatibility route is capped at the native 20 price levels per side.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            timestamp: Unix timestamp in milliseconds. If not provided, returns latest snapshot.
            depth: Requested price levels per side for this deprecated Hyperliquid compatibility route. Native
                Hyperliquid L2 data is capped at 20 levels per side; values above 20 do not return full depth here. Use
                /v1/hyperliquid/orderbook/{symbol}/l2 for full-depth aggregated L2.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/orderbook/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[param[int | None]("timestamp", timestamp), param[int | None]("depth", depth)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseOrderBook],
            error_mapper=get_orderbook_error_mapper,
            request_options=request_options,
        )

    async def get_orderbook_history(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: int | None = None,
        limit: int | None = 100,
        depth: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseOrderBookArray, GetOrderbookHistoryErrorBody]:
        """**Deprecated:** Use ``/v1/hyperliquid/orderbook/{symbol}/history`` for native 20-level Hyperliquid history or
        ``/v1/hyperliquid/orderbook/{symbol}/l2/history`` for full-depth L2 checkpoint history. Use
        ``/v1/lighter/orderbook/{symbol}/history`` for Lighter.

        Get historical deprecated compatibility order book snapshots within a time range. Historical windows use
        ``start`` and ``end`` Unix-millisecond query parameters. This Hyperliquid compatibility route is capped at 20
        levels per side.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            start: Start timestamp in Unix milliseconds. Defaults to 24h ago.
            end: End timestamp in Unix milliseconds. Defaults to now.
            cursor: Cursor for pagination (timestamp from previous response's ``next_cursor``). If not provided, starts
                from the beginning of the range.
            limit: Maximum number of results (default: 100, max: 1000)
            depth: Requested price levels per side for this deprecated Hyperliquid compatibility route. Native
                Hyperliquid L2 data is capped at 20 levels per side; values above 20 do not return full depth here. Use
                /v1/hyperliquid/orderbook/{symbol}/l2 for full-depth aggregated L2.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/orderbook/{symbol}/history"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int | None]("start", start),
                param[int | None]("end", end),
                param[int | None]("cursor", cursor),
                param[int | None]("limit", limit),
                param[int | None]("depth", depth),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseOrderBookArray],
            error_mapper=get_orderbook_history_error_mapper,
            request_options=request_options,
        )

    async def get_trades(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseTradeArray, GetTradesErrorBody]:
        """**Deprecated:** Use ``/v1/hyperliquid/trades/{symbol}`` or ``/v1/lighter/trades/{symbol}`` instead.

        Get historical trades (fills) for a coin within a time range. Includes full execution details like fees, PnL,
        and position direction.

        **Pagination:** Use the ``cursor`` parameter with the timestamp from the previous response's ``next_cursor`` for
        efficient pagination through large datasets.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            start: Start timestamp in Unix milliseconds. Defaults to 24h ago.
            end: End timestamp in Unix milliseconds. Defaults to now.
            cursor: **Recommended.** Cursor for pagination (use the value from previous response's ``next_cursor``). The
                cursor is an opaque string that should be passed as-is.
            limit: Maximum number of results (default: 100, max: 1000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/trades/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int | None]("start", start),
                param[int | None]("end", end),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseTradeArray],
            error_mapper=get_trades_error_mapper,
            request_options=request_options,
        )

    async def get_trades_cursor(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseTradeArray, GetTradesCursorErrorBody]:
        """**Deprecated:** Use ``/v1/hyperliquid/trades/{symbol}`` or ``/v1/lighter/trades/{symbol}`` instead.

        Get historical trades using cursor-based pagination. This is the same as ``/v1/trades/{symbol}`` with cursor
        pagination (which is now the default). This endpoint is maintained for backwards compatibility and explicit
        cursor-only usage.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            start: Start timestamp in Unix milliseconds. Defaults to 24h ago.
            end: End timestamp in Unix milliseconds. Defaults to now.
            cursor: Cursor for pagination (use the value from previous response's ``next_cursor``). The cursor is an
                opaque string that should be passed as-is.
            limit: Maximum number of results (default: 100, max: 1000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/trades/{symbol}/cursor"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int | None]("start", start),
                param[int | None]("end", end),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseTradeArray],
            error_mapper=get_trades_cursor_error_mapper,
            request_options=request_options,
        )

    async def list_instruments(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ApiResponseInstrumentArray, ListInstrumentsErrorBody]:
        """**Deprecated:** Use ``/v1/hyperliquid/instruments`` or ``/v1/lighter/instruments`` instead.

        Get all available trading instruments with their specifications.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/instruments"),
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseInstrumentArray],
            error_mapper=list_instruments_error_mapper,
            request_options=request_options,
        )
