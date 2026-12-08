from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ErrorCode(str, Enum):
    """Stable, machine-readable error code. Branch on this value, not on the ``error`` text.

    **Contract codes**

    | Code | HTTP | Meaning |
    |---|---|---|
    | ``invalid_parameter`` | 400 | A parameter failed to parse or validate. ``param`` names it and ``valid_values``
        lists accepted values where the set is fixed. |
    | ``invalid_symbol`` | 400 | The symbol is not listed on this venue. |
    | ``invalid_interval`` | 400 | The ``interval`` (bucket width) is not one this route accepts. |
    | ``invalid_cursor`` | 400 | The ``cursor`` is malformed, stale, or was issued for other filters. Restart pagination
        without a cursor. Trades, liquidations, L2 and L4 diffs, order history and TP/SL routes currently return the
        first page for a malformed cursor instead. |
    | ``invalid_time_range`` | 400 | ``start`` is after ``end``, a time value could not be parsed, or an order-book
        ``timestamp`` is outside the supported range. |
    | ``range_before_coverage`` | 400 | The whole requested range ends before the first instant this dataset is served
        from. |
    | ``historical_range_exceeded`` | 403 | The requested span is longer than the plan allows in one request or replay.
        |
    | ``historical_depth_exceeded`` | 403 | The request reaches further back than the plan's history window. |
    | ``unsupported_for_venue`` | 404 | The venue does not offer this datatype. The message, ``datatype`` and
        ``available_on`` name where it is served. |
    | ``route_not_found`` | 404 | No route matches the path or method. ``GET /v1/capabilities`` lists the routes each
        venue serves. |
    | ``not_found`` | 404 | The route exists but the requested resource (for example an incident, endpoint or outcome
        id) does not. |
    | ``unauthorized`` | 401 | The API key is missing or invalid. |
    | ``forbidden`` | 403 | The key is valid but not allowed to make this request, including a dataset its plan does not
        include: ``datatype``, ``required_plans`` and ``upgrade_url`` name it. A refused request is not charged. |
    | ``insufficient_credits`` | 429 | The monthly credit allowance is spent (402 on pay-per-request routes). |
    | ``rate_limited`` | 429 | Too many requests or concurrent queries. Retry after the interval in the rate-limit
        headers. |
    | ``conflict`` | 409 | The request conflicts with the current state of the resource. |
    | ``upstream_unavailable`` | 503 | A dependency is unavailable or saturated. Retry shortly; the response carries
        ``Retry-After``. |
    | ``internal_error`` | 500 | An unexpected server error. Quote ``request_id`` when contacting support. |

    **WebSocket only** (sent in ``{"type":"error"}`` messages, never by REST)

    | Code | Where | Meaning |
    |---|---|---|
    | ``endpoint_unsupported`` | WebSocket | This WebSocket endpoint does not serve the channel or operation. The
        message names the endpoint that does. |
    | ``slow_consumer`` | WebSocket | The connection fell behind a stream and messages were dropped. Re-subscribe, or
        restart the replay, to resynchronise. |

    **Route-specific codes**

    | Code | HTTP | Meaning |
    |---|---|---|
    | ``positions_unavailable`` | 503 | Account positions are temporarily unavailable for this venue. |
    | ``reconstruction_unavailable`` | 503 | The as-of positions state for this instant cannot be reconstructed right
        now. |
    | ``snapshot_advanced`` | 409 | A positions market cursor pinned a snapshot that has since been replaced or expired.
        Restart pagination. |
    | ``pagination_unavailable`` | 503 | The next positions page cannot be served right now. Retry the same cursor
        shortly. |
    | ``api_key_limit_reached`` | 403 | The account already holds the maximum number of API keys for its plan. |
    | ``wallet_requires_plan`` | 402 | A wallet-authenticated key needs an active plan for this request. |
    | ``wallet_account_required`` | 403 | Wallet sign-in needs an existing account linked to the wallet. |
    | ``wallet_free_signup_retired`` | 410 | Free wallet sign-up is no longer offered. |
    | ``account_disabled`` | 403 | The account is disabled. |
    | ``oauth_not_permitted`` | 403 | This route is not available to OAuth access tokens. |
    | ``insufficient_scope`` | 403 | The OAuth access token lacks the scope this route requires. |

    **Legacy names.** Requests without ``0xArchive-Version: 2026-10-01`` keep the four names that predate the contract;
    with the header they receive the contract names instead.

    | Code | HTTP | Meaning |
    |---|---|---|
    | ``invalid_query_params`` | 400 | Legacy name of ``invalid_parameter`` (query parameter), or of ``invalid_cursor``
        when the parameter is ``cursor``, sent without the version header. |
    | ``invalid_path_params`` | 400 | Legacy name of ``invalid_parameter`` (path parameter), sent without the version
        header. |
    | ``history_window_exceeded`` | 403 | Legacy name of ``historical_depth_exceeded``, sent without the version header.
        |
    | ``request_range_exceeded`` | 403 | Legacy name of ``historical_range_exceeded``, sent without the version header.
        |

    Treat any value not listed here as a generic error of the HTTP status."""

    INVALID_PARAMETER = "invalid_parameter"
    INVALID_SYMBOL = "invalid_symbol"
    INVALID_INTERVAL = "invalid_interval"
    INVALID_CURSOR = "invalid_cursor"
    INVALID_TIME_RANGE = "invalid_time_range"
    RANGE_BEFORE_COVERAGE = "range_before_coverage"
    HISTORICAL_RANGE_EXCEEDED = "historical_range_exceeded"
    HISTORICAL_DEPTH_EXCEEDED = "historical_depth_exceeded"
    UNSUPPORTED_FOR_VENUE = "unsupported_for_venue"
    ROUTE_NOT_FOUND = "route_not_found"
    NOT_FOUND = "not_found"
    UNAUTHORIZED = "unauthorized"
    FORBIDDEN = "forbidden"
    INSUFFICIENT_CREDITS = "insufficient_credits"
    RATE_LIMITED = "rate_limited"
    CONFLICT = "conflict"
    UPSTREAM_UNAVAILABLE = "upstream_unavailable"
    INTERNAL_ERROR = "internal_error"
    ENDPOINT_UNSUPPORTED = "endpoint_unsupported"
    SLOW_CONSUMER = "slow_consumer"
    POSITIONS_UNAVAILABLE = "positions_unavailable"
    RECONSTRUCTION_UNAVAILABLE = "reconstruction_unavailable"
    SNAPSHOT_ADVANCED = "snapshot_advanced"
    PAGINATION_UNAVAILABLE = "pagination_unavailable"
    API_KEY_LIMIT_REACHED = "api_key_limit_reached"
    WALLET_REQUIRES_PLAN = "wallet_requires_plan"
    WALLET_ACCOUNT_REQUIRED = "wallet_account_required"
    WALLET_FREE_SIGNUP_RETIRED = "wallet_free_signup_retired"
    ACCOUNT_DISABLED = "account_disabled"
    OAUTH_NOT_PERMITTED = "oauth_not_permitted"
    INSUFFICIENT_SCOPE = "insufficient_scope"
    INVALID_QUERY_PARAMS = "invalid_query_params"
    INVALID_PATH_PARAMS = "invalid_path_params"
    HISTORY_WINDOW_EXCEEDED = "history_window_exceeded"
    REQUEST_RANGE_EXCEEDED = "request_range_exceeded"

    __str__ = str.__str__


ErrorCodeOrStr: TypeAlias = Annotated[ErrorCode | str, open_enum_validator(ErrorCode)]
