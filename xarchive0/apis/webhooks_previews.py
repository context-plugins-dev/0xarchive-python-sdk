from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.dry_run_webhook_subscription_error import (
    DryRunWebhookSubscriptionErrorBody,
    dry_run_webhook_subscription_error_mapper,
)
from ..errors.estimate_webhook_subscription_error import (
    EstimateWebhookSubscriptionErrorBody,
    estimate_webhook_subscription_error_mapper,
)
from ..models.api_response_webhook_dry_run import ApiResponseWebhookDryRun
from ..models.api_response_webhook_estimate import ApiResponseWebhookEstimate
from ..models.enums.x_archive_version0 import XArchiveVersion0OrStr
from ..models.webhook_dry_run_request import WebhookDryRunRequest, WebhookDryRunRequestDict
from ..models.webhook_estimate_request import WebhookEstimateRequest, WebhookEstimateRequestDict
from ..server.server import Server


class WebhooksPreviews:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = WebhooksPreviewsWithRawResponse(client, server, auth)

    def dry_run_webhook_subscription(
        self,
        body: WebhookDryRunRequest | WebhookDryRunRequestDict,
        *,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponseWebhookDryRun:
        """Which occurrences in the last ``lookback_s`` seconds would this configuration have delivered? The
        configuration is validated and normalised exactly as a create, then evaluated against recent history. Nothing is
        stored and no delivery is sent. Available for ``account.fill``, ``account.transfer`` and ``market.liquidation``;
        another type is refused with the list of the ones that work. An address scoped type needs at least one watched
        wallet to report on. Authenticate with an API key or a signed-in dashboard session. Available on every plan,
        including Free, and metered like the market data it returns. At most six estimates and dry-runs a minute per
        account, shared between the two.

        Args:
            body: The request body.
            x_archive_version0: Selects the 2026-10 response contract. Send ``2026-10-01``; any dated version on or
                after it selects the same shapes. Without the header every response keeps its existing shape. With it: -
                The data quality routes, ``/v1/status/coverage`` and ``/v1/symbols`` answer the standard ``{success,
                data, meta}`` envelope. - Record times that are integer milliseconds by default become RFC 3339 UTC
                strings with millisecond precision, and the integer moves to a ``*_ms`` field: L4 resting-order
                ``timestamp`` (``timestamp_ms``), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood
                Chain liquidations and liquidation volume. Levels and trigger-levels ``snapshot_ts`` become RFC 3339
                with ``snapshot_ts_ms``. - Error bodies carry the contract ``error_code`` names: ``invalid_parameter``
                instead of ``invalid_query_params`` and ``invalid_path_params``, ``historical_depth_exceeded`` instead
                of ``history_window_exceeded``, and ``historical_range_exceeded`` instead of ``request_range_exceeded``;
                a malformed cursor that fails to parse answers 400 ``invalid_cursor`` instead of
                ``invalid_query_params``. With ``0xArchive-Version: 2026-10-01``, malformed cursors on trades,
                liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 ``invalid_cursor``.
                Without the header, the first six route families treat a malformed cursor as no cursor and return the
                first page; order flow answers 400 ``invalid_query_params``. Malformed trade time inputs answer 400
                ``invalid_time_range`` with the header and 400 ``invalid_query_params`` without it. The response echoes
                the selected version in its own ``0xArchive-Version`` header.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Occurrences the configuration would have delivered

        Raises:
            ApiError: Invalid request: a parameter, symbol, interval, cursor or time range failed validation. See
                ``error_code``. Authentication required: the API key is missing or invalid. Rate limit, concurrency
                limit or monthly credits exceeded. See ``error_code``. The dry-run could not be produced right now.
                Retry shortly. The scan ran out of time before it could answer. Narrow the window or the configuration
                and try again. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.dry_run_webhook_subscription(
                body, x_archive_version0=x_archive_version0, request_options=request_options
            ),
        )

    def estimate_webhook_subscription(
        self,
        body: WebhookEstimateRequest | WebhookEstimateRequestDict,
        *,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponseWebhookEstimate:
        """How often would this configuration have fired over the last ``lookback_days``? Returns the total, a count per
        day of the window, the median and busiest day, the distribution of the event's primary metric, a ladder of what
        the daily rate would be at other thresholds, and a sample of real matches, so a threshold can be chosen against
        history rather than guessed. The configuration is validated and normalised exactly as a create. Nothing is
        stored and no delivery is sent. Available for ``account.fill``, ``account.transfer``, ``account.liquidated``,
        ``market.liquidation``, ``market.pga_payment``, ``hip4.settlement``, ``market.liquidation_burst``,
        ``market.oi_delta``, ``oracle.jump`` and ``market.funding_flip``; another type is refused with the list of the
        ones that work. An address scoped type needs at least one watched wallet to report on. Authenticate with an API
        key or a signed-in dashboard session. Available on every plan, including Free, and metered like the market data
        it returns. At most six estimates and dry-runs a minute per account, shared between the two.

        Args:
            body: The request body.
            x_archive_version0: Selects the 2026-10 response contract. Send ``2026-10-01``; any dated version on or
                after it selects the same shapes. Without the header every response keeps its existing shape. With it: -
                The data quality routes, ``/v1/status/coverage`` and ``/v1/symbols`` answer the standard ``{success,
                data, meta}`` envelope. - Record times that are integer milliseconds by default become RFC 3339 UTC
                strings with millisecond precision, and the integer moves to a ``*_ms`` field: L4 resting-order
                ``timestamp`` (``timestamp_ms``), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood
                Chain liquidations and liquidation volume. Levels and trigger-levels ``snapshot_ts`` become RFC 3339
                with ``snapshot_ts_ms``. - Error bodies carry the contract ``error_code`` names: ``invalid_parameter``
                instead of ``invalid_query_params`` and ``invalid_path_params``, ``historical_depth_exceeded`` instead
                of ``history_window_exceeded``, and ``historical_range_exceeded`` instead of ``request_range_exceeded``;
                a malformed cursor that fails to parse answers 400 ``invalid_cursor`` instead of
                ``invalid_query_params``. With ``0xArchive-Version: 2026-10-01``, malformed cursors on trades,
                liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 ``invalid_cursor``.
                Without the header, the first six route families treat a malformed cursor as no cursor and return the
                first page; order flow answers 400 ``invalid_query_params``. Malformed trade time inputs answer 400
                ``invalid_time_range`` with the header and 400 ``invalid_query_params`` without it. The response echoes
                the selected version in its own ``0xArchive-Version`` header.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            How often the configuration would have fired

        Raises:
            ApiError: Invalid request: a parameter, symbol, interval, cursor or time range failed validation. See
                ``error_code``. Authentication required: the API key is missing or invalid. Rate limit, concurrency
                limit or monthly credits exceeded. See ``error_code``. The estimate could not be produced right now.
                Retry shortly. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.estimate_webhook_subscription(
                body, x_archive_version0=x_archive_version0, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> WebhooksPreviewsWithRawResponse:
        return self._with_raw_response


class AsyncWebhooksPreviews:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncWebhooksPreviewsWithRawResponse(client, server, auth)

    async def dry_run_webhook_subscription(
        self,
        body: WebhookDryRunRequest | WebhookDryRunRequestDict,
        *,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponseWebhookDryRun:
        """Which occurrences in the last ``lookback_s`` seconds would this configuration have delivered? The
        configuration is validated and normalised exactly as a create, then evaluated against recent history. Nothing is
        stored and no delivery is sent. Available for ``account.fill``, ``account.transfer`` and ``market.liquidation``;
        another type is refused with the list of the ones that work. An address scoped type needs at least one watched
        wallet to report on. Authenticate with an API key or a signed-in dashboard session. Available on every plan,
        including Free, and metered like the market data it returns. At most six estimates and dry-runs a minute per
        account, shared between the two.

        Args:
            body: The request body.
            x_archive_version0: Selects the 2026-10 response contract. Send ``2026-10-01``; any dated version on or
                after it selects the same shapes. Without the header every response keeps its existing shape. With it: -
                The data quality routes, ``/v1/status/coverage`` and ``/v1/symbols`` answer the standard ``{success,
                data, meta}`` envelope. - Record times that are integer milliseconds by default become RFC 3339 UTC
                strings with millisecond precision, and the integer moves to a ``*_ms`` field: L4 resting-order
                ``timestamp`` (``timestamp_ms``), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood
                Chain liquidations and liquidation volume. Levels and trigger-levels ``snapshot_ts`` become RFC 3339
                with ``snapshot_ts_ms``. - Error bodies carry the contract ``error_code`` names: ``invalid_parameter``
                instead of ``invalid_query_params`` and ``invalid_path_params``, ``historical_depth_exceeded`` instead
                of ``history_window_exceeded``, and ``historical_range_exceeded`` instead of ``request_range_exceeded``;
                a malformed cursor that fails to parse answers 400 ``invalid_cursor`` instead of
                ``invalid_query_params``. With ``0xArchive-Version: 2026-10-01``, malformed cursors on trades,
                liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 ``invalid_cursor``.
                Without the header, the first six route families treat a malformed cursor as no cursor and return the
                first page; order flow answers 400 ``invalid_query_params``. Malformed trade time inputs answer 400
                ``invalid_time_range`` with the header and 400 ``invalid_query_params`` without it. The response echoes
                the selected version in its own ``0xArchive-Version`` header.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Occurrences the configuration would have delivered

        Raises:
            ApiError: Invalid request: a parameter, symbol, interval, cursor or time range failed validation. See
                ``error_code``. Authentication required: the API key is missing or invalid. Rate limit, concurrency
                limit or monthly credits exceeded. See ``error_code``. The dry-run could not be produced right now.
                Retry shortly. The scan ran out of time before it could answer. Narrow the window or the configuration
                and try again. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.dry_run_webhook_subscription(
                body, x_archive_version0=x_archive_version0, request_options=request_options
            ),
        )

    async def estimate_webhook_subscription(
        self,
        body: WebhookEstimateRequest | WebhookEstimateRequestDict,
        *,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponseWebhookEstimate:
        """How often would this configuration have fired over the last ``lookback_days``? Returns the total, a count per
        day of the window, the median and busiest day, the distribution of the event's primary metric, a ladder of what
        the daily rate would be at other thresholds, and a sample of real matches, so a threshold can be chosen against
        history rather than guessed. The configuration is validated and normalised exactly as a create. Nothing is
        stored and no delivery is sent. Available for ``account.fill``, ``account.transfer``, ``account.liquidated``,
        ``market.liquidation``, ``market.pga_payment``, ``hip4.settlement``, ``market.liquidation_burst``,
        ``market.oi_delta``, ``oracle.jump`` and ``market.funding_flip``; another type is refused with the list of the
        ones that work. An address scoped type needs at least one watched wallet to report on. Authenticate with an API
        key or a signed-in dashboard session. Available on every plan, including Free, and metered like the market data
        it returns. At most six estimates and dry-runs a minute per account, shared between the two.

        Args:
            body: The request body.
            x_archive_version0: Selects the 2026-10 response contract. Send ``2026-10-01``; any dated version on or
                after it selects the same shapes. Without the header every response keeps its existing shape. With it: -
                The data quality routes, ``/v1/status/coverage`` and ``/v1/symbols`` answer the standard ``{success,
                data, meta}`` envelope. - Record times that are integer milliseconds by default become RFC 3339 UTC
                strings with millisecond precision, and the integer moves to a ``*_ms`` field: L4 resting-order
                ``timestamp`` (``timestamp_ms``), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood
                Chain liquidations and liquidation volume. Levels and trigger-levels ``snapshot_ts`` become RFC 3339
                with ``snapshot_ts_ms``. - Error bodies carry the contract ``error_code`` names: ``invalid_parameter``
                instead of ``invalid_query_params`` and ``invalid_path_params``, ``historical_depth_exceeded`` instead
                of ``history_window_exceeded``, and ``historical_range_exceeded`` instead of ``request_range_exceeded``;
                a malformed cursor that fails to parse answers 400 ``invalid_cursor`` instead of
                ``invalid_query_params``. With ``0xArchive-Version: 2026-10-01``, malformed cursors on trades,
                liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 ``invalid_cursor``.
                Without the header, the first six route families treat a malformed cursor as no cursor and return the
                first page; order flow answers 400 ``invalid_query_params``. Malformed trade time inputs answer 400
                ``invalid_time_range`` with the header and 400 ``invalid_query_params`` without it. The response echoes
                the selected version in its own ``0xArchive-Version`` header.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            How often the configuration would have fired

        Raises:
            ApiError: Invalid request: a parameter, symbol, interval, cursor or time range failed validation. See
                ``error_code``. Authentication required: the API key is missing or invalid. Rate limit, concurrency
                limit or monthly credits exceeded. See ``error_code``. The estimate could not be produced right now.
                Retry shortly. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.estimate_webhook_subscription(
                body, x_archive_version0=x_archive_version0, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncWebhooksPreviewsWithRawResponse:
        return self._with_raw_response


class WebhooksPreviewsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def dry_run_webhook_subscription(
        self,
        body: WebhookDryRunRequest | WebhookDryRunRequestDict,
        *,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseWebhookDryRun, DryRunWebhookSubscriptionErrorBody]:
        """Which occurrences in the last ``lookback_s`` seconds would this configuration have delivered? The
        configuration is validated and normalised exactly as a create, then evaluated against recent history. Nothing is
        stored and no delivery is sent. Available for ``account.fill``, ``account.transfer`` and ``market.liquidation``;
        another type is refused with the list of the ones that work. An address scoped type needs at least one watched
        wallet to report on. Authenticate with an API key or a signed-in dashboard session. Available on every plan,
        including Free, and metered like the market data it returns. At most six estimates and dry-runs a minute per
        account, shared between the two.

        Args:
            body: The request body.
            x_archive_version0: Selects the 2026-10 response contract. Send ``2026-10-01``; any dated version on or
                after it selects the same shapes. Without the header every response keeps its existing shape. With it: -
                The data quality routes, ``/v1/status/coverage`` and ``/v1/symbols`` answer the standard ``{success,
                data, meta}`` envelope. - Record times that are integer milliseconds by default become RFC 3339 UTC
                strings with millisecond precision, and the integer moves to a ``*_ms`` field: L4 resting-order
                ``timestamp`` (``timestamp_ms``), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood
                Chain liquidations and liquidation volume. Levels and trigger-levels ``snapshot_ts`` become RFC 3339
                with ``snapshot_ts_ms``. - Error bodies carry the contract ``error_code`` names: ``invalid_parameter``
                instead of ``invalid_query_params`` and ``invalid_path_params``, ``historical_depth_exceeded`` instead
                of ``history_window_exceeded``, and ``historical_range_exceeded`` instead of ``request_range_exceeded``;
                a malformed cursor that fails to parse answers 400 ``invalid_cursor`` instead of
                ``invalid_query_params``. With ``0xArchive-Version: 2026-10-01``, malformed cursors on trades,
                liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 ``invalid_cursor``.
                Without the header, the first six route families treat a malformed cursor as no cursor and return the
                first page; order flow answers 400 ``invalid_query_params``. Malformed trade time inputs answer 400
                ``invalid_time_range`` with the header and 400 ``invalid_query_params`` without it. The response echoes
                the selected version in its own ``0xArchive-Version`` header.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/webhooks/subscriptions/dry-run"),
            headers=[
                param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[WebhookDryRunRequest | WebhookDryRunRequestDict](body),
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseWebhookDryRun],
            error_mapper=dry_run_webhook_subscription_error_mapper,
            request_options=request_options,
        )

    def estimate_webhook_subscription(
        self,
        body: WebhookEstimateRequest | WebhookEstimateRequestDict,
        *,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseWebhookEstimate, EstimateWebhookSubscriptionErrorBody]:
        """How often would this configuration have fired over the last ``lookback_days``? Returns the total, a count per
        day of the window, the median and busiest day, the distribution of the event's primary metric, a ladder of what
        the daily rate would be at other thresholds, and a sample of real matches, so a threshold can be chosen against
        history rather than guessed. The configuration is validated and normalised exactly as a create. Nothing is
        stored and no delivery is sent. Available for ``account.fill``, ``account.transfer``, ``account.liquidated``,
        ``market.liquidation``, ``market.pga_payment``, ``hip4.settlement``, ``market.liquidation_burst``,
        ``market.oi_delta``, ``oracle.jump`` and ``market.funding_flip``; another type is refused with the list of the
        ones that work. An address scoped type needs at least one watched wallet to report on. Authenticate with an API
        key or a signed-in dashboard session. Available on every plan, including Free, and metered like the market data
        it returns. At most six estimates and dry-runs a minute per account, shared between the two.

        Args:
            body: The request body.
            x_archive_version0: Selects the 2026-10 response contract. Send ``2026-10-01``; any dated version on or
                after it selects the same shapes. Without the header every response keeps its existing shape. With it: -
                The data quality routes, ``/v1/status/coverage`` and ``/v1/symbols`` answer the standard ``{success,
                data, meta}`` envelope. - Record times that are integer milliseconds by default become RFC 3339 UTC
                strings with millisecond precision, and the integer moves to a ``*_ms`` field: L4 resting-order
                ``timestamp`` (``timestamp_ms``), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood
                Chain liquidations and liquidation volume. Levels and trigger-levels ``snapshot_ts`` become RFC 3339
                with ``snapshot_ts_ms``. - Error bodies carry the contract ``error_code`` names: ``invalid_parameter``
                instead of ``invalid_query_params`` and ``invalid_path_params``, ``historical_depth_exceeded`` instead
                of ``history_window_exceeded``, and ``historical_range_exceeded`` instead of ``request_range_exceeded``;
                a malformed cursor that fails to parse answers 400 ``invalid_cursor`` instead of
                ``invalid_query_params``. With ``0xArchive-Version: 2026-10-01``, malformed cursors on trades,
                liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 ``invalid_cursor``.
                Without the header, the first six route families treat a malformed cursor as no cursor and return the
                first page; order flow answers 400 ``invalid_query_params``. Malformed trade time inputs answer 400
                ``invalid_time_range`` with the header and 400 ``invalid_query_params`` without it. The response echoes
                the selected version in its own ``0xArchive-Version`` header.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/webhooks/subscriptions/estimate"),
            headers=[
                param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[WebhookEstimateRequest | WebhookEstimateRequestDict](body),
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseWebhookEstimate],
            error_mapper=estimate_webhook_subscription_error_mapper,
            request_options=request_options,
        )


class AsyncWebhooksPreviewsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def dry_run_webhook_subscription(
        self,
        body: WebhookDryRunRequest | WebhookDryRunRequestDict,
        *,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseWebhookDryRun, DryRunWebhookSubscriptionErrorBody]:
        """Which occurrences in the last ``lookback_s`` seconds would this configuration have delivered? The
        configuration is validated and normalised exactly as a create, then evaluated against recent history. Nothing is
        stored and no delivery is sent. Available for ``account.fill``, ``account.transfer`` and ``market.liquidation``;
        another type is refused with the list of the ones that work. An address scoped type needs at least one watched
        wallet to report on. Authenticate with an API key or a signed-in dashboard session. Available on every plan,
        including Free, and metered like the market data it returns. At most six estimates and dry-runs a minute per
        account, shared between the two.

        Args:
            body: The request body.
            x_archive_version0: Selects the 2026-10 response contract. Send ``2026-10-01``; any dated version on or
                after it selects the same shapes. Without the header every response keeps its existing shape. With it: -
                The data quality routes, ``/v1/status/coverage`` and ``/v1/symbols`` answer the standard ``{success,
                data, meta}`` envelope. - Record times that are integer milliseconds by default become RFC 3339 UTC
                strings with millisecond precision, and the integer moves to a ``*_ms`` field: L4 resting-order
                ``timestamp`` (``timestamp_ms``), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood
                Chain liquidations and liquidation volume. Levels and trigger-levels ``snapshot_ts`` become RFC 3339
                with ``snapshot_ts_ms``. - Error bodies carry the contract ``error_code`` names: ``invalid_parameter``
                instead of ``invalid_query_params`` and ``invalid_path_params``, ``historical_depth_exceeded`` instead
                of ``history_window_exceeded``, and ``historical_range_exceeded`` instead of ``request_range_exceeded``;
                a malformed cursor that fails to parse answers 400 ``invalid_cursor`` instead of
                ``invalid_query_params``. With ``0xArchive-Version: 2026-10-01``, malformed cursors on trades,
                liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 ``invalid_cursor``.
                Without the header, the first six route families treat a malformed cursor as no cursor and return the
                first page; order flow answers 400 ``invalid_query_params``. Malformed trade time inputs answer 400
                ``invalid_time_range`` with the header and 400 ``invalid_query_params`` without it. The response echoes
                the selected version in its own ``0xArchive-Version`` header.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/webhooks/subscriptions/dry-run"),
            headers=[
                param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[WebhookDryRunRequest | WebhookDryRunRequestDict](body),
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseWebhookDryRun],
            error_mapper=dry_run_webhook_subscription_error_mapper,
            request_options=request_options,
        )

    async def estimate_webhook_subscription(
        self,
        body: WebhookEstimateRequest | WebhookEstimateRequestDict,
        *,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseWebhookEstimate, EstimateWebhookSubscriptionErrorBody]:
        """How often would this configuration have fired over the last ``lookback_days``? Returns the total, a count per
        day of the window, the median and busiest day, the distribution of the event's primary metric, a ladder of what
        the daily rate would be at other thresholds, and a sample of real matches, so a threshold can be chosen against
        history rather than guessed. The configuration is validated and normalised exactly as a create. Nothing is
        stored and no delivery is sent. Available for ``account.fill``, ``account.transfer``, ``account.liquidated``,
        ``market.liquidation``, ``market.pga_payment``, ``hip4.settlement``, ``market.liquidation_burst``,
        ``market.oi_delta``, ``oracle.jump`` and ``market.funding_flip``; another type is refused with the list of the
        ones that work. An address scoped type needs at least one watched wallet to report on. Authenticate with an API
        key or a signed-in dashboard session. Available on every plan, including Free, and metered like the market data
        it returns. At most six estimates and dry-runs a minute per account, shared between the two.

        Args:
            body: The request body.
            x_archive_version0: Selects the 2026-10 response contract. Send ``2026-10-01``; any dated version on or
                after it selects the same shapes. Without the header every response keeps its existing shape. With it: -
                The data quality routes, ``/v1/status/coverage`` and ``/v1/symbols`` answer the standard ``{success,
                data, meta}`` envelope. - Record times that are integer milliseconds by default become RFC 3339 UTC
                strings with millisecond precision, and the integer moves to a ``*_ms`` field: L4 resting-order
                ``timestamp`` (``timestamp_ms``), CVD buckets, HIP-3 oracle reads, Lighter and Lighter on Robinhood
                Chain liquidations and liquidation volume. Levels and trigger-levels ``snapshot_ts`` become RFC 3339
                with ``snapshot_ts_ms``. - Error bodies carry the contract ``error_code`` names: ``invalid_parameter``
                instead of ``invalid_query_params`` and ``invalid_path_params``, ``historical_depth_exceeded`` instead
                of ``history_window_exceeded``, and ``historical_range_exceeded`` instead of ``request_range_exceeded``;
                a malformed cursor that fails to parse answers 400 ``invalid_cursor`` instead of
                ``invalid_query_params``. With ``0xArchive-Version: 2026-10-01``, malformed cursors on trades,
                liquidations, L2 and L4 diffs, order history, TP/SL and order-flow routes answer 400 ``invalid_cursor``.
                Without the header, the first six route families treat a malformed cursor as no cursor and return the
                first page; order flow answers 400 ``invalid_query_params``. Malformed trade time inputs answer 400
                ``invalid_time_range`` with the header and 400 ``invalid_query_params`` without it. The response echoes
                the selected version in its own ``0xArchive-Version`` header.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/webhooks/subscriptions/estimate"),
            headers=[
                param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[WebhookEstimateRequest | WebhookEstimateRequestDict](body),
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseWebhookEstimate],
            error_mapper=estimate_webhook_subscription_error_mapper,
            request_options=request_options,
        )
