<!-- Generated file — do not edit; regenerated with the SDK. -->

# Hip3BuilderPerpsPositions — operations

Accessor: `client.hip3_builder_perps_positions` · Source: `xarchive0/apis/hip3_builder_perps_positions.py` · 9 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.hip3_builder_perps_positions.get_hip3_all_positions

- **Route**: `GET /v1/hyperliquid/hip3/positions`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hip3_all_positions(*, hour: int | None = None, limit: int | None = 1000, cursor: str | None = None, format_: FormatOrStr | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `hour` — query · `limit` — query · `cursor` — query · `format_` — query `format` · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseMarketPositionArray`
- **Returns (raw)**: `ApiResult[ApiResponseMarketPositionArray, GetHip3AllPositionsErrorBody]`
- **Error**: `GetHip3AllPositionsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 409, 429, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `xarchive0/models/enums/format.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseMarketPositionArray` | `xarchive0/models/api_response_market_position_array.py` |
| `GetHip3AllPositionsErrorBody` | `xarchive0/errors/get_hip3_all_positions_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.hip3_builder_perps_positions.get_hip3_market_positions

- **Route**: `GET /v1/hyperliquid/hip3/positions/{symbol}`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hip3_market_positions(symbol: str, *, hour: int | None = None, side: Side0XarchiveHip3BuilderPerpsPositionsApiOrStr | None = None, min_value: float | None = None, limit: int | None = 100, cursor: str | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `hour` — query · `side` — query · `min_value` — query · `limit` — query · `cursor` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseMarketPositionArray`
- **Returns (raw)**: `ApiResult[ApiResponseMarketPositionArray, GetHip3MarketPositionsErrorBody]`
- **Error**: `GetHip3MarketPositionsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 409, 429, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Side0XarchiveHip3BuilderPerpsPositionsApiOrStr` | `xarchive0/models/enums/side0_xarchive_hip3_builder_perps_positions_api.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseMarketPositionArray` | `xarchive0/models/api_response_market_position_array.py` |
| `GetHip3MarketPositionsErrorBody` | `xarchive0/errors/get_hip3_market_positions_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.hip3_builder_perps_positions.get_hip3_market_positions_summary

- **Route**: `GET /v1/hyperliquid/hip3/positions/{symbol}/summary`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hip3_market_positions_summary(symbol: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, limit: int | None = 100, cursor: str | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `start` — query · `end` — query · `limit` — query · `cursor` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseMarketPositionsSummaryArray`
- **Returns (raw)**: `ApiResult[ApiResponseMarketPositionsSummaryArray, GetHip3MarketPositionsSummaryErrorBody]`
- **Error**: `GetHip3MarketPositionsSummaryErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 429, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeInput` | `xarchive0/models/unions/time_input.py` |
| `TimeInputDict` | `xarchive0/models/unions/time_input.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseMarketPositionsSummaryArray` | `xarchive0/models/api_response_market_positions_summary_array.py` |
| `GetHip3MarketPositionsSummaryErrorBody` | `xarchive0/errors/get_hip3_market_positions_summary_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.hip3_builder_perps_positions.get_hip3_wallet_account

- **Route**: `GET /v1/hyperliquid/hip3/wallets/{address}/account`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hip3_wallet_account(address: str, *, dex: str | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `address`
- **Params**: `address` — path · `dex` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseAccountSummaryArray`
- **Returns (raw)**: `ApiResult[ApiResponseAccountSummaryArray, GetHip3WalletAccountErrorBody]`
- **Error**: `GetHip3WalletAccountErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 429, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseAccountSummaryArray` | `xarchive0/models/api_response_account_summary_array.py` |
| `GetHip3WalletAccountErrorBody` | `xarchive0/errors/get_hip3_wallet_account_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.hip3_builder_perps_positions.get_hip3_wallet_account_history

- **Route**: `GET /v1/hyperliquid/hip3/wallets/{address}/account/history`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hip3_wallet_account_history(address: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, dex: str | None = None, limit: int | None = 500, cursor: str | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `address`
- **Params**: `address` — path · `start` — query · `end` — query · `dex` — query · `limit` — query · `cursor` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseAccountSummaryArray`
- **Returns (raw)**: `ApiResult[ApiResponseAccountSummaryArray, GetHip3WalletAccountHistoryErrorBody]`
- **Error**: `GetHip3WalletAccountHistoryErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 429, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeInput` | `xarchive0/models/unions/time_input.py` |
| `TimeInputDict` | `xarchive0/models/unions/time_input.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseAccountSummaryArray` | `xarchive0/models/api_response_account_summary_array.py` |
| `GetHip3WalletAccountHistoryErrorBody` | `xarchive0/errors/get_hip3_wallet_account_history_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.hip3_builder_perps_positions.get_hip3_wallet_funding

- **Route**: `GET /v1/hyperliquid/hip3/wallets/{address}/funding`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hip3_wallet_funding(address: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, symbol: str | None = None, dex: str | None = None, limit: int | None = 500, cursor: str | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `address`
- **Params**: `address` — path · `start` — query · `end` — query · `symbol` — query · `dex` — query · `limit` — query · `cursor` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseFundingPaymentArray`
- **Returns (raw)**: `ApiResult[ApiResponseFundingPaymentArray, GetHip3WalletFundingErrorBody]`
- **Error**: `GetHip3WalletFundingErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 429, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeInput` | `xarchive0/models/unions/time_input.py` |
| `TimeInputDict` | `xarchive0/models/unions/time_input.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseFundingPaymentArray` | `xarchive0/models/api_response_funding_payment_array.py` |
| `GetHip3WalletFundingErrorBody` | `xarchive0/errors/get_hip3_wallet_funding_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.hip3_builder_perps_positions.get_hip3_wallet_position_changes

- **Route**: `GET /v1/hyperliquid/hip3/wallets/{address}/positions/changes`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hip3_wallet_position_changes(address: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, symbol: str | None = None, dex: str | None = None, limit: int | None = 500, cursor: str | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `address`
- **Params**: `address` — path · `start` — query · `end` — query · `symbol` — query · `dex` — query · `limit` — query · `cursor` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponsePositionChangeArray`
- **Returns (raw)**: `ApiResult[ApiResponsePositionChangeArray, GetHip3WalletPositionChangesErrorBody]`
- **Error**: `GetHip3WalletPositionChangesErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 429, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeInput` | `xarchive0/models/unions/time_input.py` |
| `TimeInputDict` | `xarchive0/models/unions/time_input.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponsePositionChangeArray` | `xarchive0/models/api_response_position_change_array.py` |
| `GetHip3WalletPositionChangesErrorBody` | `xarchive0/errors/get_hip3_wallet_position_changes_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.hip3_builder_perps_positions.get_hip3_wallet_positions

- **Route**: `GET /v1/hyperliquid/hip3/wallets/{address}/positions`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hip3_wallet_positions(address: str, *, timestamp: TimeInput | TimeInputDict | None = None, symbol: str | None = None, dex: str | None = None, limit: int | None = 500, cursor: str | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `address`
- **Params**: `address` — path · `timestamp` — query · `symbol` — query · `dex` — query · `limit` — query · `cursor` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseWalletPositions`
- **Returns (raw)**: `ApiResult[ApiResponseWalletPositions, GetHip3WalletPositionsErrorBody]`
- **Error**: `GetHip3WalletPositionsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 429, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeInput` | `xarchive0/models/unions/time_input.py` |
| `TimeInputDict` | `xarchive0/models/unions/time_input.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseWalletPositions` | `xarchive0/models/api_response_wallet_positions.py` |
| `GetHip3WalletPositionsErrorBody` | `xarchive0/errors/get_hip3_wallet_positions_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.hip3_builder_perps_positions.get_hip3_wallet_positions_history

- **Route**: `GET /v1/hyperliquid/hip3/wallets/{address}/positions/history`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hip3_wallet_positions_history(address: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, symbol: str | None = None, dex: str | None = None, limit: int | None = 500, cursor: str | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `address`
- **Params**: `address` — path · `start` — query · `end` — query · `symbol` — query · `dex` — query · `limit` — query · `cursor` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponsePositionArray`
- **Returns (raw)**: `ApiResult[ApiResponsePositionArray, GetHip3WalletPositionsHistoryErrorBody]`
- **Error**: `GetHip3WalletPositionsHistoryErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 429, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeInput` | `xarchive0/models/unions/time_input.py` |
| `TimeInputDict` | `xarchive0/models/unions/time_input.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponsePositionArray` | `xarchive0/models/api_response_position_array.py` |
| `GetHip3WalletPositionsHistoryErrorBody` | `xarchive0/errors/get_hip3_wallet_positions_history_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

