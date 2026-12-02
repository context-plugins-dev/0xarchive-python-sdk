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
from ..errors.get_hip4_l4_diffs_error import GetHip4L4DiffsErrorBody, get_hip4_l4_diffs_error_mapper
from ..errors.get_hip4_l4_history_error import GetHip4L4HistoryErrorBody, get_hip4_l4_history_error_mapper
from ..errors.get_hip4_l4_orderbook_error import GetHip4L4OrderbookErrorBody, get_hip4_l4_orderbook_error_mapper
from ..errors.get_hip4_orderbook_error import GetHip4OrderbookErrorBody, get_hip4_orderbook_error_mapper
from ..errors.get_hip4_orderbook_history_error import (
    GetHip4OrderbookHistoryErrorBody,
    get_hip4_orderbook_history_error_mapper,
)
from ..models.api_response_l4_order_book import ApiResponseL4OrderBook
from ..models.api_response_l4_order_book_array import ApiResponseL4OrderBookArray
from ..models.api_response_order_book import ApiResponseOrderBook
from ..models.api_response_order_book_array import ApiResponseOrderBookArray
from ..models.v1_hyperliquid_hip4_orderbook_l4_diffs_response import V1HyperliquidHip4OrderbookL4DiffsResponse
from ..server.server import Server


class Hip4OutcomesOrderBook:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = Hip4OutcomesOrderBookWithRawResponse(client, server, auth)

    def get_hip4_l4_diffs(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 1000,
        request_options: RequestOptionsOrDict | None = None,
    ) -> V1HyperliquidHip4OrderbookL4DiffsResponse:
        """Get per-order diff events for the HIP-4 L4 orderbook. Each diff represents an individual order placement,
        modification, fill, or cancellation. Diff items may include an optional insert_before field (order ID or null):
        for a new ALO order granted queue priority, it names the resting order this one is inserted ahead of within its
        price level. null or absent means tail append. Present on data from 2026-07-21 onward.

        Args:
            symbol: HIP-4 coin id (e.g., ``0`` for outcome 0 Yes side, ``1`` for No side). The ``#``-prefixed form
                (``#0``, ``#1``) is also accepted.
            start: Start of the requested window as a Unix timestamp in milliseconds. ISO 8601 strings are rejected.
            end: End of the requested window as a Unix timestamp in milliseconds. ISO 8601 strings are rejected.
            cursor: Cursor for pagination (use the value from previous response's ``next_cursor``)
            limit: Maximum number of results (default: 1000, max: 10000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            L4 orderbook diff events

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_hip4_l4_diffs(
                symbol, start=start, end=end, cursor=cursor, limit=limit, request_options=request_options
            ),
        )

    def get_hip4_l4_history(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: int | None = None,
        limit: int | None = 100,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponseL4OrderBookArray:
        """Get historical L4 orderbook checkpoint list for a HIP-4 outcome side. Each checkpoint is a full L4 snapshot
        that can be used as a starting point for replay. The ``limit`` parameter defaults to 100 and is capped at 1000.
        Within each price level, bids and asks are ordered by true queue priority (ALO priority insertions included),
        not by placement time. Depth truncation is by order count, so the orders at a depth cut can differ from
        responses served before 2026-07-21.

        Args:
            symbol: HIP-4 coin id (e.g., ``0`` for outcome 0 Yes side, ``1`` for No side). The ``#``-prefixed form
                (``#0``, ``#1``) is also accepted.
            start: Start of the requested window as a Unix timestamp in milliseconds. ISO 8601 strings are rejected.
            end: End of the requested window as a Unix timestamp in milliseconds. ISO 8601 strings are rejected.
            cursor: Timestamp cursor in Unix milliseconds from the previous response metadata.
            limit: Maximum number of results (default: 100, max: 1000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Typed L4 orderbook checkpoint array

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_hip4_l4_history(
                symbol, start=start, end=end, cursor=cursor, limit=limit, request_options=request_options
            ),
        )

    def get_hip4_l4_orderbook(
        self,
        symbol: str,
        *,
        timestamp: int | None = None,
        depth: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponseL4OrderBook:
        """Get the full L4 (individual order-level) orderbook reconstruction for a HIP-4 outcome side. Returns the
        latest snapshot if no timestamp is provided. Within each price level, bids and asks are ordered by true queue
        priority (ALO priority insertions included), not by placement time. Depth truncation is by order count, so the
        orders at a depth cut can differ from responses served before 2026-07-21.

        Args:
            symbol: HIP-4 coin id (e.g., ``0`` for outcome 0 Yes side, ``1`` for No side). The ``#``-prefixed form
                (``#0``, ``#1``) is also accepted.
            timestamp: Unix timestamp in milliseconds for the HIP-4 snapshot. If omitted, returns the latest snapshot.
                ISO 8601 strings are rejected.
            depth: Maximum number of resting orders retained per side for this HIP-4 L4 snapshot. Omit for the full
                stored depth.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Typed L4 orderbook snapshot

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_hip4_l4_orderbook(
                symbol, timestamp=timestamp, depth=depth, request_options=request_options
            ),
        )

    def get_hip4_orderbook(
        self,
        symbol: str,
        *,
        timestamp: int | None = None,
        depth: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponseOrderBook:
        """Get the latest L2 order book snapshot for a HIP-4 outcome side, or at a specific timestamp. Returns L2 depth
        with price, size, and order count at each level. Data available from May 2026.

        Args:
            symbol: HIP-4 coin id (e.g., ``0`` for outcome 0 Yes side, ``1`` for No side). The ``#``-prefixed form
                (``#0``, ``#1``) is also accepted.
            timestamp: Unix timestamp in milliseconds. If not provided, returns latest snapshot.
            depth: Requested price levels per side. The HIP-4 native L2 route is capped at 20 levels per side.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Order book snapshot

        Raises:
            ApiError: Invalid request Authentication required Resource not found Rate limit exceeded ``error`` is
                ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_hip4_orderbook(
                symbol, timestamp=timestamp, depth=depth, request_options=request_options
            ),
        )

    def get_hip4_orderbook_history(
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
        """Get historical L2 order book snapshots within a time range with cursor pagination. Data available from May
        2026.

        Args:
            symbol: HIP-4 coin id (e.g., ``0`` for outcome 0 Yes side, ``1`` for No side). The ``#``-prefixed form
                (``#0``, ``#1``) is also accepted.
            start: Start timestamp in Unix milliseconds. Defaults to 24h ago.
            end: End timestamp in Unix milliseconds. Defaults to now.
            cursor: Cursor for pagination
            limit: Maximum number of results (default: 100, max: 1000)
            depth: Requested price levels per side. The HIP-4 native L2 route is capped at 20 levels per side.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of order book snapshots

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_hip4_orderbook_history(
                symbol, start=start, end=end, cursor=cursor, limit=limit, depth=depth, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> Hip4OutcomesOrderBookWithRawResponse:
        return self._with_raw_response


class AsyncHip4OutcomesOrderBook:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncHip4OutcomesOrderBookWithRawResponse(client, server, auth)

    async def get_hip4_l4_diffs(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 1000,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> V1HyperliquidHip4OrderbookL4DiffsResponse:
        """Get per-order diff events for the HIP-4 L4 orderbook. Each diff represents an individual order placement,
        modification, fill, or cancellation. Diff items may include an optional insert_before field (order ID or null):
        for a new ALO order granted queue priority, it names the resting order this one is inserted ahead of within its
        price level. null or absent means tail append. Present on data from 2026-07-21 onward.

        Args:
            symbol: HIP-4 coin id (e.g., ``0`` for outcome 0 Yes side, ``1`` for No side). The ``#``-prefixed form
                (``#0``, ``#1``) is also accepted.
            start: Start of the requested window as a Unix timestamp in milliseconds. ISO 8601 strings are rejected.
            end: End of the requested window as a Unix timestamp in milliseconds. ISO 8601 strings are rejected.
            cursor: Cursor for pagination (use the value from previous response's ``next_cursor``)
            limit: Maximum number of results (default: 1000, max: 10000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            L4 orderbook diff events

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_hip4_l4_diffs(
                symbol, start=start, end=end, cursor=cursor, limit=limit, request_options=request_options
            ),
        )

    async def get_hip4_l4_history(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: int | None = None,
        limit: int | None = 100,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponseL4OrderBookArray:
        """Get historical L4 orderbook checkpoint list for a HIP-4 outcome side. Each checkpoint is a full L4 snapshot
        that can be used as a starting point for replay. The ``limit`` parameter defaults to 100 and is capped at 1000.
        Within each price level, bids and asks are ordered by true queue priority (ALO priority insertions included),
        not by placement time. Depth truncation is by order count, so the orders at a depth cut can differ from
        responses served before 2026-07-21.

        Args:
            symbol: HIP-4 coin id (e.g., ``0`` for outcome 0 Yes side, ``1`` for No side). The ``#``-prefixed form
                (``#0``, ``#1``) is also accepted.
            start: Start of the requested window as a Unix timestamp in milliseconds. ISO 8601 strings are rejected.
            end: End of the requested window as a Unix timestamp in milliseconds. ISO 8601 strings are rejected.
            cursor: Timestamp cursor in Unix milliseconds from the previous response metadata.
            limit: Maximum number of results (default: 100, max: 1000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Typed L4 orderbook checkpoint array

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_hip4_l4_history(
                symbol, start=start, end=end, cursor=cursor, limit=limit, request_options=request_options
            ),
        )

    async def get_hip4_l4_orderbook(
        self,
        symbol: str,
        *,
        timestamp: int | None = None,
        depth: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponseL4OrderBook:
        """Get the full L4 (individual order-level) orderbook reconstruction for a HIP-4 outcome side. Returns the
        latest snapshot if no timestamp is provided. Within each price level, bids and asks are ordered by true queue
        priority (ALO priority insertions included), not by placement time. Depth truncation is by order count, so the
        orders at a depth cut can differ from responses served before 2026-07-21.

        Args:
            symbol: HIP-4 coin id (e.g., ``0`` for outcome 0 Yes side, ``1`` for No side). The ``#``-prefixed form
                (``#0``, ``#1``) is also accepted.
            timestamp: Unix timestamp in milliseconds for the HIP-4 snapshot. If omitted, returns the latest snapshot.
                ISO 8601 strings are rejected.
            depth: Maximum number of resting orders retained per side for this HIP-4 L4 snapshot. Omit for the full
                stored depth.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Typed L4 orderbook snapshot

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_hip4_l4_orderbook(
                symbol, timestamp=timestamp, depth=depth, request_options=request_options
            ),
        )

    async def get_hip4_orderbook(
        self,
        symbol: str,
        *,
        timestamp: int | None = None,
        depth: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponseOrderBook:
        """Get the latest L2 order book snapshot for a HIP-4 outcome side, or at a specific timestamp. Returns L2 depth
        with price, size, and order count at each level. Data available from May 2026.

        Args:
            symbol: HIP-4 coin id (e.g., ``0`` for outcome 0 Yes side, ``1`` for No side). The ``#``-prefixed form
                (``#0``, ``#1``) is also accepted.
            timestamp: Unix timestamp in milliseconds. If not provided, returns latest snapshot.
            depth: Requested price levels per side. The HIP-4 native L2 route is capped at 20 levels per side.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Order book snapshot

        Raises:
            ApiError: Invalid request Authentication required Resource not found Rate limit exceeded ``error`` is
                ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_hip4_orderbook(
                symbol, timestamp=timestamp, depth=depth, request_options=request_options
            ),
        )

    async def get_hip4_orderbook_history(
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
        """Get historical L2 order book snapshots within a time range with cursor pagination. Data available from May
        2026.

        Args:
            symbol: HIP-4 coin id (e.g., ``0`` for outcome 0 Yes side, ``1`` for No side). The ``#``-prefixed form
                (``#0``, ``#1``) is also accepted.
            start: Start timestamp in Unix milliseconds. Defaults to 24h ago.
            end: End timestamp in Unix milliseconds. Defaults to now.
            cursor: Cursor for pagination
            limit: Maximum number of results (default: 100, max: 1000)
            depth: Requested price levels per side. The HIP-4 native L2 route is capped at 20 levels per side.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of order book snapshots

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_hip4_orderbook_history(
                symbol, start=start, end=end, cursor=cursor, limit=limit, depth=depth, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncHip4OutcomesOrderBookWithRawResponse:
        return self._with_raw_response


class Hip4OutcomesOrderBookWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_hip4_l4_diffs(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 1000,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[V1HyperliquidHip4OrderbookL4DiffsResponse, GetHip4L4DiffsErrorBody]:
        """Get per-order diff events for the HIP-4 L4 orderbook. Each diff represents an individual order placement,
        modification, fill, or cancellation. Diff items may include an optional insert_before field (order ID or null):
        for a new ALO order granted queue priority, it names the resting order this one is inserted ahead of within its
        price level. null or absent means tail append. Present on data from 2026-07-21 onward.

        Args:
            symbol: HIP-4 coin id (e.g., ``0`` for outcome 0 Yes side, ``1`` for No side). The ``#``-prefixed form
                (``#0``, ``#1``) is also accepted.
            start: Start of the requested window as a Unix timestamp in milliseconds. ISO 8601 strings are rejected.
            end: End of the requested window as a Unix timestamp in milliseconds. ISO 8601 strings are rejected.
            cursor: Cursor for pagination (use the value from previous response's ``next_cursor``)
            limit: Maximum number of results (default: 1000, max: 10000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/hip4/orderbook/{symbol}/l4/diffs"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int | None]("start", start),
                param[int | None]("end", end),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[V1HyperliquidHip4OrderbookL4DiffsResponse],
            error_mapper=get_hip4_l4_diffs_error_mapper,
            request_options=request_options,
        )

    def get_hip4_l4_history(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: int | None = None,
        limit: int | None = 100,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseL4OrderBookArray, GetHip4L4HistoryErrorBody]:
        """Get historical L4 orderbook checkpoint list for a HIP-4 outcome side. Each checkpoint is a full L4 snapshot
        that can be used as a starting point for replay. The ``limit`` parameter defaults to 100 and is capped at 1000.
        Within each price level, bids and asks are ordered by true queue priority (ALO priority insertions included),
        not by placement time. Depth truncation is by order count, so the orders at a depth cut can differ from
        responses served before 2026-07-21.

        Args:
            symbol: HIP-4 coin id (e.g., ``0`` for outcome 0 Yes side, ``1`` for No side). The ``#``-prefixed form
                (``#0``, ``#1``) is also accepted.
            start: Start of the requested window as a Unix timestamp in milliseconds. ISO 8601 strings are rejected.
            end: End of the requested window as a Unix timestamp in milliseconds. ISO 8601 strings are rejected.
            cursor: Timestamp cursor in Unix milliseconds from the previous response metadata.
            limit: Maximum number of results (default: 100, max: 1000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/hip4/orderbook/{symbol}/l4/history"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int | None]("start", start),
                param[int | None]("end", end),
                param[int | None]("cursor", cursor),
                param[int | None]("limit", limit),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseL4OrderBookArray],
            error_mapper=get_hip4_l4_history_error_mapper,
            request_options=request_options,
        )

    def get_hip4_l4_orderbook(
        self,
        symbol: str,
        *,
        timestamp: int | None = None,
        depth: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseL4OrderBook, GetHip4L4OrderbookErrorBody]:
        """Get the full L4 (individual order-level) orderbook reconstruction for a HIP-4 outcome side. Returns the
        latest snapshot if no timestamp is provided. Within each price level, bids and asks are ordered by true queue
        priority (ALO priority insertions included), not by placement time. Depth truncation is by order count, so the
        orders at a depth cut can differ from responses served before 2026-07-21.

        Args:
            symbol: HIP-4 coin id (e.g., ``0`` for outcome 0 Yes side, ``1`` for No side). The ``#``-prefixed form
                (``#0``, ``#1``) is also accepted.
            timestamp: Unix timestamp in milliseconds for the HIP-4 snapshot. If omitted, returns the latest snapshot.
                ISO 8601 strings are rejected.
            depth: Maximum number of resting orders retained per side for this HIP-4 L4 snapshot. Omit for the full
                stored depth.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/hip4/orderbook/{symbol}/l4"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[param[int | None]("timestamp", timestamp), param[int | None]("depth", depth)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseL4OrderBook],
            error_mapper=get_hip4_l4_orderbook_error_mapper,
            request_options=request_options,
        )

    def get_hip4_orderbook(
        self,
        symbol: str,
        *,
        timestamp: int | None = None,
        depth: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseOrderBook, GetHip4OrderbookErrorBody]:
        """Get the latest L2 order book snapshot for a HIP-4 outcome side, or at a specific timestamp. Returns L2 depth
        with price, size, and order count at each level. Data available from May 2026.

        Args:
            symbol: HIP-4 coin id (e.g., ``0`` for outcome 0 Yes side, ``1`` for No side). The ``#``-prefixed form
                (``#0``, ``#1``) is also accepted.
            timestamp: Unix timestamp in milliseconds. If not provided, returns latest snapshot.
            depth: Requested price levels per side. The HIP-4 native L2 route is capped at 20 levels per side.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/hip4/orderbook/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[param[int | None]("timestamp", timestamp), param[int | None]("depth", depth)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseOrderBook],
            error_mapper=get_hip4_orderbook_error_mapper,
            request_options=request_options,
        )

    def get_hip4_orderbook_history(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: int | None = None,
        limit: int | None = 100,
        depth: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseOrderBookArray, GetHip4OrderbookHistoryErrorBody]:
        """Get historical L2 order book snapshots within a time range with cursor pagination. Data available from May
        2026.

        Args:
            symbol: HIP-4 coin id (e.g., ``0`` for outcome 0 Yes side, ``1`` for No side). The ``#``-prefixed form
                (``#0``, ``#1``) is also accepted.
            start: Start timestamp in Unix milliseconds. Defaults to 24h ago.
            end: End timestamp in Unix milliseconds. Defaults to now.
            cursor: Cursor for pagination
            limit: Maximum number of results (default: 100, max: 1000)
            depth: Requested price levels per side. The HIP-4 native L2 route is capped at 20 levels per side.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/hip4/orderbook/{symbol}/history"),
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
            error_mapper=get_hip4_orderbook_history_error_mapper,
            request_options=request_options,
        )


class AsyncHip4OutcomesOrderBookWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_hip4_l4_diffs(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 1000,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[V1HyperliquidHip4OrderbookL4DiffsResponse, GetHip4L4DiffsErrorBody]:
        """Get per-order diff events for the HIP-4 L4 orderbook. Each diff represents an individual order placement,
        modification, fill, or cancellation. Diff items may include an optional insert_before field (order ID or null):
        for a new ALO order granted queue priority, it names the resting order this one is inserted ahead of within its
        price level. null or absent means tail append. Present on data from 2026-07-21 onward.

        Args:
            symbol: HIP-4 coin id (e.g., ``0`` for outcome 0 Yes side, ``1`` for No side). The ``#``-prefixed form
                (``#0``, ``#1``) is also accepted.
            start: Start of the requested window as a Unix timestamp in milliseconds. ISO 8601 strings are rejected.
            end: End of the requested window as a Unix timestamp in milliseconds. ISO 8601 strings are rejected.
            cursor: Cursor for pagination (use the value from previous response's ``next_cursor``)
            limit: Maximum number of results (default: 1000, max: 10000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/hip4/orderbook/{symbol}/l4/diffs"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int | None]("start", start),
                param[int | None]("end", end),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[V1HyperliquidHip4OrderbookL4DiffsResponse],
            error_mapper=get_hip4_l4_diffs_error_mapper,
            request_options=request_options,
        )

    async def get_hip4_l4_history(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: int | None = None,
        limit: int | None = 100,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseL4OrderBookArray, GetHip4L4HistoryErrorBody]:
        """Get historical L4 orderbook checkpoint list for a HIP-4 outcome side. Each checkpoint is a full L4 snapshot
        that can be used as a starting point for replay. The ``limit`` parameter defaults to 100 and is capped at 1000.
        Within each price level, bids and asks are ordered by true queue priority (ALO priority insertions included),
        not by placement time. Depth truncation is by order count, so the orders at a depth cut can differ from
        responses served before 2026-07-21.

        Args:
            symbol: HIP-4 coin id (e.g., ``0`` for outcome 0 Yes side, ``1`` for No side). The ``#``-prefixed form
                (``#0``, ``#1``) is also accepted.
            start: Start of the requested window as a Unix timestamp in milliseconds. ISO 8601 strings are rejected.
            end: End of the requested window as a Unix timestamp in milliseconds. ISO 8601 strings are rejected.
            cursor: Timestamp cursor in Unix milliseconds from the previous response metadata.
            limit: Maximum number of results (default: 100, max: 1000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/hip4/orderbook/{symbol}/l4/history"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int | None]("start", start),
                param[int | None]("end", end),
                param[int | None]("cursor", cursor),
                param[int | None]("limit", limit),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseL4OrderBookArray],
            error_mapper=get_hip4_l4_history_error_mapper,
            request_options=request_options,
        )

    async def get_hip4_l4_orderbook(
        self,
        symbol: str,
        *,
        timestamp: int | None = None,
        depth: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseL4OrderBook, GetHip4L4OrderbookErrorBody]:
        """Get the full L4 (individual order-level) orderbook reconstruction for a HIP-4 outcome side. Returns the
        latest snapshot if no timestamp is provided. Within each price level, bids and asks are ordered by true queue
        priority (ALO priority insertions included), not by placement time. Depth truncation is by order count, so the
        orders at a depth cut can differ from responses served before 2026-07-21.

        Args:
            symbol: HIP-4 coin id (e.g., ``0`` for outcome 0 Yes side, ``1`` for No side). The ``#``-prefixed form
                (``#0``, ``#1``) is also accepted.
            timestamp: Unix timestamp in milliseconds for the HIP-4 snapshot. If omitted, returns the latest snapshot.
                ISO 8601 strings are rejected.
            depth: Maximum number of resting orders retained per side for this HIP-4 L4 snapshot. Omit for the full
                stored depth.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/hip4/orderbook/{symbol}/l4"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[param[int | None]("timestamp", timestamp), param[int | None]("depth", depth)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseL4OrderBook],
            error_mapper=get_hip4_l4_orderbook_error_mapper,
            request_options=request_options,
        )

    async def get_hip4_orderbook(
        self,
        symbol: str,
        *,
        timestamp: int | None = None,
        depth: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseOrderBook, GetHip4OrderbookErrorBody]:
        """Get the latest L2 order book snapshot for a HIP-4 outcome side, or at a specific timestamp. Returns L2 depth
        with price, size, and order count at each level. Data available from May 2026.

        Args:
            symbol: HIP-4 coin id (e.g., ``0`` for outcome 0 Yes side, ``1`` for No side). The ``#``-prefixed form
                (``#0``, ``#1``) is also accepted.
            timestamp: Unix timestamp in milliseconds. If not provided, returns latest snapshot.
            depth: Requested price levels per side. The HIP-4 native L2 route is capped at 20 levels per side.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/hip4/orderbook/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[param[int | None]("timestamp", timestamp), param[int | None]("depth", depth)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseOrderBook],
            error_mapper=get_hip4_orderbook_error_mapper,
            request_options=request_options,
        )

    async def get_hip4_orderbook_history(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: int | None = None,
        limit: int | None = 100,
        depth: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseOrderBookArray, GetHip4OrderbookHistoryErrorBody]:
        """Get historical L2 order book snapshots within a time range with cursor pagination. Data available from May
        2026.

        Args:
            symbol: HIP-4 coin id (e.g., ``0`` for outcome 0 Yes side, ``1`` for No side). The ``#``-prefixed form
                (``#0``, ``#1``) is also accepted.
            start: Start timestamp in Unix milliseconds. Defaults to 24h ago.
            end: End timestamp in Unix milliseconds. Defaults to now.
            cursor: Cursor for pagination
            limit: Maximum number of results (default: 100, max: 1000)
            depth: Requested price levels per side. The HIP-4 native L2 route is capped at 20 levels per side.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/hip4/orderbook/{symbol}/history"),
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
            error_mapper=get_hip4_orderbook_history_error_mapper,
            request_options=request_options,
        )
