<!-- Generated file — do not edit; regenerated with the SDK. -->

# Hip3BuilderPerpsOrders — operations

Accessor: `client.hip3_builder_perps_orders` · Source: `xarchive0/apis/hip3_builder_perps_orders.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.hip3_builder_perps_orders.get_hip3_order_flow

- **Route**: `GET /v1/hyperliquid/hip3/orders/{symbol}/flow`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hip3_order_flow(symbol: str, *, start: int | None = None, end: int | None = None, cursor: str | None = None, limit: int | None = 1000, granularity: GranularityOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `start` — query · `end` — query · `cursor` — query · `limit` — query · `granularity` — query
- **Returns (parsed)**: `V1HyperliquidHip3OrdersFlowResponse`
- **Returns (raw)**: `ApiResult[V1HyperliquidHip3OrdersFlowResponse, GetHip3OrderFlowErrorBody]`
- **Error**: `GetHip3OrderFlowErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GranularityOrStr` | `xarchive0/models/enums/granularity.py` |
| `V1HyperliquidHip3OrdersFlowResponse` | `xarchive0/models/v1_hyperliquid_hip3_orders_flow_response.py` |
| `GetHip3OrderFlowErrorBody` | `xarchive0/errors/get_hip3_order_flow_error.py` |
| `Error` | `xarchive0/models/error.py` |

### client.hip3_builder_perps_orders.get_hip3_order_history

- **Route**: `GET /v1/hyperliquid/hip3/orders/{symbol}/history`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hip3_order_history(symbol: str, *, start: int | None = None, end: int | None = None, cursor: str | None = None, limit: int | None = 1000, status: Status0XArchiveHip3BuilderPerpsOrdersApiOrStr | None = None, order_type: OrderTypeOrStr | None = None, triggered: bool | None = None, user: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `start` — query · `end` — query · `cursor` — query · `limit` — query · `status` — query · `order_type` — query · `triggered` — query · `user` — query
- **Returns (parsed)**: `V1HyperliquidHip3OrdersHistoryResponse`
- **Returns (raw)**: `ApiResult[V1HyperliquidHip3OrdersHistoryResponse, GetHip3OrderHistoryErrorBody]`
- **Error**: `GetHip3OrderHistoryErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Status0XArchiveHip3BuilderPerpsOrdersApiOrStr` | `xarchive0/models/enums/status0_x_archive_hip3_builder_perps_orders_api.py` |
| `OrderTypeOrStr` | `xarchive0/models/enums/order_type.py` |
| `V1HyperliquidHip3OrdersHistoryResponse` | `xarchive0/models/v1_hyperliquid_hip3_orders_history_response.py` |
| `GetHip3OrderHistoryErrorBody` | `xarchive0/errors/get_hip3_order_history_error.py` |
| `Error` | `xarchive0/models/error.py` |

### client.hip3_builder_perps_orders.get_hip3_tpsl

- **Route**: `GET /v1/hyperliquid/hip3/orders/{symbol}/tpsl`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hip3_tpsl(symbol: str, *, start: int | None = None, end: int | None = None, cursor: str | None = None, limit: int | None = 1000, user: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `start` — query · `end` — query · `cursor` — query · `limit` — query · `user` — query
- **Returns (parsed)**: `V1HyperliquidHip3OrdersTpslResponse`
- **Returns (raw)**: `ApiResult[V1HyperliquidHip3OrdersTpslResponse, GetHip3TpslErrorBody]`
- **Error**: `GetHip3TpslErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1HyperliquidHip3OrdersTpslResponse` | `xarchive0/models/v1_hyperliquid_hip3_orders_tpsl_response.py` |
| `GetHip3TpslErrorBody` | `xarchive0/errors/get_hip3_tpsl_error.py` |
| `Error` | `xarchive0/models/error.py` |

