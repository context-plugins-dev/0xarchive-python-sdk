<!-- Generated file — do not edit; regenerated with the SDK. -->

# HyperliquidOrders — operations

Accessor: `client.hyperliquid_orders` · Source: `xarchive0/apis/hyperliquid_orders.py` · 7 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.hyperliquid_orders.get_hyperliquid_order_flow

- **Route**: `GET /v1/hyperliquid/orders/{symbol}/flow`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hyperliquid_order_flow(symbol: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, cursor: str | None = None, limit: int | None = 1000, interval: Interval0XarchiveHip3BuilderPerpsOrdersApiOrStr | None = Interval0XarchiveHip3BuilderPerpsOrdersApi._1M, granularity: GranularityOrStr | None = Granularity._1M, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `start` — query · `end` — query · `cursor` — query · `limit` — query · `interval` — query · `granularity` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `V1HyperliquidOrdersFlowResponse`
- **Returns (raw)**: `ApiResult[V1HyperliquidOrdersFlowResponse, GetHyperliquidOrderFlowErrorBody]`
- **Error**: `GetHyperliquidOrderFlowErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeInput` | `xarchive0/models/unions/time_input.py` |
| `TimeInputDict` | `xarchive0/models/unions/time_input.py` |
| `Interval0XarchiveHip3BuilderPerpsOrdersApiOrStr` | `xarchive0/models/enums/interval0_xarchive_hip3_builder_perps_orders_api.py` |
| `GranularityOrStr` | `xarchive0/models/enums/granularity.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `V1HyperliquidOrdersFlowResponse` | `xarchive0/models/v1_hyperliquid_orders_flow_response.py` |
| `GetHyperliquidOrderFlowErrorBody` | `xarchive0/errors/get_hyperliquid_order_flow_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.hyperliquid_orders.get_hyperliquid_order_history

- **Route**: `GET /v1/hyperliquid/orders/{symbol}/history`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hyperliquid_order_history(symbol: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, cursor: str | None = None, limit: int | None = 1000, status: str | None = None, order_type: str | None = None, triggered: bool | None = None, user: str | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `start` — query · `end` — query · `cursor` — query · `limit` — query · `status` — query · `order_type` — query · `triggered` — query · `user` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `V1HyperliquidOrdersHistoryResponse`
- **Returns (raw)**: `ApiResult[V1HyperliquidOrdersHistoryResponse, GetHyperliquidOrderHistoryErrorBody]`
- **Error**: `GetHyperliquidOrderHistoryErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeInput` | `xarchive0/models/unions/time_input.py` |
| `TimeInputDict` | `xarchive0/models/unions/time_input.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `V1HyperliquidOrdersHistoryResponse` | `xarchive0/models/v1_hyperliquid_orders_history_response.py` |
| `GetHyperliquidOrderHistoryErrorBody` | `xarchive0/errors/get_hyperliquid_order_history_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.hyperliquid_orders.get_hyperliquid_tpsl

- **Route**: `GET /v1/hyperliquid/orders/{symbol}/tpsl`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hyperliquid_tpsl(symbol: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, cursor: str | None = None, limit: int | None = 1000, user: str | None = None, triggered: bool | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `start` — query · `end` — query · `cursor` — query · `limit` — query · `user` — query · `triggered` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `V1HyperliquidOrdersTpslResponse`
- **Returns (raw)**: `ApiResult[V1HyperliquidOrdersTpslResponse, GetHyperliquidTpslErrorBody]`
- **Error**: `GetHyperliquidTpslErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeInput` | `xarchive0/models/unions/time_input.py` |
| `TimeInputDict` | `xarchive0/models/unions/time_input.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `V1HyperliquidOrdersTpslResponse` | `xarchive0/models/v1_hyperliquid_orders_tpsl_response.py` |
| `GetHyperliquidTpslErrorBody` | `xarchive0/errors/get_hyperliquid_tpsl_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.hyperliquid_orders.get_hyperliquid_trigger_levels

- **Route**: `GET /v1/hyperliquid/orders/{symbol}/trigger-levels`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hyperliquid_trigger_levels(symbol: str, *, range_pct: float | None = 10.0, buckets: int | None = 50, side: SideBidOrStr | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `range_pct` — query · `buckets` — query · `side` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseTriggerLevels`
- **Returns (raw)**: `ApiResult[ApiResponseTriggerLevels, GetHyperliquidTriggerLevelsErrorBody]`
- **Error**: `GetHyperliquidTriggerLevelsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SideBidOrStr` | `xarchive0/models/enums/side_bid.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseTriggerLevels` | `xarchive0/models/api_response_trigger_levels.py` |
| `GetHyperliquidTriggerLevelsErrorBody` | `xarchive0/errors/get_hyperliquid_trigger_levels_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.hyperliquid_orders.get_hyperliquid_trigger_levels_history

- **Route**: `GET /v1/hyperliquid/orders/{symbol}/trigger-levels/history`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hyperliquid_trigger_levels_history(symbol: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, cursor: str | None = None, limit: int | None = 24, summary: bool | None = False, range_pct: float | None = 10.0, buckets: int | None = 50, side: SideBidOrStr | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `start` — query · `end` — query · `cursor` — query · `limit` — query · `summary` — query · `range_pct` — query · `buckets` — query · `side` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseTriggerLevelsHistory`
- **Returns (raw)**: `ApiResult[ApiResponseTriggerLevelsHistory, GetHyperliquidTriggerLevelsHistoryErrorBody]`
- **Error**: `GetHyperliquidTriggerLevelsHistoryErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeInput` | `xarchive0/models/unions/time_input.py` |
| `TimeInputDict` | `xarchive0/models/unions/time_input.py` |
| `SideBidOrStr` | `xarchive0/models/enums/side_bid.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseTriggerLevelsHistory` | `xarchive0/models/api_response_trigger_levels_history.py` |
| `GetHyperliquidTriggerLevelsHistoryErrorBody` | `xarchive0/errors/get_hyperliquid_trigger_levels_history_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.hyperliquid_orders.get_hyperliquid_twap

- **Route**: `GET /v1/hyperliquid/twap/{symbol}`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hyperliquid_twap(symbol: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, cursor: str | None = None, limit: int | None = 100, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `start` — query · `end` — query · `cursor` — query · `limit` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseTwapArray`
- **Returns (raw)**: `ApiResult[ApiResponseTwapArray, GetHyperliquidTwapErrorBody]`
- **Error**: `GetHyperliquidTwapErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeInput` | `xarchive0/models/unions/time_input.py` |
| `TimeInputDict` | `xarchive0/models/unions/time_input.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseTwapArray` | `xarchive0/models/api_response_twap_array.py` |
| `GetHyperliquidTwapErrorBody` | `xarchive0/errors/get_hyperliquid_twap_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.hyperliquid_orders.get_hyperliquid_user_twap

- **Route**: `GET /v1/hyperliquid/twap/user/{user}`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hyperliquid_user_twap(user: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, cursor: str | None = None, limit: int | None = 100, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `user`
- **Params**: `user` — path · `start` — query · `end` — query · `cursor` — query · `limit` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseTwapArray`
- **Returns (raw)**: `ApiResult[ApiResponseTwapArray, GetHyperliquidUserTwapErrorBody]`
- **Error**: `GetHyperliquidUserTwapErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeInput` | `xarchive0/models/unions/time_input.py` |
| `TimeInputDict` | `xarchive0/models/unions/time_input.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseTwapArray` | `xarchive0/models/api_response_twap_array.py` |
| `GetHyperliquidUserTwapErrorBody` | `xarchive0/errors/get_hyperliquid_user_twap_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

