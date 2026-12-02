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
from ..errors.get_lighter_orderbook_error import GetLighterOrderbookErrorBody, get_lighter_orderbook_error_mapper
from ..errors.get_lighter_orderbook_history_error import (
    GetLighterOrderbookHistoryErrorBody,
    get_lighter_orderbook_history_error_mapper,
)
from ..models.api_response_order_book import ApiResponseOrderBook
from ..models.api_response_order_book_array import ApiResponseOrderBookArray
from ..models.enums.granularity0_x_archive_lighter_l3_order_book_api import (
    Granularity0XArchiveLighterL3OrderBookApi,
    Granularity0XArchiveLighterL3OrderBookApiOrStr,
)
from ..server.server import Server


class LighterOrderBook:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = LighterOrderBookWithRawResponse(client, server, auth)

    def get_lighter_orderbook(
        self,
        symbol: str,
        *,
        timestamp: int | None = None,
        depth: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponseOrderBook:
        """Get the latest order book snapshot for a coin, or at a specific timestamp. Returns L2 depth with price, size,
        and order count at each level. Tick-level resolution.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH)
            timestamp: Unix timestamp in milliseconds. If not provided, returns latest snapshot.
            depth: Requested price levels per side. The Lighter native L2 route includes all served levels.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Order book snapshot

        Raises:
            ApiError: Invalid request Authentication required Resource not found Rate limit exceeded ``error`` is
                ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_lighter_orderbook(
                symbol, timestamp=timestamp, depth=depth, request_options=request_options
            ),
        )

    def get_lighter_orderbook_history(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: int | None = None,
        limit: int | None = 100,
        depth: int | None = None,
        granularity: (
            Granularity0XArchiveLighterL3OrderBookApiOrStr | None
        ) = Granularity0XArchiveLighterL3OrderBookApi.CHECKPOINT,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponseOrderBookArray:
        """Get historical order book snapshots within a time range with configurable resolution. Checkpoint history
        starts January 29, 2026; 30s/10s/1s start January 30, 2026. Use 'granularity' parameter to control data
        resolution.

        **Tick-Level Data:** When ``granularity=tick``, the response format changes. Instead of returning snapshots in
        the ``data`` array, it returns:
        - ``checkpoint``: Full orderbook state at the start of the time range
        - ``deltas``: Array of incremental changes to apply to the checkpoint

        This is the most efficient format for reconstructing high-frequency orderbook states. Use the SDK's
        ``OrderBookReconstructor`` class for client-side reconstruction.

        Args:
            symbol: Trading pair symbol (e.g., ETH, BTC)
            start: Start timestamp in Unix milliseconds. Defaults to 24h ago.
            end: End timestamp in Unix milliseconds. Defaults to now.
            cursor: Cursor for pagination
            limit: Maximum number of results (default: 100, max: 1000)
            depth: Requested price levels per side. The Lighter native L2 route includes all served levels.
            granularity: Data resolution: checkpoint (1min, default), 30s, 10s, 1s, tick. Checkpoint history starts
                January 29, 2026; 30s/10s/1s start January 30, 2026. Billed per row returned (about 1 credit per 1,000
                rows, minimum 1 credit per request). Higher resolutions return more rows. **Note:** When
                granularity=tick, the response format changes to return ``checkpoint`` and ``deltas`` instead of a
                ``data`` array.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of order book snapshots

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_lighter_orderbook_history(
                symbol,
                start=start,
                end=end,
                cursor=cursor,
                limit=limit,
                depth=depth,
                granularity=granularity,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> LighterOrderBookWithRawResponse:
        return self._with_raw_response


class AsyncLighterOrderBook:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncLighterOrderBookWithRawResponse(client, server, auth)

    async def get_lighter_orderbook(
        self,
        symbol: str,
        *,
        timestamp: int | None = None,
        depth: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponseOrderBook:
        """Get the latest order book snapshot for a coin, or at a specific timestamp. Returns L2 depth with price, size,
        and order count at each level. Tick-level resolution.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH)
            timestamp: Unix timestamp in milliseconds. If not provided, returns latest snapshot.
            depth: Requested price levels per side. The Lighter native L2 route includes all served levels.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Order book snapshot

        Raises:
            ApiError: Invalid request Authentication required Resource not found Rate limit exceeded ``error`` is
                ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_lighter_orderbook(
                symbol, timestamp=timestamp, depth=depth, request_options=request_options
            ),
        )

    async def get_lighter_orderbook_history(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: int | None = None,
        limit: int | None = 100,
        depth: int | None = None,
        granularity: (
            Granularity0XArchiveLighterL3OrderBookApiOrStr | None
        ) = Granularity0XArchiveLighterL3OrderBookApi.CHECKPOINT,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponseOrderBookArray:
        """Get historical order book snapshots within a time range with configurable resolution. Checkpoint history
        starts January 29, 2026; 30s/10s/1s start January 30, 2026. Use 'granularity' parameter to control data
        resolution.

        **Tick-Level Data:** When ``granularity=tick``, the response format changes. Instead of returning snapshots in
        the ``data`` array, it returns:
        - ``checkpoint``: Full orderbook state at the start of the time range
        - ``deltas``: Array of incremental changes to apply to the checkpoint

        This is the most efficient format for reconstructing high-frequency orderbook states. Use the SDK's
        ``OrderBookReconstructor`` class for client-side reconstruction.

        Args:
            symbol: Trading pair symbol (e.g., ETH, BTC)
            start: Start timestamp in Unix milliseconds. Defaults to 24h ago.
            end: End timestamp in Unix milliseconds. Defaults to now.
            cursor: Cursor for pagination
            limit: Maximum number of results (default: 100, max: 1000)
            depth: Requested price levels per side. The Lighter native L2 route includes all served levels.
            granularity: Data resolution: checkpoint (1min, default), 30s, 10s, 1s, tick. Checkpoint history starts
                January 29, 2026; 30s/10s/1s start January 30, 2026. Billed per row returned (about 1 credit per 1,000
                rows, minimum 1 credit per request). Higher resolutions return more rows. **Note:** When
                granularity=tick, the response format changes to return ``checkpoint`` and ``deltas`` instead of a
                ``data`` array.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of order book snapshots

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_lighter_orderbook_history(
                symbol,
                start=start,
                end=end,
                cursor=cursor,
                limit=limit,
                depth=depth,
                granularity=granularity,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncLighterOrderBookWithRawResponse:
        return self._with_raw_response


class LighterOrderBookWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_lighter_orderbook(
        self,
        symbol: str,
        *,
        timestamp: int | None = None,
        depth: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseOrderBook, GetLighterOrderbookErrorBody]:
        """Get the latest order book snapshot for a coin, or at a specific timestamp. Returns L2 depth with price, size,
        and order count at each level. Tick-level resolution.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH)
            timestamp: Unix timestamp in milliseconds. If not provided, returns latest snapshot.
            depth: Requested price levels per side. The Lighter native L2 route includes all served levels.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/lighter/orderbook/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[param[int | None]("timestamp", timestamp), param[int | None]("depth", depth)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseOrderBook],
            error_mapper=get_lighter_orderbook_error_mapper,
            request_options=request_options,
        )

    def get_lighter_orderbook_history(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: int | None = None,
        limit: int | None = 100,
        depth: int | None = None,
        granularity: (
            Granularity0XArchiveLighterL3OrderBookApiOrStr | None
        ) = Granularity0XArchiveLighterL3OrderBookApi.CHECKPOINT,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseOrderBookArray, GetLighterOrderbookHistoryErrorBody]:
        """Get historical order book snapshots within a time range with configurable resolution. Checkpoint history
        starts January 29, 2026; 30s/10s/1s start January 30, 2026. Use 'granularity' parameter to control data
        resolution.

        **Tick-Level Data:** When ``granularity=tick``, the response format changes. Instead of returning snapshots in
        the ``data`` array, it returns:
        - ``checkpoint``: Full orderbook state at the start of the time range
        - ``deltas``: Array of incremental changes to apply to the checkpoint

        This is the most efficient format for reconstructing high-frequency orderbook states. Use the SDK's
        ``OrderBookReconstructor`` class for client-side reconstruction.

        Args:
            symbol: Trading pair symbol (e.g., ETH, BTC)
            start: Start timestamp in Unix milliseconds. Defaults to 24h ago.
            end: End timestamp in Unix milliseconds. Defaults to now.
            cursor: Cursor for pagination
            limit: Maximum number of results (default: 100, max: 1000)
            depth: Requested price levels per side. The Lighter native L2 route includes all served levels.
            granularity: Data resolution: checkpoint (1min, default), 30s, 10s, 1s, tick. Checkpoint history starts
                January 29, 2026; 30s/10s/1s start January 30, 2026. Billed per row returned (about 1 credit per 1,000
                rows, minimum 1 credit per request). Higher resolutions return more rows. **Note:** When
                granularity=tick, the response format changes to return ``checkpoint`` and ``deltas`` instead of a
                ``data`` array.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/lighter/orderbook/{symbol}/history"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int | None]("start", start),
                param[int | None]("end", end),
                param[int | None]("cursor", cursor),
                param[int | None]("limit", limit),
                param[int | None]("depth", depth),
                param[Granularity0XArchiveLighterL3OrderBookApiOrStr | None]("granularity", granularity),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseOrderBookArray],
            error_mapper=get_lighter_orderbook_history_error_mapper,
            request_options=request_options,
        )


class AsyncLighterOrderBookWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_lighter_orderbook(
        self,
        symbol: str,
        *,
        timestamp: int | None = None,
        depth: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseOrderBook, GetLighterOrderbookErrorBody]:
        """Get the latest order book snapshot for a coin, or at a specific timestamp. Returns L2 depth with price, size,
        and order count at each level. Tick-level resolution.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH)
            timestamp: Unix timestamp in milliseconds. If not provided, returns latest snapshot.
            depth: Requested price levels per side. The Lighter native L2 route includes all served levels.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/lighter/orderbook/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[param[int | None]("timestamp", timestamp), param[int | None]("depth", depth)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseOrderBook],
            error_mapper=get_lighter_orderbook_error_mapper,
            request_options=request_options,
        )

    async def get_lighter_orderbook_history(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: int | None = None,
        limit: int | None = 100,
        depth: int | None = None,
        granularity: (
            Granularity0XArchiveLighterL3OrderBookApiOrStr | None
        ) = Granularity0XArchiveLighterL3OrderBookApi.CHECKPOINT,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseOrderBookArray, GetLighterOrderbookHistoryErrorBody]:
        """Get historical order book snapshots within a time range with configurable resolution. Checkpoint history
        starts January 29, 2026; 30s/10s/1s start January 30, 2026. Use 'granularity' parameter to control data
        resolution.

        **Tick-Level Data:** When ``granularity=tick``, the response format changes. Instead of returning snapshots in
        the ``data`` array, it returns:
        - ``checkpoint``: Full orderbook state at the start of the time range
        - ``deltas``: Array of incremental changes to apply to the checkpoint

        This is the most efficient format for reconstructing high-frequency orderbook states. Use the SDK's
        ``OrderBookReconstructor`` class for client-side reconstruction.

        Args:
            symbol: Trading pair symbol (e.g., ETH, BTC)
            start: Start timestamp in Unix milliseconds. Defaults to 24h ago.
            end: End timestamp in Unix milliseconds. Defaults to now.
            cursor: Cursor for pagination
            limit: Maximum number of results (default: 100, max: 1000)
            depth: Requested price levels per side. The Lighter native L2 route includes all served levels.
            granularity: Data resolution: checkpoint (1min, default), 30s, 10s, 1s, tick. Checkpoint history starts
                January 29, 2026; 30s/10s/1s start January 30, 2026. Billed per row returned (about 1 credit per 1,000
                rows, minimum 1 credit per request). Higher resolutions return more rows. **Note:** When
                granularity=tick, the response format changes to return ``checkpoint`` and ``deltas`` instead of a
                ``data`` array.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/lighter/orderbook/{symbol}/history"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int | None]("start", start),
                param[int | None]("end", end),
                param[int | None]("cursor", cursor),
                param[int | None]("limit", limit),
                param[int | None]("depth", depth),
                param[Granularity0XArchiveLighterL3OrderBookApiOrStr | None]("granularity", granularity),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseOrderBookArray],
            error_mapper=get_lighter_orderbook_history_error_mapper,
            request_options=request_options,
        )
