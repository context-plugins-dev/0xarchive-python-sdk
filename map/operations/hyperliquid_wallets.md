<!-- Generated file — do not edit; regenerated with the SDK. -->

# HyperliquidWallets — operations

Accessor: `client.hyperliquid_wallets` · Source: `xarchive0/apis/hyperliquid_wallets.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.hyperliquid_wallets.classify_hyperliquid_wallets

- **Route**: `GET /v1/hyperliquid/wallets/classify`
- **Auth**: `api_key_auth`
- **Signature**: `def classify_hyperliquid_wallets(*, min_orders: int | None = 100, min_volume_usd: float | None = 0.0, sort: SortOrStr | None = Sort.TOTAL_ORDERS, order: OrderOrStr | None = Order.DESC, limit: int | None = 100, offset: int | None = 0, uses_twap: bool | None = None, uses_priority_gas: bool | None = None, min_cancel_rate: float | None = None, max_cancel_rate: float | None = None, date: Date | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `min_orders` — query · `min_volume_usd` — query · `sort` — query · `order` — query · `limit` — query · `offset` — query · `uses_twap` — query · `uses_priority_gas` — query · `min_cancel_rate` — query · `max_cancel_rate` — query · `date` — query
- **Returns (parsed)**: `ApiResponseWalletClassifyData`
- **Returns (raw)**: `ApiResult[ApiResponseWalletClassifyData, ClassifyHyperliquidWalletsErrorBody]`
- **Error**: `ClassifyHyperliquidWalletsErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SortOrStr` | `xarchive0/models/enums/sort.py` |
| `OrderOrStr` | `xarchive0/models/enums/order.py` |
| `ApiResponseWalletClassifyData` | `xarchive0/models/api_response_wallet_classify_data.py` |
| `ClassifyHyperliquidWalletsErrorBody` | `xarchive0/errors/classify_hyperliquid_wallets_error.py` |
| `Error` | `xarchive0/models/error.py` |

