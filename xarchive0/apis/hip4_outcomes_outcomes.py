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
from ..errors.get_hip4_outcome_by_slug_error import GetHip4OutcomeBySlugErrorBody, get_hip4_outcome_by_slug_error_mapper
from ..errors.get_hip4_outcome_error import GetHip4OutcomeErrorBody, get_hip4_outcome_error_mapper
from ..errors.list_hip4_outcomes_error import ListHip4OutcomesErrorBody, list_hip4_outcomes_error_mapper
from ..models.api_response_hip4_outcome_aggregate import ApiResponseHip4OutcomeAggregate
from ..models.api_response_hip4_outcome_aggregate_array import ApiResponseHip4OutcomeAggregateArray
from ..server.server import Server


class Hip4OutcomesOutcomes:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = Hip4OutcomesOutcomesWithRawResponse(client, server, auth)

    def get_hip4_outcome(
        self, outcome_id: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResponseHip4OutcomeAggregate:
        """Get a single HIP-4 outcome by ``outcome_id``. Response uses ``Hip4OutcomeAggregate`` WITH ``aggregated_oi``
        populated: latest both-sides OI snapshot including ``outcome_display_open_interest_contracts`` (sum of side0 +
        side1), ``paired_set_supply_contracts`` (paired-set notional), and ``side_supply_parity`` (whether side0 ==
        side1 within tolerance). Currency is always ``USDH``. Data available from May 2026.

        Args:
            outcome_id: Numeric outcome ID (integer >= 0). Each outcome has two sides: side 0 (Yes) and side 1 (No).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            HIP-4 outcome detail (with ``aggregated_oi``)

        Raises:
            ApiError: Invalid request Authentication required Resource not found Rate limit exceeded ``error`` is
                ``Error | RawError``."""
        return unwrap(self._with_raw_response.get_hip4_outcome(outcome_id, request_options=request_options))

    def get_hip4_outcome_by_slug(
        self, slug: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResponseHip4OutcomeAggregate:
        """Look up a HIP-4 outcome aggregate by synthesized outcome slug or side slug, for example
        ``btc-above-78213-may-04-0600`` or ``btc-above-78213-yes-may-04-0600``. Returns the same aggregate shape as
        ``/outcomes/{outcome_id}`` with ``aggregated_oi`` populated when available.

        Args:
            slug: HIP-4 outcome or side slug.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            HIP-4 outcome aggregate

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(self._with_raw_response.get_hip4_outcome_by_slug(slug, request_options=request_options))

    def list_hip4_outcomes(
        self,
        *,
        is_settled: bool | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponseHip4OutcomeAggregateArray:
        """List HIP-4 outcome markets (one row per outcome, both sides combined). Optional ``is_settled`` filter. Cursor
        pagination. Response uses ``Hip4OutcomeAggregate`` and OMITS the ``aggregated_oi`` field. Use
        ``/outcomes/{outcome_id}`` to fetch a single outcome with ``aggregated_oi`` populated. Data available from May
        2026.

        Args:
            is_settled: Filter by settlement status. Omit to return both live and settled outcomes.
            cursor: Cursor for pagination (use the value from previous response's ``next_cursor``)
            limit: Maximum number of results (default: 100, max: 1000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of HIP-4 outcomes (without ``aggregated_oi``)

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.list_hip4_outcomes(
                is_settled=is_settled, cursor=cursor, limit=limit, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> Hip4OutcomesOutcomesWithRawResponse:
        return self._with_raw_response


class AsyncHip4OutcomesOutcomes:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncHip4OutcomesOutcomesWithRawResponse(client, server, auth)

    async def get_hip4_outcome(
        self, outcome_id: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResponseHip4OutcomeAggregate:
        """Get a single HIP-4 outcome by ``outcome_id``. Response uses ``Hip4OutcomeAggregate`` WITH ``aggregated_oi``
        populated: latest both-sides OI snapshot including ``outcome_display_open_interest_contracts`` (sum of side0 +
        side1), ``paired_set_supply_contracts`` (paired-set notional), and ``side_supply_parity`` (whether side0 ==
        side1 within tolerance). Currency is always ``USDH``. Data available from May 2026.

        Args:
            outcome_id: Numeric outcome ID (integer >= 0). Each outcome has two sides: side 0 (Yes) and side 1 (No).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            HIP-4 outcome detail (with ``aggregated_oi``)

        Raises:
            ApiError: Invalid request Authentication required Resource not found Rate limit exceeded ``error`` is
                ``Error | RawError``."""
        return unwrap(await self._with_raw_response.get_hip4_outcome(outcome_id, request_options=request_options))

    async def get_hip4_outcome_by_slug(
        self, slug: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResponseHip4OutcomeAggregate:
        """Look up a HIP-4 outcome aggregate by synthesized outcome slug or side slug, for example
        ``btc-above-78213-may-04-0600`` or ``btc-above-78213-yes-may-04-0600``. Returns the same aggregate shape as
        ``/outcomes/{outcome_id}`` with ``aggregated_oi`` populated when available.

        Args:
            slug: HIP-4 outcome or side slug.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            HIP-4 outcome aggregate

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(await self._with_raw_response.get_hip4_outcome_by_slug(slug, request_options=request_options))

    async def list_hip4_outcomes(
        self,
        *,
        is_settled: bool | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponseHip4OutcomeAggregateArray:
        """List HIP-4 outcome markets (one row per outcome, both sides combined). Optional ``is_settled`` filter. Cursor
        pagination. Response uses ``Hip4OutcomeAggregate`` and OMITS the ``aggregated_oi`` field. Use
        ``/outcomes/{outcome_id}`` to fetch a single outcome with ``aggregated_oi`` populated. Data available from May
        2026.

        Args:
            is_settled: Filter by settlement status. Omit to return both live and settled outcomes.
            cursor: Cursor for pagination (use the value from previous response's ``next_cursor``)
            limit: Maximum number of results (default: 100, max: 1000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of HIP-4 outcomes (without ``aggregated_oi``)

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.list_hip4_outcomes(
                is_settled=is_settled, cursor=cursor, limit=limit, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncHip4OutcomesOutcomesWithRawResponse:
        return self._with_raw_response


class Hip4OutcomesOutcomesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_hip4_outcome(
        self, outcome_id: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ApiResponseHip4OutcomeAggregate, GetHip4OutcomeErrorBody]:
        """Get a single HIP-4 outcome by ``outcome_id``. Response uses ``Hip4OutcomeAggregate`` WITH ``aggregated_oi``
        populated: latest both-sides OI snapshot including ``outcome_display_open_interest_contracts`` (sum of side0 +
        side1), ``paired_set_supply_contracts`` (paired-set notional), and ``side_supply_parity`` (whether side0 ==
        side1 within tolerance). Currency is always ``USDH``. Data available from May 2026.

        Args:
            outcome_id: Numeric outcome ID (integer >= 0). Each outcome has two sides: side 0 (Yes) and side 1 (No).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/hip4/outcomes/{outcome_id}"),
            path_params=[param[int]("outcome_id", outcome_id)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseHip4OutcomeAggregate],
            error_mapper=get_hip4_outcome_error_mapper,
            request_options=request_options,
        )

    def get_hip4_outcome_by_slug(
        self, slug: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ApiResponseHip4OutcomeAggregate, GetHip4OutcomeBySlugErrorBody]:
        """Look up a HIP-4 outcome aggregate by synthesized outcome slug or side slug, for example
        ``btc-above-78213-may-04-0600`` or ``btc-above-78213-yes-may-04-0600``. Returns the same aggregate shape as
        ``/outcomes/{outcome_id}`` with ``aggregated_oi`` populated when available.

        Args:
            slug: HIP-4 outcome or side slug.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/hip4/outcomes/by-slug/{slug}"),
            path_params=[param[str]("slug", slug)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseHip4OutcomeAggregate],
            error_mapper=get_hip4_outcome_by_slug_error_mapper,
            request_options=request_options,
        )

    def list_hip4_outcomes(
        self,
        *,
        is_settled: bool | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseHip4OutcomeAggregateArray, ListHip4OutcomesErrorBody]:
        """List HIP-4 outcome markets (one row per outcome, both sides combined). Optional ``is_settled`` filter. Cursor
        pagination. Response uses ``Hip4OutcomeAggregate`` and OMITS the ``aggregated_oi`` field. Use
        ``/outcomes/{outcome_id}`` to fetch a single outcome with ``aggregated_oi`` populated. Data available from May
        2026.

        Args:
            is_settled: Filter by settlement status. Omit to return both live and settled outcomes.
            cursor: Cursor for pagination (use the value from previous response's ``next_cursor``)
            limit: Maximum number of results (default: 100, max: 1000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/hip4/outcomes"),
            query_params=[
                param[bool | None]("is_settled", is_settled),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseHip4OutcomeAggregateArray],
            error_mapper=list_hip4_outcomes_error_mapper,
            request_options=request_options,
        )


class AsyncHip4OutcomesOutcomesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_hip4_outcome(
        self, outcome_id: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ApiResponseHip4OutcomeAggregate, GetHip4OutcomeErrorBody]:
        """Get a single HIP-4 outcome by ``outcome_id``. Response uses ``Hip4OutcomeAggregate`` WITH ``aggregated_oi``
        populated: latest both-sides OI snapshot including ``outcome_display_open_interest_contracts`` (sum of side0 +
        side1), ``paired_set_supply_contracts`` (paired-set notional), and ``side_supply_parity`` (whether side0 ==
        side1 within tolerance). Currency is always ``USDH``. Data available from May 2026.

        Args:
            outcome_id: Numeric outcome ID (integer >= 0). Each outcome has two sides: side 0 (Yes) and side 1 (No).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/hip4/outcomes/{outcome_id}"),
            path_params=[param[int]("outcome_id", outcome_id)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseHip4OutcomeAggregate],
            error_mapper=get_hip4_outcome_error_mapper,
            request_options=request_options,
        )

    async def get_hip4_outcome_by_slug(
        self, slug: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ApiResponseHip4OutcomeAggregate, GetHip4OutcomeBySlugErrorBody]:
        """Look up a HIP-4 outcome aggregate by synthesized outcome slug or side slug, for example
        ``btc-above-78213-may-04-0600`` or ``btc-above-78213-yes-may-04-0600``. Returns the same aggregate shape as
        ``/outcomes/{outcome_id}`` with ``aggregated_oi`` populated when available.

        Args:
            slug: HIP-4 outcome or side slug.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/hip4/outcomes/by-slug/{slug}"),
            path_params=[param[str]("slug", slug)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseHip4OutcomeAggregate],
            error_mapper=get_hip4_outcome_by_slug_error_mapper,
            request_options=request_options,
        )

    async def list_hip4_outcomes(
        self,
        *,
        is_settled: bool | None = None,
        cursor: str | None = None,
        limit: int | None = 100,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseHip4OutcomeAggregateArray, ListHip4OutcomesErrorBody]:
        """List HIP-4 outcome markets (one row per outcome, both sides combined). Optional ``is_settled`` filter. Cursor
        pagination. Response uses ``Hip4OutcomeAggregate`` and OMITS the ``aggregated_oi`` field. Use
        ``/outcomes/{outcome_id}`` to fetch a single outcome with ``aggregated_oi`` populated. Data available from May
        2026.

        Args:
            is_settled: Filter by settlement status. Omit to return both live and settled outcomes.
            cursor: Cursor for pagination (use the value from previous response's ``next_cursor``)
            limit: Maximum number of results (default: 100, max: 1000)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/hip4/outcomes"),
            query_params=[
                param[bool | None]("is_settled", is_settled),
                param[str | None]("cursor", cursor),
                param[int | None]("limit", limit),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseHip4OutcomeAggregateArray],
            error_mapper=list_hip4_outcomes_error_mapper,
            request_options=request_options,
        )
