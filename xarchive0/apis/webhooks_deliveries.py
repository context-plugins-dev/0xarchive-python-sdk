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
    json_decoder,
    param,
    unwrap,
)
from ..errors.list_webhook_deliveries_error import ListWebhookDeliveriesErrorBody, list_webhook_deliveries_error_mapper
from ..errors.redeliver_webhook_delivery_error import (
    RedeliverWebhookDeliveryErrorBody,
    redeliver_webhook_delivery_error_mapper,
)
from ..models.api_response_webhook_delivery_array import ApiResponseWebhookDeliveryArray
from ..models.api_response_webhook_redelivery import ApiResponseWebhookRedelivery
from ..models.enums.x_archive_version0 import XArchiveVersion0OrStr
from ..server.server import Server


class WebhooksDeliveries:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = WebhooksDeliveriesWithRawResponse(client, server, auth)

    def list_webhook_deliveries(
        self,
        id_: UUID,
        *,
        limit: int | None = 50,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponseWebhookDeliveryArray:
        """The endpoint's delivery log, newest first, with the event payload as sent, the attempt count, the status your
        receiver returned and the timing of the last attempt. One event and one endpoint share a single record for their
        whole life, so a repeat delivery rewrites that record rather than adding another. Authenticate with an API key
        or a signed-in dashboard session. Costs no credits.

        Args:
            id_: Endpoint identifier.
            limit: Deliveries to return, newest first. Values outside the range are clamped to it.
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
            The endpoint's delivery log

        Raises:
            ApiError: Invalid request: a parameter, symbol, interval, cursor or time range failed validation. See
                ``error_code``. Authentication required: the API key is missing or invalid. Rate limit, concurrency
                limit or monthly credits exceeded. See ``error_code``. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.list_webhook_deliveries(
                id_, limit=limit, x_archive_version0=x_archive_version0, request_options=request_options
            ),
        )

    def redeliver_webhook_delivery(
        self,
        id_: UUID,
        *,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponseWebhookRedelivery:
        """Queue a delivery that has already been attempted for another attempt. The delivery and event identifiers are
        unchanged, so a receiver that already processed the event can deduplicate on the event identifier. The record is
        reset in place: the retry window and the attempt counter start again from now, and the previous attempt's
        status, error and timing are cleared, so the log entry then describes the repeat rather than the original
        failure. If the delivery's endpoint is switched off the request is refused rather than queued, because nothing
        would be sent. A repeat delivery is a real signed delivery, so it counts against today's delivery budget, and it
        is refused on a plan without webhook delivery or once that budget is spent. Authenticate with an API key or a
        signed-in dashboard session. Costs no credits.

        Args:
            id_: Delivery identifier.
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
            The delivery was queued for another attempt

        Raises:
            ApiError: Invalid request: a parameter, symbol, interval, cursor or time range failed validation. See
                ``error_code``. Authentication required: the API key is missing or invalid. Not found. ``not_found``:
                the resource id is unknown. ``unsupported_for_venue``: the venue does not offer this datatype
                (``available_on`` names where it is served). ``route_not_found``: no route matches the path. Nothing was
                queued, either because the delivery's endpoint is switched off or because today's delivery budget is
                already spent. Rate limit, concurrency limit or monthly credits exceeded. See ``error_code``. ``error``
                is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.redeliver_webhook_delivery(
                id_, x_archive_version0=x_archive_version0, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> WebhooksDeliveriesWithRawResponse:
        return self._with_raw_response


class AsyncWebhooksDeliveries:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncWebhooksDeliveriesWithRawResponse(client, server, auth)

    async def list_webhook_deliveries(
        self,
        id_: UUID,
        *,
        limit: int | None = 50,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponseWebhookDeliveryArray:
        """The endpoint's delivery log, newest first, with the event payload as sent, the attempt count, the status your
        receiver returned and the timing of the last attempt. One event and one endpoint share a single record for their
        whole life, so a repeat delivery rewrites that record rather than adding another. Authenticate with an API key
        or a signed-in dashboard session. Costs no credits.

        Args:
            id_: Endpoint identifier.
            limit: Deliveries to return, newest first. Values outside the range are clamped to it.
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
            The endpoint's delivery log

        Raises:
            ApiError: Invalid request: a parameter, symbol, interval, cursor or time range failed validation. See
                ``error_code``. Authentication required: the API key is missing or invalid. Rate limit, concurrency
                limit or monthly credits exceeded. See ``error_code``. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.list_webhook_deliveries(
                id_, limit=limit, x_archive_version0=x_archive_version0, request_options=request_options
            ),
        )

    async def redeliver_webhook_delivery(
        self,
        id_: UUID,
        *,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponseWebhookRedelivery:
        """Queue a delivery that has already been attempted for another attempt. The delivery and event identifiers are
        unchanged, so a receiver that already processed the event can deduplicate on the event identifier. The record is
        reset in place: the retry window and the attempt counter start again from now, and the previous attempt's
        status, error and timing are cleared, so the log entry then describes the repeat rather than the original
        failure. If the delivery's endpoint is switched off the request is refused rather than queued, because nothing
        would be sent. A repeat delivery is a real signed delivery, so it counts against today's delivery budget, and it
        is refused on a plan without webhook delivery or once that budget is spent. Authenticate with an API key or a
        signed-in dashboard session. Costs no credits.

        Args:
            id_: Delivery identifier.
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
            The delivery was queued for another attempt

        Raises:
            ApiError: Invalid request: a parameter, symbol, interval, cursor or time range failed validation. See
                ``error_code``. Authentication required: the API key is missing or invalid. Not found. ``not_found``:
                the resource id is unknown. ``unsupported_for_venue``: the venue does not offer this datatype
                (``available_on`` names where it is served). ``route_not_found``: no route matches the path. Nothing was
                queued, either because the delivery's endpoint is switched off or because today's delivery budget is
                already spent. Rate limit, concurrency limit or monthly credits exceeded. See ``error_code``. ``error``
                is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.redeliver_webhook_delivery(
                id_, x_archive_version0=x_archive_version0, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncWebhooksDeliveriesWithRawResponse:
        return self._with_raw_response


class WebhooksDeliveriesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_webhook_deliveries(
        self,
        id_: UUID,
        *,
        limit: int | None = 50,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseWebhookDeliveryArray, ListWebhookDeliveriesErrorBody]:
        """The endpoint's delivery log, newest first, with the event payload as sent, the attempt count, the status your
        receiver returned and the timing of the last attempt. One event and one endpoint share a single record for their
        whole life, so a repeat delivery rewrites that record rather than adding another. Authenticate with an API key
        or a signed-in dashboard session. Costs no credits.

        Args:
            id_: Endpoint identifier.
            limit: Deliveries to return, newest first. Values outside the range are clamped to it.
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
            http_method="GET",
            url_template=self._server.default("/v1/webhooks/endpoints/{id}/deliveries"),
            path_params=[param[UUID]("id", id_)],
            query_params=[param[int | None]("limit", limit)],
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseWebhookDeliveryArray],
            error_mapper=list_webhook_deliveries_error_mapper,
            request_options=request_options,
        )

    def redeliver_webhook_delivery(
        self,
        id_: UUID,
        *,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseWebhookRedelivery, RedeliverWebhookDeliveryErrorBody]:
        """Queue a delivery that has already been attempted for another attempt. The delivery and event identifiers are
        unchanged, so a receiver that already processed the event can deduplicate on the event identifier. The record is
        reset in place: the retry window and the attempt counter start again from now, and the previous attempt's
        status, error and timing are cleared, so the log entry then describes the repeat rather than the original
        failure. If the delivery's endpoint is switched off the request is refused rather than queued, because nothing
        would be sent. A repeat delivery is a real signed delivery, so it counts against today's delivery budget, and it
        is refused on a plan without webhook delivery or once that budget is spent. Authenticate with an API key or a
        signed-in dashboard session. Costs no credits.

        Args:
            id_: Delivery identifier.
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
            url_template=self._server.default("/v1/webhooks/deliveries/{id}/redeliver"),
            path_params=[param[UUID]("id", id_)],
            headers=[
                param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseWebhookRedelivery],
            error_mapper=redeliver_webhook_delivery_error_mapper,
            request_options=request_options,
        )


class AsyncWebhooksDeliveriesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_webhook_deliveries(
        self,
        id_: UUID,
        *,
        limit: int | None = 50,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseWebhookDeliveryArray, ListWebhookDeliveriesErrorBody]:
        """The endpoint's delivery log, newest first, with the event payload as sent, the attempt count, the status your
        receiver returned and the timing of the last attempt. One event and one endpoint share a single record for their
        whole life, so a repeat delivery rewrites that record rather than adding another. Authenticate with an API key
        or a signed-in dashboard session. Costs no credits.

        Args:
            id_: Endpoint identifier.
            limit: Deliveries to return, newest first. Values outside the range are clamped to it.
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
            http_method="GET",
            url_template=self._server.default("/v1/webhooks/endpoints/{id}/deliveries"),
            path_params=[param[UUID]("id", id_)],
            query_params=[param[int | None]("limit", limit)],
            headers=[param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseWebhookDeliveryArray],
            error_mapper=list_webhook_deliveries_error_mapper,
            request_options=request_options,
        )

    async def redeliver_webhook_delivery(
        self,
        id_: UUID,
        *,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseWebhookRedelivery, RedeliverWebhookDeliveryErrorBody]:
        """Queue a delivery that has already been attempted for another attempt. The delivery and event identifiers are
        unchanged, so a receiver that already processed the event can deduplicate on the event identifier. The record is
        reset in place: the retry window and the attempt counter start again from now, and the previous attempt's
        status, error and timing are cleared, so the log entry then describes the repeat rather than the original
        failure. If the delivery's endpoint is switched off the request is refused rather than queued, because nothing
        would be sent. A repeat delivery is a real signed delivery, so it counts against today's delivery budget, and it
        is refused on a plan without webhook delivery or once that budget is spent. Authenticate with an API key or a
        signed-in dashboard session. Costs no credits.

        Args:
            id_: Delivery identifier.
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
            url_template=self._server.default("/v1/webhooks/deliveries/{id}/redeliver"),
            path_params=[param[UUID]("id", id_)],
            headers=[
                param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseWebhookRedelivery],
            error_mapper=redeliver_webhook_delivery_error_mapper,
            request_options=request_options,
        )
