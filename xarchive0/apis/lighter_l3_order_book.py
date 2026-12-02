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
from ..errors.get_lighter_l3_orderbook_error import (
    GetLighterL3OrderbookErrorBody,
    get_lighter_l3_orderbook_error_mapper,
)
from ..errors.get_lighter_l3_orderbook_history_error import (
    GetLighterL3OrderbookHistoryErrorBody,
    get_lighter_l3_orderbook_history_error_mapper,
)
from ..models.api_response_l3_order_book import ApiResponseL3OrderBook
from ..models.api_response_l3_order_book_array import ApiResponseL3OrderBookArray
from ..models.enums.granularity0_x_archive_lighter_l3_order_book_api import (
    Granularity0XArchiveLighterL3OrderBookApi,
    Granularity0XArchiveLighterL3OrderBookApiOrStr,
)
from ..server.server import Server


class LighterL3OrderBook:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = LighterL3OrderBookWithRawResponse(client, server, auth)

    def get_lighter_l3_orderbook(
        self,
        symbol: str,
        *,
        timestamp: int | None = None,
        account: int | None = None,
        depth: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponseL3OrderBook:
        """Get the current Lighter L3 order-level snapshot with price, remaining size, order_index, and
        owner_account_index. Returns up to 250 resting orders per side.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            timestamp: Unix timestamp in milliseconds for the requested Lighter snapshot. If omitted, returns the latest
                snapshot. ISO 8601 strings are rejected.
            account: Optional numeric Lighter account index filter.
            depth: Optional maximum number of resting orders returned per side. Values are clamped to the 1–250
                ingestion cap.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Typed L3 orderbook snapshot

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_lighter_l3_orderbook(
                symbol, timestamp=timestamp, account=account, depth=depth, request_options=request_options
            ),
        )

    def get_lighter_l3_orderbook_history(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: int | None = None,
        limit: int | None = 100,
        granularity: (
            Granularity0XArchiveLighterL3OrderBookApiOrStr | None
        ) = Granularity0XArchiveLighterL3OrderBookApi.CHECKPOINT,
        account: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponseL3OrderBookArray:
        """Get historical Lighter L3 order-level snapshots with price, remaining size, order_index, and
        owner_account_index. The public checkpoint-history response is an array of snapshots; each snapshot returns up
        to 250 resting orders per side. Optional ``granularity`` selects checkpoint, 30s, 10s, 1s, or tick resolution
        (checkpoint default); optional ``account`` filters by numeric account index. Data available from March 2026.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            start: Start timestamp in Unix milliseconds. Defaults to 24 hours before the request. ISO 8601 strings are
                rejected.
            end: End timestamp in Unix milliseconds. Defaults to now. ISO 8601 strings are rejected.
            cursor: Timestamp cursor in Unix milliseconds from the previous response metadata.
            limit: Maximum number of snapshots per response; effective values are clamped to 1–1000 (default: 100).
            granularity: Optional history resolution. Canonical values are checkpoint (default), 30s, 10s, 1s, and tick.
            account: Optional numeric Lighter account index filter.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Typed historical L3 orderbook snapshot array

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_lighter_l3_orderbook_history(
                symbol,
                start=start,
                end=end,
                cursor=cursor,
                limit=limit,
                granularity=granularity,
                account=account,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> LighterL3OrderBookWithRawResponse:
        return self._with_raw_response


class AsyncLighterL3OrderBook:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncLighterL3OrderBookWithRawResponse(client, server, auth)

    async def get_lighter_l3_orderbook(
        self,
        symbol: str,
        *,
        timestamp: int | None = None,
        account: int | None = None,
        depth: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponseL3OrderBook:
        """Get the current Lighter L3 order-level snapshot with price, remaining size, order_index, and
        owner_account_index. Returns up to 250 resting orders per side.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            timestamp: Unix timestamp in milliseconds for the requested Lighter snapshot. If omitted, returns the latest
                snapshot. ISO 8601 strings are rejected.
            account: Optional numeric Lighter account index filter.
            depth: Optional maximum number of resting orders returned per side. Values are clamped to the 1–250
                ingestion cap.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Typed L3 orderbook snapshot

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_lighter_l3_orderbook(
                symbol, timestamp=timestamp, account=account, depth=depth, request_options=request_options
            ),
        )

    async def get_lighter_l3_orderbook_history(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: int | None = None,
        limit: int | None = 100,
        granularity: (
            Granularity0XArchiveLighterL3OrderBookApiOrStr | None
        ) = Granularity0XArchiveLighterL3OrderBookApi.CHECKPOINT,
        account: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponseL3OrderBookArray:
        """Get historical Lighter L3 order-level snapshots with price, remaining size, order_index, and
        owner_account_index. The public checkpoint-history response is an array of snapshots; each snapshot returns up
        to 250 resting orders per side. Optional ``granularity`` selects checkpoint, 30s, 10s, 1s, or tick resolution
        (checkpoint default); optional ``account`` filters by numeric account index. Data available from March 2026.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            start: Start timestamp in Unix milliseconds. Defaults to 24 hours before the request. ISO 8601 strings are
                rejected.
            end: End timestamp in Unix milliseconds. Defaults to now. ISO 8601 strings are rejected.
            cursor: Timestamp cursor in Unix milliseconds from the previous response metadata.
            limit: Maximum number of snapshots per response; effective values are clamped to 1–1000 (default: 100).
            granularity: Optional history resolution. Canonical values are checkpoint (default), 30s, 10s, 1s, and tick.
            account: Optional numeric Lighter account index filter.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Typed historical L3 orderbook snapshot array

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_lighter_l3_orderbook_history(
                symbol,
                start=start,
                end=end,
                cursor=cursor,
                limit=limit,
                granularity=granularity,
                account=account,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncLighterL3OrderBookWithRawResponse:
        return self._with_raw_response


class LighterL3OrderBookWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_lighter_l3_orderbook(
        self,
        symbol: str,
        *,
        timestamp: int | None = None,
        account: int | None = None,
        depth: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseL3OrderBook, GetLighterL3OrderbookErrorBody]:
        """Get the current Lighter L3 order-level snapshot with price, remaining size, order_index, and
        owner_account_index. Returns up to 250 resting orders per side.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            timestamp: Unix timestamp in milliseconds for the requested Lighter snapshot. If omitted, returns the latest
                snapshot. ISO 8601 strings are rejected.
            account: Optional numeric Lighter account index filter.
            depth: Optional maximum number of resting orders returned per side. Values are clamped to the 1–250
                ingestion cap.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/lighter/l3orderbook/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int | None]("timestamp", timestamp),
                param[int | None]("account", account),
                param[int | None]("depth", depth),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseL3OrderBook],
            error_mapper=get_lighter_l3_orderbook_error_mapper,
            request_options=request_options,
        )

    def get_lighter_l3_orderbook_history(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: int | None = None,
        limit: int | None = 100,
        granularity: (
            Granularity0XArchiveLighterL3OrderBookApiOrStr | None
        ) = Granularity0XArchiveLighterL3OrderBookApi.CHECKPOINT,
        account: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseL3OrderBookArray, GetLighterL3OrderbookHistoryErrorBody]:
        """Get historical Lighter L3 order-level snapshots with price, remaining size, order_index, and
        owner_account_index. The public checkpoint-history response is an array of snapshots; each snapshot returns up
        to 250 resting orders per side. Optional ``granularity`` selects checkpoint, 30s, 10s, 1s, or tick resolution
        (checkpoint default); optional ``account`` filters by numeric account index. Data available from March 2026.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            start: Start timestamp in Unix milliseconds. Defaults to 24 hours before the request. ISO 8601 strings are
                rejected.
            end: End timestamp in Unix milliseconds. Defaults to now. ISO 8601 strings are rejected.
            cursor: Timestamp cursor in Unix milliseconds from the previous response metadata.
            limit: Maximum number of snapshots per response; effective values are clamped to 1–1000 (default: 100).
            granularity: Optional history resolution. Canonical values are checkpoint (default), 30s, 10s, 1s, and tick.
            account: Optional numeric Lighter account index filter.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/lighter/l3orderbook/{symbol}/history"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int | None]("start", start),
                param[int | None]("end", end),
                param[int | None]("cursor", cursor),
                param[int | None]("limit", limit),
                param[Granularity0XArchiveLighterL3OrderBookApiOrStr | None]("granularity", granularity),
                param[int | None]("account", account),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseL3OrderBookArray],
            error_mapper=get_lighter_l3_orderbook_history_error_mapper,
            request_options=request_options,
        )


class AsyncLighterL3OrderBookWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_lighter_l3_orderbook(
        self,
        symbol: str,
        *,
        timestamp: int | None = None,
        account: int | None = None,
        depth: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseL3OrderBook, GetLighterL3OrderbookErrorBody]:
        """Get the current Lighter L3 order-level snapshot with price, remaining size, order_index, and
        owner_account_index. Returns up to 250 resting orders per side.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            timestamp: Unix timestamp in milliseconds for the requested Lighter snapshot. If omitted, returns the latest
                snapshot. ISO 8601 strings are rejected.
            account: Optional numeric Lighter account index filter.
            depth: Optional maximum number of resting orders returned per side. Values are clamped to the 1–250
                ingestion cap.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/lighter/l3orderbook/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int | None]("timestamp", timestamp),
                param[int | None]("account", account),
                param[int | None]("depth", depth),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseL3OrderBook],
            error_mapper=get_lighter_l3_orderbook_error_mapper,
            request_options=request_options,
        )

    async def get_lighter_l3_orderbook_history(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: int | None = None,
        limit: int | None = 100,
        granularity: (
            Granularity0XArchiveLighterL3OrderBookApiOrStr | None
        ) = Granularity0XArchiveLighterL3OrderBookApi.CHECKPOINT,
        account: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseL3OrderBookArray, GetLighterL3OrderbookHistoryErrorBody]:
        """Get historical Lighter L3 order-level snapshots with price, remaining size, order_index, and
        owner_account_index. The public checkpoint-history response is an array of snapshots; each snapshot returns up
        to 250 resting orders per side. Optional ``granularity`` selects checkpoint, 30s, 10s, 1s, or tick resolution
        (checkpoint default); optional ``account`` filters by numeric account index. Data available from March 2026.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            start: Start timestamp in Unix milliseconds. Defaults to 24 hours before the request. ISO 8601 strings are
                rejected.
            end: End timestamp in Unix milliseconds. Defaults to now. ISO 8601 strings are rejected.
            cursor: Timestamp cursor in Unix milliseconds from the previous response metadata.
            limit: Maximum number of snapshots per response; effective values are clamped to 1–1000 (default: 100).
            granularity: Optional history resolution. Canonical values are checkpoint (default), 30s, 10s, 1s, and tick.
            account: Optional numeric Lighter account index filter.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/lighter/l3orderbook/{symbol}/history"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int | None]("start", start),
                param[int | None]("end", end),
                param[int | None]("cursor", cursor),
                param[int | None]("limit", limit),
                param[Granularity0XArchiveLighterL3OrderBookApiOrStr | None]("granularity", granularity),
                param[int | None]("account", account),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseL3OrderBookArray],
            error_mapper=get_lighter_l3_orderbook_history_error_mapper,
            request_options=request_options,
        )
