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
from ..errors.get_hip3_orderbook_error import GetHip3OrderbookErrorBody, get_hip3_orderbook_error_mapper
from ..errors.get_hip3_orderbook_history_error import (
    GetHip3OrderbookHistoryErrorBody,
    get_hip3_orderbook_history_error_mapper,
)
from ..models.api_response_order_book import ApiResponseOrderBook
from ..models.api_response_order_book_array import ApiResponseOrderBookArray
from ..server.server import Server


class Hip3BuilderPerpsOrderBook:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = Hip3BuilderPerpsOrderBookWithRawResponse(client, server, auth)

    def get_hip3_orderbook(
        self,
        symbol: str,
        *,
        timestamp: int | None = None,
        depth: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponseOrderBook:
        """Get the latest venue-native HIP-3 L2 order book snapshot, or a snapshot at a specific timestamp. This native
        route is capped at the 20 price levels per side provided by Hyperliquid source snapshots. Use
        ``/v1/hyperliquid/hip3/orderbook/{symbol}/l2`` for full-depth aggregated L2 derived from L4. Coverage is
        symbol-specific; inspect ``/v1/symbols`` ``coverage_by_type.orderbook`` before relying on historical
        availability.

        Args:
            symbol: HIP-3 symbol name (e.g., xyz:XYZ100)
            timestamp: Unix timestamp in milliseconds. If not provided, returns latest snapshot.
            depth: Requested price levels per side for this native venue snapshot. Hyperliquid native L2 data is capped
                at 20 levels per side; values above 20 do not return full depth on this route. Use the /l2 routes for
                full-depth aggregated L2.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Order book snapshot

        Raises:
            ApiError: Invalid request Authentication required Resource not found Rate limit exceeded ``error`` is
                ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_hip3_orderbook(
                symbol, timestamp=timestamp, depth=depth, request_options=request_options
            ),
        )

    def get_hip3_orderbook_history(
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
        """Get historical venue-native HIP-3 L2 order book snapshots within a time range. Historical windows use
        ``start`` and ``end`` Unix-millisecond query parameters. This native route is capped at 20 price levels per
        side; use ``/v1/hyperliquid/hip3/orderbook/{symbol}/l2/history`` for full-depth checkpoint history derived from
        L4.

        Args:
            symbol: Trading pair symbol (e.g., km:US500, xyz:XYZ100). HIP-3 symbols are case-sensitive.
            start: Start timestamp in Unix milliseconds. Defaults to 24h ago.
            end: End timestamp in Unix milliseconds. Defaults to now.
            cursor: Cursor for pagination
            limit: Maximum number of results (default: 100, max: 1000)
            depth: Requested price levels per side for this native venue snapshot. Hyperliquid native L2 data is capped
                at 20 levels per side; values above 20 do not return full depth on this route. Use the /l2 routes for
                full-depth aggregated L2.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of order book snapshots

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_hip3_orderbook_history(
                symbol, start=start, end=end, cursor=cursor, limit=limit, depth=depth, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> Hip3BuilderPerpsOrderBookWithRawResponse:
        return self._with_raw_response


class AsyncHip3BuilderPerpsOrderBook:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncHip3BuilderPerpsOrderBookWithRawResponse(client, server, auth)

    async def get_hip3_orderbook(
        self,
        symbol: str,
        *,
        timestamp: int | None = None,
        depth: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponseOrderBook:
        """Get the latest venue-native HIP-3 L2 order book snapshot, or a snapshot at a specific timestamp. This native
        route is capped at the 20 price levels per side provided by Hyperliquid source snapshots. Use
        ``/v1/hyperliquid/hip3/orderbook/{symbol}/l2`` for full-depth aggregated L2 derived from L4. Coverage is
        symbol-specific; inspect ``/v1/symbols`` ``coverage_by_type.orderbook`` before relying on historical
        availability.

        Args:
            symbol: HIP-3 symbol name (e.g., xyz:XYZ100)
            timestamp: Unix timestamp in milliseconds. If not provided, returns latest snapshot.
            depth: Requested price levels per side for this native venue snapshot. Hyperliquid native L2 data is capped
                at 20 levels per side; values above 20 do not return full depth on this route. Use the /l2 routes for
                full-depth aggregated L2.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Order book snapshot

        Raises:
            ApiError: Invalid request Authentication required Resource not found Rate limit exceeded ``error`` is
                ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_hip3_orderbook(
                symbol, timestamp=timestamp, depth=depth, request_options=request_options
            ),
        )

    async def get_hip3_orderbook_history(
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
        """Get historical venue-native HIP-3 L2 order book snapshots within a time range. Historical windows use
        ``start`` and ``end`` Unix-millisecond query parameters. This native route is capped at 20 price levels per
        side; use ``/v1/hyperliquid/hip3/orderbook/{symbol}/l2/history`` for full-depth checkpoint history derived from
        L4.

        Args:
            symbol: Trading pair symbol (e.g., km:US500, xyz:XYZ100). HIP-3 symbols are case-sensitive.
            start: Start timestamp in Unix milliseconds. Defaults to 24h ago.
            end: End timestamp in Unix milliseconds. Defaults to now.
            cursor: Cursor for pagination
            limit: Maximum number of results (default: 100, max: 1000)
            depth: Requested price levels per side for this native venue snapshot. Hyperliquid native L2 data is capped
                at 20 levels per side; values above 20 do not return full depth on this route. Use the /l2 routes for
                full-depth aggregated L2.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of order book snapshots

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_hip3_orderbook_history(
                symbol, start=start, end=end, cursor=cursor, limit=limit, depth=depth, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncHip3BuilderPerpsOrderBookWithRawResponse:
        return self._with_raw_response


class Hip3BuilderPerpsOrderBookWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_hip3_orderbook(
        self,
        symbol: str,
        *,
        timestamp: int | None = None,
        depth: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseOrderBook, GetHip3OrderbookErrorBody]:
        """Get the latest venue-native HIP-3 L2 order book snapshot, or a snapshot at a specific timestamp. This native
        route is capped at the 20 price levels per side provided by Hyperliquid source snapshots. Use
        ``/v1/hyperliquid/hip3/orderbook/{symbol}/l2`` for full-depth aggregated L2 derived from L4. Coverage is
        symbol-specific; inspect ``/v1/symbols`` ``coverage_by_type.orderbook`` before relying on historical
        availability.

        Args:
            symbol: HIP-3 symbol name (e.g., xyz:XYZ100)
            timestamp: Unix timestamp in milliseconds. If not provided, returns latest snapshot.
            depth: Requested price levels per side for this native venue snapshot. Hyperliquid native L2 data is capped
                at 20 levels per side; values above 20 do not return full depth on this route. Use the /l2 routes for
                full-depth aggregated L2.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/hip3/orderbook/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[param[int | None]("timestamp", timestamp), param[int | None]("depth", depth)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseOrderBook],
            error_mapper=get_hip3_orderbook_error_mapper,
            request_options=request_options,
        )

    def get_hip3_orderbook_history(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: int | None = None,
        limit: int | None = 100,
        depth: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseOrderBookArray, GetHip3OrderbookHistoryErrorBody]:
        """Get historical venue-native HIP-3 L2 order book snapshots within a time range. Historical windows use
        ``start`` and ``end`` Unix-millisecond query parameters. This native route is capped at 20 price levels per
        side; use ``/v1/hyperliquid/hip3/orderbook/{symbol}/l2/history`` for full-depth checkpoint history derived from
        L4.

        Args:
            symbol: Trading pair symbol (e.g., km:US500, xyz:XYZ100). HIP-3 symbols are case-sensitive.
            start: Start timestamp in Unix milliseconds. Defaults to 24h ago.
            end: End timestamp in Unix milliseconds. Defaults to now.
            cursor: Cursor for pagination
            limit: Maximum number of results (default: 100, max: 1000)
            depth: Requested price levels per side for this native venue snapshot. Hyperliquid native L2 data is capped
                at 20 levels per side; values above 20 do not return full depth on this route. Use the /l2 routes for
                full-depth aggregated L2.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/hip3/orderbook/{symbol}/history"),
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
            error_mapper=get_hip3_orderbook_history_error_mapper,
            request_options=request_options,
        )


class AsyncHip3BuilderPerpsOrderBookWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_hip3_orderbook(
        self,
        symbol: str,
        *,
        timestamp: int | None = None,
        depth: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseOrderBook, GetHip3OrderbookErrorBody]:
        """Get the latest venue-native HIP-3 L2 order book snapshot, or a snapshot at a specific timestamp. This native
        route is capped at the 20 price levels per side provided by Hyperliquid source snapshots. Use
        ``/v1/hyperliquid/hip3/orderbook/{symbol}/l2`` for full-depth aggregated L2 derived from L4. Coverage is
        symbol-specific; inspect ``/v1/symbols`` ``coverage_by_type.orderbook`` before relying on historical
        availability.

        Args:
            symbol: HIP-3 symbol name (e.g., xyz:XYZ100)
            timestamp: Unix timestamp in milliseconds. If not provided, returns latest snapshot.
            depth: Requested price levels per side for this native venue snapshot. Hyperliquid native L2 data is capped
                at 20 levels per side; values above 20 do not return full depth on this route. Use the /l2 routes for
                full-depth aggregated L2.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/hip3/orderbook/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[param[int | None]("timestamp", timestamp), param[int | None]("depth", depth)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseOrderBook],
            error_mapper=get_hip3_orderbook_error_mapper,
            request_options=request_options,
        )

    async def get_hip3_orderbook_history(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: int | None = None,
        limit: int | None = 100,
        depth: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseOrderBookArray, GetHip3OrderbookHistoryErrorBody]:
        """Get historical venue-native HIP-3 L2 order book snapshots within a time range. Historical windows use
        ``start`` and ``end`` Unix-millisecond query parameters. This native route is capped at 20 price levels per
        side; use ``/v1/hyperliquid/hip3/orderbook/{symbol}/l2/history`` for full-depth checkpoint history derived from
        L4.

        Args:
            symbol: Trading pair symbol (e.g., km:US500, xyz:XYZ100). HIP-3 symbols are case-sensitive.
            start: Start timestamp in Unix milliseconds. Defaults to 24h ago.
            end: End timestamp in Unix milliseconds. Defaults to now.
            cursor: Cursor for pagination
            limit: Maximum number of results (default: 100, max: 1000)
            depth: Requested price levels per side for this native venue snapshot. Hyperliquid native L2 data is capped
                at 20 levels per side; values above 20 do not return full depth on this route. Use the /l2 routes for
                full-depth aggregated L2.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/hip3/orderbook/{symbol}/history"),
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
            error_mapper=get_hip3_orderbook_history_error_mapper,
            request_options=request_options,
        )
