<!-- Generated file — do not edit; regenerated with the SDK. -->

# SDK map — 0xarchive (Python)

> A generated table of contents for this SDK. Consult this map and its sub-pages to learn signatures, error types, and server/auth wiring **by lookup**. Model shapes and enum values are *not* duplicated here — the map names the module declaring each type; read the shape there. Every name is the emitted spelling, so a wrong one fails at import rather than working silently.

|  |  |
| --- | --- |
| SDK display name | 0xarchive |
| Root package | `xarchive0` |
| Distribution name | `xarchive0` |
| Requires | Python 3.10 or later |
| API spec version | `1.16.0` |
| Generator | APIMatic |

Staleness check: the API spec version above changes when the SDK is regenerated from a new spec, and the package version is what `pip show` reports for the installed SDK. If a lookup here fails at import, re-read the module named in the row.

All `Source` paths on this map and its sub-pages are relative to the **SDK root** — the directory holding this file and `pyproject.toml` — never to the page that carries them. Open them as-is from the SDK root; if the SDK sits under a subdirectory of a larger repo, prefix that subdirectory.

---

## Getting a client

### Synchronous client

```python
from xarchive0 import Xarchive0Client

client = Xarchive0Client(
    api_key_auth="YOUR_API_KEY", bearer_auth="YOUR_BEARER_TOKEN", browser_session_cookie_auth="YOUR_API_KEY"
)

# TODO: call endpoints here -- see api-reference.md

client.close()
```

Alternatively, scope it — `with Xarchive0Client(...) as client:` closes the pool on exit.

### Asynchronous client

```python
from asyncio import run

from xarchive0 import AsyncXarchive0Client


async def main() -> None:
    client = AsyncXarchive0Client(
        api_key_auth="YOUR_API_KEY", bearer_auth="YOUR_BEARER_TOKEN", browser_session_cookie_auth="YOUR_API_KEY"
    )
    # TODO: call endpoints here, awaiting each -- see api-reference.md
    await client.aclose()


run(main())
```

Alternatively, scope it — `async with AsyncXarchive0Client(...) as client:` closes the pool on exit.

`AsyncClient` (`xarchive0/async_client.py`) mirrors `Client` method for method, each endpoint method a coroutine. It takes the same keywords, except that each client accepts only its own transport and — where the **Async Type** column differs — only its own flavour.

`Client` and `AsyncClient` are aliases of `Xarchive0Client` and `AsyncXarchive0Client` — the names tracebacks and `repr()` show; all four import from the root.

`close()` / `aclose()` closes the transport even when you supplied one via `custom_http_client=` / `custom_async_http_client=`, and a closed client cannot be reused.

Every API group is a property on the client (e.g. `client.data_quality`). Every constructor argument is optional and keyword-only. Sources: `xarchive0/client.py`, `xarchive0/async_client.py`:

| Keyword | Sync Type | Async Type | Default |
| --- | --- | --- | --- |
| `base_url` | `str \| None` | `str \| None` | `None` |
| `timeout` | `float` | `float` | `30.0` seconds |
| `retry_options` | `int \| RetryOptionsOrDict \| None` | `int \| RetryOptionsOrDict \| None` | `None` |
| `logging_options` | `LoggingOptionsOrDict \| None` | `LoggingOptionsOrDict \| None` | `None` |
| `hooks` | `Sequence[SdkHook] \| SdkHooksDict \| None` | `Sequence[AsyncSdkHook] \| AsyncSdkHooksDict \| None` | `None` |
| `custom_http_client` | `HttpClient \| None` | — | `None` |
| `custom_async_http_client` | — | `AsyncHttpClient \| None` | `None` |
| `api_key_auth` | `str \| Callable[[], str] \| None` | `str \| Callable[[], Awaitable[str]] \| None` | `None` |
| `bearer_auth` | `str \| Callable[[], str] \| None` | `str \| Callable[[], Awaitable[str]] \| None` | `None` |
| `browser_session_cookie_auth` | `str \| Callable[[], str] \| None` | `str \| Callable[[], Awaitable[str]] \| None` | `None` |

The types those columns name — where each imports from and, for a credentials dict, its keys:

| Type | Import from | Shape |
| --- | --- | --- |
| `RetryOptionsOrDict` | `xarchive0.core` | a retry count, `RetryOptions`, or a dict: `max_retries: int` · `initial_delay: float` · `backoff_factor: float` · `max_delay: float` · `max_jitter: float` · `status_codes_to_retry: frozenset[int]` · `http_methods_to_retry: frozenset[HttpMethod]` |
| `LoggingOptionsOrDict` | `xarchive0.core` | `LoggingOptions` or a dict: `log_request_headers: bool` · `log_response_headers: bool` · `log_request_body: bool` · `body_size_limit: int` · `redaction_placeholder: str` · `unmask_headers: AbstractSet[str]` · `mask_headers: AbstractSet[str]` · `mask_keys: AbstractSet[str]` |
| `SdkHook` | `xarchive0.core` | protocol — `before_request(request: HttpRequest, context: HookContext) -> HttpRequest` · `after_response(response: HttpResponse, context: HookContext) -> HttpResponse`; subclass it and override either, or pass plain functions as an `SdkHooksDict` |
| `SdkHooksDict` | `xarchive0.core` | dict — `on_request`: functions `(HttpRequest, HookContext) -> HttpRequest` · `on_response`: functions `(HttpResponse, HookContext) -> HttpResponse`; both optional, the `on_request` ones run first, any other key is ignored |
| `HttpClient` | `xarchive0.core` | protocol — `send(request: HttpRequest) -> HttpResponse` · `close()`; `send` returns once the head has arrived and never reads the body, and raises `SdkConnectionError` (from `core`; `SdkTimeoutError` for a timeout) when no response arrives, as the response's reads do for a body they cannot deliver, naming the call as `request.method` and `safe_url(request.url)` — anything else it raises is never retried |
| `Callable` | `xarchive0.core` | — |
| `AsyncSdkHook` | `xarchive0.core` | protocol — the same two methods as `async def`, taking `AsyncHookContext` and `AsyncHttpResponse`; `async def` functions go in an `AsyncSdkHooksDict` |
| `AsyncSdkHooksDict` | `xarchive0.core` | dict — the same two keys, each function `async def`, taking `AsyncHookContext` and, for a response, `AsyncHttpResponse` |
| `AsyncHttpClient` | `xarchive0.core` | protocol — `async send(request: HttpRequest) -> AsyncHttpResponse` · `async aclose()`; the same obligation, awaited |
| `Awaitable` | `xarchive0.core` | — |

### Retries — on by default

`retry_options` left at `None` applies the default `RetryOptions` policy below, so an unconfigured client **retries**: a request whose method is in `http_methods_to_retry` is sent again when it gets a status in `status_codes_to_retry`, or no response at all, and the last outcome reaches you only once its retries are spent. A body that cannot be re-sent byte for byte — a streamed file upload — is never retried. `retry_options=0` (or `{"max_retries": 0}`) turns retrying off; a bare count sets `max_retries` and leaves every other field at its default.

`RetryOptions` fields (source: `xarchive0/core/retries.py`). Pass only the fields you change; each one left out takes its default:

| Field | Type | Default |
| --- | --- | --- |
| `max_retries` | `int` | `3` |
| `initial_delay` | `float` (seconds) | `1.0` |
| `backoff_factor` | `float` | `2.0` |
| `max_delay` | `float` (seconds) | `60.0` |
| `max_jitter` | `float` (seconds) | `0.5` |
| `status_codes_to_retry` | `frozenset[int]` | `frozenset({408, 429, 500, 502, 503, 504})` |
| `http_methods_to_retry` | `frozenset[HttpMethod]` | `frozenset({"GET", "HEAD", "PUT", "OPTIONS"})` |

The wait before retry *n* is `initial_delay × backoff_factor^(n−1)` plus up to `max_jitter` of random delay, the sum capped at `max_delay`; a `Retry-After` header replaces it, trimmed to `max_delay`.

A single call overrides two of these through `request_options` (`xarchive0/core/request_options.py`): `max_retries` and `status_codes_to_retry`, each merged over the client's policy field by field — `request_options={"max_retries": 0}` turns retrying off for that one call and leaves every other call alone.

### Logging — off by default

Every HTTP exchange is written through the standard `logging` module under the `xarchive0` logger, and the SDK configures nothing itself. Set that logger's level to turn it on: INFO writes the request line and a 2xx response line, WARNING a non-2xx response line and each retry, ERROR a call that ends in an exception, and DEBUG the header dumps and the request body that the flags below turn on. Or set `XARCHIVE0_LOG=info|debug` before the process starts: it sets the level, turns the three flags on for `debug`, and adds a stderr handler only where nothing listens.

`LoggingOptions` fields (source: `xarchive0/core/logging.py`). Pass only the fields you change; each one left out takes its default, and a name set you pass replaces its default:

| Field | Type | Default |
| --- | --- | --- |
| `log_request_headers` | `bool` | `False` |
| `log_response_headers` | `bool` | `False` |
| `log_request_body` | `bool` | `False` |
| `body_size_limit` | `int` (bytes) | `32768` |
| `redaction_placeholder` | `str` | `"REDACTED"` |
| `unmask_headers` | `AbstractSet[str]` | `frozenset()` |
| `mask_headers` | `AbstractSet[str]` | `frozenset()` |
| `mask_keys` | `AbstractSet[str]` | `frozenset({"sig", "signature", "access_token", "apikey", "api_key", "client_secret", "password", "refresh_token", "code", "assertion", "client_assertion"})` |

A single call is quietened through `request_options` (`xarchive0/core/request_options.py`): `log_level`, a `logging` level constant, is a floor below which that call's records are not written; it never turns a dump or the body on. A header value prints `REDACTED` unless its name is on the runtime's safe list, a query value unless its key is a paging name, and a form field whose key is in `mask_keys` always; a JSON body prints as sent; a response body is never logged.

### Hooks — none by default

A hook is caller code run on every attempt of every request, retries included (source: `xarchive0/core/hooks.py`). `before_request` runs after authentication and before the request line is logged, and returns the request to send: the one it was given, or a `dataclasses.replace` of it. `after_response` runs after the response line and the 401 check and before the retry decision, and returns the response the call acts on. The client's hooks run first, in order, then the call's.

A single call adds hooks through `request_options` (`xarchive0/core/request_options.py`): `hooks`, a list of hooks or an `SdkHooksDict`, appended to the client's and never replacing them. The client keeps the hooks it was given uncopied, so a list changed after construction is read by the next call. On the async client the per-call options are `AsyncRequestOptions`, whose `hooks` are `AsyncSdkHook` or an `AsyncSdkHooksDict`; a hook of the other flavour is a type error, and nothing is checked at run time.

A hook that raises ends the call with that exception, after any open response is closed. The one exception is `SdkConnectionError` raised from `before_request` naming the call, `safe_url(context.url)`: the attempt is retried as a failed send, under the same method and retry-count rules as a transport failure. Raised from `after_response`, it ends the call like any other exception.

---

## Error-handling model (read once — applies to every operation)

Every operation is reached in two response modes:

- **Parsed call.** Returns the decoded payload and raises `ApiError` on an error status, with the decoded body on `.error` and the status on `.status_code`.
- **Raw call.** Reached through `.with_raw_response`; returns `ApiResult` — `Success` or `Failure` — and never raises for an API error. Read `.payload` on a `Success` or `.error` on a `Failure`; both carry `.status_code` and `.headers`.

Everything a call raises derives from `SdkError`, so one `except SdkError` covers any number of calls; every member names the call as `.method` and `.url` and keeps what caused it on `__cause__`. Besides `ApiError`, three members raise in **both** modes: `ResponseDecodeError` for a body its declared type rejects, `SdkConnectionError` for no usable response (`SdkTimeoutError` when it timed out) and `AuthSchemeError` for a credential that could not be applied. `ApiError` and `ResponseDecodeError` are siblings, so `except ApiError` never catches a 2xx that broke its contract.

What `.error` holds is fixed per operation. There are two cases:

- **Case A — typed error.** The operation documents at least one error status, so `xarchive0/errors/` declares a union alias over the bodies those statuses map to — `RawError` is always its last arm, for any undocumented status — and `.error` is annotated with that alias. Narrow it with a `match` class pattern or `isinstance`. The operation blocks name the alias and the status each arm maps from.
- **Case B — raw error.** The operation documents no error status; `.error` is `RawError` (`xarchive0/core/results.py`): `status_code: int` · `content: bytes` · `text(encoding="utf-8"): str` · `json(): Any`.

Core runtime types (`xarchive0/core/`) — public members with their **declared types**, verbatim from source:

| Type | Public members | Source |
| --- | --- | --- |
| `SdkError` — the root of everything a call raises | `method: HttpMethod` · `url: str` — the path rendered, no query; the cause on `__cause__` | `xarchive0/core/exceptions.py` |
| `ApiError` — raised by every parsed call; `.error` is a Case A alias from `xarchive0/errors/` or `RawError` | `error: E` · `status_code: int` · `headers: Mapping[str, str]` · `method: HttpMethod` · `url: str` | `xarchive0/core/exceptions.py` |
| `ResponseDecodeError` — a body its declared type rejects, in both modes | `status_code: int` · `headers: Mapping[str, str]` · `method` · `url` | `xarchive0/core/exceptions.py` |
| `SdkConnectionError` — no usable response, in both modes | `method` · `url`; the HTTP library's exception on `__cause__` | `xarchive0/core/exceptions.py` |
| `SdkTimeoutError` — the `SdkConnectionError` that timed out | `timeout: float` · `method` · `url` | `xarchive0/core/exceptions.py` |
| `AuthSchemeError` — a credential that could not be applied, in both modes | `scheme_failures: tuple[Exception, ...]` · `method` · `url` | `xarchive0/core/exceptions.py` |
| `ApiResult[T, E]` — returned by every raw call; the `Success[T] \| Failure[E]` union | `payload: T` (on `Success`) · `error: E` (on `Failure`) · `status_code: int` · `headers: Mapping[str, str]` · `method: HttpMethod` · `url: str` (all four on either) | `xarchive0/core/results.py` |
| `RawError` | `status_code: int` · `content: bytes` · `text(encoding="utf-8"): str` · `json(): Any` | `xarchive0/core/results.py` |

Typed error bodies (the arms of a Case A alias) are ordinary models — no special handling. The operation's **Type sources** table gives the module that declares each one; read field names, declared types and JSON aliases there, as for any other model.

```python
try:
    response = client.data_quality.get_data_quality_coverage(x_archive_version0=XArchiveVersion0._2026_10_01)
except ApiError as e:
    # Case A — typed error: e.error is GetDataQualityCoverageErrorBody.
    match e.error:
        case ErrorResponse():
            # Handle 401.
            print(e.status_code, e.error)
        case RawError():
            # Any other error status.
            print(e.status_code, e.error.text())
except ResponseDecodeError as e:
    # Body rejected by its declared type.
    print(f"{e.status_code}: undecodable body ({type(e.__cause__).__name__})")
except SdkTimeoutError as e:
    # No response, body or next event in time.
    print(f"{e.method} {e.url} timed out after {e.timeout} s")
except SdkConnectionError as e:
    # Refused, dropped, or cut off mid-body.
    print(f"{e.method} {e.url} could not connect: {e.__cause__!r}")
except AuthSchemeError as e:
    # A credential could not be applied; one failure per scheme tried.
    for failure in e.scheme_failures:
        print(f"{e.method} {e.url} unauthenticated: {failure}")
except SdkError as e:
    # A member added later.
    print(e)
except Exception as e:
    # Not a call failure: input refused before sending (ValueError), a handler you wrote raising, or a bug here.
    print(f"not a call failure: {e!r}")
    raise e
```

**Raw (`.with_raw_response`) variants: present on every operation** — the same call returns `ApiResult` instead of raising, with the same body on `Failure.error`. Of **239 operations**, **238 are Case A (typed)** and **1 is Case B (raw)**.

---

## Operations — by controller (72 pages, 239 operations)

Each links to a sub-page with one block per operation, headed by its full accessor path: the HTTP verb and route (for a mock, a raw request or a provider-side log — never reconstruct it from the method name), the sync parsed signature with its required positional parameters, each parameter's role and — where it differs — wire name, both return types, and its error case — **Case A** names the alias and the status each arm maps from, **Case B** names `RawError`. Every block also carries a **Type sources** table — every *generated* type it names, with the module that declares it. A runtime type — a file alias, a date/time or byte converter — is not listed there.

**Each block states what is specific to its operation. Everything below holds for every operation, and blocks never restate it — silence means the default applies.**

| Applies to every operation | Stated where |
| --- | --- |
| **Four spellings, one signature** — the same method name and parameters on `Client` and `AsyncClient`, each also reachable through `.with_raw_response`; the async twin is a coroutine to `await`, with the same return types and error case, and where the **Async Type** column differs, pass the type it names | Getting a client |
| **Parsed raises, raw returns** — `ApiError` versus `ApiResult` | Error-handling model |
| **Case B error is always `RawError`** — also the last arm of every Case A alias, where a block's **Error arms** bullet ends in it | Error-handling model |
| **A trailing `request_options`** — keyword-only and optional, for per-call overrides such as a timeout, extra headers, `max_retries`, `status_codes_to_retry`, `log_level` or `hooks`; every signature ends with it | here (`xarchive0/core/request_options.py`), Retries, Logging, Hooks |
| **Base URL `https://api.0xarchive.io`** — this SDK's only server; override it with `base_url="https://…"` | Servers & auth |
| **Parameter names are literal** — signatures are generated code verbatim, and everything behind the bare `*` must be passed by name | here |
| **A parameter's wire name is its Python name** — sent as-is on the path, query string, header or body, unless the block's **Params** bullet carries a wire name beside the role | here |

**The operation's behavioural prose lives on the operation itself**, as the method's docstring in the module named at the top of its page, and again in `api-reference.md` with a per-parameter description and a usage sample. Blocks here give you the contract — names, types, shapes, errors. Where an operation's *semantics* decide what you must pass, that is what the docstring settles; read it there rather than filling it in from memory.

Sub-pages chunk per `###` block: each block is self-contained given the table above, and assumes this page is loaded beside it.

| Controller | Class | Ops | Page |
| --- | --- | --- | --- |
| `client.data_quality` | `DataQuality` / `AsyncDataQuality` | 9 | [map/operations/data_quality.md](map/operations/data_quality.md) |
| `client.hip3_liquidations` | `Hip3Liquidations` / `AsyncHip3Liquidations` | 2 | [map/operations/hip3_liquidations.md](map/operations/hip3_liquidations.md) |
| `client.hip3_orders` | `Hip3Orders` / `AsyncHip3Orders` | 2 | [map/operations/hip3_orders.md](map/operations/hip3_orders.md) |
| `client.hip3_builder_perps_breadth` | `Hip3BuilderPerpsBreadth` / `AsyncHip3BuilderPerpsBreadth` | 4 | [map/operations/hip3_builder_perps_breadth.md](map/operations/hip3_builder_perps_breadth.md) |
| `client.hip3_builder_perps_candles` | `Hip3BuilderPerpsCandles` / `AsyncHip3BuilderPerpsCandles` | 1 | [map/operations/hip3_builder_perps_candles.md](map/operations/hip3_builder_perps_candles.md) |
| `client.hip3_builder_perps_convenience` | `Hip3BuilderPerpsConvenience` / `AsyncHip3BuilderPerpsConvenience` | 4 | [map/operations/hip3_builder_perps_convenience.md](map/operations/hip3_builder_perps_convenience.md) |
| `client.hip3_builder_perps_full_depth_l2_order_book` | `Hip3BuilderPerpsFullDepthL2OrderBook` / `AsyncHip3BuilderPerpsFullDepthL2OrderBook` | 3 | [map/operations/hip3_builder_perps_full_depth_l2_order_book.md](map/operations/hip3_builder_perps_full_depth_l2_order_book.md) |
| `client.hip3_builder_perps_funding` | `Hip3BuilderPerpsFunding` / `AsyncHip3BuilderPerpsFunding` | 2 | [map/operations/hip3_builder_perps_funding.md](map/operations/hip3_builder_perps_funding.md) |
| `client.hip3_builder_perps_instruments` | `Hip3BuilderPerpsInstruments` / `AsyncHip3BuilderPerpsInstruments` | 2 | [map/operations/hip3_builder_perps_instruments.md](map/operations/hip3_builder_perps_instruments.md) |
| `client.hip3_builder_perps_l4_order_book` | `Hip3BuilderPerpsL4OrderBook` / `AsyncHip3BuilderPerpsL4OrderBook` | 3 | [map/operations/hip3_builder_perps_l4_order_book.md](map/operations/hip3_builder_perps_l4_order_book.md) |
| `client.hip3_builder_perps_liquidations` | `Hip3BuilderPerpsLiquidations` / `AsyncHip3BuilderPerpsLiquidations` | 2 | [map/operations/hip3_builder_perps_liquidations.md](map/operations/hip3_builder_perps_liquidations.md) |
| `client.hip3_builder_perps_open_interest` | `Hip3BuilderPerpsOpenInterest` / `AsyncHip3BuilderPerpsOpenInterest` | 2 | [map/operations/hip3_builder_perps_open_interest.md](map/operations/hip3_builder_perps_open_interest.md) |
| `client.hip3_builder_perps_oracle` | `Hip3BuilderPerpsOracle` / `AsyncHip3BuilderPerpsOracle` | 2 | [map/operations/hip3_builder_perps_oracle.md](map/operations/hip3_builder_perps_oracle.md) |
| `client.hip3_builder_perps_order_book` | `Hip3BuilderPerpsOrderBook` / `AsyncHip3BuilderPerpsOrderBook` | 2 | [map/operations/hip3_builder_perps_order_book.md](map/operations/hip3_builder_perps_order_book.md) |
| `client.hip3_builder_perps_orders` | `Hip3BuilderPerpsOrders` / `AsyncHip3BuilderPerpsOrders` | 5 | [map/operations/hip3_builder_perps_orders.md](map/operations/hip3_builder_perps_orders.md) |
| `client.hip3_builder_perps_positions` | `Hip3BuilderPerpsPositions` / `AsyncHip3BuilderPerpsPositions` | 9 | [map/operations/hip3_builder_perps_positions.md](map/operations/hip3_builder_perps_positions.md) |
| `client.hip3_builder_perps_trades` | `Hip3BuilderPerpsTrades` / `AsyncHip3BuilderPerpsTrades` | 2 | [map/operations/hip3_builder_perps_trades.md](map/operations/hip3_builder_perps_trades.md) |
| `client.hip3_builder_perps_wallets` | `Hip3BuilderPerpsWallets` / `AsyncHip3BuilderPerpsWallets` | 2 | [map/operations/hip3_builder_perps_wallets.md](map/operations/hip3_builder_perps_wallets.md) |
| `client.hip4_outcomes_candles` | `Hip4OutcomesCandles` / `AsyncHip4OutcomesCandles` | 1 | [map/operations/hip4_outcomes_candles.md](map/operations/hip4_outcomes_candles.md) |
| `client.hip4_outcomes_convenience` | `Hip4OutcomesConvenience` / `AsyncHip4OutcomesConvenience` | 3 | [map/operations/hip4_outcomes_convenience.md](map/operations/hip4_outcomes_convenience.md) |
| `client.hip4_outcomes_instruments` | `Hip4OutcomesInstruments` / `AsyncHip4OutcomesInstruments` | 2 | [map/operations/hip4_outcomes_instruments.md](map/operations/hip4_outcomes_instruments.md) |
| `client.hip4_outcomes_open_interest` | `Hip4OutcomesOpenInterest` / `AsyncHip4OutcomesOpenInterest` | 2 | [map/operations/hip4_outcomes_open_interest.md](map/operations/hip4_outcomes_open_interest.md) |
| `client.hip4_outcomes_order_book` | `Hip4OutcomesOrderBook` / `AsyncHip4OutcomesOrderBook` | 5 | [map/operations/hip4_outcomes_order_book.md](map/operations/hip4_outcomes_order_book.md) |
| `client.hip4_outcomes_orders` | `Hip4OutcomesOrders` / `AsyncHip4OutcomesOrders` | 5 | [map/operations/hip4_outcomes_orders.md](map/operations/hip4_outcomes_orders.md) |
| `client.hip4_outcomes_outcomes` | `Hip4OutcomesOutcomes` / `AsyncHip4OutcomesOutcomes` | 3 | [map/operations/hip4_outcomes_outcomes.md](map/operations/hip4_outcomes_outcomes.md) |
| `client.hip4_outcomes_questions` | `Hip4OutcomesQuestions` / `AsyncHip4OutcomesQuestions` | 2 | [map/operations/hip4_outcomes_questions.md](map/operations/hip4_outcomes_questions.md) |
| `client.hip4_outcomes_trades` | `Hip4OutcomesTrades` / `AsyncHip4OutcomesTrades` | 2 | [map/operations/hip4_outcomes_trades.md](map/operations/hip4_outcomes_trades.md) |
| `client.hyperliquid_breadth` | `HyperliquidBreadth` / `AsyncHyperliquidBreadth` | 4 | [map/operations/hyperliquid_breadth.md](map/operations/hyperliquid_breadth.md) |
| `client.hyperliquid_candles` | `HyperliquidCandles` / `AsyncHyperliquidCandles` | 1 | [map/operations/hyperliquid_candles.md](map/operations/hyperliquid_candles.md) |
| `client.hyperliquid_convenience` | `HyperliquidConvenience` / `AsyncHyperliquidConvenience` | 5 | [map/operations/hyperliquid_convenience.md](map/operations/hyperliquid_convenience.md) |
| `client.hyperliquid_full_depth_l2_order_book` | `HyperliquidFullDepthL2OrderBook` / `AsyncHyperliquidFullDepthL2OrderBook` | 3 | [map/operations/hyperliquid_full_depth_l2_order_book.md](map/operations/hyperliquid_full_depth_l2_order_book.md) |
| `client.hyperliquid_funding` | `HyperliquidFunding` / `AsyncHyperliquidFunding` | 2 | [map/operations/hyperliquid_funding.md](map/operations/hyperliquid_funding.md) |
| `client.hyperliquid_instruments` | `HyperliquidInstruments` / `AsyncHyperliquidInstruments` | 2 | [map/operations/hyperliquid_instruments.md](map/operations/hyperliquid_instruments.md) |
| `client.hyperliquid_l4_order_book` | `HyperliquidL4OrderBook` / `AsyncHyperliquidL4OrderBook` | 3 | [map/operations/hyperliquid_l4_order_book.md](map/operations/hyperliquid_l4_order_book.md) |
| `client.hyperliquid_liquidations` | `HyperliquidLiquidations` / `AsyncHyperliquidLiquidations` | 4 | [map/operations/hyperliquid_liquidations.md](map/operations/hyperliquid_liquidations.md) |
| `client.hyperliquid_open_interest` | `HyperliquidOpenInterest` / `AsyncHyperliquidOpenInterest` | 2 | [map/operations/hyperliquid_open_interest.md](map/operations/hyperliquid_open_interest.md) |
| `client.hyperliquid_order_book` | `HyperliquidOrderBook` / `AsyncHyperliquidOrderBook` | 2 | [map/operations/hyperliquid_order_book.md](map/operations/hyperliquid_order_book.md) |
| `client.hyperliquid_orders` | `HyperliquidOrders` / `AsyncHyperliquidOrders` | 7 | [map/operations/hyperliquid_orders.md](map/operations/hyperliquid_orders.md) |
| `client.hyperliquid_positions` | `HyperliquidPositions` / `AsyncHyperliquidPositions` | 9 | [map/operations/hyperliquid_positions.md](map/operations/hyperliquid_positions.md) |
| `client.hyperliquid_trades` | `HyperliquidTrades` / `AsyncHyperliquidTrades` | 1 | [map/operations/hyperliquid_trades.md](map/operations/hyperliquid_trades.md) |
| `client.hyperliquid_wallets` | `HyperliquidWallets` / `AsyncHyperliquidWallets` | 2 | [map/operations/hyperliquid_wallets.md](map/operations/hyperliquid_wallets.md) |
| `client.hyperliquid_spot` | `HyperliquidSpot` / `AsyncHyperliquidSpot` | 12 | [map/operations/hyperliquid_spot.md](map/operations/hyperliquid_spot.md) |
| `client.hyperliquid_spot_candles` | `HyperliquidSpotCandles` / `AsyncHyperliquidSpotCandles` | 1 | [map/operations/hyperliquid_spot_candles.md](map/operations/hyperliquid_spot_candles.md) |
| `client.hyperliquid_spot_order_book` | `HyperliquidSpotOrderBook` / `AsyncHyperliquidSpotOrderBook` | 1 | [map/operations/hyperliquid_spot_order_book.md](map/operations/hyperliquid_spot_order_book.md) |
| `client.legacy` | `Legacy` / `AsyncLegacy` | 10 | [map/operations/legacy.md](map/operations/legacy.md) |
| `client.lighter_candles` | `LighterCandles` / `AsyncLighterCandles` | 1 | [map/operations/lighter_candles.md](map/operations/lighter_candles.md) |
| `client.lighter_convenience` | `LighterConvenience` / `AsyncLighterConvenience` | 3 | [map/operations/lighter_convenience.md](map/operations/lighter_convenience.md) |
| `client.lighter_funding` | `LighterFunding` / `AsyncLighterFunding` | 2 | [map/operations/lighter_funding.md](map/operations/lighter_funding.md) |
| `client.lighter_instruments` | `LighterInstruments` / `AsyncLighterInstruments` | 2 | [map/operations/lighter_instruments.md](map/operations/lighter_instruments.md) |
| `client.lighter_l3_order_book` | `LighterL3OrderBook` / `AsyncLighterL3OrderBook` | 2 | [map/operations/lighter_l3_order_book.md](map/operations/lighter_l3_order_book.md) |
| `client.lighter_liquidations` | `LighterLiquidations` / `AsyncLighterLiquidations` | 2 | [map/operations/lighter_liquidations.md](map/operations/lighter_liquidations.md) |
| `client.lighter_open_interest` | `LighterOpenInterest` / `AsyncLighterOpenInterest` | 2 | [map/operations/lighter_open_interest.md](map/operations/lighter_open_interest.md) |
| `client.lighter_order_book` | `LighterOrderBook` / `AsyncLighterOrderBook` | 2 | [map/operations/lighter_order_book.md](map/operations/lighter_order_book.md) |
| `client.lighter_positions` | `LighterPositions` / `AsyncLighterPositions` | 9 | [map/operations/lighter_positions.md](map/operations/lighter_positions.md) |
| `client.lighter_trades` | `LighterTrades` / `AsyncLighterTrades` | 2 | [map/operations/lighter_trades.md](map/operations/lighter_trades.md) |
| `client.lighter_on_robinhood_chain_candles` | `LighterOnRobinhoodChainCandles` / `AsyncLighterOnRobinhoodChainCandles` | 1 | [map/operations/lighter_on_robinhood_chain_candles.md](map/operations/lighter_on_robinhood_chain_candles.md) |
| `client.lighter_on_robinhood_chain_convenience` | `LighterOnRobinhoodChainConvenience` / `AsyncLighterOnRobinhoodChainConvenience` | 3 | [map/operations/lighter_on_robinhood_chain_convenience.md](map/operations/lighter_on_robinhood_chain_convenience.md) |
| `client.lighter_on_robinhood_chain_funding` | `LighterOnRobinhoodChainFunding` / `AsyncLighterOnRobinhoodChainFunding` | 2 | [map/operations/lighter_on_robinhood_chain_funding.md](map/operations/lighter_on_robinhood_chain_funding.md) |
| `client.lighter_on_robinhood_chain_instruments` | `LighterOnRobinhoodChainInstruments` / `AsyncLighterOnRobinhoodChainInstruments` | 2 | [map/operations/lighter_on_robinhood_chain_instruments.md](map/operations/lighter_on_robinhood_chain_instruments.md) |
| `client.lighter_on_robinhood_chain_liquidations` | `LighterOnRobinhoodChainLiquidations` / `AsyncLighterOnRobinhoodChainLiquidations` | 2 | [map/operations/lighter_on_robinhood_chain_liquidations.md](map/operations/lighter_on_robinhood_chain_liquidations.md) |
| `client.lighter_on_robinhood_chain_open_interest` | `LighterOnRobinhoodChainOpenInterest` / `AsyncLighterOnRobinhoodChainOpenInterest` | 2 | [map/operations/lighter_on_robinhood_chain_open_interest.md](map/operations/lighter_on_robinhood_chain_open_interest.md) |
| `client.lighter_on_robinhood_chain_order_book` | `LighterOnRobinhoodChainOrderBook` / `AsyncLighterOnRobinhoodChainOrderBook` | 2 | [map/operations/lighter_on_robinhood_chain_order_book.md](map/operations/lighter_on_robinhood_chain_order_book.md) |
| `client.lighter_on_robinhood_chain_positions` | `LighterOnRobinhoodChainPositions` / `AsyncLighterOnRobinhoodChainPositions` | 8 | [map/operations/lighter_on_robinhood_chain_positions.md](map/operations/lighter_on_robinhood_chain_positions.md) |
| `client.lighter_on_robinhood_chain_trades` | `LighterOnRobinhoodChainTrades` / `AsyncLighterOnRobinhoodChainTrades` | 2 | [map/operations/lighter_on_robinhood_chain_trades.md](map/operations/lighter_on_robinhood_chain_trades.md) |
| `client.system` | `System` / `AsyncSystem` | 7 | [map/operations/system.md](map/operations/system.md) |
| `client.web3_authentication` | `Web3Authentication` / `AsyncWeb3Authentication` | 6 | [map/operations/web3_authentication.md](map/operations/web3_authentication.md) |
| `client.webhooks_catalog_and_limits` | `WebhooksCatalogAndLimits` / `AsyncWebhooksCatalogAndLimits` | 2 | [map/operations/webhooks_catalog_and_limits.md](map/operations/webhooks_catalog_and_limits.md) |
| `client.webhooks_deliveries` | `WebhooksDeliveries` / `AsyncWebhooksDeliveries` | 2 | [map/operations/webhooks_deliveries.md](map/operations/webhooks_deliveries.md) |
| `client.webhooks_endpoints` | `WebhooksEndpoints` / `AsyncWebhooksEndpoints` | 6 | [map/operations/webhooks_endpoints.md](map/operations/webhooks_endpoints.md) |
| `client.webhooks_previews` | `WebhooksPreviews` / `AsyncWebhooksPreviews` | 2 | [map/operations/webhooks_previews.md](map/operations/webhooks_previews.md) |
| `client.webhooks_subscriptions` | `WebhooksSubscriptions` / `AsyncWebhooksSubscriptions` | 6 | [map/operations/webhooks_subscriptions.md](map/operations/webhooks_subscriptions.md) |
| `client.webhooks_watched_addresses` | `WebhooksWatchedAddresses` / `AsyncWebhooksWatchedAddresses` | 3 | [map/operations/webhooks_watched_addresses.md](map/operations/webhooks_watched_addresses.md) |

---

## Models — where they live, how to build them

**Shapes live only in the source.** Every module under `xarchive0/models/` declares one type plus its input companion, and every module under `xarchive0/errors/` one alias plus the mapper that builds it; no two share a name. Take a type's module from the operation's **Type sources** table. When no retrieved chunk names it, the module is the type name in snake_case under the kind's directory below (`AccountSummary` ↔ `account_summary.py`; an error alias drops its `Body` suffix: `AddWebhookWatchedAddressErrorBody` ↔ `add_webhook_watched_address_error.py`). Never grep for a type.

| Group | Count | Directory (module = `<type_name>.py`) |
| --- | --- | --- |
| Models (`SdkBaseModel` pydantic classes) | 272 | `xarchive0/models/` |
| Enums (`Enum` over `str` / `int`) — Python member names + wire values | 66 | `xarchive0/models/enums/` |
| Unions (plain) — `TypeAlias` over the arms | 15 | `xarchive0/models/unions/` |
| Error aliases (one per Case A operation) | 238 | `xarchive0/errors/` |

Conventions: a model is a `SdkBaseModel` (pydantic) class; a field whose wire name differs from its Python name carries it as `Field(alias=…)` (`class_` ↔ `"class"`) — read the alias off the field rather than deriving it. An omittable field is annotated `Optional[T]` and defaults to `UNSET`, and one that may also be explicitly null is `OptionalNullable[T]`; both come from `core` and neither is `typing.Optional` — there is no `None` arm unless the spec declared the property nullable, so passing `None` to the first is a type error rather than a value that serializes.

Every model, enum and union also has an **input companion**, exported beside it from the same package (`AccountSummary` ↔ `AccountSummaryDict`). Wherever a signature names the companion you may pass either the model instance or a plain dict with the same keys, whichever reads better at the call site. An enum is a real `Enum` subclass over `str` / `int`; its companion is spelled `<Name>OrStr` or `<Name>OrInt` (`XArchiveVersion0` ↔ `XArchiveVersion0OrStr`) and additionally accepts a wire value this SDK version does not know. A union is a `TypeAlias` over its arms, ending in `Unknown`: a value this SDK version does not know, kept as it arrived in `.root` and sent back unchanged. An untagged one takes the first arm, in the order listed, that accepts the value.

Import paths by content type (`from <package> import <Name>`):

| Contents | Import from |
| --- | --- |
| Client (root) | `xarchive0` |
| Operation controllers | `xarchive0.apis` |
| Models | `xarchive0.models` |
| Enums | `xarchive0.models.enums` |
| Unions | `xarchive0.models.unions`, `xarchive0.models` |
| Error aliases | `xarchive0.errors` |
| Core runtime (`SdkError`, `ApiError`, `ApiResult`, `RawError`, …) | `xarchive0.core` |

---

## Servers & auth

**API key (header `X-API-Key`).** Pass `api_key_auth="<api_key>"`, or a function returning it; sent as the `X-API-Key` request header. A function is called on every request (an `async def` on the async client) and must return the credential: one that returns `None` or an empty string raises `AuthSchemeError` before anything is sent, as an empty string passed directly does. Left unset in code, it is read from `XARCHIVE0_API_KEY_AUTH`.

**Bearer token.** Pass `bearer_auth="<token>"`, or a function returning it. A function is called on every request (an `async def` on the async client) and must return the credential: one that returns `None` or an empty string raises `AuthSchemeError` before anything is sent, as an empty string passed directly does. Left unset in code, it is read from `XARCHIVE0_BEARER_AUTH`.

**API key (cookie `ox_access_token`).** Pass `browser_session_cookie_auth="<api_key>"`, or a function returning it; sent as the `ox_access_token` cookie. A function is called on every request (an `async def` on the async client) and must return the credential: one that returns `None` or an empty string raises `AuthSchemeError` before anything is sent, as an empty string passed directly does. Left unset in code, it is read from `XARCHIVE0_BROWSER_SESSION_COOKIE_AUTH`.

Operation blocks name their scheme in an **Auth** bullet; an operation whose spec declares no scheme carries no such bullet.

- `AND` — every scheme listed must be configured for the call to succeed.
- `OR` — any one of the schemes listed can be used; the first one you configured is the one sent, in the order listed.

A credential an operation requires but you did not configure fails that call with `AuthSchemeError` before anything is sent, naming the missing keyword; it is never sent anonymously. A keyword left unset in code is read from its environment variables once, when the client is built; a blank variable counts as unset, and a credentials object is read only when every member it requires is set. A `401` to a token the SDK issued drops that token and re-sends the call once with a fresh one; a `401` to a Basic, bearer or API-key credential is returned as it is.

**One environment, one server** (`xarchive0/server/server_config.py`). The spec declares a single environment, so no `environment` keyword exists; the base URL and its override point:

| Base URL | Override point |
| --- | --- |
| `https://api.0xarchive.io` | `base_url="https://…"` |

