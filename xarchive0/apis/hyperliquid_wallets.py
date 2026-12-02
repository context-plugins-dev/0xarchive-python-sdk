from __future__ import annotations

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    Date,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_decoder,
    param,
    unwrap,
)
from ..errors.classify_hyperliquid_wallets_error import (
    ClassifyHyperliquidWalletsErrorBody,
    classify_hyperliquid_wallets_error_mapper,
)
from ..models.api_response_wallet_classify_data import ApiResponseWalletClassifyData
from ..models.enums.order import Order, OrderOrStr
from ..models.enums.sort import Sort, SortOrStr
from ..server.server import Server


class HyperliquidWallets:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = HyperliquidWalletsWithRawResponse(client, server, auth)

    def classify_hyperliquid_wallets(
        self,
        *,
        min_orders: int | None = 100,
        min_volume_usd: float | None = 0.0,
        sort: SortOrStr | None = Sort.TOTAL_ORDERS,
        order: OrderOrStr | None = Order.DESC,
        limit: int | None = 100,
        offset: int | None = 0,
        uses_twap: bool | None = None,
        uses_priority_gas: bool | None = None,
        min_cancel_rate: float | None = None,
        max_cancel_rate: float | None = None,
        date: Date | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResponseWalletClassifyData:
        """Return precomputed daily behavioral metrics for active Hyperliquid wallets with filtering, sorting, and
        pagination. Explicit endpoint cost is 10 credits per request, with row-based metering applied to returned wallet
        count where enabled.

        Args:
            min_orders: Minimum order count. Default 100.
            min_volume_usd: Minimum fill volume in USD.
            sort: Metric to sort by.
            order: Sort order.
            limit: Maximum wallets to return (default: 100, max: 1000).
            offset: Pagination offset. Capped at 100000.
            uses_twap: Filter wallets by TWAP usage.
            uses_priority_gas: Filter wallets by priority-gas usage.
            min_cancel_rate: Minimum cancel rate, from 0.0 to 1.0.
            max_cancel_rate: Maximum cancel rate, from 0.0 to 1.0.
            date: Daily snapshot date (YYYY-MM-DD). Defaults to yesterday.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Wallet classification results

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.classify_hyperliquid_wallets(
                min_orders=min_orders,
                min_volume_usd=min_volume_usd,
                sort=sort,
                order=order,
                limit=limit,
                offset=offset,
                uses_twap=uses_twap,
                uses_priority_gas=uses_priority_gas,
                min_cancel_rate=min_cancel_rate,
                max_cancel_rate=max_cancel_rate,
                date=date,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> HyperliquidWalletsWithRawResponse:
        return self._with_raw_response


class AsyncHyperliquidWallets:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncHyperliquidWalletsWithRawResponse(client, server, auth)

    async def classify_hyperliquid_wallets(
        self,
        *,
        min_orders: int | None = 100,
        min_volume_usd: float | None = 0.0,
        sort: SortOrStr | None = Sort.TOTAL_ORDERS,
        order: OrderOrStr | None = Order.DESC,
        limit: int | None = 100,
        offset: int | None = 0,
        uses_twap: bool | None = None,
        uses_priority_gas: bool | None = None,
        min_cancel_rate: float | None = None,
        max_cancel_rate: float | None = None,
        date: Date | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResponseWalletClassifyData:
        """Return precomputed daily behavioral metrics for active Hyperliquid wallets with filtering, sorting, and
        pagination. Explicit endpoint cost is 10 credits per request, with row-based metering applied to returned wallet
        count where enabled.

        Args:
            min_orders: Minimum order count. Default 100.
            min_volume_usd: Minimum fill volume in USD.
            sort: Metric to sort by.
            order: Sort order.
            limit: Maximum wallets to return (default: 100, max: 1000).
            offset: Pagination offset. Capped at 100000.
            uses_twap: Filter wallets by TWAP usage.
            uses_priority_gas: Filter wallets by priority-gas usage.
            min_cancel_rate: Minimum cancel rate, from 0.0 to 1.0.
            max_cancel_rate: Maximum cancel rate, from 0.0 to 1.0.
            date: Daily snapshot date (YYYY-MM-DD). Defaults to yesterday.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Wallet classification results

        Raises:
            ApiError: Invalid request Authentication required Rate limit exceeded ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.classify_hyperliquid_wallets(
                min_orders=min_orders,
                min_volume_usd=min_volume_usd,
                sort=sort,
                order=order,
                limit=limit,
                offset=offset,
                uses_twap=uses_twap,
                uses_priority_gas=uses_priority_gas,
                min_cancel_rate=min_cancel_rate,
                max_cancel_rate=max_cancel_rate,
                date=date,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncHyperliquidWalletsWithRawResponse:
        return self._with_raw_response


class HyperliquidWalletsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def classify_hyperliquid_wallets(
        self,
        *,
        min_orders: int | None = 100,
        min_volume_usd: float | None = 0.0,
        sort: SortOrStr | None = Sort.TOTAL_ORDERS,
        order: OrderOrStr | None = Order.DESC,
        limit: int | None = 100,
        offset: int | None = 0,
        uses_twap: bool | None = None,
        uses_priority_gas: bool | None = None,
        min_cancel_rate: float | None = None,
        max_cancel_rate: float | None = None,
        date: Date | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseWalletClassifyData, ClassifyHyperliquidWalletsErrorBody]:
        """Return precomputed daily behavioral metrics for active Hyperliquid wallets with filtering, sorting, and
        pagination. Explicit endpoint cost is 10 credits per request, with row-based metering applied to returned wallet
        count where enabled.

        Args:
            min_orders: Minimum order count. Default 100.
            min_volume_usd: Minimum fill volume in USD.
            sort: Metric to sort by.
            order: Sort order.
            limit: Maximum wallets to return (default: 100, max: 1000).
            offset: Pagination offset. Capped at 100000.
            uses_twap: Filter wallets by TWAP usage.
            uses_priority_gas: Filter wallets by priority-gas usage.
            min_cancel_rate: Minimum cancel rate, from 0.0 to 1.0.
            max_cancel_rate: Maximum cancel rate, from 0.0 to 1.0.
            date: Daily snapshot date (YYYY-MM-DD). Defaults to yesterday.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/wallets/classify"),
            query_params=[
                param[int | None]("min_orders", min_orders),
                param[float | None]("min_volume_usd", min_volume_usd),
                param[SortOrStr | None]("sort", sort),
                param[OrderOrStr | None]("order", order),
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
                param[bool | None]("uses_twap", uses_twap),
                param[bool | None]("uses_priority_gas", uses_priority_gas),
                param[float | None]("min_cancel_rate", min_cancel_rate),
                param[float | None]("max_cancel_rate", max_cancel_rate),
                param[Date | None]("date", date),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ApiResponseWalletClassifyData],
            error_mapper=classify_hyperliquid_wallets_error_mapper,
            request_options=request_options,
        )


class AsyncHyperliquidWalletsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def classify_hyperliquid_wallets(
        self,
        *,
        min_orders: int | None = 100,
        min_volume_usd: float | None = 0.0,
        sort: SortOrStr | None = Sort.TOTAL_ORDERS,
        order: OrderOrStr | None = Order.DESC,
        limit: int | None = 100,
        offset: int | None = 0,
        uses_twap: bool | None = None,
        uses_priority_gas: bool | None = None,
        min_cancel_rate: float | None = None,
        max_cancel_rate: float | None = None,
        date: Date | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ApiResponseWalletClassifyData, ClassifyHyperliquidWalletsErrorBody]:
        """Return precomputed daily behavioral metrics for active Hyperliquid wallets with filtering, sorting, and
        pagination. Explicit endpoint cost is 10 credits per request, with row-based metering applied to returned wallet
        count where enabled.

        Args:
            min_orders: Minimum order count. Default 100.
            min_volume_usd: Minimum fill volume in USD.
            sort: Metric to sort by.
            order: Sort order.
            limit: Maximum wallets to return (default: 100, max: 1000).
            offset: Pagination offset. Capped at 100000.
            uses_twap: Filter wallets by TWAP usage.
            uses_priority_gas: Filter wallets by priority-gas usage.
            min_cancel_rate: Minimum cancel rate, from 0.0 to 1.0.
            max_cancel_rate: Maximum cancel rate, from 0.0 to 1.0.
            date: Daily snapshot date (YYYY-MM-DD). Defaults to yesterday.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/hyperliquid/wallets/classify"),
            query_params=[
                param[int | None]("min_orders", min_orders),
                param[float | None]("min_volume_usd", min_volume_usd),
                param[SortOrStr | None]("sort", sort),
                param[OrderOrStr | None]("order", order),
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
                param[bool | None]("uses_twap", uses_twap),
                param[bool | None]("uses_priority_gas", uses_priority_gas),
                param[float | None]("min_cancel_rate", min_cancel_rate),
                param[float | None]("max_cancel_rate", max_cancel_rate),
                param[Date | None]("date", date),
            ],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ApiResponseWalletClassifyData],
            error_mapper=classify_hyperliquid_wallets_error_mapper,
            request_options=request_options,
        )
