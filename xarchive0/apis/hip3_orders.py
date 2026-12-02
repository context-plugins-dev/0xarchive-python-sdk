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
from ..errors.get_hip3_trigger_levels_error import GetHip3TriggerLevelsErrorBody, get_hip3_trigger_levels_error_mapper
from ..errors.get_hip3_trigger_levels_history_error import (
    GetHip3TriggerLevelsHistoryErrorBody,
    get_hip3_trigger_levels_history_error_mapper,
)
from ..models.api_response_trigger_levels import ApiResponseTriggerLevels
from ..models.api_response_trigger_levels_history import ApiResponseTriggerLevelsHistory
from ..models.enums.side0_x_archive_hip3_liquidations_api import Side0XArchiveHip3LiquidationsApiOrStr
from ..server.server import Server


class Hip3Orders:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = Hip3OrdersWithRawResponse(client, server, auth)

    def get_hip3_trigger_levels(
        self,
        symbol: str,
        *,
        range_pct: float | None = 10.0,
        buckets: int | None = 50,
        side: Side0XArchiveHip3LiquidationsApiOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponseTriggerLevels:
        """Currently pending stop-loss and take-profit trigger orders grouped into price buckets near the current
        mid/mark price. These are voluntary trigger orders, not projected forced liquidations; for forced-liquidation
        levels use /liquidations/{symbol}/levels. Current-state map with an as_of freshness timestamp. Historical
        snapshots (15-minute cadence, retained from 2026-07-27) are at the /history variant.

        Args:
            symbol: Trading pair symbol.
            range_pct: Percentage range around the snapshot mid/mark price. Clamped between 1 and 50. Default 10.
            buckets: Number of price buckets. Clamped between 10 and 200. Default 50.
            side: Optional side filter. bid/buy/B keeps the long (or bid) side, ask/sell/A keeps the short (or ask)
                side; the other side is zeroed.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Get HIP-3 trigger levels

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_hip3_trigger_levels(
                symbol, range_pct=range_pct, buckets=buckets, side=side, request_options=request_options
            ),
        )

    def get_hip3_trigger_levels_history(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 24,
        summary: bool | None = False,
        range_pct: float | None = 10.0,
        buckets: int | None = 50,
        side: Side0XArchiveHip3LiquidationsApiOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponseTriggerLevelsHistory:
        """Historical trigger-levels snapshots (15-minute cadence, retained from 2026-07-27), ascending by snapshot_ts.
        Cursor pagination: pass start/end/limit and follow meta.next_cursor as the cursor parameter. summary=true lists
        snapshots cheaply without histograms.

        Args:
            symbol: Trading pair symbol.
            start: Range start, epoch milliseconds inclusive. Default: 24 hours before end.
            end: Range end, epoch milliseconds inclusive. Default: now.
            cursor: Cursor from meta.next_cursor of the previous page (a snapshot_ts in epoch milliseconds, exclusive).
                The page continues strictly after it.
            limit: Snapshots per page. Default 24, maximum 100. When a page is full, meta.next_cursor carries the cursor
                for the next page.
            summary: When true, items contain snapshot_ts, mid price and totals only (no levels array). Cheap way to
                discover which snapshots exist before fetching full histograms.
            range_pct: Percentage range around the snapshot mid/mark price. Clamped between 1 and 50. Default 10.
            buckets: Number of price buckets. Clamped between 10 and 200. Default 50.
            side: Optional side filter. bid/buy/B keeps the long (or bid) side, ask/sell/A keeps the short (or ask)
                side; the other side is zeroed.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Get HIP-3 trigger levels history

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_hip3_trigger_levels_history(
                symbol,
                start=start,
                end=end,
                cursor=cursor,
                limit=limit,
                summary=summary,
                range_pct=range_pct,
                buckets=buckets,
                side=side,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> Hip3OrdersWithRawResponse:
        return self._with_raw_response


class AsyncHip3Orders:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncHip3OrdersWithRawResponse(client, server, auth)

    async def get_hip3_trigger_levels(
        self,
        symbol: str,
        *,
        range_pct: float | None = 10.0,
        buckets: int | None = 50,
        side: Side0XArchiveHip3LiquidationsApiOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponseTriggerLevels:
        """Currently pending stop-loss and take-profit trigger orders grouped into price buckets near the current
        mid/mark price. These are voluntary trigger orders, not projected forced liquidations; for forced-liquidation
        levels use /liquidations/{symbol}/levels. Current-state map with an as_of freshness timestamp. Historical
        snapshots (15-minute cadence, retained from 2026-07-27) are at the /history variant.

        Args:
            symbol: Trading pair symbol.
            range_pct: Percentage range around the snapshot mid/mark price. Clamped between 1 and 50. Default 10.
            buckets: Number of price buckets. Clamped between 10 and 200. Default 50.
            side: Optional side filter. bid/buy/B keeps the long (or bid) side, ask/sell/A keeps the short (or ask)
                side; the other side is zeroed.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Get HIP-3 trigger levels

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_hip3_trigger_levels(
                symbol, range_pct=range_pct, buckets=buckets, side=side, request_options=request_options
            ),
        )

    async def get_hip3_trigger_levels_history(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 24,
        summary: bool | None = False,
        range_pct: float | None = 10.0,
        buckets: int | None = 50,
        side: Side0XArchiveHip3LiquidationsApiOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponseTriggerLevelsHistory:
        """Historical trigger-levels snapshots (15-minute cadence, retained from 2026-07-27), ascending by snapshot_ts.
        Cursor pagination: pass start/end/limit and follow meta.next_cursor as the cursor parameter. summary=true lists
        snapshots cheaply without histograms.

        Args:
            symbol: Trading pair symbol.
            start: Range start, epoch milliseconds inclusive. Default: 24 hours before end.
            end: Range end, epoch milliseconds inclusive. Default: now.
            cursor: Cursor from meta.next_cursor of the previous page (a snapshot_ts in epoch milliseconds, exclusive).
                The page continues strictly after it.
            limit: Snapshots per page. Default 24, maximum 100. When a page is full, meta.next_cursor carries the cursor
                for the next page.
            summary: When true, items contain snapshot_ts, mid price and totals only (no levels array). Cheap way to
                discover which snapshots exist before fetching full histograms.
            range_pct: Percentage range around the snapshot mid/mark price. Clamped between 1 and 50. Default 10.
            buckets: Number of price buckets. Clamped between 10 and 200. Default 50.
            side: Optional side filter. bid/buy/B keeps the long (or bid) side, ask/sell/A keeps the short (or ask)
                side; the other side is zeroed.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Get HIP-3 trigger levels history

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_hip3_trigger_levels_history(
                symbol,
                start=start,
                end=end,
                cursor=cursor,
                limit=limit,
                summary=summary,
                range_pct=range_pct,
                buckets=buckets,
                side=side,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncHip3OrdersWithRawResponse:
        return self._with_raw_response


class Hip3OrdersWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_hip3_trigger_levels(
        self,
        symbol: str,
        *,
        range_pct: float | None = 10.0,
        buckets: int | None = 50,
        side: Side0XArchiveHip3LiquidationsApiOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseTriggerLevels, GetHip3TriggerLevelsErrorBody]:
        """Currently pending stop-loss and take-profit trigger orders grouped into price buckets near the current
        mid/mark price. These are voluntary trigger orders, not projected forced liquidations; for forced-liquidation
        levels use /liquidations/{symbol}/levels. Current-state map with an as_of freshness timestamp. Historical
        snapshots (15-minute cadence, retained from 2026-07-27) are at the /history variant.

        Args:
            symbol: Trading pair symbol.
            range_pct: Percentage range around the snapshot mid/mark price. Clamped between 1 and 50. Default 10.
            buckets: Number of price buckets. Clamped between 10 and 200. Default 50.
            side: Optional side filter. bid/buy/B keeps the long (or bid) side, ask/sell/A keeps the short (or ask)
                side; the other side is zeroed.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/hip3/orders/{symbol}/trigger-levels"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[float | None]("range_pct", range_pct),
                param[int | None]("buckets", buckets),
                param[Side0XArchiveHip3LiquidationsApiOrStr | None]("side", side),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseTriggerLevels],
            error_mapper=get_hip3_trigger_levels_error_mapper,
            request_options=request_options,
        )

    def get_hip3_trigger_levels_history(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 24,
        summary: bool | None = False,
        range_pct: float | None = 10.0,
        buckets: int | None = 50,
        side: Side0XArchiveHip3LiquidationsApiOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseTriggerLevelsHistory, GetHip3TriggerLevelsHistoryErrorBody]:
        """Historical trigger-levels snapshots (15-minute cadence, retained from 2026-07-27), ascending by snapshot_ts.
        Cursor pagination: pass start/end/limit and follow meta.next_cursor as the cursor parameter. summary=true lists
        snapshots cheaply without histograms.

        Args:
            symbol: Trading pair symbol.
            start: Range start, epoch milliseconds inclusive. Default: 24 hours before end.
            end: Range end, epoch milliseconds inclusive. Default: now.
            cursor: Cursor from meta.next_cursor of the previous page (a snapshot_ts in epoch milliseconds, exclusive).
                The page continues strictly after it.
            limit: Snapshots per page. Default 24, maximum 100. When a page is full, meta.next_cursor carries the cursor
                for the next page.
            summary: When true, items contain snapshot_ts, mid price and totals only (no levels array). Cheap way to
                discover which snapshots exist before fetching full histograms.
            range_pct: Percentage range around the snapshot mid/mark price. Clamped between 1 and 50. Default 10.
            buckets: Number of price buckets. Clamped between 10 and 200. Default 50.
            side: Optional side filter. bid/buy/B keeps the long (or bid) side, ask/sell/A keeps the short (or ask)
                side; the other side is zeroed.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/hip3/orders/{symbol}/trigger-levels/history"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int | None]("start", start),
                param[int | None]("end", end),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
                param[bool | None]("summary", summary),
                param[float | None]("range_pct", range_pct),
                param[int | None]("buckets", buckets),
                param[Side0XArchiveHip3LiquidationsApiOrStr | None]("side", side),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseTriggerLevelsHistory],
            error_mapper=get_hip3_trigger_levels_history_error_mapper,
            request_options=request_options,
        )


class AsyncHip3OrdersWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_hip3_trigger_levels(
        self,
        symbol: str,
        *,
        range_pct: float | None = 10.0,
        buckets: int | None = 50,
        side: Side0XArchiveHip3LiquidationsApiOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseTriggerLevels, GetHip3TriggerLevelsErrorBody]:
        """Currently pending stop-loss and take-profit trigger orders grouped into price buckets near the current
        mid/mark price. These are voluntary trigger orders, not projected forced liquidations; for forced-liquidation
        levels use /liquidations/{symbol}/levels. Current-state map with an as_of freshness timestamp. Historical
        snapshots (15-minute cadence, retained from 2026-07-27) are at the /history variant.

        Args:
            symbol: Trading pair symbol.
            range_pct: Percentage range around the snapshot mid/mark price. Clamped between 1 and 50. Default 10.
            buckets: Number of price buckets. Clamped between 10 and 200. Default 50.
            side: Optional side filter. bid/buy/B keeps the long (or bid) side, ask/sell/A keeps the short (or ask)
                side; the other side is zeroed.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/hip3/orders/{symbol}/trigger-levels"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[float | None]("range_pct", range_pct),
                param[int | None]("buckets", buckets),
                param[Side0XArchiveHip3LiquidationsApiOrStr | None]("side", side),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseTriggerLevels],
            error_mapper=get_hip3_trigger_levels_error_mapper,
            request_options=request_options,
        )

    async def get_hip3_trigger_levels_history(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 24,
        summary: bool | None = False,
        range_pct: float | None = 10.0,
        buckets: int | None = 50,
        side: Side0XArchiveHip3LiquidationsApiOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseTriggerLevelsHistory, GetHip3TriggerLevelsHistoryErrorBody]:
        """Historical trigger-levels snapshots (15-minute cadence, retained from 2026-07-27), ascending by snapshot_ts.
        Cursor pagination: pass start/end/limit and follow meta.next_cursor as the cursor parameter. summary=true lists
        snapshots cheaply without histograms.

        Args:
            symbol: Trading pair symbol.
            start: Range start, epoch milliseconds inclusive. Default: 24 hours before end.
            end: Range end, epoch milliseconds inclusive. Default: now.
            cursor: Cursor from meta.next_cursor of the previous page (a snapshot_ts in epoch milliseconds, exclusive).
                The page continues strictly after it.
            limit: Snapshots per page. Default 24, maximum 100. When a page is full, meta.next_cursor carries the cursor
                for the next page.
            summary: When true, items contain snapshot_ts, mid price and totals only (no levels array). Cheap way to
                discover which snapshots exist before fetching full histograms.
            range_pct: Percentage range around the snapshot mid/mark price. Clamped between 1 and 50. Default 10.
            buckets: Number of price buckets. Clamped between 10 and 200. Default 50.
            side: Optional side filter. bid/buy/B keeps the long (or bid) side, ask/sell/A keeps the short (or ask)
                side; the other side is zeroed.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/hip3/orders/{symbol}/trigger-levels/history"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int | None]("start", start),
                param[int | None]("end", end),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
                param[bool | None]("summary", summary),
                param[float | None]("range_pct", range_pct),
                param[int | None]("buckets", buckets),
                param[Side0XArchiveHip3LiquidationsApiOrStr | None]("side", side),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseTriggerLevelsHistory],
            error_mapper=get_hip3_trigger_levels_history_error_mapper,
            request_options=request_options,
        )
