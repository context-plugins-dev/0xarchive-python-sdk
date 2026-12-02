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
from ..errors.get_current_hip4_open_interest_error import (
    GetCurrentHip4OpenInterestErrorBody,
    get_current_hip4_open_interest_error_mapper,
)
from ..errors.get_hip4_open_interest_error import GetHip4OpenInterestErrorBody, get_hip4_open_interest_error_mapper
from ..models.api_response_hip4_open_interest import ApiResponseHip4OpenInterest
from ..models.api_response_hip4_open_interest_array import ApiResponseHip4OpenInterestArray
from ..models.enums.interval import IntervalOrStr
from ..server.server import Server


class Hip4OutcomesOpenInterest:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = Hip4OutcomesOpenInterestWithRawResponse(client, server, auth)

    def get_current_hip4_open_interest(
        self, symbol: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResponseHip4OpenInterest:
        """Get the latest per-side open interest value for a HIP-4 outcome side. Mirrors HIP-3 OI shape plus
        ``outcome_id`` and ``side`` fields. Note: ``mark_price`` for HIP-4 outcomes is an implied probability in [0,1],
        not a USD price; same field name as perps because Hyperliquid upstream uses ``markPx`` for both.

        Args:
            symbol: HIP-4 coin id (e.g., ``0`` for outcome 0 Yes side, ``1`` for No side). The ``#``-prefixed form
                (``#0``, ``#1``) is also accepted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Current open interest

        Raises:
            ApiError: Invalid request Authentication required Resource not found Rate limit exceeded ``error`` is
                ``Error | RawError``."""
        return unwrap(self._with_raw_response.get_current_hip4_open_interest(symbol, request_options=request_options))

    def get_hip4_open_interest(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: int | None = None,
        limit: int | None = 100,
        interval: IntervalOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponseHip4OpenInterestArray:
        """Get historical per-side open interest data for a HIP-4 outcome side. Mirrors HIP-3 OI shape plus
        ``outcome_id`` and ``side`` fields. Display/paired/parity aggregates (sum across both sides, paired-set supply,
        side-supply parity check) live on ``/outcomes/{outcome_id}.aggregated_oi``, NOT on this endpoint. Note:
        ``mark_price`` for HIP-4 outcomes is an implied probability in [0,1], not a USD price; same field name as perps
        because Hyperliquid upstream uses ``markPx`` for both. Data available from May 2026.

        Args:
            symbol: HIP-4 coin id (e.g., ``0`` for outcome 0 Yes side, ``1`` for No side). The ``#``-prefixed form
                (``#0``, ``#1``) is also accepted.
            start: Start timestamp in Unix milliseconds. Defaults to 24h ago.
            end: End timestamp in Unix milliseconds. Defaults to now.
            cursor: Cursor for pagination
            limit: Maximum number of results (default: 100, max: 1000)
            interval: Aggregation interval. When omitted, returns raw ~10 sec outcome-side open-interest updates.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Open interest data

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.get_hip4_open_interest(
                symbol,
                start=start,
                end=end,
                cursor=cursor,
                limit=limit,
                interval=interval,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> Hip4OutcomesOpenInterestWithRawResponse:
        return self._with_raw_response


class AsyncHip4OutcomesOpenInterest:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncHip4OutcomesOpenInterestWithRawResponse(client, server, auth)

    async def get_current_hip4_open_interest(
        self, symbol: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResponseHip4OpenInterest:
        """Get the latest per-side open interest value for a HIP-4 outcome side. Mirrors HIP-3 OI shape plus
        ``outcome_id`` and ``side`` fields. Note: ``mark_price`` for HIP-4 outcomes is an implied probability in [0,1],
        not a USD price; same field name as perps because Hyperliquid upstream uses ``markPx`` for both.

        Args:
            symbol: HIP-4 coin id (e.g., ``0`` for outcome 0 Yes side, ``1`` for No side). The ``#``-prefixed form
                (``#0``, ``#1``) is also accepted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Current open interest

        Raises:
            ApiError: Invalid request Authentication required Resource not found Rate limit exceeded ``error`` is
                ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_current_hip4_open_interest(symbol, request_options=request_options)
        )

    async def get_hip4_open_interest(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: int | None = None,
        limit: int | None = 100,
        interval: IntervalOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponseHip4OpenInterestArray:
        """Get historical per-side open interest data for a HIP-4 outcome side. Mirrors HIP-3 OI shape plus
        ``outcome_id`` and ``side`` fields. Display/paired/parity aggregates (sum across both sides, paired-set supply,
        side-supply parity check) live on ``/outcomes/{outcome_id}.aggregated_oi``, NOT on this endpoint. Note:
        ``mark_price`` for HIP-4 outcomes is an implied probability in [0,1], not a USD price; same field name as perps
        because Hyperliquid upstream uses ``markPx`` for both. Data available from May 2026.

        Args:
            symbol: HIP-4 coin id (e.g., ``0`` for outcome 0 Yes side, ``1`` for No side). The ``#``-prefixed form
                (``#0``, ``#1``) is also accepted.
            start: Start timestamp in Unix milliseconds. Defaults to 24h ago.
            end: End timestamp in Unix milliseconds. Defaults to now.
            cursor: Cursor for pagination
            limit: Maximum number of results (default: 100, max: 1000)
            interval: Aggregation interval. When omitted, returns raw ~10 sec outcome-side open-interest updates.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Open interest data

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_hip4_open_interest(
                symbol,
                start=start,
                end=end,
                cursor=cursor,
                limit=limit,
                interval=interval,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncHip4OutcomesOpenInterestWithRawResponse:
        return self._with_raw_response


class Hip4OutcomesOpenInterestWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_current_hip4_open_interest(
        self, symbol: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ApiResponseHip4OpenInterest, GetCurrentHip4OpenInterestErrorBody]:
        """Get the latest per-side open interest value for a HIP-4 outcome side. Mirrors HIP-3 OI shape plus
        ``outcome_id`` and ``side`` fields. Note: ``mark_price`` for HIP-4 outcomes is an implied probability in [0,1],
        not a USD price; same field name as perps because Hyperliquid upstream uses ``markPx`` for both.

        Args:
            symbol: HIP-4 coin id (e.g., ``0`` for outcome 0 Yes side, ``1`` for No side). The ``#``-prefixed form
                (``#0``, ``#1``) is also accepted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/hip4/openinterest/{symbol}/current"),
            path_params=[param[str]("symbol", symbol)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseHip4OpenInterest],
            error_mapper=get_current_hip4_open_interest_error_mapper,
            request_options=request_options,
        )

    def get_hip4_open_interest(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: int | None = None,
        limit: int | None = 100,
        interval: IntervalOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseHip4OpenInterestArray, GetHip4OpenInterestErrorBody]:
        """Get historical per-side open interest data for a HIP-4 outcome side. Mirrors HIP-3 OI shape plus
        ``outcome_id`` and ``side`` fields. Display/paired/parity aggregates (sum across both sides, paired-set supply,
        side-supply parity check) live on ``/outcomes/{outcome_id}.aggregated_oi``, NOT on this endpoint. Note:
        ``mark_price`` for HIP-4 outcomes is an implied probability in [0,1], not a USD price; same field name as perps
        because Hyperliquid upstream uses ``markPx`` for both. Data available from May 2026.

        Args:
            symbol: HIP-4 coin id (e.g., ``0`` for outcome 0 Yes side, ``1`` for No side). The ``#``-prefixed form
                (``#0``, ``#1``) is also accepted.
            start: Start timestamp in Unix milliseconds. Defaults to 24h ago.
            end: End timestamp in Unix milliseconds. Defaults to now.
            cursor: Cursor for pagination
            limit: Maximum number of results (default: 100, max: 1000)
            interval: Aggregation interval. When omitted, returns raw ~10 sec outcome-side open-interest updates.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/hip4/openinterest/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int | None]("start", start),
                param[int | None]("end", end),
                param[int | None]("cursor", cursor),
                param[int | None]("limit", limit),
                param[IntervalOrStr | None]("interval", interval),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseHip4OpenInterestArray],
            error_mapper=get_hip4_open_interest_error_mapper,
            request_options=request_options,
        )


class AsyncHip4OutcomesOpenInterestWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_current_hip4_open_interest(
        self, symbol: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ApiResponseHip4OpenInterest, GetCurrentHip4OpenInterestErrorBody]:
        """Get the latest per-side open interest value for a HIP-4 outcome side. Mirrors HIP-3 OI shape plus
        ``outcome_id`` and ``side`` fields. Note: ``mark_price`` for HIP-4 outcomes is an implied probability in [0,1],
        not a USD price; same field name as perps because Hyperliquid upstream uses ``markPx`` for both.

        Args:
            symbol: HIP-4 coin id (e.g., ``0`` for outcome 0 Yes side, ``1`` for No side). The ``#``-prefixed form
                (``#0``, ``#1``) is also accepted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/hip4/openinterest/{symbol}/current"),
            path_params=[param[str]("symbol", symbol)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseHip4OpenInterest],
            error_mapper=get_current_hip4_open_interest_error_mapper,
            request_options=request_options,
        )

    async def get_hip4_open_interest(
        self,
        symbol: str,
        *,
        start: int | None = None,
        end: int | None = None,
        cursor: int | None = None,
        limit: int | None = 100,
        interval: IntervalOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseHip4OpenInterestArray, GetHip4OpenInterestErrorBody]:
        """Get historical per-side open interest data for a HIP-4 outcome side. Mirrors HIP-3 OI shape plus
        ``outcome_id`` and ``side`` fields. Display/paired/parity aggregates (sum across both sides, paired-set supply,
        side-supply parity check) live on ``/outcomes/{outcome_id}.aggregated_oi``, NOT on this endpoint. Note:
        ``mark_price`` for HIP-4 outcomes is an implied probability in [0,1], not a USD price; same field name as perps
        because Hyperliquid upstream uses ``markPx`` for both. Data available from May 2026.

        Args:
            symbol: HIP-4 coin id (e.g., ``0`` for outcome 0 Yes side, ``1`` for No side). The ``#``-prefixed form
                (``#0``, ``#1``) is also accepted.
            start: Start timestamp in Unix milliseconds. Defaults to 24h ago.
            end: End timestamp in Unix milliseconds. Defaults to now.
            cursor: Cursor for pagination
            limit: Maximum number of results (default: 100, max: 1000)
            interval: Aggregation interval. When omitted, returns raw ~10 sec outcome-side open-interest updates.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/hip4/openinterest/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            query_params=[
                param[int | None]("start", start),
                param[int | None]("end", end),
                param[int | None]("cursor", cursor),
                param[int | None]("limit", limit),
                param[IntervalOrStr | None]("interval", interval),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseHip4OpenInterestArray],
            error_mapper=get_hip4_open_interest_error_mapper,
            request_options=request_options,
        )
