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
from ..errors.get_lighter_instrument_error import GetLighterInstrumentErrorBody, get_lighter_instrument_error_mapper
from ..errors.list_lighter_instruments_error import (
    ListLighterInstrumentsErrorBody,
    list_lighter_instruments_error_mapper,
)
from ..models.api_response_lighter_instrument import ApiResponseLighterInstrument
from ..models.api_response_lighter_instrument_array import ApiResponseLighterInstrumentArray
from ..server.server import Server


class LighterInstruments:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = LighterInstrumentsWithRawResponse(client, server, auth)

    def get_lighter_instrument(
        self, symbol: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResponseLighterInstrument:
        """Get details for a specific Lighter trading instrument. Returns a ``LighterInstrument`` object which includes
        fees, market ID, and minimum order amounts.

        Args:
            symbol: Trading pair symbol (e.g., ETH, BTC)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Lighter instrument details

        Raises:
            ApiError: Invalid request Authentication required Resource not found Rate limit exceeded ``error`` is
                ``Error | RawError``."""
        return unwrap(self._with_raw_response.get_lighter_instrument(symbol, request_options=request_options))

    def list_lighter_instruments(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResponseLighterInstrumentArray:
        """Get all available Lighter trading instruments with their specifications. Returns ``LighterInstrument``
        objects which include fees, market IDs, and minimum order amounts.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of Lighter instruments

        Raises:
            ApiError: Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(self._with_raw_response.list_lighter_instruments(request_options=request_options))

    @property
    def with_raw_response(self) -> LighterInstrumentsWithRawResponse:
        return self._with_raw_response


class AsyncLighterInstruments:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncLighterInstrumentsWithRawResponse(client, server, auth)

    async def get_lighter_instrument(
        self, symbol: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResponseLighterInstrument:
        """Get details for a specific Lighter trading instrument. Returns a ``LighterInstrument`` object which includes
        fees, market ID, and minimum order amounts.

        Args:
            symbol: Trading pair symbol (e.g., ETH, BTC)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Lighter instrument details

        Raises:
            ApiError: Invalid request Authentication required Resource not found Rate limit exceeded ``error`` is
                ``Error | RawError``."""
        return unwrap(await self._with_raw_response.get_lighter_instrument(symbol, request_options=request_options))

    async def list_lighter_instruments(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResponseLighterInstrumentArray:
        """Get all available Lighter trading instruments with their specifications. Returns ``LighterInstrument``
        objects which include fees, market IDs, and minimum order amounts.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of Lighter instruments

        Raises:
            ApiError: Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(await self._with_raw_response.list_lighter_instruments(request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncLighterInstrumentsWithRawResponse:
        return self._with_raw_response


class LighterInstrumentsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_lighter_instrument(
        self, symbol: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ApiResponseLighterInstrument, GetLighterInstrumentErrorBody]:
        """Get details for a specific Lighter trading instrument. Returns a ``LighterInstrument`` object which includes
        fees, market ID, and minimum order amounts.

        Args:
            symbol: Trading pair symbol (e.g., ETH, BTC)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/lighter/instruments/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseLighterInstrument],
            error_mapper=get_lighter_instrument_error_mapper,
            request_options=request_options,
        )

    def list_lighter_instruments(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ApiResponseLighterInstrumentArray, ListLighterInstrumentsErrorBody]:
        """Get all available Lighter trading instruments with their specifications. Returns ``LighterInstrument``
        objects which include fees, market IDs, and minimum order amounts.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/lighter/instruments"),
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseLighterInstrumentArray],
            error_mapper=list_lighter_instruments_error_mapper,
            request_options=request_options,
        )


class AsyncLighterInstrumentsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_lighter_instrument(
        self, symbol: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ApiResponseLighterInstrument, GetLighterInstrumentErrorBody]:
        """Get details for a specific Lighter trading instrument. Returns a ``LighterInstrument`` object which includes
        fees, market ID, and minimum order amounts.

        Args:
            symbol: Trading pair symbol (e.g., ETH, BTC)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/lighter/instruments/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseLighterInstrument],
            error_mapper=get_lighter_instrument_error_mapper,
            request_options=request_options,
        )

    async def list_lighter_instruments(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ApiResponseLighterInstrumentArray, ListLighterInstrumentsErrorBody]:
        """Get all available Lighter trading instruments with their specifications. Returns ``LighterInstrument``
        objects which include fees, market IDs, and minimum order amounts.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/lighter/instruments"),
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseLighterInstrumentArray],
            error_mapper=list_lighter_instruments_error_mapper,
            request_options=request_options,
        )
