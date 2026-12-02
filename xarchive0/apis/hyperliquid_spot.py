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
from ..errors.get_hyperliquid_spot_freshness_error import (
    GetHyperliquidSpotFreshnessErrorBody,
    get_hyperliquid_spot_freshness_error_mapper,
)
from ..errors.get_hyperliquid_spot_l4_diffs_error import (
    GetHyperliquidSpotL4DiffsErrorBody,
    get_hyperliquid_spot_l4_diffs_error_mapper,
)
from ..errors.get_hyperliquid_spot_l4_history_error import (
    GetHyperliquidSpotL4HistoryErrorBody,
    get_hyperliquid_spot_l4_history_error_mapper,
)
from ..errors.get_hyperliquid_spot_l4_orderbook_error import (
    GetHyperliquidSpotL4OrderbookErrorBody,
    get_hyperliquid_spot_l4_orderbook_error_mapper,
)
from ..errors.get_hyperliquid_spot_order_history_error import (
    GetHyperliquidSpotOrderHistoryErrorBody,
    get_hyperliquid_spot_order_history_error_mapper,
)
from ..errors.get_hyperliquid_spot_orderbook_error import (
    GetHyperliquidSpotOrderbookErrorBody,
    get_hyperliquid_spot_orderbook_error_mapper,
)
from ..errors.get_hyperliquid_spot_pair_error import (
    GetHyperliquidSpotPairErrorBody,
    get_hyperliquid_spot_pair_error_mapper,
)
from ..errors.get_hyperliquid_spot_pairs_error import (
    GetHyperliquidSpotPairsErrorBody,
    get_hyperliquid_spot_pairs_error_mapper,
)
from ..errors.get_hyperliquid_spot_trades_error import (
    GetHyperliquidSpotTradesErrorBody,
    get_hyperliquid_spot_trades_error_mapper,
)
from ..errors.get_hyperliquid_spot_twap_error import (
    GetHyperliquidSpotTwapErrorBody,
    get_hyperliquid_spot_twap_error_mapper,
)
from ..errors.get_hyperliquid_spot_user_twap_error import (
    GetHyperliquidSpotUserTwapErrorBody,
    get_hyperliquid_spot_user_twap_error_mapper,
)
from ..errors.get_spot_trades_recent_error import GetSpotTradesRecentErrorBody, get_spot_trades_recent_error_mapper
from ..models.api_response_l4_order_book import ApiResponseL4OrderBook
from ..models.api_response_l4_order_book_array import ApiResponseL4OrderBookArray
from ..models.api_response_order_book import ApiResponseOrderBook
from ..models.api_response_spot_freshness import ApiResponseSpotFreshness
from ..models.api_response_spot_pair import ApiResponseSpotPair
from ..models.api_response_spot_pair_array import ApiResponseSpotPairArray
from ..models.api_response_spot_twap_array import ApiResponseSpotTwapArray
from ..models.api_response_trade_array import ApiResponseTradeArray
from ..models.unions.end import End, EndDict
from ..models.unions.start import Start, StartDict
from ..models.unions.timestamp_model import TimestampModel, TimestampModelDict
from ..models.v1_hyperliquid_spot_orderbook_l4_diffs_response import V1HyperliquidSpotOrderbookL4DiffsResponse
from ..models.v1_hyperliquid_spot_orders_history_response import V1HyperliquidSpotOrdersHistoryResponse
from ..server.server import Server


class HyperliquidSpot:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = HyperliquidSpotWithRawResponse(client, server, auth)

    def get_hyperliquid_spot_freshness(
        self, symbol: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResponseSpotFreshness:
        """Check when Spot order book, trade, L4, orders, and TWAP data was last updated for a Hyperliquid Spot pair.

        Args:
            symbol: Hyperliquid Spot pair symbol, for example HYPE-USDC
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Hyperliquid Spot freshness data

        Raises:
            ApiError: Invalid request Authentication required Resource not found Rate limit exceeded ``error`` is
                ``Error | RawError``."""
        return unwrap(self._with_raw_response.get_hyperliquid_spot_freshness(symbol, request_options=request_options))

    def get_hyperliquid_spot_l4_diffs(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        request_options: RequestOptionsOrDict | None = None,
    ) -> V1HyperliquidSpotOrderbookL4DiffsResponse:
        """Get per-order diff events for Hyperliquid Spot L4 reconstruction. Diff items may include an optional
        insert_before field (order ID or null): for a new ALO order granted queue priority, it names the resting order
        this one is inserted ahead of within its price level. null or absent means tail append. Present on data from
        2026-07-21 onward.

        Args:
            symbol: Hyperliquid Spot pair symbol, for example HYPE-USDC
            start: Start of the requested window as a Unix timestamp in milliseconds. ISO 8601 strings are rejected.
            end: End of the requested window as a Unix timestamp in milliseconds. ISO 8601 strings are rejected.
            cursor: Cursor for pagination. Use the value from the previous response metadata.
            limit: Maximum number of records to return.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            L4 orderbook diff events

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_hyperliquid_spot_l4_diffs(
                symbol, start=start, end=end, cursor=cursor, limit=limit, request_options=request_options
            ),
        )

    def get_hyperliquid_spot_l4_history(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: int | None = None,
        limit: int | None = 10,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponseL4OrderBookArray:
        """Get historical Hyperliquid Spot L4 order book reconstruction windows. Within each price level, bids and asks
        are ordered by true queue priority (ALO priority insertions included), not by placement time. Depth truncation
        is by order count, so the orders at a depth cut can differ from responses served before 2026-07-21.

        Args:
            symbol: Hyperliquid Spot pair symbol, for example HYPE-USDC
            start: Start of the requested window as a Unix timestamp in milliseconds. ISO 8601 strings are rejected.
            end: End of the requested window as a Unix timestamp in milliseconds. ISO 8601 strings are rejected.
            cursor: Timestamp cursor in Unix milliseconds from the previous response metadata.
            limit: Maximum number of records to return (default: 10, hard cap: 10).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Typed L4 orderbook checkpoint array

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_hyperliquid_spot_l4_history(
                symbol, start=start, end=end, cursor=cursor, limit=limit, request_options=request_options
            ),
        )

    def get_hyperliquid_spot_l4_orderbook(
        self,
        symbol: str,
        *,
        timestamp: int | None = None,
        depth: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponseL4OrderBook:
        """Get the L4 order-level reconstruction checkpoint for a Hyperliquid Spot pair. Within each price level, bids
        and asks are ordered by true queue priority (ALO priority insertions included), not by placement time. Depth
        truncation is by order count, so the orders at a depth cut can differ from responses served before 2026-07-21.

        Args:
            symbol: Hyperliquid Spot pair symbol, for example HYPE-USDC
            timestamp: Unix timestamp in milliseconds for the Hyperliquid Spot snapshot. If omitted, returns the latest
                snapshot. ISO 8601 strings are rejected.
            depth: Maximum number of resting orders retained per side for this Hyperliquid Spot L4 snapshot. Omit for
                the full stored depth.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Typed L4 orderbook snapshot

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_hyperliquid_spot_l4_orderbook(
                symbol, timestamp=timestamp, depth=depth, request_options=request_options
            ),
        )

    def get_hyperliquid_spot_order_history(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        request_options: RequestOptionsOrDict | None = None,
    ) -> V1HyperliquidSpotOrdersHistoryResponse:
        """Get historical order events for a Hyperliquid Spot pair.

        Args:
            symbol: Hyperliquid Spot pair symbol, for example HYPE-USDC
            start: Start timestamp, Unix milliseconds (e.g. 1767225600000)
            end: End timestamp, Unix milliseconds
            cursor: Cursor for pagination. Use the value from the previous response metadata.
            limit: Maximum number of records to return.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Order lifecycle events

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_hyperliquid_spot_order_history(
                symbol, start=start, end=end, cursor=cursor, limit=limit, request_options=request_options
            ),
        )

    def get_hyperliquid_spot_orderbook(
        self,
        symbol: str,
        *,
        timestamp: TimestampModel | TimestampModelDict | None = None,
        depth: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponseOrderBook:
        """Get the latest Hyperliquid Spot order book snapshot for a pair, or a historical snapshot when timestamp is
        supplied.

        Args:
            symbol: Hyperliquid Spot pair symbol, for example HYPE-USDC
            timestamp: Timestamp for historical lookup. Supports the timestamp format used by the route family.
            depth: Number of price levels per side.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Order book snapshot

        Raises:
            ApiError: Invalid request Authentication required Resource not found Rate limit exceeded ``error`` is
                ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_hyperliquid_spot_orderbook(
                symbol, timestamp=timestamp, depth=depth, request_options=request_options
            ),
        )

    def get_hyperliquid_spot_pair(
        self, symbol: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResponseSpotPair:
        """Get metadata for one Hyperliquid Spot pair.

        Args:
            symbol: Hyperliquid Spot pair symbol, for example HYPE-USDC
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Hyperliquid Spot pair metadata

        Raises:
            ApiError: Invalid request Authentication required Resource not found Rate limit exceeded ``error`` is
                ``Error | RawError``."""
        return unwrap(self._with_raw_response.get_hyperliquid_spot_pair(symbol, request_options=request_options))

    def get_hyperliquid_spot_pairs(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResponseSpotPairArray:
        """List Hyperliquid Spot pairs available through 0xArchive.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of Hyperliquid Spot pairs

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(self._with_raw_response.get_hyperliquid_spot_pairs(request_options=request_options))

    def get_hyperliquid_spot_trades(
        self,
        symbol: str,
        *,
        start: Start | StartDict | None = None,
        end: End | EndDict | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponseTradeArray:
        """Get bounded historical trades for a Hyperliquid Spot pair.

        Args:
            symbol: Hyperliquid Spot pair symbol, for example HYPE-USDC
            start: Start timestamp for bounded historical queries.
            end: End timestamp for bounded historical queries.
            cursor: Cursor for pagination. Use the value from the previous response metadata.
            limit: Maximum number of records to return.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of trades with cursor for next page

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_hyperliquid_spot_trades(
                symbol, start=start, end=end, cursor=cursor, limit=limit, request_options=request_options
            ),
        )

    def get_hyperliquid_spot_twap(
        self,
        symbol: str,
        *,
        start: Start | StartDict | None = None,
        end: End | EndDict | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponseSpotTwapArray:
        """Get TWAP data for a Hyperliquid Spot pair.

        Args:
            symbol: Hyperliquid Spot pair symbol, for example HYPE-USDC
            start: Start timestamp for bounded historical queries.
            end: End timestamp for bounded historical queries.
            cursor: Cursor for pagination. Use the value from the previous response metadata.
            limit: Maximum number of records to return.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Hyperliquid Spot TWAP data

        Raises:
            ApiError: Invalid request Authentication required Resource not found Rate limit exceeded ``error`` is
                ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_hyperliquid_spot_twap(
                symbol, start=start, end=end, cursor=cursor, limit=limit, request_options=request_options
            ),
        )

    def get_hyperliquid_spot_user_twap(
        self,
        user: str,
        *,
        start: Start | StartDict | None = None,
        end: End | EndDict | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponseSpotTwapArray:
        """Get TWAP data scoped to a Hyperliquid user address.

        Args:
            user: Hyperliquid user address.
            start: Start timestamp for bounded historical queries.
            end: End timestamp for bounded historical queries.
            cursor: Cursor for pagination. Use the value from the previous response metadata.
            limit: Maximum number of records to return.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Hyperliquid Spot user TWAP data

        Raises:
            ApiError: Invalid request Authentication required Resource not found Rate limit exceeded ``error`` is
                ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_hyperliquid_spot_user_twap(
                user, start=start, end=end, cursor=cursor, limit=limit, request_options=request_options
            ),
        )

    def get_spot_trades_recent(
        self, symbol: str, *, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResponseTradeArray:
        """Get the most recent trades for a Hyperliquid spot pair, ordered by timestamp descending.

        Args:
            symbol: Spot trading pair symbol in dashed form (e.g., HYPE-USDC, PURR-USDC)
            limit: Number of trades to return (default: 100, max: 10000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of recent trades

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_spot_trades_recent(symbol, limit=limit, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> HyperliquidSpotWithRawResponse:
        return self._with_raw_response


class AsyncHyperliquidSpot:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncHyperliquidSpotWithRawResponse(client, server, auth)

    async def get_hyperliquid_spot_freshness(
        self, symbol: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResponseSpotFreshness:
        """Check when Spot order book, trade, L4, orders, and TWAP data was last updated for a Hyperliquid Spot pair.

        Args:
            symbol: Hyperliquid Spot pair symbol, for example HYPE-USDC
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Hyperliquid Spot freshness data

        Raises:
            ApiError: Invalid request Authentication required Resource not found Rate limit exceeded ``error`` is
                ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_hyperliquid_spot_freshness(symbol, request_options=request_options)
        )

    async def get_hyperliquid_spot_l4_diffs(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> V1HyperliquidSpotOrderbookL4DiffsResponse:
        """Get per-order diff events for Hyperliquid Spot L4 reconstruction. Diff items may include an optional
        insert_before field (order ID or null): for a new ALO order granted queue priority, it names the resting order
        this one is inserted ahead of within its price level. null or absent means tail append. Present on data from
        2026-07-21 onward.

        Args:
            symbol: Hyperliquid Spot pair symbol, for example HYPE-USDC
            start: Start of the requested window as a Unix timestamp in milliseconds. ISO 8601 strings are rejected.
            end: End of the requested window as a Unix timestamp in milliseconds. ISO 8601 strings are rejected.
            cursor: Cursor for pagination. Use the value from the previous response metadata.
            limit: Maximum number of records to return.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            L4 orderbook diff events

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_hyperliquid_spot_l4_diffs(
                symbol, start=start, end=end, cursor=cursor, limit=limit, request_options=request_options
            ),
        )

    async def get_hyperliquid_spot_l4_history(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: int | None = None,
        limit: int | None = 10,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponseL4OrderBookArray:
        """Get historical Hyperliquid Spot L4 order book reconstruction windows. Within each price level, bids and asks
        are ordered by true queue priority (ALO priority insertions included), not by placement time. Depth truncation
        is by order count, so the orders at a depth cut can differ from responses served before 2026-07-21.

        Args:
            symbol: Hyperliquid Spot pair symbol, for example HYPE-USDC
            start: Start of the requested window as a Unix timestamp in milliseconds. ISO 8601 strings are rejected.
            end: End of the requested window as a Unix timestamp in milliseconds. ISO 8601 strings are rejected.
            cursor: Timestamp cursor in Unix milliseconds from the previous response metadata.
            limit: Maximum number of records to return (default: 10, hard cap: 10).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Typed L4 orderbook checkpoint array

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_hyperliquid_spot_l4_history(
                symbol, start=start, end=end, cursor=cursor, limit=limit, request_options=request_options
            ),
        )

    async def get_hyperliquid_spot_l4_orderbook(
        self,
        symbol: str,
        *,
        timestamp: int | None = None,
        depth: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponseL4OrderBook:
        """Get the L4 order-level reconstruction checkpoint for a Hyperliquid Spot pair. Within each price level, bids
        and asks are ordered by true queue priority (ALO priority insertions included), not by placement time. Depth
        truncation is by order count, so the orders at a depth cut can differ from responses served before 2026-07-21.

        Args:
            symbol: Hyperliquid Spot pair symbol, for example HYPE-USDC
            timestamp: Unix timestamp in milliseconds for the Hyperliquid Spot snapshot. If omitted, returns the latest
                snapshot. ISO 8601 strings are rejected.
            depth: Maximum number of resting orders retained per side for this Hyperliquid Spot L4 snapshot. Omit for
                the full stored depth.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Typed L4 orderbook snapshot

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_hyperliquid_spot_l4_orderbook(
                symbol, timestamp=timestamp, depth=depth, request_options=request_options
            ),
        )

    async def get_hyperliquid_spot_order_history(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> V1HyperliquidSpotOrdersHistoryResponse:
        """Get historical order events for a Hyperliquid Spot pair.

        Args:
            symbol: Hyperliquid Spot pair symbol, for example HYPE-USDC
            start: Start timestamp, Unix milliseconds (e.g. 1767225600000)
            end: End timestamp, Unix milliseconds
            cursor: Cursor for pagination. Use the value from the previous response metadata.
            limit: Maximum number of records to return.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Order lifecycle events

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_hyperliquid_spot_order_history(
                symbol, start=start, end=end, cursor=cursor, limit=limit, request_options=request_options
            ),
        )

    async def get_hyperliquid_spot_orderbook(
        self,
        symbol: str,
        *,
        timestamp: TimestampModel | TimestampModelDict | None = None,
        depth: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponseOrderBook:
        """Get the latest Hyperliquid Spot order book snapshot for a pair, or a historical snapshot when timestamp is
        supplied.

        Args:
            symbol: Hyperliquid Spot pair symbol, for example HYPE-USDC
            timestamp: Timestamp for historical lookup. Supports the timestamp format used by the route family.
            depth: Number of price levels per side.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Order book snapshot

        Raises:
            ApiError: Invalid request Authentication required Resource not found Rate limit exceeded ``error`` is
                ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_hyperliquid_spot_orderbook(
                symbol, timestamp=timestamp, depth=depth, request_options=request_options
            ),
        )

    async def get_hyperliquid_spot_pair(
        self, symbol: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResponseSpotPair:
        """Get metadata for one Hyperliquid Spot pair.

        Args:
            symbol: Hyperliquid Spot pair symbol, for example HYPE-USDC
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Hyperliquid Spot pair metadata

        Raises:
            ApiError: Invalid request Authentication required Resource not found Rate limit exceeded ``error`` is
                ``Error | RawError``."""
        return unwrap(await self._with_raw_response.get_hyperliquid_spot_pair(symbol, request_options=request_options))

    async def get_hyperliquid_spot_pairs(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResponseSpotPairArray:
        """List Hyperliquid Spot pairs available through 0xArchive.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of Hyperliquid Spot pairs

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(await self._with_raw_response.get_hyperliquid_spot_pairs(request_options=request_options))

    async def get_hyperliquid_spot_trades(
        self,
        symbol: str,
        *,
        start: Start | StartDict | None = None,
        end: End | EndDict | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponseTradeArray:
        """Get bounded historical trades for a Hyperliquid Spot pair.

        Args:
            symbol: Hyperliquid Spot pair symbol, for example HYPE-USDC
            start: Start timestamp for bounded historical queries.
            end: End timestamp for bounded historical queries.
            cursor: Cursor for pagination. Use the value from the previous response metadata.
            limit: Maximum number of records to return.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of trades with cursor for next page

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_hyperliquid_spot_trades(
                symbol, start=start, end=end, cursor=cursor, limit=limit, request_options=request_options
            ),
        )

    async def get_hyperliquid_spot_twap(
        self,
        symbol: str,
        *,
        start: Start | StartDict | None = None,
        end: End | EndDict | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponseSpotTwapArray:
        """Get TWAP data for a Hyperliquid Spot pair.

        Args:
            symbol: Hyperliquid Spot pair symbol, for example HYPE-USDC
            start: Start timestamp for bounded historical queries.
            end: End timestamp for bounded historical queries.
            cursor: Cursor for pagination. Use the value from the previous response metadata.
            limit: Maximum number of records to return.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Hyperliquid Spot TWAP data

        Raises:
            ApiError: Invalid request Authentication required Resource not found Rate limit exceeded ``error`` is
                ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_hyperliquid_spot_twap(
                symbol, start=start, end=end, cursor=cursor, limit=limit, request_options=request_options
            ),
        )

    async def get_hyperliquid_spot_user_twap(
        self,
        user: str,
        *,
        start: Start | StartDict | None = None,
        end: End | EndDict | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponseSpotTwapArray:
        """Get TWAP data scoped to a Hyperliquid user address.

        Args:
            user: Hyperliquid user address.
            start: Start timestamp for bounded historical queries.
            end: End timestamp for bounded historical queries.
            cursor: Cursor for pagination. Use the value from the previous response metadata.
            limit: Maximum number of records to return.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Hyperliquid Spot user TWAP data

        Raises:
            ApiError: Invalid request Authentication required Resource not found Rate limit exceeded ``error`` is
                ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_hyperliquid_spot_user_twap(
                user, start=start, end=end, cursor=cursor, limit=limit, request_options=request_options
            ),
        )

    async def get_spot_trades_recent(
        self, symbol: str, *, limit: int | None = 100, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResponseTradeArray:
        """Get the most recent trades for a Hyperliquid spot pair, ordered by timestamp descending.

        Args:
            symbol: Spot trading pair symbol in dashed form (e.g., HYPE-USDC, PURR-USDC)
            limit: Number of trades to return (default: 100, max: 10000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of recent trades

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_spot_trades_recent(symbol, limit=limit, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncHyperliquidSpotWithRawResponse:
        return self._with_raw_response


class HyperliquidSpotWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_hyperliquid_spot_freshness(
        self, symbol: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ApiResponseSpotFreshness, GetHyperliquidSpotFreshnessErrorBody]:
        """Check when Spot order book, trade, L4, orders, and TWAP data was last updated for a Hyperliquid Spot pair.

        Args:
            symbol: Hyperliquid Spot pair symbol, for example HYPE-USDC
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/spot/freshness/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseSpotFreshness],
            error_mapper=get_hyperliquid_spot_freshness_error_mapper,
            request_options=request_options,
        )

    def get_hyperliquid_spot_l4_diffs(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[V1HyperliquidSpotOrderbookL4DiffsResponse, GetHyperliquidSpotL4DiffsErrorBody]:
        """Get per-order diff events for Hyperliquid Spot L4 reconstruction. Diff items may include an optional
        insert_before field (order ID or null): for a new ALO order granted queue priority, it names the resting order
        this one is inserted ahead of within its price level. null or absent means tail append. Present on data from
        2026-07-21 onward.

        Args:
            symbol: Hyperliquid Spot pair symbol, for example HYPE-USDC
            start: Start of the requested window as a Unix timestamp in milliseconds. ISO 8601 strings are rejected.
            end: End of the requested window as a Unix timestamp in milliseconds. ISO 8601 strings are rejected.
            cursor: Cursor for pagination. Use the value from the previous response metadata.
            limit: Maximum number of records to return.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/spot/orderbook/{symbol}/l4/diffs"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int | None]("start", start),
                param[int | None]("end", end),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[V1HyperliquidSpotOrderbookL4DiffsResponse],
            error_mapper=get_hyperliquid_spot_l4_diffs_error_mapper,
            request_options=request_options,
        )

    def get_hyperliquid_spot_l4_history(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: int | None = None,
        limit: int | None = 10,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseL4OrderBookArray, GetHyperliquidSpotL4HistoryErrorBody]:
        """Get historical Hyperliquid Spot L4 order book reconstruction windows. Within each price level, bids and asks
        are ordered by true queue priority (ALO priority insertions included), not by placement time. Depth truncation
        is by order count, so the orders at a depth cut can differ from responses served before 2026-07-21.

        Args:
            symbol: Hyperliquid Spot pair symbol, for example HYPE-USDC
            start: Start of the requested window as a Unix timestamp in milliseconds. ISO 8601 strings are rejected.
            end: End of the requested window as a Unix timestamp in milliseconds. ISO 8601 strings are rejected.
            cursor: Timestamp cursor in Unix milliseconds from the previous response metadata.
            limit: Maximum number of records to return (default: 10, hard cap: 10).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/spot/orderbook/{symbol}/l4/history"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int | None]("start", start),
                param[int | None]("end", end),
                param[int | None]("cursor", cursor),
                param[int | None]("limit", limit),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseL4OrderBookArray],
            error_mapper=get_hyperliquid_spot_l4_history_error_mapper,
            request_options=request_options,
        )

    def get_hyperliquid_spot_l4_orderbook(
        self,
        symbol: str,
        *,
        timestamp: int | None = None,
        depth: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseL4OrderBook, GetHyperliquidSpotL4OrderbookErrorBody]:
        """Get the L4 order-level reconstruction checkpoint for a Hyperliquid Spot pair. Within each price level, bids
        and asks are ordered by true queue priority (ALO priority insertions included), not by placement time. Depth
        truncation is by order count, so the orders at a depth cut can differ from responses served before 2026-07-21.

        Args:
            symbol: Hyperliquid Spot pair symbol, for example HYPE-USDC
            timestamp: Unix timestamp in milliseconds for the Hyperliquid Spot snapshot. If omitted, returns the latest
                snapshot. ISO 8601 strings are rejected.
            depth: Maximum number of resting orders retained per side for this Hyperliquid Spot L4 snapshot. Omit for
                the full stored depth.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/spot/orderbook/{symbol}/l4"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[param[int | None]("timestamp", timestamp), param[int | None]("depth", depth)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseL4OrderBook],
            error_mapper=get_hyperliquid_spot_l4_orderbook_error_mapper,
            request_options=request_options,
        )

    def get_hyperliquid_spot_order_history(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[V1HyperliquidSpotOrdersHistoryResponse, GetHyperliquidSpotOrderHistoryErrorBody]:
        """Get historical order events for a Hyperliquid Spot pair.

        Args:
            symbol: Hyperliquid Spot pair symbol, for example HYPE-USDC
            start: Start timestamp, Unix milliseconds (e.g. 1767225600000)
            end: End timestamp, Unix milliseconds
            cursor: Cursor for pagination. Use the value from the previous response metadata.
            limit: Maximum number of records to return.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/spot/orders/{symbol}/history"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int | None]("start", start),
                param[int | None]("end", end),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[V1HyperliquidSpotOrdersHistoryResponse],
            error_mapper=get_hyperliquid_spot_order_history_error_mapper,
            request_options=request_options,
        )

    def get_hyperliquid_spot_orderbook(
        self,
        symbol: str,
        *,
        timestamp: TimestampModel | TimestampModelDict | None = None,
        depth: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseOrderBook, GetHyperliquidSpotOrderbookErrorBody]:
        """Get the latest Hyperliquid Spot order book snapshot for a pair, or a historical snapshot when timestamp is
        supplied.

        Args:
            symbol: Hyperliquid Spot pair symbol, for example HYPE-USDC
            timestamp: Timestamp for historical lookup. Supports the timestamp format used by the route family.
            depth: Number of price levels per side.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/spot/orderbook/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[TimestampModel | TimestampModelDict | None]("timestamp", timestamp),
                param[int | None]("depth", depth),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseOrderBook],
            error_mapper=get_hyperliquid_spot_orderbook_error_mapper,
            request_options=request_options,
        )

    def get_hyperliquid_spot_pair(
        self, symbol: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ApiResponseSpotPair, GetHyperliquidSpotPairErrorBody]:
        """Get metadata for one Hyperliquid Spot pair.

        Args:
            symbol: Hyperliquid Spot pair symbol, for example HYPE-USDC
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/spot/pairs/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseSpotPair],
            error_mapper=get_hyperliquid_spot_pair_error_mapper,
            request_options=request_options,
        )

    def get_hyperliquid_spot_pairs(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ApiResponseSpotPairArray, GetHyperliquidSpotPairsErrorBody]:
        """List Hyperliquid Spot pairs available through 0xArchive.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/spot/pairs"),
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseSpotPairArray],
            error_mapper=get_hyperliquid_spot_pairs_error_mapper,
            request_options=request_options,
        )

    def get_hyperliquid_spot_trades(
        self,
        symbol: str,
        *,
        start: Start | StartDict | None = None,
        end: End | EndDict | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseTradeArray, GetHyperliquidSpotTradesErrorBody]:
        """Get bounded historical trades for a Hyperliquid Spot pair.

        Args:
            symbol: Hyperliquid Spot pair symbol, for example HYPE-USDC
            start: Start timestamp for bounded historical queries.
            end: End timestamp for bounded historical queries.
            cursor: Cursor for pagination. Use the value from the previous response metadata.
            limit: Maximum number of records to return.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/spot/trades/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[Start | StartDict | None]("start", start),
                param[End | EndDict | None]("end", end),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseTradeArray],
            error_mapper=get_hyperliquid_spot_trades_error_mapper,
            request_options=request_options,
        )

    def get_hyperliquid_spot_twap(
        self,
        symbol: str,
        *,
        start: Start | StartDict | None = None,
        end: End | EndDict | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseSpotTwapArray, GetHyperliquidSpotTwapErrorBody]:
        """Get TWAP data for a Hyperliquid Spot pair.

        Args:
            symbol: Hyperliquid Spot pair symbol, for example HYPE-USDC
            start: Start timestamp for bounded historical queries.
            end: End timestamp for bounded historical queries.
            cursor: Cursor for pagination. Use the value from the previous response metadata.
            limit: Maximum number of records to return.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/spot/twap/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[Start | StartDict | None]("start", start),
                param[End | EndDict | None]("end", end),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseSpotTwapArray],
            error_mapper=get_hyperliquid_spot_twap_error_mapper,
            request_options=request_options,
        )

    def get_hyperliquid_spot_user_twap(
        self,
        user: str,
        *,
        start: Start | StartDict | None = None,
        end: End | EndDict | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseSpotTwapArray, GetHyperliquidSpotUserTwapErrorBody]:
        """Get TWAP data scoped to a Hyperliquid user address.

        Args:
            user: Hyperliquid user address.
            start: Start timestamp for bounded historical queries.
            end: End timestamp for bounded historical queries.
            cursor: Cursor for pagination. Use the value from the previous response metadata.
            limit: Maximum number of records to return.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/spot/twap/user/{user}"),
            path_params=[param[str]("user", user)],
            query_params=[
                param[Start | StartDict | None]("start", start),
                param[End | EndDict | None]("end", end),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseSpotTwapArray],
            error_mapper=get_hyperliquid_spot_user_twap_error_mapper,
            request_options=request_options,
        )

    def get_spot_trades_recent(
        self, symbol: str, *, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ApiResponseTradeArray, GetSpotTradesRecentErrorBody]:
        """Get the most recent trades for a Hyperliquid spot pair, ordered by timestamp descending.

        Args:
            symbol: Spot trading pair symbol in dashed form (e.g., HYPE-USDC, PURR-USDC)
            limit: Number of trades to return (default: 100, max: 10000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/spot/trades/{symbol}/recent"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[param[int | None]("limit", limit)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseTradeArray],
            error_mapper=get_spot_trades_recent_error_mapper,
            request_options=request_options,
        )


class AsyncHyperliquidSpotWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_hyperliquid_spot_freshness(
        self, symbol: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ApiResponseSpotFreshness, GetHyperliquidSpotFreshnessErrorBody]:
        """Check when Spot order book, trade, L4, orders, and TWAP data was last updated for a Hyperliquid Spot pair.

        Args:
            symbol: Hyperliquid Spot pair symbol, for example HYPE-USDC
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/spot/freshness/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseSpotFreshness],
            error_mapper=get_hyperliquid_spot_freshness_error_mapper,
            request_options=request_options,
        )

    async def get_hyperliquid_spot_l4_diffs(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[V1HyperliquidSpotOrderbookL4DiffsResponse, GetHyperliquidSpotL4DiffsErrorBody]:
        """Get per-order diff events for Hyperliquid Spot L4 reconstruction. Diff items may include an optional
        insert_before field (order ID or null): for a new ALO order granted queue priority, it names the resting order
        this one is inserted ahead of within its price level. null or absent means tail append. Present on data from
        2026-07-21 onward.

        Args:
            symbol: Hyperliquid Spot pair symbol, for example HYPE-USDC
            start: Start of the requested window as a Unix timestamp in milliseconds. ISO 8601 strings are rejected.
            end: End of the requested window as a Unix timestamp in milliseconds. ISO 8601 strings are rejected.
            cursor: Cursor for pagination. Use the value from the previous response metadata.
            limit: Maximum number of records to return.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/spot/orderbook/{symbol}/l4/diffs"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int | None]("start", start),
                param[int | None]("end", end),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[V1HyperliquidSpotOrderbookL4DiffsResponse],
            error_mapper=get_hyperliquid_spot_l4_diffs_error_mapper,
            request_options=request_options,
        )

    async def get_hyperliquid_spot_l4_history(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: int | None = None,
        limit: int | None = 10,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseL4OrderBookArray, GetHyperliquidSpotL4HistoryErrorBody]:
        """Get historical Hyperliquid Spot L4 order book reconstruction windows. Within each price level, bids and asks
        are ordered by true queue priority (ALO priority insertions included), not by placement time. Depth truncation
        is by order count, so the orders at a depth cut can differ from responses served before 2026-07-21.

        Args:
            symbol: Hyperliquid Spot pair symbol, for example HYPE-USDC
            start: Start of the requested window as a Unix timestamp in milliseconds. ISO 8601 strings are rejected.
            end: End of the requested window as a Unix timestamp in milliseconds. ISO 8601 strings are rejected.
            cursor: Timestamp cursor in Unix milliseconds from the previous response metadata.
            limit: Maximum number of records to return (default: 10, hard cap: 10).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/spot/orderbook/{symbol}/l4/history"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int | None]("start", start),
                param[int | None]("end", end),
                param[int | None]("cursor", cursor),
                param[int | None]("limit", limit),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseL4OrderBookArray],
            error_mapper=get_hyperliquid_spot_l4_history_error_mapper,
            request_options=request_options,
        )

    async def get_hyperliquid_spot_l4_orderbook(
        self,
        symbol: str,
        *,
        timestamp: int | None = None,
        depth: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseL4OrderBook, GetHyperliquidSpotL4OrderbookErrorBody]:
        """Get the L4 order-level reconstruction checkpoint for a Hyperliquid Spot pair. Within each price level, bids
        and asks are ordered by true queue priority (ALO priority insertions included), not by placement time. Depth
        truncation is by order count, so the orders at a depth cut can differ from responses served before 2026-07-21.

        Args:
            symbol: Hyperliquid Spot pair symbol, for example HYPE-USDC
            timestamp: Unix timestamp in milliseconds for the Hyperliquid Spot snapshot. If omitted, returns the latest
                snapshot. ISO 8601 strings are rejected.
            depth: Maximum number of resting orders retained per side for this Hyperliquid Spot L4 snapshot. Omit for
                the full stored depth.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/spot/orderbook/{symbol}/l4"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[param[int | None]("timestamp", timestamp), param[int | None]("depth", depth)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseL4OrderBook],
            error_mapper=get_hyperliquid_spot_l4_orderbook_error_mapper,
            request_options=request_options,
        )

    async def get_hyperliquid_spot_order_history(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[V1HyperliquidSpotOrdersHistoryResponse, GetHyperliquidSpotOrderHistoryErrorBody]:
        """Get historical order events for a Hyperliquid Spot pair.

        Args:
            symbol: Hyperliquid Spot pair symbol, for example HYPE-USDC
            start: Start timestamp, Unix milliseconds (e.g. 1767225600000)
            end: End timestamp, Unix milliseconds
            cursor: Cursor for pagination. Use the value from the previous response metadata.
            limit: Maximum number of records to return.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/spot/orders/{symbol}/history"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int | None]("start", start),
                param[int | None]("end", end),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[V1HyperliquidSpotOrdersHistoryResponse],
            error_mapper=get_hyperliquid_spot_order_history_error_mapper,
            request_options=request_options,
        )

    async def get_hyperliquid_spot_orderbook(
        self,
        symbol: str,
        *,
        timestamp: TimestampModel | TimestampModelDict | None = None,
        depth: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseOrderBook, GetHyperliquidSpotOrderbookErrorBody]:
        """Get the latest Hyperliquid Spot order book snapshot for a pair, or a historical snapshot when timestamp is
        supplied.

        Args:
            symbol: Hyperliquid Spot pair symbol, for example HYPE-USDC
            timestamp: Timestamp for historical lookup. Supports the timestamp format used by the route family.
            depth: Number of price levels per side.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/spot/orderbook/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[TimestampModel | TimestampModelDict | None]("timestamp", timestamp),
                param[int | None]("depth", depth),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseOrderBook],
            error_mapper=get_hyperliquid_spot_orderbook_error_mapper,
            request_options=request_options,
        )

    async def get_hyperliquid_spot_pair(
        self, symbol: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ApiResponseSpotPair, GetHyperliquidSpotPairErrorBody]:
        """Get metadata for one Hyperliquid Spot pair.

        Args:
            symbol: Hyperliquid Spot pair symbol, for example HYPE-USDC
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/spot/pairs/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseSpotPair],
            error_mapper=get_hyperliquid_spot_pair_error_mapper,
            request_options=request_options,
        )

    async def get_hyperliquid_spot_pairs(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ApiResponseSpotPairArray, GetHyperliquidSpotPairsErrorBody]:
        """List Hyperliquid Spot pairs available through 0xArchive.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/spot/pairs"),
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseSpotPairArray],
            error_mapper=get_hyperliquid_spot_pairs_error_mapper,
            request_options=request_options,
        )

    async def get_hyperliquid_spot_trades(
        self,
        symbol: str,
        *,
        start: Start | StartDict | None = None,
        end: End | EndDict | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseTradeArray, GetHyperliquidSpotTradesErrorBody]:
        """Get bounded historical trades for a Hyperliquid Spot pair.

        Args:
            symbol: Hyperliquid Spot pair symbol, for example HYPE-USDC
            start: Start timestamp for bounded historical queries.
            end: End timestamp for bounded historical queries.
            cursor: Cursor for pagination. Use the value from the previous response metadata.
            limit: Maximum number of records to return.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/spot/trades/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[Start | StartDict | None]("start", start),
                param[End | EndDict | None]("end", end),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseTradeArray],
            error_mapper=get_hyperliquid_spot_trades_error_mapper,
            request_options=request_options,
        )

    async def get_hyperliquid_spot_twap(
        self,
        symbol: str,
        *,
        start: Start | StartDict | None = None,
        end: End | EndDict | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseSpotTwapArray, GetHyperliquidSpotTwapErrorBody]:
        """Get TWAP data for a Hyperliquid Spot pair.

        Args:
            symbol: Hyperliquid Spot pair symbol, for example HYPE-USDC
            start: Start timestamp for bounded historical queries.
            end: End timestamp for bounded historical queries.
            cursor: Cursor for pagination. Use the value from the previous response metadata.
            limit: Maximum number of records to return.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/spot/twap/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[Start | StartDict | None]("start", start),
                param[End | EndDict | None]("end", end),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseSpotTwapArray],
            error_mapper=get_hyperliquid_spot_twap_error_mapper,
            request_options=request_options,
        )

    async def get_hyperliquid_spot_user_twap(
        self,
        user: str,
        *,
        start: Start | StartDict | None = None,
        end: End | EndDict | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseSpotTwapArray, GetHyperliquidSpotUserTwapErrorBody]:
        """Get TWAP data scoped to a Hyperliquid user address.

        Args:
            user: Hyperliquid user address.
            start: Start timestamp for bounded historical queries.
            end: End timestamp for bounded historical queries.
            cursor: Cursor for pagination. Use the value from the previous response metadata.
            limit: Maximum number of records to return.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/spot/twap/user/{user}"),
            path_params=[param[str]("user", user)],
            query_params=[
                param[Start | StartDict | None]("start", start),
                param[End | EndDict | None]("end", end),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseSpotTwapArray],
            error_mapper=get_hyperliquid_spot_user_twap_error_mapper,
            request_options=request_options,
        )

    async def get_spot_trades_recent(
        self, symbol: str, *, limit: int | None = 100, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ApiResponseTradeArray, GetSpotTradesRecentErrorBody]:
        """Get the most recent trades for a Hyperliquid spot pair, ordered by timestamp descending.

        Args:
            symbol: Spot trading pair symbol in dashed form (e.g., HYPE-USDC, PURR-USDC)
            limit: Number of trades to return (default: 100, max: 10000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/spot/trades/{symbol}/recent"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[param[int | None]("limit", limit)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseTradeArray],
            error_mapper=get_spot_trades_recent_error_mapper,
            request_options=request_options,
        )
