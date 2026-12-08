<!-- Generated file — do not edit; regenerated with the SDK. -->

# Hip4OutcomesOrders — operations

Accessor: `client.hip4_outcomes_orders` · Source: `xarchive0/apis/hip4_outcomes_orders.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.hip4_outcomes_orders.get_hip4_order_flow

- **Route**: `GET /v1/hyperliquid/hip4/orders/{symbol}/flow`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hip4_order_flow(symbol: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, cursor: str | None = None, limit: int | None = 1000, interval: Interval0XarchiveHip3BuilderPerpsOrdersApiOrStr | None = Interval0XarchiveHip3BuilderPerpsOrdersApi._1M, granularity: GranularityOrStr | None = Granularity._1M, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `start` — query · `end` — query · `cursor` — query · `limit` — query · `interval` — query · `granularity` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `V1HyperliquidHip4OrdersFlowResponse`
- **Returns (raw)**: `ApiResult[V1HyperliquidHip4OrdersFlowResponse, GetHip4OrderFlowErrorBody]`
- **Error**: `GetHip4OrderFlowErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeInput` | `xarchive0/models/unions/time_input.py` |
| `TimeInputDict` | `xarchive0/models/unions/time_input.py` |
| `Interval0XarchiveHip3BuilderPerpsOrdersApiOrStr` | `xarchive0/models/enums/interval0_xarchive_hip3_builder_perps_orders_api.py` |
| `GranularityOrStr` | `xarchive0/models/enums/granularity.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `V1HyperliquidHip4OrdersFlowResponse` | `xarchive0/models/v1_hyperliquid_hip4_orders_flow_response.py` |
| `GetHip4OrderFlowErrorBody` | `xarchive0/errors/get_hip4_order_flow_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.hip4_outcomes_orders.get_hip4_order_history

- **Route**: `GET /v1/hyperliquid/hip4/orders/{symbol}/history`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hip4_order_history(symbol: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, cursor: str | None = None, limit: int | None = 1000, status: str | None = None, order_type: str | None = None, triggered: bool | None = None, user: str | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `start` — query · `end` — query · `cursor` — query · `limit` — query · `status` — query · `order_type` — query · `triggered` — query · `user` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `V1HyperliquidHip4OrdersHistoryResponse`
- **Returns (raw)**: `ApiResult[V1HyperliquidHip4OrdersHistoryResponse, GetHip4OrderHistoryErrorBody]`
- **Error**: `GetHip4OrderHistoryErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeInput` | `xarchive0/models/unions/time_input.py` |
| `TimeInputDict` | `xarchive0/models/unions/time_input.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `V1HyperliquidHip4OrdersHistoryResponse` | `xarchive0/models/v1_hyperliquid_hip4_orders_history_response.py` |
| `GetHip4OrderHistoryErrorBody` | `xarchive0/errors/get_hip4_order_history_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.hip4_outcomes_orders.get_hip4_tpsl

- **Route**: `GET /v1/hyperliquid/hip4/orders/{symbol}/tpsl`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hip4_tpsl(symbol: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, cursor: str | None = None, limit: int | None = 1000, user: str | None = None, triggered: bool | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `start` — query · `end` — query · `cursor` — query · `limit` — query · `user` — query · `triggered` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `V1HyperliquidHip4OrdersTpslResponse`
- **Returns (raw)**: `ApiResult[V1HyperliquidHip4OrdersTpslResponse, GetHip4TpslErrorBody]`
- **Error**: `GetHip4TpslErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeInput` | `xarchive0/models/unions/time_input.py` |
| `TimeInputDict` | `xarchive0/models/unions/time_input.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `V1HyperliquidHip4OrdersTpslResponse` | `xarchive0/models/v1_hyperliquid_hip4_orders_tpsl_response.py` |
| `GetHip4TpslErrorBody` | `xarchive0/errors/get_hip4_tpsl_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.hip4_outcomes_orders.get_hip4_twap

- **Route**: `GET /v1/hyperliquid/hip4/twap/{symbol}`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hip4_twap(symbol: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, cursor: str | None = None, limit: int | None = 100, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `start` — query · `end` — query · `cursor` — query · `limit` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseTwapArray`
- **Returns (raw)**: `ApiResult[ApiResponseTwapArray, GetHip4TwapErrorBody]`
- **Error**: `GetHip4TwapErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeInput` | `xarchive0/models/unions/time_input.py` |
| `TimeInputDict` | `xarchive0/models/unions/time_input.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseTwapArray` | `xarchive0/models/api_response_twap_array.py` |
| `GetHip4TwapErrorBody` | `xarchive0/errors/get_hip4_twap_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.hip4_outcomes_orders.get_hip4_user_twap

- **Route**: `GET /v1/hyperliquid/hip4/twap/user/{user}`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hip4_user_twap(user: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, cursor: str | None = None, limit: int | None = 100, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `user`
- **Params**: `user` — path · `start` — query · `end` — query · `cursor` — query · `limit` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseTwapArray`
- **Returns (raw)**: `ApiResult[ApiResponseTwapArray, GetHip4UserTwapErrorBody]`
- **Error**: `GetHip4UserTwapErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeInput` | `xarchive0/models/unions/time_input.py` |
| `TimeInputDict` | `xarchive0/models/unions/time_input.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseTwapArray` | `xarchive0/models/api_response_twap_array.py` |
| `GetHip4UserTwapErrorBody` | `xarchive0/errors/get_hip4_user_twap_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

