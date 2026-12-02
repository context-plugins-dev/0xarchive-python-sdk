from __future__ import annotations

from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    BaseRawResponse,
    RawClient,
    RawError,
    RequestOptionsOrDict,
    async_json_decoder,
    json_decoder,
    raw_error_response,
    unwrap,
)
from ..errors.get_public_coverage_status_error import (
    GetPublicCoverageStatusErrorBody,
    get_public_coverage_status_error_mapper,
)
from ..errors.get_public_stats_error import GetPublicStatsErrorBody, get_public_stats_error_mapper
from ..errors.list_symbols_error import ListSymbolsErrorBody, list_symbols_error_mapper
from ..models.coverage_response import CoverageResponse
from ..models.health_response import HealthResponse
from ..models.stats_response import StatsResponse
from ..models.symbols_response import SymbolsResponse
from ..server.server import Server


class System:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = SystemWithRawResponse(client, server)

    def get_public_coverage_status(self, *, request_options: RequestOptionsOrDict | None = None) -> CoverageResponse:
        """Get the public coverage summary used by status and discovery surfaces. Response is cached by the API for five
        minutes. This no-auth public utility route reuses the data-quality coverage shape and is not a legacy alias.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Public coverage status

        Raises:
            ApiError: Invalid request Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(self._with_raw_response.get_public_coverage_status(request_options=request_options))

    def get_public_stats(self, *, request_options: RequestOptionsOrDict | None = None) -> StatsResponse:
        """Get lightweight public statistics used by website/product surfaces. This is a no-auth public utility route,
        not a legacy alias.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Public statistics

        Raises:
            ApiError: Invalid request Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(self._with_raw_response.get_public_stats(request_options=request_options))

    def health_check(self, *, request_options: RequestOptionsOrDict | None = None) -> HealthResponse:
        """Check API health status. No authentication required.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            API is healthy

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.health_check(request_options=request_options))

    def list_symbols(self, *, request_options: RequestOptionsOrDict | None = None) -> SymbolsResponse:
        """List the public market symbol universe across supported 0xArchive venue families. This no-auth feed powers
        website discovery and can be used before choosing a venue-specific route. It is a public utility route, not a
        legacy alias.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Public symbol universe

        Raises:
            ApiError: Invalid request Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(self._with_raw_response.list_symbols(request_options=request_options))

    @property
    def with_raw_response(self) -> SystemWithRawResponse:
        return self._with_raw_response


class AsyncSystem:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncSystemWithRawResponse(client, server)

    async def get_public_coverage_status(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> CoverageResponse:
        """Get the public coverage summary used by status and discovery surfaces. Response is cached by the API for five
        minutes. This no-auth public utility route reuses the data-quality coverage shape and is not a legacy alias.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Public coverage status

        Raises:
            ApiError: Invalid request Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(await self._with_raw_response.get_public_coverage_status(request_options=request_options))

    async def get_public_stats(self, *, request_options: AsyncRequestOptionsOrDict | None = None) -> StatsResponse:
        """Get lightweight public statistics used by website/product surfaces. This is a no-auth public utility route,
        not a legacy alias.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Public statistics

        Raises:
            ApiError: Invalid request Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(await self._with_raw_response.get_public_stats(request_options=request_options))

    async def health_check(self, *, request_options: AsyncRequestOptionsOrDict | None = None) -> HealthResponse:
        """Check API health status. No authentication required.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            API is healthy

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.health_check(request_options=request_options))

    async def list_symbols(self, *, request_options: AsyncRequestOptionsOrDict | None = None) -> SymbolsResponse:
        """List the public market symbol universe across supported 0xArchive venue families. This no-auth feed powers
        website discovery and can be used before choosing a venue-specific route. It is a public utility route, not a
        legacy alias.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Public symbol universe

        Raises:
            ApiError: Invalid request Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(await self._with_raw_response.list_symbols(request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncSystemWithRawResponse:
        return self._with_raw_response


class SystemWithRawResponse(BaseRawResponse[RawClient, Server]):
    def get_public_coverage_status(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[CoverageResponse, GetPublicCoverageStatusErrorBody]:
        """Get the public coverage summary used by status and discovery surfaces. Response is cached by the API for five
        minutes. This no-auth public utility route reuses the data-quality coverage shape and is not a legacy alias.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/status/coverage"),
            decoder=json_decoder[CoverageResponse],
            error_mapper=get_public_coverage_status_error_mapper,
            request_options=request_options,
        )

    def get_public_stats(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[StatsResponse, GetPublicStatsErrorBody]:
        """Get lightweight public statistics used by website/product surfaces. This is a no-auth public utility route,
        not a legacy alias.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/stats"),
            decoder=json_decoder[StatsResponse],
            error_mapper=get_public_stats_error_mapper,
            request_options=request_options,
        )

    def health_check(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[HealthResponse, RawError]:
        """Check API health status. No authentication required.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/health"),
            decoder=json_decoder[HealthResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def list_symbols(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[SymbolsResponse, ListSymbolsErrorBody]:
        """List the public market symbol universe across supported 0xArchive venue families. This no-auth feed powers
        website discovery and can be used before choosing a venue-specific route. It is a public utility route, not a
        legacy alias.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/symbols"),
            decoder=json_decoder[SymbolsResponse],
            error_mapper=list_symbols_error_mapper,
            request_options=request_options,
        )


class AsyncSystemWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def get_public_coverage_status(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[CoverageResponse, GetPublicCoverageStatusErrorBody]:
        """Get the public coverage summary used by status and discovery surfaces. Response is cached by the API for five
        minutes. This no-auth public utility route reuses the data-quality coverage shape and is not a legacy alias.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/status/coverage"),
            decoder=async_json_decoder[CoverageResponse],
            error_mapper=get_public_coverage_status_error_mapper,
            request_options=request_options,
        )

    async def get_public_stats(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[StatsResponse, GetPublicStatsErrorBody]:
        """Get lightweight public statistics used by website/product surfaces. This is a no-auth public utility route,
        not a legacy alias.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/stats"),
            decoder=async_json_decoder[StatsResponse],
            error_mapper=get_public_stats_error_mapper,
            request_options=request_options,
        )

    async def health_check(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[HealthResponse, RawError]:
        """Check API health status. No authentication required.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/health"),
            decoder=async_json_decoder[HealthResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def list_symbols(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[SymbolsResponse, ListSymbolsErrorBody]:
        """List the public market symbol universe across supported 0xArchive venue families. This no-auth feed powers
        website discovery and can be used before choosing a venue-specific route. It is a public utility route, not a
        legacy alias.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/symbols"),
            decoder=async_json_decoder[SymbolsResponse],
            error_mapper=list_symbols_error_mapper,
            request_options=request_options,
        )
