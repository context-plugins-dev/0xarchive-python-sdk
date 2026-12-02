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
from ..errors.get_hyperliquid_full_depth_l2_diffs_error import (
    GetHyperliquidFullDepthL2DiffsErrorBody,
    get_hyperliquid_full_depth_l2_diffs_error_mapper,
)
from ..errors.get_hyperliquid_full_depth_l2_history_error import (
    GetHyperliquidFullDepthL2HistoryErrorBody,
    get_hyperliquid_full_depth_l2_history_error_mapper,
)
from ..errors.get_hyperliquid_full_depth_l2_orderbook_error import (
    GetHyperliquidFullDepthL2OrderbookErrorBody,
    get_hyperliquid_full_depth_l2_orderbook_error_mapper,
)
from ..models.api_response_full_depth_l2_order_book import ApiResponseFullDepthL2OrderBook
from ..models.api_response_full_depth_l2_order_book_array import ApiResponseFullDepthL2OrderBookArray
from ..models.api_response_l2_order_book_diff_array import ApiResponseL2OrderBookDiffArray
from ..server.server import Server


class HyperliquidFullDepthL2OrderBook:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = HyperliquidFullDepthL2OrderBookWithRawResponse(client, server, auth)

    def get_hyperliquid_full_depth_l2_diffs(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponseL2OrderBookDiffArray:
        """Get tick-level aggregate L2 diffs derived from L4 deltas for Hyperliquid.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            start: Start timestamp in Unix milliseconds. Defaults to 24h ago.
            end: End timestamp in Unix milliseconds. Defaults to now.
            cursor: Cursor for pagination in ``timestamp_ms_block_number`` form from the previous response's
                ``next_cursor``.
            limit: Maximum number of diff events (default: 100, max: 1000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Full-depth L2 diff events

        Raises:
            ApiError: Invalid request Authentication required Resource not found Rate limit exceeded ``error`` is
                ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_hyperliquid_full_depth_l2_diffs(
                symbol, start=start, end=end, cursor=cursor, limit=limit, request_options=request_options
            ),
        )

    def get_hyperliquid_full_depth_l2_history(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: int | None = None,
        limit: int | None = 100,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponseFullDepthL2OrderBookArray:
        """Get paginated full-depth L2 checkpoint snapshots derived from L4 data for Hyperliquid from March 10, 2026
        onward. The route returns full checkpoint depth; it does not currently accept a per-request depth override.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            start: Start timestamp in Unix milliseconds. Defaults to 24h ago.
            end: End timestamp in Unix milliseconds. Defaults to now.
            cursor: Cursor for pagination (timestamp from previous response's ``next_cursor``)
            limit: Maximum number of checkpoint snapshots (default: 100, max: 1000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Full-depth L2 checkpoint snapshots

        Raises:
            ApiError: Invalid request Authentication required Resource not found Rate limit exceeded ``error`` is
                ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_hyperliquid_full_depth_l2_history(
                symbol, start=start, end=end, cursor=cursor, limit=limit, request_options=request_options
            ),
        )

    def get_hyperliquid_full_depth_l2_orderbook(
        self,
        symbol: str,
        *,
        timestamp: int | None = None,
        depth: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponseFullDepthL2OrderBook:
        """Get a full-depth aggregated L2 order book snapshot derived from L4 data for Hyperliquid. Use this route when
        you need full-depth aggregated L2 from March 10, 2026 onward. The native /orderbook route remains capped at 20
        venue-native levels.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            timestamp: Unix timestamp in milliseconds. If not provided, returns the latest full-depth L2 snapshot.
            depth: Requested aggregated L2 levels per side. This dedicated route returns all available aggregated levels
                for the selected symbol and checkpoint.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Full-depth L2 order book snapshot

        Raises:
            ApiError: Invalid request Authentication required Resource not found Rate limit exceeded ``error`` is
                ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_hyperliquid_full_depth_l2_orderbook(
                symbol, timestamp=timestamp, depth=depth, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> HyperliquidFullDepthL2OrderBookWithRawResponse:
        return self._with_raw_response


class AsyncHyperliquidFullDepthL2OrderBook:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncHyperliquidFullDepthL2OrderBookWithRawResponse(client, server, auth)

    async def get_hyperliquid_full_depth_l2_diffs(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponseL2OrderBookDiffArray:
        """Get tick-level aggregate L2 diffs derived from L4 deltas for Hyperliquid.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            start: Start timestamp in Unix milliseconds. Defaults to 24h ago.
            end: End timestamp in Unix milliseconds. Defaults to now.
            cursor: Cursor for pagination in ``timestamp_ms_block_number`` form from the previous response's
                ``next_cursor``.
            limit: Maximum number of diff events (default: 100, max: 1000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Full-depth L2 diff events

        Raises:
            ApiError: Invalid request Authentication required Resource not found Rate limit exceeded ``error`` is
                ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_hyperliquid_full_depth_l2_diffs(
                symbol, start=start, end=end, cursor=cursor, limit=limit, request_options=request_options
            ),
        )

    async def get_hyperliquid_full_depth_l2_history(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: int | None = None,
        limit: int | None = 100,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponseFullDepthL2OrderBookArray:
        """Get paginated full-depth L2 checkpoint snapshots derived from L4 data for Hyperliquid from March 10, 2026
        onward. The route returns full checkpoint depth; it does not currently accept a per-request depth override.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            start: Start timestamp in Unix milliseconds. Defaults to 24h ago.
            end: End timestamp in Unix milliseconds. Defaults to now.
            cursor: Cursor for pagination (timestamp from previous response's ``next_cursor``)
            limit: Maximum number of checkpoint snapshots (default: 100, max: 1000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Full-depth L2 checkpoint snapshots

        Raises:
            ApiError: Invalid request Authentication required Resource not found Rate limit exceeded ``error`` is
                ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_hyperliquid_full_depth_l2_history(
                symbol, start=start, end=end, cursor=cursor, limit=limit, request_options=request_options
            ),
        )

    async def get_hyperliquid_full_depth_l2_orderbook(
        self,
        symbol: str,
        *,
        timestamp: int | None = None,
        depth: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponseFullDepthL2OrderBook:
        """Get a full-depth aggregated L2 order book snapshot derived from L4 data for Hyperliquid. Use this route when
        you need full-depth aggregated L2 from March 10, 2026 onward. The native /orderbook route remains capped at 20
        venue-native levels.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            timestamp: Unix timestamp in milliseconds. If not provided, returns the latest full-depth L2 snapshot.
            depth: Requested aggregated L2 levels per side. This dedicated route returns all available aggregated levels
                for the selected symbol and checkpoint.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Full-depth L2 order book snapshot

        Raises:
            ApiError: Invalid request Authentication required Resource not found Rate limit exceeded ``error`` is
                ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_hyperliquid_full_depth_l2_orderbook(
                symbol, timestamp=timestamp, depth=depth, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncHyperliquidFullDepthL2OrderBookWithRawResponse:
        return self._with_raw_response


class HyperliquidFullDepthL2OrderBookWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_hyperliquid_full_depth_l2_diffs(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseL2OrderBookDiffArray, GetHyperliquidFullDepthL2DiffsErrorBody]:
        """Get tick-level aggregate L2 diffs derived from L4 deltas for Hyperliquid.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            start: Start timestamp in Unix milliseconds. Defaults to 24h ago.
            end: End timestamp in Unix milliseconds. Defaults to now.
            cursor: Cursor for pagination in ``timestamp_ms_block_number`` form from the previous response's
                ``next_cursor``.
            limit: Maximum number of diff events (default: 100, max: 1000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/orderbook/{symbol}/l2/diffs"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int | None]("start", start),
                param[int | None]("end", end),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseL2OrderBookDiffArray],
            error_mapper=get_hyperliquid_full_depth_l2_diffs_error_mapper,
            request_options=request_options,
        )

    def get_hyperliquid_full_depth_l2_history(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: int | None = None,
        limit: int | None = 100,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseFullDepthL2OrderBookArray, GetHyperliquidFullDepthL2HistoryErrorBody]:
        """Get paginated full-depth L2 checkpoint snapshots derived from L4 data for Hyperliquid from March 10, 2026
        onward. The route returns full checkpoint depth; it does not currently accept a per-request depth override.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            start: Start timestamp in Unix milliseconds. Defaults to 24h ago.
            end: End timestamp in Unix milliseconds. Defaults to now.
            cursor: Cursor for pagination (timestamp from previous response's ``next_cursor``)
            limit: Maximum number of checkpoint snapshots (default: 100, max: 1000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/orderbook/{symbol}/l2/history"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int | None]("start", start),
                param[int | None]("end", end),
                param[int | None]("cursor", cursor),
                param[int | None]("limit", limit),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseFullDepthL2OrderBookArray],
            error_mapper=get_hyperliquid_full_depth_l2_history_error_mapper,
            request_options=request_options,
        )

    def get_hyperliquid_full_depth_l2_orderbook(
        self,
        symbol: str,
        *,
        timestamp: int | None = None,
        depth: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseFullDepthL2OrderBook, GetHyperliquidFullDepthL2OrderbookErrorBody]:
        """Get a full-depth aggregated L2 order book snapshot derived from L4 data for Hyperliquid. Use this route when
        you need full-depth aggregated L2 from March 10, 2026 onward. The native /orderbook route remains capped at 20
        venue-native levels.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            timestamp: Unix timestamp in milliseconds. If not provided, returns the latest full-depth L2 snapshot.
            depth: Requested aggregated L2 levels per side. This dedicated route returns all available aggregated levels
                for the selected symbol and checkpoint.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/orderbook/{symbol}/l2"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[param[int | None]("timestamp", timestamp), param[int | None]("depth", depth)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseFullDepthL2OrderBook],
            error_mapper=get_hyperliquid_full_depth_l2_orderbook_error_mapper,
            request_options=request_options,
        )


class AsyncHyperliquidFullDepthL2OrderBookWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_hyperliquid_full_depth_l2_diffs(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseL2OrderBookDiffArray, GetHyperliquidFullDepthL2DiffsErrorBody]:
        """Get tick-level aggregate L2 diffs derived from L4 deltas for Hyperliquid.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            start: Start timestamp in Unix milliseconds. Defaults to 24h ago.
            end: End timestamp in Unix milliseconds. Defaults to now.
            cursor: Cursor for pagination in ``timestamp_ms_block_number`` form from the previous response's
                ``next_cursor``.
            limit: Maximum number of diff events (default: 100, max: 1000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/orderbook/{symbol}/l2/diffs"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int | None]("start", start),
                param[int | None]("end", end),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseL2OrderBookDiffArray],
            error_mapper=get_hyperliquid_full_depth_l2_diffs_error_mapper,
            request_options=request_options,
        )

    async def get_hyperliquid_full_depth_l2_history(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: int | None = None,
        limit: int | None = 100,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseFullDepthL2OrderBookArray, GetHyperliquidFullDepthL2HistoryErrorBody]:
        """Get paginated full-depth L2 checkpoint snapshots derived from L4 data for Hyperliquid from March 10, 2026
        onward. The route returns full checkpoint depth; it does not currently accept a per-request depth override.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            start: Start timestamp in Unix milliseconds. Defaults to 24h ago.
            end: End timestamp in Unix milliseconds. Defaults to now.
            cursor: Cursor for pagination (timestamp from previous response's ``next_cursor``)
            limit: Maximum number of checkpoint snapshots (default: 100, max: 1000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/orderbook/{symbol}/l2/history"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int | None]("start", start),
                param[int | None]("end", end),
                param[int | None]("cursor", cursor),
                param[int | None]("limit", limit),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseFullDepthL2OrderBookArray],
            error_mapper=get_hyperliquid_full_depth_l2_history_error_mapper,
            request_options=request_options,
        )

    async def get_hyperliquid_full_depth_l2_orderbook(
        self,
        symbol: str,
        *,
        timestamp: int | None = None,
        depth: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseFullDepthL2OrderBook, GetHyperliquidFullDepthL2OrderbookErrorBody]:
        """Get a full-depth aggregated L2 order book snapshot derived from L4 data for Hyperliquid. Use this route when
        you need full-depth aggregated L2 from March 10, 2026 onward. The native /orderbook route remains capped at 20
        venue-native levels.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            timestamp: Unix timestamp in milliseconds. If not provided, returns the latest full-depth L2 snapshot.
            depth: Requested aggregated L2 levels per side. This dedicated route returns all available aggregated levels
                for the selected symbol and checkpoint.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/orderbook/{symbol}/l2"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[param[int | None]("timestamp", timestamp), param[int | None]("depth", depth)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseFullDepthL2OrderBook],
            error_mapper=get_hyperliquid_full_depth_l2_orderbook_error_mapper,
            request_options=request_options,
        )
