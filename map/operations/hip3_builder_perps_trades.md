<!-- Generated file — do not edit; regenerated with the SDK. -->

# Hip3BuilderPerpsTrades — operations

Accessor: `client.hip3_builder_perps_trades` · Source: `xarchive0/apis/hip3_builder_perps_trades.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.hip3_builder_perps_trades.get_hip3_recent_trades

- **Route**: `GET /v1/hyperliquid/hip3/trades/{symbol}/recent`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hip3_recent_trades(symbol: str, *, limit: int | None = 100, side: SideBuyOrStr | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `limit` — query · `side` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseTradeArray`
- **Returns (raw)**: `ApiResult[ApiResponseTradeArray, GetHip3RecentTradesErrorBody]`
- **Error**: `GetHip3RecentTradesErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SideBuyOrStr` | `xarchive0/models/enums/side_buy.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseTradeArray` | `xarchive0/models/api_response_trade_array.py` |
| `GetHip3RecentTradesErrorBody` | `xarchive0/errors/get_hip3_recent_trades_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.hip3_builder_perps_trades.get_hip3_trades

- **Route**: `GET /v1/hyperliquid/hip3/trades/{symbol}`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hip3_trades(symbol: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, side: SideBuyOrStr | None = None, cursor: str | None = None, limit: int | None = 100, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `start` — query · `end` — query · `side` — query · `cursor` — query · `limit` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseTradeArray`
- **Returns (raw)**: `ApiResult[ApiResponseTradeArray, GetHip3TradesErrorBody]`
- **Error**: `GetHip3TradesErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeInput` | `xarchive0/models/unions/time_input.py` |
| `TimeInputDict` | `xarchive0/models/unions/time_input.py` |
| `SideBuyOrStr` | `xarchive0/models/enums/side_buy.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseTradeArray` | `xarchive0/models/api_response_trade_array.py` |
| `GetHip3TradesErrorBody` | `xarchive0/errors/get_hip3_trades_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

