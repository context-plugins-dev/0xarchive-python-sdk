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
from ..errors.get_hyperliquid_instrument_error import (
    GetHyperliquidInstrumentErrorBody,
    get_hyperliquid_instrument_error_mapper,
)
from ..errors.list_hyperliquid_instruments_error import (
    ListHyperliquidInstrumentsErrorBody,
    list_hyperliquid_instruments_error_mapper,
)
from ..models.api_response_instrument import ApiResponseInstrument
from ..models.api_response_instrument_array import ApiResponseInstrumentArray
from ..server.server import Server


class HyperliquidInstruments:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = HyperliquidInstrumentsWithRawResponse(client, server, auth)

    def get_hyperliquid_instrument(
        self, symbol: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResponseInstrument:
        """Get details for a specific Hyperliquid trading instrument.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Instrument details

        Raises:
            ApiError: Invalid request Authentication required Resource not found Rate limit exceeded ``error`` is
                ``Error | RawError``."""
        return unwrap(self._with_raw_response.get_hyperliquid_instrument(symbol, request_options=request_options))

    def list_hyperliquid_instruments(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResponseInstrumentArray:
        """Get all available Hyperliquid trading instruments with their specifications.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of instruments

        Raises:
            ApiError: Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(self._with_raw_response.list_hyperliquid_instruments(request_options=request_options))

    @property
    def with_raw_response(self) -> HyperliquidInstrumentsWithRawResponse:
        return self._with_raw_response


class AsyncHyperliquidInstruments:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncHyperliquidInstrumentsWithRawResponse(client, server, auth)

    async def get_hyperliquid_instrument(
        self, symbol: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResponseInstrument:
        """Get details for a specific Hyperliquid trading instrument.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Instrument details

        Raises:
            ApiError: Invalid request Authentication required Resource not found Rate limit exceeded ``error`` is
                ``Error | RawError``."""
        return unwrap(await self._with_raw_response.get_hyperliquid_instrument(symbol, request_options=request_options))

    async def list_hyperliquid_instruments(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResponseInstrumentArray:
        """Get all available Hyperliquid trading instruments with their specifications.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of instruments

        Raises:
            ApiError: Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(await self._with_raw_response.list_hyperliquid_instruments(request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncHyperliquidInstrumentsWithRawResponse:
        return self._with_raw_response


class HyperliquidInstrumentsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_hyperliquid_instrument(
        self, symbol: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ApiResponseInstrument, GetHyperliquidInstrumentErrorBody]:
        """Get details for a specific Hyperliquid trading instrument.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/instruments/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseInstrument],
            error_mapper=get_hyperliquid_instrument_error_mapper,
            request_options=request_options,
        )

    def list_hyperliquid_instruments(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ApiResponseInstrumentArray, ListHyperliquidInstrumentsErrorBody]:
        """Get all available Hyperliquid trading instruments with their specifications.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/instruments"),
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseInstrumentArray],
            error_mapper=list_hyperliquid_instruments_error_mapper,
            request_options=request_options,
        )


class AsyncHyperliquidInstrumentsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_hyperliquid_instrument(
        self, symbol: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ApiResponseInstrument, GetHyperliquidInstrumentErrorBody]:
        """Get details for a specific Hyperliquid trading instrument.

        Args:
            symbol: Trading pair symbol (e.g., BTC, ETH, SOL)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/instruments/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseInstrument],
            error_mapper=get_hyperliquid_instrument_error_mapper,
            request_options=request_options,
        )

    async def list_hyperliquid_instruments(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ApiResponseInstrumentArray, ListHyperliquidInstrumentsErrorBody]:
        """Get all available Hyperliquid trading instruments with their specifications.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/instruments"),
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseInstrumentArray],
            error_mapper=list_hyperliquid_instruments_error_mapper,
            request_options=request_options,
        )
