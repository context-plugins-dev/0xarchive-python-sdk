<!-- Generated file — do not edit; regenerated with the SDK. -->

# Web3Authentication — operations

Accessor: `client.web3_authentication` · Source: `xarchive0/apis/web3_authentication.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.web3_authentication.web3_challenge

- **Route**: `POST /v1/auth/web3/challenge`
- **Signature**: `def web3_challenge(body: Web3ChallengeRequest | Web3ChallengeRequestDict, *, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `x_archive_version0` — header `0xArchive-Version` · `body` — JSON body
- **Returns (parsed)**: `Web3ChallengeResponse`
- **Returns (raw)**: `ApiResult[Web3ChallengeResponse, Web3ChallengeErrorBody]`
- **Error**: `Web3ChallengeErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Web3ChallengeRequest` | `xarchive0/models/web3_challenge_request.py` |
| `Web3ChallengeRequestDict` | `xarchive0/models/web3_challenge_request.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `Web3ChallengeResponse` | `xarchive0/models/web3_challenge_response.py` |
| `Web3ChallengeErrorBody` | `xarchive0/errors/web3_challenge_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.web3_authentication.web3_list_keys

- **Route**: `POST /v1/web3/keys`
- **Signature**: `def web3_list_keys(body: Web3KeysRequest | Web3KeysRequestDict, *, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `x_archive_version0` — header `0xArchive-Version` · `body` — JSON body
- **Returns (parsed)**: `Web3KeysResponse`
- **Returns (raw)**: `ApiResult[Web3KeysResponse, Web3ListKeysErrorBody]`
- **Error**: `Web3ListKeysErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Web3KeysRequest` | `xarchive0/models/web3_keys_request.py` |
| `Web3KeysRequestDict` | `xarchive0/models/web3_keys_request.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `Web3KeysResponse` | `xarchive0/models/web3_keys_response.py` |
| `Web3ListKeysErrorBody` | `xarchive0/errors/web3_list_keys_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.web3_authentication.web3_revoke_key

- **Route**: `POST /v1/web3/keys/revoke`
- **Signature**: `def web3_revoke_key(body: Web3RevokeRequest | Web3RevokeRequestDict, *, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `x_archive_version0` — header `0xArchive-Version` · `body` — JSON body
- **Returns (parsed)**: `Web3RevokeResponse`
- **Returns (raw)**: `ApiResult[Web3RevokeResponse, Web3RevokeKeyErrorBody]`
- **Error**: `Web3RevokeKeyErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Web3RevokeRequest` | `xarchive0/models/web3_revoke_request.py` |
| `Web3RevokeRequestDict` | `xarchive0/models/web3_revoke_request.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `Web3RevokeResponse` | `xarchive0/models/web3_revoke_response.py` |
| `Web3RevokeKeyErrorBody` | `xarchive0/errors/web3_revoke_key_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.web3_authentication.web3_signup

- **Route**: `POST /v1/web3/signup`
- **Signature**: `def web3_signup(*, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, Web3SignupErrorBody]`
- **Error**: `Web3SignupErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [410] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `Web3SignupErrorBody` | `xarchive0/errors/web3_signup_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.web3_authentication.web3_subscribe

- **Route**: `POST /v1/web3/subscribe`
- **Signature**: `def web3_subscribe(body: Web3SubscribeRequest | Web3SubscribeRequestDict, *, x_archive_version0: XArchiveVersion0OrStr | None = None, payment_signature: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `x_archive_version0` — header `0xArchive-Version` · `payment_signature` — header `payment-signature` · `body` — JSON body
- **Returns (parsed)**: `Web3SubscribeResponse`
- **Returns (raw)**: `ApiResult[Web3SubscribeResponse, Web3SubscribeErrorBody]`
- **Error**: `Web3SubscribeErrorBody` — **Case A (typed)**
- **Error arms**: `V1Web3Subscribe402ErrorWeb3Subscribe` [402] · `ErrorResponse` [403, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Web3SubscribeRequest` | `xarchive0/models/web3_subscribe_request.py` |
| `Web3SubscribeRequestDict` | `xarchive0/models/web3_subscribe_request.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `Web3SubscribeResponse` | `xarchive0/models/web3_subscribe_response.py` |
| `Web3SubscribeErrorBody` | `xarchive0/errors/web3_subscribe_error.py` |
| `V1Web3Subscribe402ErrorWeb3Subscribe` | `xarchive0/models/v1_web3_subscribe402_error_web3_subscribe.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.web3_authentication.web3_verify

- **Route**: `POST /v1/auth/web3/verify`
- **Signature**: `def web3_verify(body: Web3VerifyRequest | Web3VerifyRequestDict, *, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `x_archive_version0` — header `0xArchive-Version` · `body` — JSON body
- **Returns (parsed)**: `Web3AuthResponse`
- **Returns (raw)**: `ApiResult[Web3AuthResponse, Web3VerifyErrorBody]`
- **Error**: `Web3VerifyErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Web3VerifyRequest` | `xarchive0/models/web3_verify_request.py` |
| `Web3VerifyRequestDict` | `xarchive0/models/web3_verify_request.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `Web3AuthResponse` | `xarchive0/models/web3_auth_response.py` |
| `Web3VerifyErrorBody` | `xarchive0/errors/web3_verify_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

