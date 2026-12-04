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
        request_options: RequestOptionsOrDict | None = None,
    ) -> Web3ChallengeResponse:
        """Get a single-use SIWE (Sign-In with Ethereum) challenge message for existing-wallet sign-in, wallet key
        management, or paid x402 access. The nonce expires after 10 minutes. A challenge does not create a Free account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            SIWE challenge message

        Raises:
            ApiError: Invalid request Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(self._with_raw_response.web3_challenge(body, request_options=request_options))

    def web3_list_keys(
        self, body: Web3KeysRequest | Web3KeysRequestDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> Web3KeysResponse:
        """List all API keys belonging to the authenticated wallet. Requires a fresh SIWE challenge signed with
        ``personal_sign`` (EIP-191).

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of API keys

        Raises:
            ApiError: Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(self._with_raw_response.web3_list_keys(body, request_options=request_options))

    def web3_revoke_key(
        self, body: Web3RevokeRequest | Web3RevokeRequestDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> Web3RevokeResponse:
        """Revoke a specific API key by its ID. Requires a fresh SIWE challenge signed with ``personal_sign`` (EIP-191).

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Key revoked successfully

        Raises:
            ApiError: Authentication required Resource not found Rate limit exceeded ``error`` is ``Error |
                RawError``."""
        return unwrap(self._with_raw_response.web3_revoke_key(body, request_options=request_options))

    def web3_signup(self, *, request_options: RequestOptionsOrDict | None = None) -> None:
        """Compatibility tombstone for the retired wallet-only Free signup flow. This endpoint never creates an account
        or API key and always returns HTTP 410 with ``wallet_free_signup_retired``. Create a standard Free account at
        https://0xarchive.io/signup, or use ``/v1/web3/subscribe`` for paid wallet access.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Raises:
            ApiError: Wallet-only Free signup is retired. ``error`` is ``Web3ErrorResponse | RawError``."""
        return unwrap(self._with_raw_response.web3_signup(request_options=request_options))

    def web3_subscribe(
        self,
        body: Web3SubscribeRequest | Web3SubscribeRequestDict,
        *,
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
            payment_signature: Base64-encoded x402 v2 payment payload containing the EIP-3009 signed USDC transfer
                authorization. Omit on first request to receive payment details.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Subscription created successfully (returned when valid payment-signature header is provided)

        Raises:
            ApiError: Payment required. Response includes payment details: amount (micro-USDC), pay_to address, and
                network. Sign and retry with payment-signature header. The existing wallet account is disabled. No
                facilitator verification or settlement is attempted. Rate limit exceeded ``error`` is
                ``V1Web3Subscribe402ErrorWeb3Subscribe | Web3ErrorResponse | Error | RawError``."""
        return unwrap(
            self._with_raw_response.web3_subscribe(
                body, payment_signature=payment_signature, request_options=request_options
            ),
        )

    def web3_verify(
        self, body: Web3VerifyRequest | Web3VerifyRequestDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> Web3AuthResponse:
        """Verify a signed SIWE message for an existing active wallet account, consume the single-use nonce, and set
        auth cookies for browser/session flows. Unknown wallets receive HTTP 403 with ``wallet_account_required``;
        verification never creates a Free account. Standard Free signup is available at https://0xarchive.io/signup and
        paid wallet access at ``/v1/web3/subscribe``.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            SIWE verification succeeded and session cookies were set.

        Raises:
            ApiError: Invalid request Authentication required The wallet does not have an existing account. Rate limit
                exceeded ``error`` is ``Error | Web3ErrorResponse | RawError``."""
        return unwrap(self._with_raw_response.web3_verify(body, request_options=request_options))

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
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Web3ChallengeResponse:
        """Get a single-use SIWE (Sign-In with Ethereum) challenge message for existing-wallet sign-in, wallet key
        management, or paid x402 access. The nonce expires after 10 minutes. A challenge does not create a Free account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            SIWE challenge message

        Raises:
            ApiError: Invalid request Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(await self._with_raw_response.web3_challenge(body, request_options=request_options))

    async def web3_list_keys(
        self, body: Web3KeysRequest | Web3KeysRequestDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Web3KeysResponse:
        """List all API keys belonging to the authenticated wallet. Requires a fresh SIWE challenge signed with
        ``personal_sign`` (EIP-191).

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            List of API keys

        Raises:
            ApiError: Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(await self._with_raw_response.web3_list_keys(body, request_options=request_options))

    async def web3_revoke_key(
        self,
        body: Web3RevokeRequest | Web3RevokeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Web3RevokeResponse:
        """Revoke a specific API key by its ID. Requires a fresh SIWE challenge signed with ``personal_sign`` (EIP-191).

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Key revoked successfully

        Raises:
            ApiError: Authentication required Resource not found Rate limit exceeded ``error`` is ``Error |
                RawError``."""
        return unwrap(await self._with_raw_response.web3_revoke_key(body, request_options=request_options))

    async def web3_signup(self, *, request_options: AsyncRequestOptionsOrDict | None = None) -> None:
        """Compatibility tombstone for the retired wallet-only Free signup flow. This endpoint never creates an account
        or API key and always returns HTTP 410 with ``wallet_free_signup_retired``. Create a standard Free account at
        https://0xarchive.io/signup, or use ``/v1/web3/subscribe`` for paid wallet access.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Raises:
            ApiError: Wallet-only Free signup is retired. ``error`` is ``Web3ErrorResponse | RawError``."""
        return unwrap(await self._with_raw_response.web3_signup(request_options=request_options))

    async def web3_subscribe(
        self,
        body: Web3SubscribeRequest | Web3SubscribeRequestDict,
        *,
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
            payment_signature: Base64-encoded x402 v2 payment payload containing the EIP-3009 signed USDC transfer
                authorization. Omit on first request to receive payment details.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Subscription created successfully (returned when valid payment-signature header is provided)

        Raises:
            ApiError: Payment required. Response includes payment details: amount (micro-USDC), pay_to address, and
                network. Sign and retry with payment-signature header. The existing wallet account is disabled. No
                facilitator verification or settlement is attempted. Rate limit exceeded ``error`` is
                ``V1Web3Subscribe402ErrorWeb3Subscribe | Web3ErrorResponse | Error | RawError``."""
        return unwrap(
            await self._with_raw_response.web3_subscribe(
                body, payment_signature=payment_signature, request_options=request_options
            ),
        )

    async def web3_verify(
        self,
        body: Web3VerifyRequest | Web3VerifyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Web3AuthResponse:
        """Verify a signed SIWE message for an existing active wallet account, consume the single-use nonce, and set
        auth cookies for browser/session flows. Unknown wallets receive HTTP 403 with ``wallet_account_required``;
        verification never creates a Free account. Standard Free signup is available at https://0xarchive.io/signup and
        paid wallet access at ``/v1/web3/subscribe``.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            SIWE verification succeeded and session cookies were set.

        Raises:
            ApiError: Invalid request Authentication required The wallet does not have an existing account. Rate limit
                exceeded ``error`` is ``Error | Web3ErrorResponse | RawError``."""
        return unwrap(await self._with_raw_response.web3_verify(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncWeb3AuthenticationWithRawResponse:
        return self._with_raw_response


class Web3AuthenticationWithRawResponse(BaseRawResponse[RawClient, Server]):
    def web3_challenge(
        self,
        body: Web3ChallengeRequest | Web3ChallengeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Web3ChallengeResponse, Web3ChallengeErrorBody]:
        """Get a single-use SIWE (Sign-In with Ethereum) challenge message for existing-wallet sign-in, wallet key
        management, or paid x402 access. The nonce expires after 10 minutes. A challenge does not create a Free account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/auth/web3/challenge"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[Web3ChallengeRequest | Web3ChallengeRequestDict](body),
            decoder=json_decoder[Web3ChallengeResponse],
            error_mapper=web3_challenge_error_mapper,
            request_options=request_options,
        )

    def web3_list_keys(
        self, body: Web3KeysRequest | Web3KeysRequestDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Web3KeysResponse, Web3ListKeysErrorBody]:
        """List all API keys belonging to the authenticated wallet. Requires a fresh SIWE challenge signed with
        ``personal_sign`` (EIP-191).

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/web3/keys"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[Web3KeysRequest | Web3KeysRequestDict](body),
            decoder=json_decoder[Web3KeysResponse],
            error_mapper=web3_list_keys_error_mapper,
            request_options=request_options,
        )

    def web3_revoke_key(
        self, body: Web3RevokeRequest | Web3RevokeRequestDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Web3RevokeResponse, Web3RevokeKeyErrorBody]:
        """Revoke a specific API key by its ID. Requires a fresh SIWE challenge signed with ``personal_sign`` (EIP-191).

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/web3/keys/revoke"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[Web3RevokeRequest | Web3RevokeRequestDict](body),
            decoder=json_decoder[Web3RevokeResponse],
            error_mapper=web3_revoke_key_error_mapper,
            request_options=request_options,
        )

    def web3_signup(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, Web3SignupErrorBody]:
        """Compatibility tombstone for the retired wallet-only Free signup flow. This endpoint never creates an account
        or API key and always returns HTTP 410 with ``wallet_free_signup_retired``. Create a standard Free account at
        https://0xarchive.io/signup, or use ``/v1/web3/subscribe`` for paid wallet access.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/web3/signup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=empty_response,
            error_mapper=web3_signup_error_mapper,
            request_options=request_options,
        )

    def web3_subscribe(
        self,
        body: Web3SubscribeRequest | Web3SubscribeRequestDict,
        *,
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
                param[str | None]("payment-signature", payment_signature),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[Web3SubscribeRequest | Web3SubscribeRequestDict](body),
            decoder=json_decoder[Web3SubscribeResponse],
            error_mapper=web3_subscribe_error_mapper,
            request_options=request_options,
        )

    def web3_verify(
        self, body: Web3VerifyRequest | Web3VerifyRequestDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Web3AuthResponse, Web3VerifyErrorBody]:
        """Verify a signed SIWE message for an existing active wallet account, consume the single-use nonce, and set
        auth cookies for browser/session flows. Unknown wallets receive HTTP 403 with ``wallet_account_required``;
        verification never creates a Free account. Standard Free signup is available at https://0xarchive.io/signup and
        paid wallet access at ``/v1/web3/subscribe``.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/auth/web3/verify"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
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
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Web3ChallengeResponse, Web3ChallengeErrorBody]:
        """Get a single-use SIWE (Sign-In with Ethereum) challenge message for existing-wallet sign-in, wallet key
        management, or paid x402 access. The nonce expires after 10 minutes. A challenge does not create a Free account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/auth/web3/challenge"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[Web3ChallengeRequest | Web3ChallengeRequestDict](body),
            decoder=async_json_decoder[Web3ChallengeResponse],
            error_mapper=web3_challenge_error_mapper,
            request_options=request_options,
        )

    async def web3_list_keys(
        self, body: Web3KeysRequest | Web3KeysRequestDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Web3KeysResponse, Web3ListKeysErrorBody]:
        """List all API keys belonging to the authenticated wallet. Requires a fresh SIWE challenge signed with
        ``personal_sign`` (EIP-191).

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/web3/keys"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[Web3KeysRequest | Web3KeysRequestDict](body),
            decoder=async_json_decoder[Web3KeysResponse],
            error_mapper=web3_list_keys_error_mapper,
            request_options=request_options,
        )

    async def web3_revoke_key(
        self,
        body: Web3RevokeRequest | Web3RevokeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Web3RevokeResponse, Web3RevokeKeyErrorBody]:
        """Revoke a specific API key by its ID. Requires a fresh SIWE challenge signed with ``personal_sign`` (EIP-191).

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/web3/keys/revoke"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[Web3RevokeRequest | Web3RevokeRequestDict](body),
            decoder=async_json_decoder[Web3RevokeResponse],
            error_mapper=web3_revoke_key_error_mapper,
            request_options=request_options,
        )

    async def web3_signup(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, Web3SignupErrorBody]:
        """Compatibility tombstone for the retired wallet-only Free signup flow. This endpoint never creates an account
        or API key and always returns HTTP 410 with ``wallet_free_signup_retired``. Create a standard Free account at
        https://0xarchive.io/signup, or use ``/v1/web3/subscribe`` for paid wallet access.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/web3/signup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_empty_response,
            error_mapper=web3_signup_error_mapper,
            request_options=request_options,
        )

    async def web3_subscribe(
        self,
        body: Web3SubscribeRequest | Web3SubscribeRequestDict,
        *,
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
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Web3AuthResponse, Web3VerifyErrorBody]:
        """Verify a signed SIWE message for an existing active wallet account, consume the single-use nonce, and set
        auth cookies for browser/session flows. Unknown wallets receive HTTP 403 with ``wallet_account_required``;
        verification never creates a Free account. Standard Free signup is available at https://0xarchive.io/signup and
        paid wallet access at ``/v1/web3/subscribe``.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/auth/web3/verify"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[Web3VerifyRequest | Web3VerifyRequestDict](body),
            decoder=async_json_decoder[Web3AuthResponse],
            error_mapper=web3_verify_error_mapper,
            request_options=request_options,
        )
