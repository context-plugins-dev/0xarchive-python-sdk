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
from ..errors.get_hip4_instrument_error import GetHip4InstrumentErrorBody, get_hip4_instrument_error_mapper
from ..errors.list_hip4_instruments_error import ListHip4InstrumentsErrorBody, list_hip4_instruments_error_mapper
from ..models.api_response_hip4_outcome import ApiResponseHip4Outcome
from ..models.api_response_hip4_outcome_array import ApiResponseHip4OutcomeArray
from ..server.server import Server


class Hip4OutcomesInstruments:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = Hip4OutcomesInstrumentsWithRawResponse(client, server, auth)

    def get_hip4_instrument(
        self, symbol: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResponseHip4Outcome:
        """Get a single HIP-4 per-side instrument by coin id (e.g., ``0``, ``1``). The ``#``-prefixed form (``#0``,
        ``#1``) is also accepted.

        Args:
            symbol: HIP-4 coin id (e.g., ``0`` for outcome 0 Yes side, ``1`` for No side). The ``#``-prefixed form
                (``#0``, ``#1``) is also accepted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            HIP-4 instrument detail

        Raises:
            ApiError: Invalid request Authentication required Resource not found Rate limit exceeded ``error`` is
                ``Error | RawError``."""
        return unwrap(self._with_raw_response.get_hip4_instrument(symbol, request_options=request_options))

    def list_hip4_instruments(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResponseHip4OutcomeArray:
        """List all HIP-4 outcome-market per-side instruments (one row per ``#N`` coin). Each outcome has two sides:
        side 0 (Yes) and side 1 (No). Coins are ``#``-prefixed.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of HIP-4 per-side instruments

        Raises:
            ApiError: Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(self._with_raw_response.list_hip4_instruments(request_options=request_options))

    @property
    def with_raw_response(self) -> Hip4OutcomesInstrumentsWithRawResponse:
        return self._with_raw_response


class AsyncHip4OutcomesInstruments:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncHip4OutcomesInstrumentsWithRawResponse(client, server, auth)

    async def get_hip4_instrument(
        self, symbol: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResponseHip4Outcome:
        """Get a single HIP-4 per-side instrument by coin id (e.g., ``0``, ``1``). The ``#``-prefixed form (``#0``,
        ``#1``) is also accepted.

        Args:
            symbol: HIP-4 coin id (e.g., ``0`` for outcome 0 Yes side, ``1`` for No side). The ``#``-prefixed form
                (``#0``, ``#1``) is also accepted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            HIP-4 instrument detail

        Raises:
            ApiError: Invalid request Authentication required Resource not found Rate limit exceeded ``error`` is
                ``Error | RawError``."""
        return unwrap(await self._with_raw_response.get_hip4_instrument(symbol, request_options=request_options))

    async def list_hip4_instruments(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResponseHip4OutcomeArray:
        """List all HIP-4 outcome-market per-side instruments (one row per ``#N`` coin). Each outcome has two sides:
        side 0 (Yes) and side 1 (No). Coins are ``#``-prefixed.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of HIP-4 per-side instruments

        Raises:
            ApiError: Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(await self._with_raw_response.list_hip4_instruments(request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncHip4OutcomesInstrumentsWithRawResponse:
        return self._with_raw_response


class Hip4OutcomesInstrumentsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_hip4_instrument(
        self, symbol: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ApiResponseHip4Outcome, GetHip4InstrumentErrorBody]:
        """Get a single HIP-4 per-side instrument by coin id (e.g., ``0``, ``1``). The ``#``-prefixed form (``#0``,
        ``#1``) is also accepted.

        Args:
            symbol: HIP-4 coin id (e.g., ``0`` for outcome 0 Yes side, ``1`` for No side). The ``#``-prefixed form
                (``#0``, ``#1``) is also accepted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/hip4/instruments/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseHip4Outcome],
            error_mapper=get_hip4_instrument_error_mapper,
            request_options=request_options,
        )

    def list_hip4_instruments(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ApiResponseHip4OutcomeArray, ListHip4InstrumentsErrorBody]:
        """List all HIP-4 outcome-market per-side instruments (one row per ``#N`` coin). Each outcome has two sides:
        side 0 (Yes) and side 1 (No). Coins are ``#``-prefixed.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/hip4/instruments"),
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseHip4OutcomeArray],
            error_mapper=list_hip4_instruments_error_mapper,
            request_options=request_options,
        )


class AsyncHip4OutcomesInstrumentsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_hip4_instrument(
        self, symbol: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ApiResponseHip4Outcome, GetHip4InstrumentErrorBody]:
        """Get a single HIP-4 per-side instrument by coin id (e.g., ``0``, ``1``). The ``#``-prefixed form (``#0``,
        ``#1``) is also accepted.

        Args:
            symbol: HIP-4 coin id (e.g., ``0`` for outcome 0 Yes side, ``1`` for No side). The ``#``-prefixed form
                (``#0``, ``#1``) is also accepted.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/hip4/instruments/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseHip4Outcome],
            error_mapper=get_hip4_instrument_error_mapper,
            request_options=request_options,
        )

    async def list_hip4_instruments(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ApiResponseHip4OutcomeArray, ListHip4InstrumentsErrorBody]:
        """List all HIP-4 outcome-market per-side instruments (one row per ``#N`` coin). Each outcome has two sides:
        side 0 (Yes) and side 1 (No). Coins are ``#``-prefixed.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/hip4/instruments"),
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseHip4OutcomeArray],
            error_mapper=list_hip4_instruments_error_mapper,
            request_options=request_options,
        )
