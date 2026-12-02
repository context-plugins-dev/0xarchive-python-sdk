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
from ..errors.get_hip4_freshness_error import GetHip4FreshnessErrorBody, get_hip4_freshness_error_mapper
from ..errors.get_hip4_price_history_error import GetHip4PriceHistoryErrorBody, get_hip4_price_history_error_mapper
from ..errors.get_hip4_summary_error import GetHip4SummaryErrorBody, get_hip4_summary_error_mapper
from ..models.api_response_coin_freshness import ApiResponseCoinFreshness
from ..models.api_response_coin_summary import ApiResponseCoinSummary
from ..models.api_response_price_snapshot_array import ApiResponsePriceSnapshotArray
from ..models.enums.interval import IntervalOrStr
from ..server.server import Server


class Hip4OutcomesConvenience:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = Hip4OutcomesConvenienceWithRawResponse(client, server, auth)

    def get_hip4_freshness(
        self, symbol: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResponseCoinFreshness:
        """Check when HIP-4 order book, trade, and outcome-side open-interest data was last updated. The shared
        freshness envelope can describe funding and liquidations for other families; those buckets are omitted for HIP-4
        because HIP-4 has no funding dataset or liquidation endpoint.

        Args:
            symbol: HIP-4 coin id (e.g., ``0`` for outcome 0 Yes side, ``1`` for No side). The ``#``-prefixed form
                (``#0``, ``#1``) is also accepted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Data freshness for the coin

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(self._with_raw_response.get_hip4_freshness(symbol, request_options=request_options))

    def get_hip4_price_history(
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
        """Get mark/mid price history for a HIP-4 outcome side. Lightweight projection of open interest data. Note:
        ``mark_price`` for HIP-4 outcomes is an implied probability in [0,1], not a USD price; same field name as perps
        because Hyperliquid upstream uses ``markPx`` for both. ``oracle_price`` is omitted for HIP-4 (outcomes have no
        oracle feed).

        Args:
            symbol: HIP-4 coin id (e.g., ``0`` for outcome 0 Yes side, ``1`` for No side). The ``#``-prefixed form
                (``#0``, ``#1``) is also accepted.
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
            self._with_raw_response.get_hip4_price_history(
                symbol,
                start=start,
                end=end,
                interval=interval,
                limit=limit,
                cursor=cursor,
                request_options=request_options,
            ),
        )

    def get_hip4_summary(
        self, symbol: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResponseCoinSummary:
        """Get a combined market summary for a HIP-4 outcome side: latest mark price (implied probability in [0,1] for
        HIP-4, NOT USD), mid price, outcome-side open interest, and 24h volume. The shared summary schema retains
        optional funding, premium, oracle-price, and liquidation fields for compatibility across venue families; those
        fields are omitted for HIP-4 because they are not applicable. HIP-4 has no funding dataset or liquidation
        endpoint.

        Args:
            symbol: HIP-4 coin id (e.g., ``0`` for outcome 0 Yes side, ``1`` for No side). The ``#``-prefixed form
                (``#0``, ``#1``) is also accepted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Market summary for the coin

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(self._with_raw_response.get_hip4_summary(symbol, request_options=request_options))

    @property
    def with_raw_response(self) -> Hip4OutcomesConvenienceWithRawResponse:
        return self._with_raw_response


class AsyncHip4OutcomesConvenience:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncHip4OutcomesConvenienceWithRawResponse(client, server, auth)

    async def get_hip4_freshness(
        self, symbol: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResponseCoinFreshness:
        """Check when HIP-4 order book, trade, and outcome-side open-interest data was last updated. The shared
        freshness envelope can describe funding and liquidations for other families; those buckets are omitted for HIP-4
        because HIP-4 has no funding dataset or liquidation endpoint.

        Args:
            symbol: HIP-4 coin id (e.g., ``0`` for outcome 0 Yes side, ``1`` for No side). The ``#``-prefixed form
                (``#0``, ``#1``) is also accepted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Data freshness for the coin

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(await self._with_raw_response.get_hip4_freshness(symbol, request_options=request_options))

    async def get_hip4_price_history(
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
        """Get mark/mid price history for a HIP-4 outcome side. Lightweight projection of open interest data. Note:
        ``mark_price`` for HIP-4 outcomes is an implied probability in [0,1], not a USD price; same field name as perps
        because Hyperliquid upstream uses ``markPx`` for both. ``oracle_price`` is omitted for HIP-4 (outcomes have no
        oracle feed).

        Args:
            symbol: HIP-4 coin id (e.g., ``0`` for outcome 0 Yes side, ``1`` for No side). The ``#``-prefixed form
                (``#0``, ``#1``) is also accepted.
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
            await self._with_raw_response.get_hip4_price_history(
                symbol,
                start=start,
                end=end,
                interval=interval,
                limit=limit,
                cursor=cursor,
                request_options=request_options,
            ),
        )

    async def get_hip4_summary(
        self, symbol: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResponseCoinSummary:
        """Get a combined market summary for a HIP-4 outcome side: latest mark price (implied probability in [0,1] for
        HIP-4, NOT USD), mid price, outcome-side open interest, and 24h volume. The shared summary schema retains
        optional funding, premium, oracle-price, and liquidation fields for compatibility across venue families; those
        fields are omitted for HIP-4 because they are not applicable. HIP-4 has no funding dataset or liquidation
        endpoint.

        Args:
            symbol: HIP-4 coin id (e.g., ``0`` for outcome 0 Yes side, ``1`` for No side). The ``#``-prefixed form
                (``#0``, ``#1``) is also accepted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Market summary for the coin

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(await self._with_raw_response.get_hip4_summary(symbol, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncHip4OutcomesConvenienceWithRawResponse:
        return self._with_raw_response


class Hip4OutcomesConvenienceWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_hip4_freshness(
        self, symbol: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ApiResponseCoinFreshness, GetHip4FreshnessErrorBody]:
        """Check when HIP-4 order book, trade, and outcome-side open-interest data was last updated. The shared
        freshness envelope can describe funding and liquidations for other families; those buckets are omitted for HIP-4
        because HIP-4 has no funding dataset or liquidation endpoint.

        Args:
            symbol: HIP-4 coin id (e.g., ``0`` for outcome 0 Yes side, ``1`` for No side). The ``#``-prefixed form
                (``#0``, ``#1``) is also accepted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/hip4/freshness/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseCoinFreshness],
            error_mapper=get_hip4_freshness_error_mapper,
            request_options=request_options,
        )

    def get_hip4_price_history(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        interval: IntervalOrStr | None = None,
        limit: int | None = 100,
        cursor: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponsePriceSnapshotArray, GetHip4PriceHistoryErrorBody]:
        """Get mark/mid price history for a HIP-4 outcome side. Lightweight projection of open interest data. Note:
        ``mark_price`` for HIP-4 outcomes is an implied probability in [0,1], not a USD price; same field name as perps
        because Hyperliquid upstream uses ``markPx`` for both. ``oracle_price`` is omitted for HIP-4 (outcomes have no
        oracle feed).

        Args:
            symbol: HIP-4 coin id (e.g., ``0`` for outcome 0 Yes side, ``1`` for No side). The ``#``-prefixed form
                (``#0``, ``#1``) is also accepted.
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
            url_template=self._server.default("/v1/hyperliquid/hip4/prices/{symbol}"),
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
            error_mapper=get_hip4_price_history_error_mapper,
            request_options=request_options,
        )

    def get_hip4_summary(
        self, symbol: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ApiResponseCoinSummary, GetHip4SummaryErrorBody]:
        """Get a combined market summary for a HIP-4 outcome side: latest mark price (implied probability in [0,1] for
        HIP-4, NOT USD), mid price, outcome-side open interest, and 24h volume. The shared summary schema retains
        optional funding, premium, oracle-price, and liquidation fields for compatibility across venue families; those
        fields are omitted for HIP-4 because they are not applicable. HIP-4 has no funding dataset or liquidation
        endpoint.

        Args:
            symbol: HIP-4 coin id (e.g., ``0`` for outcome 0 Yes side, ``1`` for No side). The ``#``-prefixed form
                (``#0``, ``#1``) is also accepted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/hip4/summary/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseCoinSummary],
            error_mapper=get_hip4_summary_error_mapper,
            request_options=request_options,
        )


class AsyncHip4OutcomesConvenienceWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_hip4_freshness(
        self, symbol: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ApiResponseCoinFreshness, GetHip4FreshnessErrorBody]:
        """Check when HIP-4 order book, trade, and outcome-side open-interest data was last updated. The shared
        freshness envelope can describe funding and liquidations for other families; those buckets are omitted for HIP-4
        because HIP-4 has no funding dataset or liquidation endpoint.

        Args:
            symbol: HIP-4 coin id (e.g., ``0`` for outcome 0 Yes side, ``1`` for No side). The ``#``-prefixed form
                (``#0``, ``#1``) is also accepted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/hip4/freshness/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseCoinFreshness],
            error_mapper=get_hip4_freshness_error_mapper,
            request_options=request_options,
        )

    async def get_hip4_price_history(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        interval: IntervalOrStr | None = None,
        limit: int | None = 100,
        cursor: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponsePriceSnapshotArray, GetHip4PriceHistoryErrorBody]:
        """Get mark/mid price history for a HIP-4 outcome side. Lightweight projection of open interest data. Note:
        ``mark_price`` for HIP-4 outcomes is an implied probability in [0,1], not a USD price; same field name as perps
        because Hyperliquid upstream uses ``markPx`` for both. ``oracle_price`` is omitted for HIP-4 (outcomes have no
        oracle feed).

        Args:
            symbol: HIP-4 coin id (e.g., ``0`` for outcome 0 Yes side, ``1`` for No side). The ``#``-prefixed form
                (``#0``, ``#1``) is also accepted.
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
            url_template=self._server.default("/v1/hyperliquid/hip4/prices/{symbol}"),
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
            error_mapper=get_hip4_price_history_error_mapper,
            request_options=request_options,
        )

    async def get_hip4_summary(
        self, symbol: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ApiResponseCoinSummary, GetHip4SummaryErrorBody]:
        """Get a combined market summary for a HIP-4 outcome side: latest mark price (implied probability in [0,1] for
        HIP-4, NOT USD), mid price, outcome-side open interest, and 24h volume. The shared summary schema retains
        optional funding, premium, oracle-price, and liquidation fields for compatibility across venue families; those
        fields are omitted for HIP-4 because they are not applicable. HIP-4 has no funding dataset or liquidation
        endpoint.

        Args:
            symbol: HIP-4 coin id (e.g., ``0`` for outcome 0 Yes side, ``1`` for No side). The ``#``-prefixed form
                (``#0``, ``#1``) is also accepted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/hip4/summary/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseCoinSummary],
            error_mapper=get_hip4_summary_error_mapper,
            request_options=request_options,
        )
