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
from ..errors.get_hip3_breadth_above_vwap_current_error import (
    GetHip3BreadthAboveVwapCurrentErrorBody,
    get_hip3_breadth_above_vwap_current_error_mapper,
)
from ..errors.get_hip3_breadth_above_vwap_error import (
    GetHip3BreadthAboveVwapErrorBody,
    get_hip3_breadth_above_vwap_error_mapper,
)
from ..models.api_response_breadth_snapshot import ApiResponseBreadthSnapshot
from ..models.api_response_breadth_snapshot_array import ApiResponseBreadthSnapshotArray
from ..models.enums.interval import IntervalOrStr
from ..server.server import Server


class Hip3BuilderPerpsBreadth:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = Hip3BuilderPerpsBreadthWithRawResponse(client, server, auth)

    def get_hip3_breadth_above_vwap(
        self,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        interval: IntervalOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponseBreadthSnapshotArray:
        """Get historical aggregate HIP-3 breadth snapshots. Each row reports the percentage of eligible instruments
        above their current UTC-session VWAP and its auditable counts. Eligibility excludes instruments with no session
        volume or a last completed candle older than 5 minutes, so coverage varies by market hours. ``start`` and
        ``end`` are Unix timestamps in milliseconds and default to the last 24 hours. The optional ``interval``
        downsamples by selecting the last stored snapshot in each bucket; percentages are never averaged because the
        denominator can vary. The optional ``cursor`` is an epoch-millisecond timestamp from ``meta.next_cursor`` and is
        exclusive. Snapshots are written every minute. Data collection begins August 28, 2026.

        Args:
            start: Start timestamp in Unix milliseconds. Defaults to 24h ago.
            end: End timestamp in Unix milliseconds. Defaults to now.
            cursor: Cursor timestamp in Unix milliseconds. Pass ``meta.next_cursor`` from the prior response; results
                after this timestamp are returned.
            limit: Maximum number of snapshots (default: 100, max: 1000).
            interval: Optional aggregation interval. Downsampled intervals select the last stored snapshot in each
                bucket; percentages are never averaged.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Historical HIP-3 breadth snapshots

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_hip3_breadth_above_vwap(
                start=start, end=end, cursor=cursor, limit=limit, interval=interval, request_options=request_options
            ),
        )

    def get_hip3_breadth_above_vwap_current(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResponseBreadthSnapshot:
        """Get the latest aggregate percentage of eligible HIP-3 instruments trading above their current UTC-session
        VWAP. Each instrument contributes one vote; VWAP uses candle quote volume divided by base volume and compares
        the last completed 1-minute candle close. The session resets at 00:00 UTC. Instruments with no session volume or
        a last completed candle older than 5 minutes are excluded, so coverage varies by market hours. ``value_pct`` is
        null when no instruments are eligible, never 0. This route is aggregate-only and does not expose per-symbol
        VWAPs. Snapshots are written every minute. Data collection begins August 28, 2026.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Current HIP-3 breadth snapshot

        Raises:
            ApiError: Authentication required Resource not found Rate limit exceeded ``error`` is ``Error |
                RawError``."""
        return unwrap(self._with_raw_response.get_hip3_breadth_above_vwap_current(request_options=request_options))

    @property
    def with_raw_response(self) -> Hip3BuilderPerpsBreadthWithRawResponse:
        return self._with_raw_response


class AsyncHip3BuilderPerpsBreadth:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncHip3BuilderPerpsBreadthWithRawResponse(client, server, auth)

    async def get_hip3_breadth_above_vwap(
        self,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        interval: IntervalOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponseBreadthSnapshotArray:
        """Get historical aggregate HIP-3 breadth snapshots. Each row reports the percentage of eligible instruments
        above their current UTC-session VWAP and its auditable counts. Eligibility excludes instruments with no session
        volume or a last completed candle older than 5 minutes, so coverage varies by market hours. ``start`` and
        ``end`` are Unix timestamps in milliseconds and default to the last 24 hours. The optional ``interval``
        downsamples by selecting the last stored snapshot in each bucket; percentages are never averaged because the
        denominator can vary. The optional ``cursor`` is an epoch-millisecond timestamp from ``meta.next_cursor`` and is
        exclusive. Snapshots are written every minute. Data collection begins August 28, 2026.

        Args:
            start: Start timestamp in Unix milliseconds. Defaults to 24h ago.
            end: End timestamp in Unix milliseconds. Defaults to now.
            cursor: Cursor timestamp in Unix milliseconds. Pass ``meta.next_cursor`` from the prior response; results
                after this timestamp are returned.
            limit: Maximum number of snapshots (default: 100, max: 1000).
            interval: Optional aggregation interval. Downsampled intervals select the last stored snapshot in each
                bucket; percentages are never averaged.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Historical HIP-3 breadth snapshots

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_hip3_breadth_above_vwap(
                start=start, end=end, cursor=cursor, limit=limit, interval=interval, request_options=request_options
            ),
        )

    async def get_hip3_breadth_above_vwap_current(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResponseBreadthSnapshot:
        """Get the latest aggregate percentage of eligible HIP-3 instruments trading above their current UTC-session
        VWAP. Each instrument contributes one vote; VWAP uses candle quote volume divided by base volume and compares
        the last completed 1-minute candle close. The session resets at 00:00 UTC. Instruments with no session volume or
        a last completed candle older than 5 minutes are excluded, so coverage varies by market hours. ``value_pct`` is
        null when no instruments are eligible, never 0. This route is aggregate-only and does not expose per-symbol
        VWAPs. Snapshots are written every minute. Data collection begins August 28, 2026.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Current HIP-3 breadth snapshot

        Raises:
            ApiError: Authentication required Resource not found Rate limit exceeded ``error`` is ``Error |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_hip3_breadth_above_vwap_current(request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncHip3BuilderPerpsBreadthWithRawResponse:
        return self._with_raw_response


class Hip3BuilderPerpsBreadthWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_hip3_breadth_above_vwap(
        self,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        interval: IntervalOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseBreadthSnapshotArray, GetHip3BreadthAboveVwapErrorBody]:
        """Get historical aggregate HIP-3 breadth snapshots. Each row reports the percentage of eligible instruments
        above their current UTC-session VWAP and its auditable counts. Eligibility excludes instruments with no session
        volume or a last completed candle older than 5 minutes, so coverage varies by market hours. ``start`` and
        ``end`` are Unix timestamps in milliseconds and default to the last 24 hours. The optional ``interval``
        downsamples by selecting the last stored snapshot in each bucket; percentages are never averaged because the
        denominator can vary. The optional ``cursor`` is an epoch-millisecond timestamp from ``meta.next_cursor`` and is
        exclusive. Snapshots are written every minute. Data collection begins August 28, 2026.

        Args:
            start: Start timestamp in Unix milliseconds. Defaults to 24h ago.
            end: End timestamp in Unix milliseconds. Defaults to now.
            cursor: Cursor timestamp in Unix milliseconds. Pass ``meta.next_cursor`` from the prior response; results
                after this timestamp are returned.
            limit: Maximum number of snapshots (default: 100, max: 1000).
            interval: Optional aggregation interval. Downsampled intervals select the last stored snapshot in each
                bucket; percentages are never averaged.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/hip3/breadth/above-vwap"),
            query_params=[
                param[int | None]("start", start),
                param[int | None]("end", end),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
                param[IntervalOrStr | None]("interval", interval),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseBreadthSnapshotArray],
            error_mapper=get_hip3_breadth_above_vwap_error_mapper,
            request_options=request_options,
        )

    def get_hip3_breadth_above_vwap_current(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ApiResponseBreadthSnapshot, GetHip3BreadthAboveVwapCurrentErrorBody]:
        """Get the latest aggregate percentage of eligible HIP-3 instruments trading above their current UTC-session
        VWAP. Each instrument contributes one vote; VWAP uses candle quote volume divided by base volume and compares
        the last completed 1-minute candle close. The session resets at 00:00 UTC. Instruments with no session volume or
        a last completed candle older than 5 minutes are excluded, so coverage varies by market hours. ``value_pct`` is
        null when no instruments are eligible, never 0. This route is aggregate-only and does not expose per-symbol
        VWAPs. Snapshots are written every minute. Data collection begins August 28, 2026.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/hip3/breadth/above-vwap/current"),
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseBreadthSnapshot],
            error_mapper=get_hip3_breadth_above_vwap_current_error_mapper,
            request_options=request_options,
        )


class AsyncHip3BuilderPerpsBreadthWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_hip3_breadth_above_vwap(
        self,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        interval: IntervalOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseBreadthSnapshotArray, GetHip3BreadthAboveVwapErrorBody]:
        """Get historical aggregate HIP-3 breadth snapshots. Each row reports the percentage of eligible instruments
        above their current UTC-session VWAP and its auditable counts. Eligibility excludes instruments with no session
        volume or a last completed candle older than 5 minutes, so coverage varies by market hours. ``start`` and
        ``end`` are Unix timestamps in milliseconds and default to the last 24 hours. The optional ``interval``
        downsamples by selecting the last stored snapshot in each bucket; percentages are never averaged because the
        denominator can vary. The optional ``cursor`` is an epoch-millisecond timestamp from ``meta.next_cursor`` and is
        exclusive. Snapshots are written every minute. Data collection begins August 28, 2026.

        Args:
            start: Start timestamp in Unix milliseconds. Defaults to 24h ago.
            end: End timestamp in Unix milliseconds. Defaults to now.
            cursor: Cursor timestamp in Unix milliseconds. Pass ``meta.next_cursor`` from the prior response; results
                after this timestamp are returned.
            limit: Maximum number of snapshots (default: 100, max: 1000).
            interval: Optional aggregation interval. Downsampled intervals select the last stored snapshot in each
                bucket; percentages are never averaged.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/hip3/breadth/above-vwap"),
            query_params=[
                param[int | None]("start", start),
                param[int | None]("end", end),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
                param[IntervalOrStr | None]("interval", interval),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseBreadthSnapshotArray],
            error_mapper=get_hip3_breadth_above_vwap_error_mapper,
            request_options=request_options,
        )

    async def get_hip3_breadth_above_vwap_current(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ApiResponseBreadthSnapshot, GetHip3BreadthAboveVwapCurrentErrorBody]:
        """Get the latest aggregate percentage of eligible HIP-3 instruments trading above their current UTC-session
        VWAP. Each instrument contributes one vote; VWAP uses candle quote volume divided by base volume and compares
        the last completed 1-minute candle close. The session resets at 00:00 UTC. Instruments with no session volume or
        a last completed candle older than 5 minutes are excluded, so coverage varies by market hours. ``value_pct`` is
        null when no instruments are eligible, never 0. This route is aggregate-only and does not expose per-symbol
        VWAPs. Snapshots are written every minute. Data collection begins August 28, 2026.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/hip3/breadth/above-vwap/current"),
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseBreadthSnapshot],
            error_mapper=get_hip3_breadth_above_vwap_current_error_mapper,
            request_options=request_options,
        )
