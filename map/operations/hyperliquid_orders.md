<!-- Generated file — do not edit; regenerated with the SDK. -->

# HyperliquidOrders — operations

Accessor: `client.hyperliquid_orders` · Source: `xarchive0/apis/hyperliquid_orders.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.hyperliquid_orders.get_hyperliquid_order_flow

- **Route**: `GET /v1/hyperliquid/orders/{symbol}/flow`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hyperliquid_order_flow(symbol: str, *, start: int | None = None, end: int | None = None, cursor: str | None = None, limit: int | None = 1000, granularity: GranularityOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `start` — query · `end` — query · `cursor` — query · `limit` — query · `granularity` — query
- **Returns (parsed)**: `V1HyperliquidOrdersFlowResponse`
- **Returns (raw)**: `ApiResult[V1HyperliquidOrdersFlowResponse, GetHyperliquidOrderFlowErrorBody]`
- **Error**: `GetHyperliquidOrderFlowErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GranularityOrStr` | `xarchive0/models/enums/granularity.py` |
| `V1HyperliquidOrdersFlowResponse` | `xarchive0/models/v1_hyperliquid_orders_flow_response.py` |
| `GetHyperliquidOrderFlowErrorBody` | `xarchive0/errors/get_hyperliquid_order_flow_error.py` |
| `Error` | `xarchive0/models/error.py` |

### client.hyperliquid_orders.get_hyperliquid_order_history

- **Route**: `GET /v1/hyperliquid/orders/{symbol}/history`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hyperliquid_order_history(symbol: str, *, start: int | None = None, end: int | None = None, cursor: str | None = None, limit: int | None = 1000, status: Status0XArchiveHip3BuilderPerpsOrdersApiOrStr | None = None, order_type: OrderTypeOrStr | None = None, triggered: bool | None = None, user: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `start` — query · `end` — query · `cursor` — query · `limit` — query · `status` — query · `order_type` — query · `triggered` — query · `user` — query
- **Returns (parsed)**: `V1HyperliquidOrdersHistoryResponse`
- **Returns (raw)**: `ApiResult[V1HyperliquidOrdersHistoryResponse, GetHyperliquidOrderHistoryErrorBody]`
- **Error**: `GetHyperliquidOrderHistoryErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Status0XArchiveHip3BuilderPerpsOrdersApiOrStr` | `xarchive0/models/enums/status0_x_archive_hip3_builder_perps_orders_api.py` |
| `OrderTypeOrStr` | `xarchive0/models/enums/order_type.py` |
| `V1HyperliquidOrdersHistoryResponse` | `xarchive0/models/v1_hyperliquid_orders_history_response.py` |
| `GetHyperliquidOrderHistoryErrorBody` | `xarchive0/errors/get_hyperliquid_order_history_error.py` |
| `Error` | `xarchive0/models/error.py` |

### client.hyperliquid_orders.get_hyperliquid_tpsl

- **Route**: `GET /v1/hyperliquid/orders/{symbol}/tpsl`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hyperliquid_tpsl(symbol: str, *, start: int | None = None, end: int | None = None, cursor: str | None = None, limit: int | None = 1000, user: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `start` — query · `end` — query · `cursor` — query · `limit` — query · `user` — query
- **Returns (parsed)**: `V1HyperliquidOrdersTpslResponse`
- **Returns (raw)**: `ApiResult[V1HyperliquidOrdersTpslResponse, GetHyperliquidTpslErrorBody]`
- **Error**: `GetHyperliquidTpslErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1HyperliquidOrdersTpslResponse` | `xarchive0/models/v1_hyperliquid_orders_tpsl_response.py` |
| `GetHyperliquidTpslErrorBody` | `xarchive0/errors/get_hyperliquid_tpsl_error.py` |
| `Error` | `xarchive0/models/error.py` |

### client.hyperliquid_orders.get_hyperliquid_trigger_levels

- **Route**: `GET /v1/hyperliquid/orders/{symbol}/trigger-levels`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hyperliquid_trigger_levels(symbol: str, *, range_pct: float | None = 10.0, buckets: int | None = 50, side: Side0XArchiveHip3LiquidationsApiOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `range_pct` — query · `buckets` — query · `side` — query
- **Returns (parsed)**: `ApiResponseTriggerLevels`
- **Returns (raw)**: `ApiResult[ApiResponseTriggerLevels, GetHyperliquidTriggerLevelsErrorBody]`
- **Error**: `GetHyperliquidTriggerLevelsErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Side0XArchiveHip3LiquidationsApiOrStr` | `xarchive0/models/enums/side0_x_archive_hip3_liquidations_api.py` |
| `ApiResponseTriggerLevels` | `xarchive0/models/api_response_trigger_levels.py` |
| `GetHyperliquidTriggerLevelsErrorBody` | `xarchive0/errors/get_hyperliquid_trigger_levels_error.py` |
| `Error` | `xarchive0/models/error.py` |

### client.hyperliquid_orders.get_hyperliquid_trigger_levels_history

- **Route**: `GET /v1/hyperliquid/orders/{symbol}/trigger-levels/history`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hyperliquid_trigger_levels_history(symbol: str, *, start: int | None = None, end: int | None = None, cursor: str | None = None, limit: int | None = 24, summary: bool | None = False, range_pct: float | None = 10.0, buckets: int | None = 50, side: Side0XArchiveHip3LiquidationsApiOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `start` — query · `end` — query · `cursor` — query · `limit` — query · `summary` — query · `range_pct` — query · `buckets` — query · `side` — query
- **Returns (parsed)**: `ApiResponseTriggerLevelsHistory`
- **Returns (raw)**: `ApiResult[ApiResponseTriggerLevelsHistory, GetHyperliquidTriggerLevelsHistoryErrorBody]`
- **Error**: `GetHyperliquidTriggerLevelsHistoryErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Side0XArchiveHip3LiquidationsApiOrStr` | `xarchive0/models/enums/side0_x_archive_hip3_liquidations_api.py` |
| `ApiResponseTriggerLevelsHistory` | `xarchive0/models/api_response_trigger_levels_history.py` |
| `GetHyperliquidTriggerLevelsHistoryErrorBody` | `xarchive0/errors/get_hyperliquid_trigger_levels_history_error.py` |
| `Error` | `xarchive0/models/error.py` |

