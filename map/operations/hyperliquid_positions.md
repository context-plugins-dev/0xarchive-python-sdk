<!-- Generated file — do not edit; regenerated with the SDK. -->

# HyperliquidPositions — operations

Accessor: `client.hyperliquid_positions` · Source: `xarchive0/apis/hyperliquid_positions.py` · 9 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.hyperliquid_positions.get_hyperliquid_all_positions

- **Route**: `GET /v1/hyperliquid/positions`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hyperliquid_all_positions(*, hour: int | None = None, limit: int | None = 1000, cursor: str | None = None, format_: FormatOrStr | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `hour` — query · `limit` — query · `cursor` — query · `format_` — query `format` · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseMarketPositionArray`
- **Returns (raw)**: `ApiResult[ApiResponseMarketPositionArray, GetHyperliquidAllPositionsErrorBody]`
- **Error**: `GetHyperliquidAllPositionsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 409, 429, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `xarchive0/models/enums/format.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseMarketPositionArray` | `xarchive0/models/api_response_market_position_array.py` |
| `GetHyperliquidAllPositionsErrorBody` | `xarchive0/errors/get_hyperliquid_all_positions_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.hyperliquid_positions.get_hyperliquid_market_positions

- **Route**: `GET /v1/hyperliquid/positions/{symbol}`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hyperliquid_market_positions(symbol: str, *, hour: int | None = None, side: Side0XarchiveHip3BuilderPerpsPositionsApiOrStr | None = None, min_value: float | None = None, limit: int | None = 100, cursor: str | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `hour` — query · `side` — query · `min_value` — query · `limit` — query · `cursor` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseMarketPositionArray`
- **Returns (raw)**: `ApiResult[ApiResponseMarketPositionArray, GetHyperliquidMarketPositionsErrorBody]`
- **Error**: `GetHyperliquidMarketPositionsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 409, 429, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Side0XarchiveHip3BuilderPerpsPositionsApiOrStr` | `xarchive0/models/enums/side0_xarchive_hip3_builder_perps_positions_api.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseMarketPositionArray` | `xarchive0/models/api_response_market_position_array.py` |
| `GetHyperliquidMarketPositionsErrorBody` | `xarchive0/errors/get_hyperliquid_market_positions_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.hyperliquid_positions.get_hyperliquid_market_positions_summary

- **Route**: `GET /v1/hyperliquid/positions/{symbol}/summary`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hyperliquid_market_positions_summary(symbol: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, limit: int | None = 100, cursor: str | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `symbol`
- **Params**: `symbol` — path · `start` — query · `end` — query · `limit` — query · `cursor` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseMarketPositionsSummaryArray`
- **Returns (raw)**: `ApiResult[ApiResponseMarketPositionsSummaryArray, GetHyperliquidMarketPositionsSummaryErrorBody]`
- **Error**: `GetHyperliquidMarketPositionsSummaryErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 429, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeInput` | `xarchive0/models/unions/time_input.py` |
| `TimeInputDict` | `xarchive0/models/unions/time_input.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseMarketPositionsSummaryArray` | `xarchive0/models/api_response_market_positions_summary_array.py` |
| `GetHyperliquidMarketPositionsSummaryErrorBody` | `xarchive0/errors/get_hyperliquid_market_positions_summary_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.hyperliquid_positions.get_hyperliquid_wallet_account

- **Route**: `GET /v1/hyperliquid/wallets/{address}/account`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hyperliquid_wallet_account(address: str, *, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `address`
- **Params**: `address` — path · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseAccountSummaryArray`
- **Returns (raw)**: `ApiResult[ApiResponseAccountSummaryArray, GetHyperliquidWalletAccountErrorBody]`
- **Error**: `GetHyperliquidWalletAccountErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 429, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseAccountSummaryArray` | `xarchive0/models/api_response_account_summary_array.py` |
| `GetHyperliquidWalletAccountErrorBody` | `xarchive0/errors/get_hyperliquid_wallet_account_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.hyperliquid_positions.get_hyperliquid_wallet_account_history

- **Route**: `GET /v1/hyperliquid/wallets/{address}/account/history`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hyperliquid_wallet_account_history(address: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, limit: int | None = 500, cursor: str | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `address`
- **Params**: `address` — path · `start` — query · `end` — query · `limit` — query · `cursor` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseAccountSummaryArray`
- **Returns (raw)**: `ApiResult[ApiResponseAccountSummaryArray, GetHyperliquidWalletAccountHistoryErrorBody]`
- **Error**: `GetHyperliquidWalletAccountHistoryErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 429, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeInput` | `xarchive0/models/unions/time_input.py` |
| `TimeInputDict` | `xarchive0/models/unions/time_input.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseAccountSummaryArray` | `xarchive0/models/api_response_account_summary_array.py` |
| `GetHyperliquidWalletAccountHistoryErrorBody` | `xarchive0/errors/get_hyperliquid_wallet_account_history_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.hyperliquid_positions.get_hyperliquid_wallet_funding

- **Route**: `GET /v1/hyperliquid/wallets/{address}/funding`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hyperliquid_wallet_funding(address: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, symbol: str | None = None, limit: int | None = 500, cursor: str | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `address`
- **Params**: `address` — path · `start` — query · `end` — query · `symbol` — query · `limit` — query · `cursor` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseFundingPaymentArray`
- **Returns (raw)**: `ApiResult[ApiResponseFundingPaymentArray, GetHyperliquidWalletFundingErrorBody]`
- **Error**: `GetHyperliquidWalletFundingErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 429, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeInput` | `xarchive0/models/unions/time_input.py` |
| `TimeInputDict` | `xarchive0/models/unions/time_input.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseFundingPaymentArray` | `xarchive0/models/api_response_funding_payment_array.py` |
| `GetHyperliquidWalletFundingErrorBody` | `xarchive0/errors/get_hyperliquid_wallet_funding_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.hyperliquid_positions.get_hyperliquid_wallet_position_changes

- **Route**: `GET /v1/hyperliquid/wallets/{address}/positions/changes`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hyperliquid_wallet_position_changes(address: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, symbol: str | None = None, limit: int | None = 500, cursor: str | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `address`
- **Params**: `address` — path · `start` — query · `end` — query · `symbol` — query · `limit` — query · `cursor` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponsePositionChangeArray`
- **Returns (raw)**: `ApiResult[ApiResponsePositionChangeArray, GetHyperliquidWalletPositionChangesErrorBody]`
- **Error**: `GetHyperliquidWalletPositionChangesErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 429, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeInput` | `xarchive0/models/unions/time_input.py` |
| `TimeInputDict` | `xarchive0/models/unions/time_input.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponsePositionChangeArray` | `xarchive0/models/api_response_position_change_array.py` |
| `GetHyperliquidWalletPositionChangesErrorBody` | `xarchive0/errors/get_hyperliquid_wallet_position_changes_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.hyperliquid_positions.get_hyperliquid_wallet_positions

- **Route**: `GET /v1/hyperliquid/wallets/{address}/positions`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hyperliquid_wallet_positions(address: str, *, timestamp: TimeInput | TimeInputDict | None = None, symbol: str | None = None, limit: int | None = 500, cursor: str | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `address`
- **Params**: `address` — path · `timestamp` — query · `symbol` — query · `limit` — query · `cursor` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseWalletPositions`
- **Returns (raw)**: `ApiResult[ApiResponseWalletPositions, GetHyperliquidWalletPositionsErrorBody]`
- **Error**: `GetHyperliquidWalletPositionsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 429, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeInput` | `xarchive0/models/unions/time_input.py` |
| `TimeInputDict` | `xarchive0/models/unions/time_input.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseWalletPositions` | `xarchive0/models/api_response_wallet_positions.py` |
| `GetHyperliquidWalletPositionsErrorBody` | `xarchive0/errors/get_hyperliquid_wallet_positions_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.hyperliquid_positions.get_hyperliquid_wallet_positions_history

- **Route**: `GET /v1/hyperliquid/wallets/{address}/positions/history`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hyperliquid_wallet_positions_history(address: str, *, start: TimeInput | TimeInputDict | None = None, end: TimeInput | TimeInputDict | None = None, symbol: str | None = None, limit: int | None = 500, cursor: str | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `address`
- **Params**: `address` — path · `start` — query · `end` — query · `symbol` — query · `limit` — query · `cursor` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponsePositionArray`
- **Returns (raw)**: `ApiResult[ApiResponsePositionArray, GetHyperliquidWalletPositionsHistoryErrorBody]`
- **Error**: `GetHyperliquidWalletPositionsHistoryErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 429, 503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TimeInput` | `xarchive0/models/unions/time_input.py` |
| `TimeInputDict` | `xarchive0/models/unions/time_input.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponsePositionArray` | `xarchive0/models/api_response_position_array.py` |
| `GetHyperliquidWalletPositionsHistoryErrorBody` | `xarchive0/errors/get_hyperliquid_wallet_positions_history_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

