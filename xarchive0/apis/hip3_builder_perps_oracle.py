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
from ..errors.get_hip3_oracle_discovery_bounds_error import (
    GetHip3OracleDiscoveryBoundsErrorBody,
    get_hip3_oracle_discovery_bounds_error_mapper,
)
from ..errors.get_hip3_oracle_external_price_error import (
    GetHip3OracleExternalPriceErrorBody,
    get_hip3_oracle_external_price_error_mapper,
)
from ..models.api_response_hip3_oracle_discovery_bounds import ApiResponseHip3OracleDiscoveryBounds
from ..models.api_response_hip3_oracle_external_price import ApiResponseHip3OracleExternalPrice
from ..server.server import Server


class Hip3BuilderPerpsOracle:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = Hip3BuilderPerpsOracleWithRawResponse(client, server, auth)

    def get_hip3_oracle_discovery_bounds(
        self, symbol: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResponseHip3OracleDiscoveryBounds:
        """Get the instantaneous discovery bounds for a HIP-3 market using the current reference price and max leverage.
        The full ratcheted range can be wider when deployer-specific reset config applies. Live responses currently
        meter this route at 1 credit per request.

        Args:
            symbol: HIP-3 symbol with builder prefix. Case-sensitive.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            HIP-3 oracle discovery bounds

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(self._with_raw_response.get_hip3_oracle_discovery_bounds(symbol, request_options=request_options))

    def get_hip3_oracle_external_price(
        self, symbol: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResponseHip3OracleExternalPrice:
        """Get the latest deployer-pushed external reference price and mark price for a HIP-3 market. Live responses
        currently meter this route at 1 credit per request.

        Args:
            symbol: HIP-3 symbol with builder prefix. Case-sensitive.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            HIP-3 oracle external price

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(self._with_raw_response.get_hip3_oracle_external_price(symbol, request_options=request_options))

    @property
    def with_raw_response(self) -> Hip3BuilderPerpsOracleWithRawResponse:
        return self._with_raw_response


class AsyncHip3BuilderPerpsOracle:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncHip3BuilderPerpsOracleWithRawResponse(client, server, auth)

    async def get_hip3_oracle_discovery_bounds(
        self, symbol: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResponseHip3OracleDiscoveryBounds:
        """Get the instantaneous discovery bounds for a HIP-3 market using the current reference price and max leverage.
        The full ratcheted range can be wider when deployer-specific reset config applies. Live responses currently
        meter this route at 1 credit per request.

        Args:
            symbol: HIP-3 symbol with builder prefix. Case-sensitive.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            HIP-3 oracle discovery bounds

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_hip3_oracle_discovery_bounds(symbol, request_options=request_options)
        )

    async def get_hip3_oracle_external_price(
        self, symbol: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResponseHip3OracleExternalPrice:
        """Get the latest deployer-pushed external reference price and mark price for a HIP-3 market. Live responses
        currently meter this route at 1 credit per request.

        Args:
            symbol: HIP-3 symbol with builder prefix. Case-sensitive.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            HIP-3 oracle external price

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.get_hip3_oracle_external_price(symbol, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncHip3BuilderPerpsOracleWithRawResponse:
        return self._with_raw_response


class Hip3BuilderPerpsOracleWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_hip3_oracle_discovery_bounds(
        self, symbol: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ApiResponseHip3OracleDiscoveryBounds, GetHip3OracleDiscoveryBoundsErrorBody]:
        """Get the instantaneous discovery bounds for a HIP-3 market using the current reference price and max leverage.
        The full ratcheted range can be wider when deployer-specific reset config applies. Live responses currently
        meter this route at 1 credit per request.

        Args:
            symbol: HIP-3 symbol with builder prefix. Case-sensitive.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/hip3/oracle/discovery-bounds/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseHip3OracleDiscoveryBounds],
            error_mapper=get_hip3_oracle_discovery_bounds_error_mapper,
            request_options=request_options,
        )

    def get_hip3_oracle_external_price(
        self, symbol: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ApiResponseHip3OracleExternalPrice, GetHip3OracleExternalPriceErrorBody]:
        """Get the latest deployer-pushed external reference price and mark price for a HIP-3 market. Live responses
        currently meter this route at 1 credit per request.

        Args:
            symbol: HIP-3 symbol with builder prefix. Case-sensitive.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/hip3/oracle/external-price/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseHip3OracleExternalPrice],
            error_mapper=get_hip3_oracle_external_price_error_mapper,
            request_options=request_options,
        )


class AsyncHip3BuilderPerpsOracleWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_hip3_oracle_discovery_bounds(
        self, symbol: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ApiResponseHip3OracleDiscoveryBounds, GetHip3OracleDiscoveryBoundsErrorBody]:
        """Get the instantaneous discovery bounds for a HIP-3 market using the current reference price and max leverage.
        The full ratcheted range can be wider when deployer-specific reset config applies. Live responses currently
        meter this route at 1 credit per request.

        Args:
            symbol: HIP-3 symbol with builder prefix. Case-sensitive.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/hip3/oracle/discovery-bounds/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseHip3OracleDiscoveryBounds],
            error_mapper=get_hip3_oracle_discovery_bounds_error_mapper,
            request_options=request_options,
        )

    async def get_hip3_oracle_external_price(
        self, symbol: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ApiResponseHip3OracleExternalPrice, GetHip3OracleExternalPriceErrorBody]:
        """Get the latest deployer-pushed external reference price and mark price for a HIP-3 market. Live responses
        currently meter this route at 1 credit per request.

        Args:
            symbol: HIP-3 symbol with builder prefix. Case-sensitive.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/hip3/oracle/external-price/{symbol}"),
            path_params=[param[str]("symbol", symbol)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseHip3OracleExternalPrice],
            error_mapper=get_hip3_oracle_external_price_error_mapper,
            request_options=request_options,
        )
