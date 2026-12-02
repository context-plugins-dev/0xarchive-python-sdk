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
from ..errors.get_hip3_instrument_error import GetHip3InstrumentErrorBody, get_hip3_instrument_error_mapper
from ..errors.list_hip3_instruments_error import ListHip3InstrumentsErrorBody, list_hip3_instruments_error_mapper
from ..models.api_response_hip3_instrument import ApiResponseHip3Instrument
from ..models.api_response_hip3_instrument_array import ApiResponseHip3InstrumentArray
from ..server.server import Server


class Hip3BuilderPerpsInstruments:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = Hip3BuilderPerpsInstrumentsWithRawResponse(client, server, auth)

    def get_hip3_instrument(
        self, symbol: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResponseHip3Instrument:
        """Get a specific HIP-3 instrument by coin name with latest market data. Coin names are case-sensitive (e.g.,
        km:US500, xyz:XYZ100).

        Args:
            symbol: HIP-3 symbol name (e.g., km:US500, xyz:XYZ100). Case-sensitive.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            HIP-3 instrument details

        Raises:
            ApiError: Invalid request Authentication required Resource not found Rate limit exceeded ``error`` is
                ``Error | RawError``."""
        return unwrap(self._with_raw_response.get_hip3_instrument(symbol, request_options=request_options))

    def list_hip3_instruments(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResponseHip3InstrumentArray:
        """List currently available HIP-3 builder-deployed perpetuals with latest market data (mark price, open
        interest, mid price). Use this route for discovery before selecting a symbol-specific data route.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of HIP-3 instruments

        Raises:
            ApiError: Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(self._with_raw_response.list_hip3_instruments(request_options=request_options))

    @property
    def with_raw_response(self) -> Hip3BuilderPerpsInstrumentsWithRawResponse:
        return self._with_raw_response


class AsyncHip3BuilderPerpsInstruments:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncHip3BuilderPerpsInstrumentsWithRawResponse(client, server, auth)

    async def get_hip3_instrument(
        self, symbol: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResponseHip3Instrument:
        """Get a specific HIP-3 instrument by coin name with latest market data. Coin names are case-sensitive (e.g.,
        km:US500, xyz:XYZ100).

        Args:
            symbol: HIP-3 symbol name (e.g., km:US500, xyz:XYZ100). Case-sensitive.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            HIP-3 instrument details

        Raises:
            ApiError: Invalid request Authentication required Resource not found Rate limit exceeded ``error`` is
                ``Error | RawError``."""
        return unwrap(await self._with_raw_response.get_hip3_instrument(symbol, request_options=request_options))

    async def list_hip3_instruments(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResponseHip3InstrumentArray:
        """List currently available HIP-3 builder-deployed perpetuals with latest market data (mark price, open
        interest, mid price). Use this route for discovery before selecting a symbol-specific data route.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of HIP-3 instruments

        Raises:
            ApiError: Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(await self._with_raw_response.list_hip3_instruments(request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncHip3BuilderPerpsInstrumentsWithRawResponse:
        return self._with_raw_response


class Hip3BuilderPerpsInstrumentsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_hip3_instrument(
        self, symbol: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ApiResponseHip3Instrument, GetHip3InstrumentErrorBody]:
        """Get a specific HIP-3 instrument by coin name with latest market data. Coin names are case-sensitive (e.g.,
        km:US500, xyz:XYZ100).

        Args:
            symbol: HIP-3 symbol name (e.g., km:US500, xyz:XYZ100). Case-sensitive.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/hip3/instruments/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseHip3Instrument],
            error_mapper=get_hip3_instrument_error_mapper,
            request_options=request_options,
        )

    def list_hip3_instruments(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ApiResponseHip3InstrumentArray, ListHip3InstrumentsErrorBody]:
        """List currently available HIP-3 builder-deployed perpetuals with latest market data (mark price, open
        interest, mid price). Use this route for discovery before selecting a symbol-specific data route.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/hip3/instruments"),
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseHip3InstrumentArray],
            error_mapper=list_hip3_instruments_error_mapper,
            request_options=request_options,
        )


class AsyncHip3BuilderPerpsInstrumentsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_hip3_instrument(
        self, symbol: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ApiResponseHip3Instrument, GetHip3InstrumentErrorBody]:
        """Get a specific HIP-3 instrument by coin name with latest market data. Coin names are case-sensitive (e.g.,
        km:US500, xyz:XYZ100).

        Args:
            symbol: HIP-3 symbol name (e.g., km:US500, xyz:XYZ100). Case-sensitive.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/hip3/instruments/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseHip3Instrument],
            error_mapper=get_hip3_instrument_error_mapper,
            request_options=request_options,
        )

    async def list_hip3_instruments(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ApiResponseHip3InstrumentArray, ListHip3InstrumentsErrorBody]:
        """List currently available HIP-3 builder-deployed perpetuals with latest market data (mark price, open
        interest, mid price). Use this route for discovery before selecting a symbol-specific data route.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/hip3/instruments"),
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseHip3InstrumentArray],
            error_mapper=list_hip3_instruments_error_mapper,
            request_options=request_options,
        )
