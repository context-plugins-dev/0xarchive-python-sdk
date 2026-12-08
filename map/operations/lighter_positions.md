<!-- Generated file — do not edit; regenerated with the SDK. -->

# LighterPositions — operations

Accessor: `client.lighter_positions` · Source: `xarchive0/apis/lighter_positions.py` · 9 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.lighter_positions.get_lighter_account_position_changes

- **Route**: `GET /v1/lighter/accounts/{account_index}/positions/changes`
- **Auth**: `api_key_auth`
- **Signature**: `def get_lighter_account_position_changes(account_index: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, symbol: str | None = None, limit: int | None = 500, cursor: str | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_index`
- **Params**: `account_index` — path · `start` — query · `end` — query · `symbol` — query · `limit` — query · `cursor` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponsePositionChangeArray`
- **Returns (raw)**: `ApiResult[ApiResponsePositionChangeArray, GetLighterAccountPositionChangesErrorBody]`
- **Error**: `GetLighterAccountPositionChangesErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 429, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeInput` | `xarchive0/models/unions/time_input.py` |
| `TimeInputDict` | `xarchive0/models/unions/time_input.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponsePositionChangeArray` | `xarchive0/models/api_response_position_change_array.py` |
| `GetLighterAccountPositionChangesErrorBody` | `xarchive0/errors/get_lighter_account_position_changes_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.lighter_positions.get_lighter_account_positions

- **Route**: `GET /v1/lighter/accounts/{account_index}/positions`
- **Auth**: `api_key_auth`
- **Signature**: `def get_lighter_account_positions(account_index: str, *, timestamp: TimeInput | TimeInputDict | None = None, symbol: str | None = None, limit: int | None = 500, cursor: str | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_index`
- **Params**: `account_index` — path · `timestamp` — query · `symbol` — query · `limit` — query · `cursor` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseWalletPositions`
- **Returns (raw)**: `ApiResult[ApiResponseWalletPositions, GetLighterAccountPositionsErrorBody]`
- **Error**: `GetLighterAccountPositionsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 429, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeInput` | `xarchive0/models/unions/time_input.py` |
| `TimeInputDict` | `xarchive0/models/unions/time_input.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseWalletPositions` | `xarchive0/models/api_response_wallet_positions.py` |
| `GetLighterAccountPositionsErrorBody` | `xarchive0/errors/get_lighter_account_positions_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.lighter_positions.get_lighter_account_positions_history

- **Route**: `GET /v1/lighter/accounts/{account_index}/positions/history`
- **Auth**: `api_key_auth`
- **Signature**: `def get_lighter_account_positions_history(account_index: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, symbol: str | None = None, limit: int | None = 500, cursor: str | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_index`
- **Params**: `account_index` — path · `start` — query · `end` — query · `symbol` — query · `limit` — query · `cursor` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponsePositionArray`
- **Returns (raw)**: `ApiResult[ApiResponsePositionArray, GetLighterAccountPositionsHistoryErrorBody]`
- **Error**: `GetLighterAccountPositionsHistoryErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 429, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeInput` | `xarchive0/models/unions/time_input.py` |
| `TimeInputDict` | `xarchive0/models/unions/time_input.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponsePositionArray` | `xarchive0/models/api_response_position_array.py` |
| `GetLighterAccountPositionsHistoryErrorBody` | `xarchive0/errors/get_lighter_account_positions_history_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.lighter_positions.get_lighter_account_summary

- **Route**: `GET /v1/lighter/accounts/{account_index}/account`
- **Auth**: `api_key_auth`
- **Signature**: `def get_lighter_account_summary(account_index: str, *, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_index`
- **Params**: `account_index` — path · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseAccountSummaryArray`
- **Returns (raw)**: `ApiResult[ApiResponseAccountSummaryArray, GetLighterAccountSummaryErrorBody]`
- **Error**: `GetLighterAccountSummaryErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 429, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseAccountSummaryArray` | `xarchive0/models/api_response_account_summary_array.py` |
| `GetLighterAccountSummaryErrorBody` | `xarchive0/errors/get_lighter_account_summary_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.lighter_positions.get_lighter_account_summary_history

- **Route**: `GET /v1/lighter/accounts/{account_index}/account/history`
- **Auth**: `api_key_auth`
- **Signature**: `def get_lighter_account_summary_history(account_index: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, limit: int | None = 500, cursor: str | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_index`
- **Params**: `account_index` — path · `start` — query · `end` — query · `limit` — query · `cursor` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseAccountSummaryArray`
- **Returns (raw)**: `ApiResult[ApiResponseAccountSummaryArray, GetLighterAccountSummaryHistoryErrorBody]`
- **Error**: `GetLighterAccountSummaryHistoryErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 429, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeInput` | `xarchive0/models/unions/time_input.py` |
| `TimeInputDict` | `xarchive0/models/unions/time_input.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseAccountSummaryArray` | `xarchive0/models/api_response_account_summary_array.py` |
| `GetLighterAccountSummaryHistoryErrorBody` | `xarchive0/errors/get_lighter_account_summary_history_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.lighter_positions.get_lighter_accounts_by_l1

- **Route**: `GET /v1/lighter/accounts`
- **Auth**: `api_key_auth`
- **Signature**: `def get_lighter_accounts_by_l1(l1_address: str, *, limit: int | None = 500, cursor: str | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `l1_address`
- **Params**: `l1_address` — query · `limit` — query · `cursor` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseLighterL1Accounts`
- **Returns (raw)**: `ApiResult[ApiResponseLighterL1Accounts, GetLighterAccountsByL1ErrorBody]`
- **Error**: `GetLighterAccountsByL1ErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 429, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseLighterL1Accounts` | `xarchive0/models/api_response_lighter_l1_accounts.py` |
| `GetLighterAccountsByL1ErrorBody` | `xarchive0/errors/get_lighter_accounts_by_l1_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.lighter_positions.get_lighter_all_positions

- **Route**: `GET /v1/lighter/positions`
- **Auth**: `api_key_auth`
- **Signature**: `def get_lighter_all_positions(*, hour: int | None = None, include_system: bool | None = False, limit: int | None = 1000, cursor: str | None = None, format_: FormatOrStr | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `hour` — query · `include_system` — query · `limit` — query · `cursor` — query · `format_` — query `format` · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseMarketPositionArray`
- **Returns (raw)**: `ApiResult[ApiResponseMarketPositionArray, GetLighterAllPositionsErrorBody]`
- **Error**: `GetLighterAllPositionsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 409, 429, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `xarchive0/models/enums/format.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseMarketPositionArray` | `xarchive0/models/api_response_market_position_array.py` |
| `GetLighterAllPositionsErrorBody` | `xarchive0/errors/get_lighter_all_positions_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.lighter_positions.get_lighter_market_positions

- **Route**: `GET /v1/lighter/positions/{symbol}`
- **Auth**: `api_key_auth`
- **Signature**: `def get_lighter_market_positions(symbol: str, *, hour: int | None = None, side: Side0XarchiveHip3BuilderPerpsPositionsApiOrStr | None = None, min_value: float | None = None, include_system: bool | None = False, limit: int | None = 100, cursor: str | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `hour` — query · `side` — query · `min_value` — query · `include_system` — query · `limit` — query · `cursor` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseMarketPositionArray`
- **Returns (raw)**: `ApiResult[ApiResponseMarketPositionArray, GetLighterMarketPositionsErrorBody]`
- **Error**: `GetLighterMarketPositionsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 409, 429, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Side0XarchiveHip3BuilderPerpsPositionsApiOrStr` | `xarchive0/models/enums/side0_xarchive_hip3_builder_perps_positions_api.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseMarketPositionArray` | `xarchive0/models/api_response_market_position_array.py` |
| `GetLighterMarketPositionsErrorBody` | `xarchive0/errors/get_lighter_market_positions_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.lighter_positions.get_lighter_market_positions_summary

- **Route**: `GET /v1/lighter/positions/{symbol}/summary`
- **Auth**: `api_key_auth`
- **Signature**: `def get_lighter_market_positions_summary(symbol: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, include_system: bool | None = False, limit: int | None = 100, cursor: str | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `start` — query · `end` — query · `include_system` — query · `limit` — query · `cursor` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseMarketPositionsSummaryArray`
- **Returns (raw)**: `ApiResult[ApiResponseMarketPositionsSummaryArray, GetLighterMarketPositionsSummaryErrorBody]`
- **Error**: `GetLighterMarketPositionsSummaryErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 429, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeInput` | `xarchive0/models/unions/time_input.py` |
| `TimeInputDict` | `xarchive0/models/unions/time_input.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseMarketPositionsSummaryArray` | `xarchive0/models/api_response_market_positions_summary_array.py` |
| `GetLighterMarketPositionsSummaryErrorBody` | `xarchive0/errors/get_lighter_market_positions_summary_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

