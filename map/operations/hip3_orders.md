<!-- Generated file — do not edit; regenerated with the SDK. -->

# Hip3Orders — operations

Accessor: `client.hip3_orders` · Source: `xarchive0/apis/hip3_orders.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.hip3_orders.get_hip3_trigger_levels

- **Route**: `GET /v1/hyperliquid/hip3/orders/{symbol}/trigger-levels`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hip3_trigger_levels(symbol: str, *, range_pct: float | None = 10.0, buckets: int | None = 50, side: Side0XArchiveHip3LiquidationsApiOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `range_pct` — query · `buckets` — query · `side` — query
- **Returns (parsed)**: `ApiResponseTriggerLevels`
- **Returns (raw)**: `ApiResult[ApiResponseTriggerLevels, GetHip3TriggerLevelsErrorBody]`
- **Error**: `GetHip3TriggerLevelsErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Side0XArchiveHip3LiquidationsApiOrStr` | `xarchive0/models/enums/side0_x_archive_hip3_liquidations_api.py` |
| `ApiResponseTriggerLevels` | `xarchive0/models/api_response_trigger_levels.py` |
| `GetHip3TriggerLevelsErrorBody` | `xarchive0/errors/get_hip3_trigger_levels_error.py` |
| `Error` | `xarchive0/models/error.py` |

### client.hip3_orders.get_hip3_trigger_levels_history

- **Route**: `GET /v1/hyperliquid/hip3/orders/{symbol}/trigger-levels/history`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hip3_trigger_levels_history(symbol: str, *, start: int | None = None, end: int | None = None, cursor: str | None = None, limit: int | None = 24, summary: bool | None = False, range_pct: float | None = 10.0, buckets: int | None = 50, side: Side0XArchiveHip3LiquidationsApiOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `start` — query · `end` — query · `cursor` — query · `limit` — query · `summary` — query · `range_pct` — query · `buckets` — query · `side` — query
- **Returns (parsed)**: `ApiResponseTriggerLevelsHistory`
- **Returns (raw)**: `ApiResult[ApiResponseTriggerLevelsHistory, GetHip3TriggerLevelsHistoryErrorBody]`
- **Error**: `GetHip3TriggerLevelsHistoryErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Side0XArchiveHip3LiquidationsApiOrStr` | `xarchive0/models/enums/side0_x_archive_hip3_liquidations_api.py` |
| `ApiResponseTriggerLevelsHistory` | `xarchive0/models/api_response_trigger_levels_history.py` |
| `GetHip3TriggerLevelsHistoryErrorBody` | `xarchive0/errors/get_hip3_trigger_levels_history_error.py` |
| `Error` | `xarchive0/models/error.py` |

