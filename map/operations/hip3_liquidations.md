<!-- Generated file — do not edit; regenerated with the SDK. -->

# Hip3Liquidations — operations

Accessor: `client.hip3_liquidations` · Source: `xarchive0/apis/hip3_liquidations.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.hip3_liquidations.get_hip3_liquidation_levels

- **Route**: `GET /v1/hyperliquid/hip3/liquidations/{symbol}/levels`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hip3_liquidation_levels(symbol: str, *, range_pct: float | None = 10.0, buckets: int | None = 50, side: Side0XarchiveHip3LiquidationsApiOrStr | None = None, at: TimeInput | TimeInputDict | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `range_pct` — query · `buckets` — query · `side` — query · `at` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseLiquidationLevels`
- **Returns (raw)**: `ApiResult[ApiResponseLiquidationLevels, GetHip3LiquidationLevelsErrorBody]`
- **Error**: `GetHip3LiquidationLevelsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Side0XarchiveHip3LiquidationsApiOrStr` | `xarchive0/models/enums/side0_xarchive_hip3_liquidations_api.py` |
| `TimeInput` | `xarchive0/models/unions/time_input.py` |
| `TimeInputDict` | `xarchive0/models/unions/time_input.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseLiquidationLevels` | `xarchive0/models/api_response_liquidation_levels.py` |
| `GetHip3LiquidationLevelsErrorBody` | `xarchive0/errors/get_hip3_liquidation_levels_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.hip3_liquidations.get_hip3_liquidation_levels_history

- **Route**: `GET /v1/hyperliquid/hip3/liquidations/{symbol}/levels/history`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hip3_liquidation_levels_history(symbol: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, cursor: str | None = None, limit: int | None = 24, summary: bool | None = False, range_pct: float | None = 10.0, buckets: int | None = 50, side: Side0XarchiveHip3LiquidationsApiOrStr | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `start` — query · `end` — query · `cursor` — query · `limit` — query · `summary` — query · `range_pct` — query · `buckets` — query · `side` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseLiquidationLevelsHistory`
- **Returns (raw)**: `ApiResult[ApiResponseLiquidationLevelsHistory, GetHip3LiquidationLevelsHistoryErrorBody]`
- **Error**: `GetHip3LiquidationLevelsHistoryErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeInput` | `xarchive0/models/unions/time_input.py` |
| `TimeInputDict` | `xarchive0/models/unions/time_input.py` |
| `Side0XarchiveHip3LiquidationsApiOrStr` | `xarchive0/models/enums/side0_xarchive_hip3_liquidations_api.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseLiquidationLevelsHistory` | `xarchive0/models/api_response_liquidation_levels_history.py` |
| `GetHip3LiquidationLevelsHistoryErrorBody` | `xarchive0/errors/get_hip3_liquidation_levels_history_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

