from __future__ import annotations

from uuid import UUID, uuid4

from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    BaseRawResponse,
    RawClient,
    RequestOptionsOrDict,
    async_empty_response,
    async_json_decoder,
    empty_response,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.web3_challenge_error import Web3ChallengeErrorBody, web3_challenge_error_mapper
from ..errors.web3_list_keys_error import Web3ListKeysErrorBody, web3_list_keys_error_mapper
from ..errors.web3_revoke_key_error import Web3RevokeKeyErrorBody, web3_revoke_key_error_mapper
from ..errors.web3_signup_error import Web3SignupErrorBody, web3_signup_error_mapper
from ..errors.web3_subscribe_error import Web3SubscribeErrorBody, web3_subscribe_error_mapper
from ..errors.web3_verify_error import Web3VerifyErrorBody, web3_verify_error_mapper
from ..models.enums.x_archive_version0 import XArchiveVersion0OrStr
from ..models.web3_auth_response import Web3AuthResponse
from ..models.web3_challenge_request import Web3ChallengeRequest, Web3ChallengeRequestDict
from ..models.web3_challenge_response import Web3ChallengeResponse
from ..models.web3_keys_request import Web3KeysRequest, Web3KeysRequestDict
from ..models.web3_keys_response import Web3KeysResponse
from ..models.web3_revoke_request import Web3RevokeRequest, Web3RevokeRequestDict
from ..models.web3_revoke_response import Web3RevokeResponse
from ..models.web3_subscribe_request import Web3SubscribeRequest, Web3SubscribeRequestDict
from ..models.web3_subscribe_response import Web3SubscribeResponse
from ..models.web3_verify_request import Web3VerifyRequest, Web3VerifyRequestDict
from ..server.server import Server


class Web3Authentication:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = Web3AuthenticationWithRawResponse(client, server)

    def web3_challenge(
        self,
        body: Web3ChallengeRequest | Web3ChallengeRequestDict,
        *,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Web3ChallengeResponse:
        """Get a single-use SIWE (Sign-In with Ethereum) challenge message for existing-wallet sign-in, wallet key
        management, or paid x402 access. The nonce expires after 10 minutes. A challenge does not create a Free account.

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
            SIWE challenge message

        Raises:
            ApiError: Invalid request: a parameter, symbol, interval, cursor or time range failed validation. See
                ``error_code``. Rate limit, concurrency limit or monthly credits exceeded. See ``error_code``. ``error``
                is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.web3_challenge(
                body, x_archive_version0=x_archive_version0, request_options=request_options
            ),
        )

    def web3_list_keys(
        self,
        body: Web3KeysRequest | Web3KeysRequestDict,
        *,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Web3KeysResponse:
        """List all API keys belonging to the authenticated wallet. Requires a fresh SIWE challenge signed with
        ``personal_sign`` (EIP-191).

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
            List of API keys

        Raises:
            ApiError: Authentication required: the API key is missing or invalid. Rate limit, concurrency limit or
                monthly credits exceeded. See ``error_code``. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.web3_list_keys(
                body, x_archive_version0=x_archive_version0, request_options=request_options
            ),
        )

    def web3_revoke_key(
        self,
        body: Web3RevokeRequest | Web3RevokeRequestDict,
        *,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Web3RevokeResponse:
        """Revoke a specific API key by its ID. Requires a fresh SIWE challenge signed with ``personal_sign`` (EIP-191).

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
            Key revoked successfully

        Raises:
            ApiError: Authentication required: the API key is missing or invalid. Not found. ``not_found``: the resource
                id is unknown. ``unsupported_for_venue``: the venue does not offer this datatype (``available_on`` names
                where it is served). ``route_not_found``: no route matches the path. Rate limit, concurrency limit or
                monthly credits exceeded. See ``error_code``. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.web3_revoke_key(
                body, x_archive_version0=x_archive_version0, request_options=request_options
            ),
        )

    def web3_signup(
        self,
        *,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Compatibility tombstone for the retired wallet-only Free signup flow. This endpoint never creates an account
        or API key and always returns HTTP 410 with ``wallet_free_signup_retired``. Create a standard Free account at
        https://0xarchive.io/signup, or use ``/v1/web3/subscribe`` for paid wallet access.

        Args:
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

        Raises:
            ApiError: Wallet-only Free signup is retired. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.web3_signup(x_archive_version0=x_archive_version0, request_options=request_options)
        )

    def web3_subscribe(
        self,
        body: Web3SubscribeRequest | Web3SubscribeRequestDict,
        *,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        payment_signature: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Web3SubscribeResponse:
        """x402-protected endpoint for purchasing 30-day Build or Pro access with USDC on Base. Unknown wallets receive
        an account and API key only after successful payment settlement. Existing disabled wallets are rejected before
        facilitator verification or settlement.

        **Flow:**
        1. POST with ``{ "tier": "build" }`` (no payment header) → Server returns 402 with payment details (amount,
            pay_to address, network)
        2. Sign an EIP-712 ``TransferWithAuthorization`` (EIP-3009) on USDC Base for the specified amount
        3. Build x402 v2 payment payload, base64-encode it, and retry with ``payment-signature`` header
        4. Server verifies and settles payment via the facilitator → grants access → returns API key

        No API key required. Payment establishes paid wallet access.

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
            payment_signature: Base64-encoded x402 v2 payment payload containing the EIP-3009 signed USDC transfer
                authorization. Omit on first request to receive payment details.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Subscription created successfully (returned when valid payment-signature header is provided)

        Raises:
            ApiError: Payment required. Response includes payment details: amount (micro-USDC), pay_to address, and
                network. Sign and retry with payment-signature header. The existing wallet account is disabled. No
                facilitator verification or settlement is attempted. Rate limit, concurrency limit or monthly credits
                exceeded. See ``error_code``. ``error`` is ``V1Web3Subscribe402ErrorWeb3Subscribe | ErrorResponse |
                RawError``."""
        return unwrap(
            self._with_raw_response.web3_subscribe(
                body,
                x_archive_version0=x_archive_version0,
                payment_signature=payment_signature,
                request_options=request_options,
            ),
        )

    def web3_verify(
        self,
        body: Web3VerifyRequest | Web3VerifyRequestDict,
        *,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Web3AuthResponse:
        """Verify a signed SIWE message for an existing active wallet account, consume the single-use nonce, and set
        auth cookies for browser/session flows. Unknown wallets receive HTTP 403 with ``wallet_account_required``;
        verification never creates a Free account. Standard Free signup is available at https://0xarchive.io/signup and
        paid wallet access at ``/v1/web3/subscribe``.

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
            SIWE verification succeeded and session cookies were set.

        Raises:
            ApiError: Invalid request: a parameter, symbol, interval, cursor or time range failed validation. See
                ``error_code``. Authentication required: the API key is missing or invalid. The wallet does not have an
                existing account. Rate limit, concurrency limit or monthly credits exceeded. See ``error_code``.
                ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.web3_verify(
                body, x_archive_version0=x_archive_version0, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> Web3AuthenticationWithRawResponse:
        return self._with_raw_response


class AsyncWeb3Authentication:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncWeb3AuthenticationWithRawResponse(client, server)

    async def web3_challenge(
        self,
        body: Web3ChallengeRequest | Web3ChallengeRequestDict,
        *,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Web3ChallengeResponse:
        """Get a single-use SIWE (Sign-In with Ethereum) challenge message for existing-wallet sign-in, wallet key
        management, or paid x402 access. The nonce expires after 10 minutes. A challenge does not create a Free account.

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
            SIWE challenge message

        Raises:
            ApiError: Invalid request: a parameter, symbol, interval, cursor or time range failed validation. See
                ``error_code``. Rate limit, concurrency limit or monthly credits exceeded. See ``error_code``. ``error``
                is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.web3_challenge(
                body, x_archive_version0=x_archive_version0, request_options=request_options
            ),
        )

    async def web3_list_keys(
        self,
        body: Web3KeysRequest | Web3KeysRequestDict,
        *,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Web3KeysResponse:
        """List all API keys belonging to the authenticated wallet. Requires a fresh SIWE challenge signed with
        ``personal_sign`` (EIP-191).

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
            List of API keys

        Raises:
            ApiError: Authentication required: the API key is missing or invalid. Rate limit, concurrency limit or
                monthly credits exceeded. See ``error_code``. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.web3_list_keys(
                body, x_archive_version0=x_archive_version0, request_options=request_options
            ),
        )

    async def web3_revoke_key(
        self,
        body: Web3RevokeRequest | Web3RevokeRequestDict,
        *,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Web3RevokeResponse:
        """Revoke a specific API key by its ID. Requires a fresh SIWE challenge signed with ``personal_sign`` (EIP-191).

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
            Key revoked successfully

        Raises:
            ApiError: Authentication required: the API key is missing or invalid. Not found. ``not_found``: the resource
                id is unknown. ``unsupported_for_venue``: the venue does not offer this datatype (``available_on`` names
                where it is served). ``route_not_found``: no route matches the path. Rate limit, concurrency limit or
                monthly credits exceeded. See ``error_code``. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.web3_revoke_key(
                body, x_archive_version0=x_archive_version0, request_options=request_options
            ),
        )

    async def web3_signup(
        self,
        *,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Compatibility tombstone for the retired wallet-only Free signup flow. This endpoint never creates an account
        or API key and always returns HTTP 410 with ``wallet_free_signup_retired``. Create a standard Free account at
        https://0xarchive.io/signup, or use ``/v1/web3/subscribe`` for paid wallet access.

        Args:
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

        Raises:
            ApiError: Wallet-only Free signup is retired. ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.web3_signup(
                x_archive_version0=x_archive_version0, request_options=request_options
            ),
        )

    async def web3_subscribe(
        self,
        body: Web3SubscribeRequest | Web3SubscribeRequestDict,
        *,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        payment_signature: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Web3SubscribeResponse:
        """x402-protected endpoint for purchasing 30-day Build or Pro access with USDC on Base. Unknown wallets receive
        an account and API key only after successful payment settlement. Existing disabled wallets are rejected before
        facilitator verification or settlement.

        **Flow:**
        1. POST with ``{ "tier": "build" }`` (no payment header) → Server returns 402 with payment details (amount,
            pay_to address, network)
        2. Sign an EIP-712 ``TransferWithAuthorization`` (EIP-3009) on USDC Base for the specified amount
        3. Build x402 v2 payment payload, base64-encode it, and retry with ``payment-signature`` header
        4. Server verifies and settles payment via the facilitator → grants access → returns API key

        No API key required. Payment establishes paid wallet access.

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
            payment_signature: Base64-encoded x402 v2 payment payload containing the EIP-3009 signed USDC transfer
                authorization. Omit on first request to receive payment details.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Subscription created successfully (returned when valid payment-signature header is provided)

        Raises:
            ApiError: Payment required. Response includes payment details: amount (micro-USDC), pay_to address, and
                network. Sign and retry with payment-signature header. The existing wallet account is disabled. No
                facilitator verification or settlement is attempted. Rate limit, concurrency limit or monthly credits
                exceeded. See ``error_code``. ``error`` is ``V1Web3Subscribe402ErrorWeb3Subscribe | ErrorResponse |
                RawError``."""
        return unwrap(
            await self._with_raw_response.web3_subscribe(
                body,
                x_archive_version0=x_archive_version0,
                payment_signature=payment_signature,
                request_options=request_options,
            ),
        )

    async def web3_verify(
        self,
        body: Web3VerifyRequest | Web3VerifyRequestDict,
        *,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Web3AuthResponse:
        """Verify a signed SIWE message for an existing active wallet account, consume the single-use nonce, and set
        auth cookies for browser/session flows. Unknown wallets receive HTTP 403 with ``wallet_account_required``;
        verification never creates a Free account. Standard Free signup is available at https://0xarchive.io/signup and
        paid wallet access at ``/v1/web3/subscribe``.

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
            SIWE verification succeeded and session cookies were set.

        Raises:
            ApiError: Invalid request: a parameter, symbol, interval, cursor or time range failed validation. See
                ``error_code``. Authentication required: the API key is missing or invalid. The wallet does not have an
                existing account. Rate limit, concurrency limit or monthly credits exceeded. See ``error_code``.
                ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.web3_verify(
                body, x_archive_version0=x_archive_version0, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncWeb3AuthenticationWithRawResponse:
        return self._with_raw_response


class Web3AuthenticationWithRawResponse(BaseRawResponse[RawClient, Server]):
    def web3_challenge(
        self,
        body: Web3ChallengeRequest | Web3ChallengeRequestDict,
        *,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Web3ChallengeResponse, Web3ChallengeErrorBody]:
        """Get a single-use SIWE (Sign-In with Ethereum) challenge message for existing-wallet sign-in, wallet key
        management, or paid x402 access. The nonce expires after 10 minutes. A challenge does not create a Free account.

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
            url_template=self._server.default("/v1/auth/web3/challenge"),
            headers=[
                param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[Web3ChallengeRequest | Web3ChallengeRequestDict](body),
            decoder=json_decoder[Web3ChallengeResponse],
            error_mapper=web3_challenge_error_mapper,
            request_options=request_options,
        )

    def web3_list_keys(
        self,
        body: Web3KeysRequest | Web3KeysRequestDict,
        *,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Web3KeysResponse, Web3ListKeysErrorBody]:
        """List all API keys belonging to the authenticated wallet. Requires a fresh SIWE challenge signed with
        ``personal_sign`` (EIP-191).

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
            url_template=self._server.default("/v1/web3/keys"),
            headers=[
                param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[Web3KeysRequest | Web3KeysRequestDict](body),
            decoder=json_decoder[Web3KeysResponse],
            error_mapper=web3_list_keys_error_mapper,
            request_options=request_options,
        )

    def web3_revoke_key(
        self,
        body: Web3RevokeRequest | Web3RevokeRequestDict,
        *,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Web3RevokeResponse, Web3RevokeKeyErrorBody]:
        """Revoke a specific API key by its ID. Requires a fresh SIWE challenge signed with ``personal_sign`` (EIP-191).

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
            url_template=self._server.default("/v1/web3/keys/revoke"),
            headers=[
                param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[Web3RevokeRequest | Web3RevokeRequestDict](body),
            decoder=json_decoder[Web3RevokeResponse],
            error_mapper=web3_revoke_key_error_mapper,
            request_options=request_options,
        )

    def web3_signup(
        self,
        *,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, Web3SignupErrorBody]:
        """Compatibility tombstone for the retired wallet-only Free signup flow. This endpoint never creates an account
        or API key and always returns HTTP 410 with ``wallet_free_signup_retired``. Create a standard Free account at
        https://0xarchive.io/signup, or use ``/v1/web3/subscribe`` for paid wallet access.

        Args:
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
            url_template=self._server.default("/v1/web3/signup"),
            headers=[
                param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            decoder=empty_response,
            error_mapper=web3_signup_error_mapper,
            request_options=request_options,
        )

    def web3_subscribe(
        self,
        body: Web3SubscribeRequest | Web3SubscribeRequestDict,
        *,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        payment_signature: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Web3SubscribeResponse, Web3SubscribeErrorBody]:
        """x402-protected endpoint for purchasing 30-day Build or Pro access with USDC on Base. Unknown wallets receive
        an account and API key only after successful payment settlement. Existing disabled wallets are rejected before
        facilitator verification or settlement.

        **Flow:**
        1. POST with ``{ "tier": "build" }`` (no payment header) → Server returns 402 with payment details (amount,
            pay_to address, network)
        2. Sign an EIP-712 ``TransferWithAuthorization`` (EIP-3009) on USDC Base for the specified amount
        3. Build x402 v2 payment payload, base64-encode it, and retry with ``payment-signature`` header
        4. Server verifies and settles payment via the facilitator → grants access → returns API key

        No API key required. Payment establishes paid wallet access.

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
            payment_signature: Base64-encoded x402 v2 payment payload containing the EIP-3009 signed USDC transfer
                authorization. Omit on first request to receive payment details.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/web3/subscribe"),
            headers=[
                param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0),
                param[str | None]("payment-signature", payment_signature),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[Web3SubscribeRequest | Web3SubscribeRequestDict](body),
            decoder=json_decoder[Web3SubscribeResponse],
            error_mapper=web3_subscribe_error_mapper,
            request_options=request_options,
        )

    def web3_verify(
        self,
        body: Web3VerifyRequest | Web3VerifyRequestDict,
        *,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Web3AuthResponse, Web3VerifyErrorBody]:
        """Verify a signed SIWE message for an existing active wallet account, consume the single-use nonce, and set
        auth cookies for browser/session flows. Unknown wallets receive HTTP 403 with ``wallet_account_required``;
        verification never creates a Free account. Standard Free signup is available at https://0xarchive.io/signup and
        paid wallet access at ``/v1/web3/subscribe``.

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
            url_template=self._server.default("/v1/auth/web3/verify"),
            headers=[
                param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[Web3VerifyRequest | Web3VerifyRequestDict](body),
            decoder=json_decoder[Web3AuthResponse],
            error_mapper=web3_verify_error_mapper,
            request_options=request_options,
        )


class AsyncWeb3AuthenticationWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def web3_challenge(
        self,
        body: Web3ChallengeRequest | Web3ChallengeRequestDict,
        *,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Web3ChallengeResponse, Web3ChallengeErrorBody]:
        """Get a single-use SIWE (Sign-In with Ethereum) challenge message for existing-wallet sign-in, wallet key
        management, or paid x402 access. The nonce expires after 10 minutes. A challenge does not create a Free account.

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
            url_template=self._server.default("/v1/auth/web3/challenge"),
            headers=[
                param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[Web3ChallengeRequest | Web3ChallengeRequestDict](body),
            decoder=async_json_decoder[Web3ChallengeResponse],
            error_mapper=web3_challenge_error_mapper,
            request_options=request_options,
        )

    async def web3_list_keys(
        self,
        body: Web3KeysRequest | Web3KeysRequestDict,
        *,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Web3KeysResponse, Web3ListKeysErrorBody]:
        """List all API keys belonging to the authenticated wallet. Requires a fresh SIWE challenge signed with
        ``personal_sign`` (EIP-191).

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
            url_template=self._server.default("/v1/web3/keys"),
            headers=[
                param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[Web3KeysRequest | Web3KeysRequestDict](body),
            decoder=async_json_decoder[Web3KeysResponse],
            error_mapper=web3_list_keys_error_mapper,
            request_options=request_options,
        )

    async def web3_revoke_key(
        self,
        body: Web3RevokeRequest | Web3RevokeRequestDict,
        *,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Web3RevokeResponse, Web3RevokeKeyErrorBody]:
        """Revoke a specific API key by its ID. Requires a fresh SIWE challenge signed with ``personal_sign`` (EIP-191).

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
            url_template=self._server.default("/v1/web3/keys/revoke"),
            headers=[
                param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[Web3RevokeRequest | Web3RevokeRequestDict](body),
            decoder=async_json_decoder[Web3RevokeResponse],
            error_mapper=web3_revoke_key_error_mapper,
            request_options=request_options,
        )

    async def web3_signup(
        self,
        *,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, Web3SignupErrorBody]:
        """Compatibility tombstone for the retired wallet-only Free signup flow. This endpoint never creates an account
        or API key and always returns HTTP 410 with ``wallet_free_signup_retired``. Create a standard Free account at
        https://0xarchive.io/signup, or use ``/v1/web3/subscribe`` for paid wallet access.

        Args:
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
            url_template=self._server.default("/v1/web3/signup"),
            headers=[
                param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            decoder=async_empty_response,
            error_mapper=web3_signup_error_mapper,
            request_options=request_options,
        )

    async def web3_subscribe(
        self,
        body: Web3SubscribeRequest | Web3SubscribeRequestDict,
        *,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        payment_signature: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Web3SubscribeResponse, Web3SubscribeErrorBody]:
        """x402-protected endpoint for purchasing 30-day Build or Pro access with USDC on Base. Unknown wallets receive
        an account and API key only after successful payment settlement. Existing disabled wallets are rejected before
        facilitator verification or settlement.

        **Flow:**
        1. POST with ``{ "tier": "build" }`` (no payment header) → Server returns 402 with payment details (amount,
            pay_to address, network)
        2. Sign an EIP-712 ``TransferWithAuthorization`` (EIP-3009) on USDC Base for the specified amount
        3. Build x402 v2 payment payload, base64-encode it, and retry with ``payment-signature`` header
        4. Server verifies and settles payment via the facilitator → grants access → returns API key

        No API key required. Payment establishes paid wallet access.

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
            payment_signature: Base64-encoded x402 v2 payment payload containing the EIP-3009 signed USDC transfer
                authorization. Omit on first request to receive payment details.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/web3/subscribe"),
            headers=[
                param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0),
                param[str | None]("payment-signature", payment_signature),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[Web3SubscribeRequest | Web3SubscribeRequestDict](body),
            decoder=async_json_decoder[Web3SubscribeResponse],
            error_mapper=web3_subscribe_error_mapper,
            request_options=request_options,
        )

    async def web3_verify(
        self,
        body: Web3VerifyRequest | Web3VerifyRequestDict,
        *,
        x_archive_version0: XArchiveVersion0OrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Web3AuthResponse, Web3VerifyErrorBody]:
        """Verify a signed SIWE message for an existing active wallet account, consume the single-use nonce, and set
        auth cookies for browser/session flows. Unknown wallets receive HTTP 403 with ``wallet_account_required``;
        verification never creates a Free account. Standard Free signup is available at https://0xarchive.io/signup and
        paid wallet access at ``/v1/web3/subscribe``.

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
            url_template=self._server.default("/v1/auth/web3/verify"),
            headers=[
                param[XArchiveVersion0OrStr | None]("0xArchive-Version", x_archive_version0),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[Web3VerifyRequest | Web3VerifyRequestDict](body),
            decoder=async_json_decoder[Web3AuthResponse],
            error_mapper=web3_verify_error_mapper,
            request_options=request_options,
        )
