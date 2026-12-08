<!-- Generated file — do not edit; regenerated with the SDK. -->

# Hip3BuilderPerpsWallets — operations

Accessor: `client.hip3_builder_perps_wallets` · Source: `xarchive0/apis/hip3_builder_perps_wallets.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.hip3_builder_perps_wallets.classify_hip3_wallets

- **Route**: `GET /v1/hyperliquid/hip3/wallets/classify`
- **Auth**: `api_key_auth`
- **Signature**: `def classify_hip3_wallets(*, min_orders: int | None = 100, min_volume_usd: float | None = 0.0, sort: SortOrStr | None = Sort.TOTAL_ORDERS, order: OrderOrStr | None = Order.DESC, limit: int | None = 100, offset: int | None = 0, uses_twap: bool | None = None, uses_priority_gas: bool | None = None, min_cancel_rate: float | None = None, max_cancel_rate: float | None = None, date: Date | None = None, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `min_orders` — query · `min_volume_usd` — query · `sort` — query · `order` — query · `limit` — query · `offset` — query · `uses_twap` — query · `uses_priority_gas` — query · `min_cancel_rate` — query · `max_cancel_rate` — query · `date` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseWalletClassifyData`
- **Returns (raw)**: `ApiResult[ApiResponseWalletClassifyData, ClassifyHip3WalletsErrorBody]`
- **Error**: `ClassifyHip3WalletsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SortOrStr` | `xarchive0/models/enums/sort.py` |
| `OrderOrStr` | `xarchive0/models/enums/order.py` |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseWalletClassifyData` | `xarchive0/models/api_response_wallet_classify_data.py` |
| `ClassifyHip3WalletsErrorBody` | `xarchive0/errors/classify_hip3_wallets_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

### client.hip3_builder_perps_wallets.get_hip3_wallet_profile

- **Route**: `GET /v1/hyperliquid/hip3/wallets/{address}/profile`
- **Auth**: `api_key_auth`
- **Signature**: `def get_hip3_wallet_profile(address: str, *, coin: str | None = None, hours: int | None = 24, x_archive_version0: XArchiveVersion0OrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `address`
- **Params**: `address` — path · `coin` — query · `hours` — query · `x_archive_version0` — header `0xArchive-Version`
- **Returns (parsed)**: `ApiResponseWalletProfile`
- **Returns (raw)**: `ApiResult[ApiResponseWalletProfile, GetHip3WalletProfileErrorBody]`
- **Error**: `GetHip3WalletProfileErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [400, 401, 403, 404, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `XArchiveVersion0OrStr` | `xarchive0/models/enums/x_archive_version0.py` |
| `ApiResponseWalletProfile` | `xarchive0/models/api_response_wallet_profile.py` |
| `GetHip3WalletProfileErrorBody` | `xarchive0/errors/get_hip3_wallet_profile_error.py` |
| `ErrorResponse` | `xarchive0/models/error_response.py` |

