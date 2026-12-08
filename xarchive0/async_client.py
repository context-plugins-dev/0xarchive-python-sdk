from __future__ import annotations

import os
from collections.abc import Awaitable, Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.data_quality import AsyncDataQuality
from .apis.hip3_builder_perps_breadth import AsyncHip3BuilderPerpsBreadth
from .apis.hip3_builder_perps_candles import AsyncHip3BuilderPerpsCandles
from .apis.hip3_builder_perps_convenience import AsyncHip3BuilderPerpsConvenience
from .apis.hip3_builder_perps_full_depth_l2_order_book import AsyncHip3BuilderPerpsFullDepthL2OrderBook
from .apis.hip3_builder_perps_funding import AsyncHip3BuilderPerpsFunding
from .apis.hip3_builder_perps_instruments import AsyncHip3BuilderPerpsInstruments
from .apis.hip3_builder_perps_l4_order_book import AsyncHip3BuilderPerpsL4OrderBook
from .apis.hip3_builder_perps_liquidations import AsyncHip3BuilderPerpsLiquidations
from .apis.hip3_builder_perps_open_interest import AsyncHip3BuilderPerpsOpenInterest
from .apis.hip3_builder_perps_oracle import AsyncHip3BuilderPerpsOracle
from .apis.hip3_builder_perps_order_book import AsyncHip3BuilderPerpsOrderBook
from .apis.hip3_builder_perps_orders import AsyncHip3BuilderPerpsOrders
from .apis.hip3_builder_perps_positions import AsyncHip3BuilderPerpsPositions
from .apis.hip3_builder_perps_trades import AsyncHip3BuilderPerpsTrades
from .apis.hip3_builder_perps_wallets import AsyncHip3BuilderPerpsWallets
from .apis.hip3_liquidations import AsyncHip3Liquidations
from .apis.hip3_orders import AsyncHip3Orders
from .apis.hip4_outcomes_candles import AsyncHip4OutcomesCandles
from .apis.hip4_outcomes_convenience import AsyncHip4OutcomesConvenience
from .apis.hip4_outcomes_instruments import AsyncHip4OutcomesInstruments
from .apis.hip4_outcomes_open_interest import AsyncHip4OutcomesOpenInterest
from .apis.hip4_outcomes_order_book import AsyncHip4OutcomesOrderBook
from .apis.hip4_outcomes_orders import AsyncHip4OutcomesOrders
from .apis.hip4_outcomes_outcomes import AsyncHip4OutcomesOutcomes
from .apis.hip4_outcomes_questions import AsyncHip4OutcomesQuestions
from .apis.hip4_outcomes_trades import AsyncHip4OutcomesTrades
from .apis.hyperliquid_breadth import AsyncHyperliquidBreadth
from .apis.hyperliquid_candles import AsyncHyperliquidCandles
from .apis.hyperliquid_convenience import AsyncHyperliquidConvenience
from .apis.hyperliquid_full_depth_l2_order_book import AsyncHyperliquidFullDepthL2OrderBook
from .apis.hyperliquid_funding import AsyncHyperliquidFunding
from .apis.hyperliquid_instruments import AsyncHyperliquidInstruments
from .apis.hyperliquid_l4_order_book import AsyncHyperliquidL4OrderBook
from .apis.hyperliquid_liquidations import AsyncHyperliquidLiquidations
from .apis.hyperliquid_open_interest import AsyncHyperliquidOpenInterest
from .apis.hyperliquid_order_book import AsyncHyperliquidOrderBook
from .apis.hyperliquid_orders import AsyncHyperliquidOrders
from .apis.hyperliquid_positions import AsyncHyperliquidPositions
from .apis.hyperliquid_spot import AsyncHyperliquidSpot
from .apis.hyperliquid_spot_candles import AsyncHyperliquidSpotCandles
from .apis.hyperliquid_spot_order_book import AsyncHyperliquidSpotOrderBook
from .apis.hyperliquid_trades import AsyncHyperliquidTrades
from .apis.hyperliquid_wallets import AsyncHyperliquidWallets
from .apis.legacy import AsyncLegacy
from .apis.lighter_candles import AsyncLighterCandles
from .apis.lighter_convenience import AsyncLighterConvenience
from .apis.lighter_funding import AsyncLighterFunding
from .apis.lighter_instruments import AsyncLighterInstruments
from .apis.lighter_l3_order_book import AsyncLighterL3OrderBook
from .apis.lighter_liquidations import AsyncLighterLiquidations
from .apis.lighter_on_robinhood_chain_candles import AsyncLighterOnRobinhoodChainCandles
from .apis.lighter_on_robinhood_chain_convenience import AsyncLighterOnRobinhoodChainConvenience
from .apis.lighter_on_robinhood_chain_funding import AsyncLighterOnRobinhoodChainFunding
from .apis.lighter_on_robinhood_chain_instruments import AsyncLighterOnRobinhoodChainInstruments
from .apis.lighter_on_robinhood_chain_liquidations import AsyncLighterOnRobinhoodChainLiquidations
from .apis.lighter_on_robinhood_chain_open_interest import AsyncLighterOnRobinhoodChainOpenInterest
from .apis.lighter_on_robinhood_chain_order_book import AsyncLighterOnRobinhoodChainOrderBook
from .apis.lighter_on_robinhood_chain_positions import AsyncLighterOnRobinhoodChainPositions
from .apis.lighter_on_robinhood_chain_trades import AsyncLighterOnRobinhoodChainTrades
from .apis.lighter_open_interest import AsyncLighterOpenInterest
from .apis.lighter_order_book import AsyncLighterOrderBook
from .apis.lighter_positions import AsyncLighterPositions
from .apis.lighter_trades import AsyncLighterTrades
from .apis.system import AsyncSystem
from .apis.web3_authentication import AsyncWeb3Authentication
from .apis.webhooks_catalog_and_limits import AsyncWebhooksCatalogAndLimits
from .apis.webhooks_deliveries import AsyncWebhooksDeliveries
from .apis.webhooks_endpoints import AsyncWebhooksEndpoints
from .apis.webhooks_previews import AsyncWebhooksPreviews
from .apis.webhooks_subscriptions import AsyncWebhooksSubscriptions
from .apis.webhooks_watched_addresses import AsyncWebhooksWatchedAddresses
from .auth import AsyncAuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseXarchive0Client
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    AsyncApiKeyCookieScheme,
    AsyncApiKeyHeaderScheme,
    AsyncBearerAuthScheme,
    AsyncHttpClient,
    AsyncHttpx2Client,
    AsyncRawClient,
    AsyncSdkHook,
    AsyncSdkHooksDict,
    LoggingOptionsOrDict,
    RetryOptionsOrDict,
    UnconfiguredAuthScheme,
    param,
)


class AsyncXarchive0Client(BaseXarchive0Client[AsyncRawClient]):
    def __init__(
        self,
        *,
        base_url: str | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[AsyncSdkHook] | AsyncSdkHooksDict | None = None,
        custom_async_http_client: AsyncHttpClient | None = None,
        api_key_auth: str | Callable[[], Awaitable[str]] | None = None,
        bearer_auth: str | Callable[[], Awaitable[str]] | None = None,
        browser_session_cookie_auth: str | Callable[[], Awaitable[str]] | None = None,
    ) -> None:
        super().__init__(
            base_url=base_url, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = AsyncRawClient(
            http_client=(
                custom_async_http_client if custom_async_http_client is not None else AsyncHttpx2Client(timeout=timeout)
            ),
            retry_options=self._retry_options,
            logging_options=self._logging_options,
            hooks=hooks if hooks is not None else [],
            global_headers=[
                param[str]("User-Agent", "Xarchive0Client/1.16.0 Python"),
                param[str]("X-APIMatic-Lang", "Python"),
                param[str]("X-APIMatic-Package-Version", "1.16.0"),
                param[str]("X-APIMatic-Gen-Version", "4.0.0"),
                param[str]("X-APIMatic-OS", OPERATING_SYSTEM),
                param[str]("X-APIMatic-Runtime", PYTHON_RUNTIME),
            ],
        )
        if api_key_auth is None:
            api_key_auth = os.environ.get("XARCHIVE0_API_KEY_AUTH", "").strip() or None
        if bearer_auth is None:
            bearer_auth = os.environ.get("XARCHIVE0_BEARER_AUTH", "").strip() or None
        if browser_session_cookie_auth is None:
            browser_session_cookie_auth = os.environ.get("XARCHIVE0_BROWSER_SESSION_COOKIE_AUTH", "").strip() or None
        self._auth = AsyncAuthSchemes(
            api_key_auth=(
                AsyncApiKeyHeaderScheme("X-API-Key", api_key_auth)
                if api_key_auth is not None
                else UnconfiguredAuthScheme("api_key_auth")
            ),
            bearer_auth=(
                AsyncBearerAuthScheme(bearer_auth) if bearer_auth is not None else UnconfiguredAuthScheme("bearer_auth")
            ),
            browser_session_cookie_auth=(
                AsyncApiKeyCookieScheme("ox_access_token", browser_session_cookie_auth)
                if browser_session_cookie_auth is not None
                else UnconfiguredAuthScheme("browser_session_cookie_auth")
            ),
        )

    @cached_property
    def data_quality(self) -> AsyncDataQuality:
        return AsyncDataQuality(self._raw_client, self._server, self._auth)

    @cached_property
    def hip3_liquidations(self) -> AsyncHip3Liquidations:
        return AsyncHip3Liquidations(self._raw_client, self._server, self._auth)

    @cached_property
    def hip3_orders(self) -> AsyncHip3Orders:
        return AsyncHip3Orders(self._raw_client, self._server, self._auth)

    @cached_property
    def hip3_builder_perps_breadth(self) -> AsyncHip3BuilderPerpsBreadth:
        return AsyncHip3BuilderPerpsBreadth(self._raw_client, self._server, self._auth)

    @cached_property
    def hip3_builder_perps_candles(self) -> AsyncHip3BuilderPerpsCandles:
        return AsyncHip3BuilderPerpsCandles(self._raw_client, self._server, self._auth)

    @cached_property
    def hip3_builder_perps_convenience(self) -> AsyncHip3BuilderPerpsConvenience:
        return AsyncHip3BuilderPerpsConvenience(self._raw_client, self._server, self._auth)

    @cached_property
    def hip3_builder_perps_full_depth_l2_order_book(self) -> AsyncHip3BuilderPerpsFullDepthL2OrderBook:
        return AsyncHip3BuilderPerpsFullDepthL2OrderBook(self._raw_client, self._server, self._auth)

    @cached_property
    def hip3_builder_perps_funding(self) -> AsyncHip3BuilderPerpsFunding:
        return AsyncHip3BuilderPerpsFunding(self._raw_client, self._server, self._auth)

    @cached_property
    def hip3_builder_perps_instruments(self) -> AsyncHip3BuilderPerpsInstruments:
        return AsyncHip3BuilderPerpsInstruments(self._raw_client, self._server, self._auth)

    @cached_property
    def hip3_builder_perps_l4_order_book(self) -> AsyncHip3BuilderPerpsL4OrderBook:
        return AsyncHip3BuilderPerpsL4OrderBook(self._raw_client, self._server, self._auth)

    @cached_property
    def hip3_builder_perps_liquidations(self) -> AsyncHip3BuilderPerpsLiquidations:
        return AsyncHip3BuilderPerpsLiquidations(self._raw_client, self._server, self._auth)

    @cached_property
    def hip3_builder_perps_open_interest(self) -> AsyncHip3BuilderPerpsOpenInterest:
        return AsyncHip3BuilderPerpsOpenInterest(self._raw_client, self._server, self._auth)

    @cached_property
    def hip3_builder_perps_oracle(self) -> AsyncHip3BuilderPerpsOracle:
        return AsyncHip3BuilderPerpsOracle(self._raw_client, self._server, self._auth)

    @cached_property
    def hip3_builder_perps_order_book(self) -> AsyncHip3BuilderPerpsOrderBook:
        return AsyncHip3BuilderPerpsOrderBook(self._raw_client, self._server, self._auth)

    @cached_property
    def hip3_builder_perps_orders(self) -> AsyncHip3BuilderPerpsOrders:
        return AsyncHip3BuilderPerpsOrders(self._raw_client, self._server, self._auth)

    @cached_property
    def hip3_builder_perps_positions(self) -> AsyncHip3BuilderPerpsPositions:
        return AsyncHip3BuilderPerpsPositions(self._raw_client, self._server, self._auth)

    @cached_property
    def hip3_builder_perps_trades(self) -> AsyncHip3BuilderPerpsTrades:
        return AsyncHip3BuilderPerpsTrades(self._raw_client, self._server, self._auth)

    @cached_property
    def hip3_builder_perps_wallets(self) -> AsyncHip3BuilderPerpsWallets:
        return AsyncHip3BuilderPerpsWallets(self._raw_client, self._server, self._auth)

    @cached_property
    def hip4_outcomes_candles(self) -> AsyncHip4OutcomesCandles:
        return AsyncHip4OutcomesCandles(self._raw_client, self._server, self._auth)

    @cached_property
    def hip4_outcomes_convenience(self) -> AsyncHip4OutcomesConvenience:
        return AsyncHip4OutcomesConvenience(self._raw_client, self._server, self._auth)

    @cached_property
    def hip4_outcomes_instruments(self) -> AsyncHip4OutcomesInstruments:
        return AsyncHip4OutcomesInstruments(self._raw_client, self._server, self._auth)

    @cached_property
    def hip4_outcomes_open_interest(self) -> AsyncHip4OutcomesOpenInterest:
        return AsyncHip4OutcomesOpenInterest(self._raw_client, self._server, self._auth)

    @cached_property
    def hip4_outcomes_order_book(self) -> AsyncHip4OutcomesOrderBook:
        return AsyncHip4OutcomesOrderBook(self._raw_client, self._server, self._auth)

    @cached_property
    def hip4_outcomes_orders(self) -> AsyncHip4OutcomesOrders:
        return AsyncHip4OutcomesOrders(self._raw_client, self._server, self._auth)

    @cached_property
    def hip4_outcomes_outcomes(self) -> AsyncHip4OutcomesOutcomes:
        return AsyncHip4OutcomesOutcomes(self._raw_client, self._server, self._auth)

    @cached_property
    def hip4_outcomes_questions(self) -> AsyncHip4OutcomesQuestions:
        return AsyncHip4OutcomesQuestions(self._raw_client, self._server, self._auth)

    @cached_property
    def hip4_outcomes_trades(self) -> AsyncHip4OutcomesTrades:
        return AsyncHip4OutcomesTrades(self._raw_client, self._server, self._auth)

    @cached_property
    def hyperliquid_breadth(self) -> AsyncHyperliquidBreadth:
        return AsyncHyperliquidBreadth(self._raw_client, self._server, self._auth)

    @cached_property
    def hyperliquid_candles(self) -> AsyncHyperliquidCandles:
        return AsyncHyperliquidCandles(self._raw_client, self._server, self._auth)

    @cached_property
    def hyperliquid_convenience(self) -> AsyncHyperliquidConvenience:
        return AsyncHyperliquidConvenience(self._raw_client, self._server, self._auth)

    @cached_property
    def hyperliquid_full_depth_l2_order_book(self) -> AsyncHyperliquidFullDepthL2OrderBook:
        return AsyncHyperliquidFullDepthL2OrderBook(self._raw_client, self._server, self._auth)

    @cached_property
    def hyperliquid_funding(self) -> AsyncHyperliquidFunding:
        return AsyncHyperliquidFunding(self._raw_client, self._server, self._auth)

    @cached_property
    def hyperliquid_instruments(self) -> AsyncHyperliquidInstruments:
        return AsyncHyperliquidInstruments(self._raw_client, self._server, self._auth)

    @cached_property
    def hyperliquid_l4_order_book(self) -> AsyncHyperliquidL4OrderBook:
        return AsyncHyperliquidL4OrderBook(self._raw_client, self._server, self._auth)

    @cached_property
    def hyperliquid_liquidations(self) -> AsyncHyperliquidLiquidations:
        return AsyncHyperliquidLiquidations(self._raw_client, self._server, self._auth)

    @cached_property
    def hyperliquid_open_interest(self) -> AsyncHyperliquidOpenInterest:
        return AsyncHyperliquidOpenInterest(self._raw_client, self._server, self._auth)

    @cached_property
    def hyperliquid_order_book(self) -> AsyncHyperliquidOrderBook:
        return AsyncHyperliquidOrderBook(self._raw_client, self._server, self._auth)

    @cached_property
    def hyperliquid_orders(self) -> AsyncHyperliquidOrders:
        return AsyncHyperliquidOrders(self._raw_client, self._server, self._auth)

    @cached_property
    def hyperliquid_positions(self) -> AsyncHyperliquidPositions:
        return AsyncHyperliquidPositions(self._raw_client, self._server, self._auth)

    @cached_property
    def hyperliquid_trades(self) -> AsyncHyperliquidTrades:
        return AsyncHyperliquidTrades(self._raw_client, self._server, self._auth)

    @cached_property
    def hyperliquid_wallets(self) -> AsyncHyperliquidWallets:
        return AsyncHyperliquidWallets(self._raw_client, self._server, self._auth)

    @cached_property
    def hyperliquid_spot(self) -> AsyncHyperliquidSpot:
        return AsyncHyperliquidSpot(self._raw_client, self._server, self._auth)

    @cached_property
    def hyperliquid_spot_candles(self) -> AsyncHyperliquidSpotCandles:
        return AsyncHyperliquidSpotCandles(self._raw_client, self._server, self._auth)

    @cached_property
    def hyperliquid_spot_order_book(self) -> AsyncHyperliquidSpotOrderBook:
        return AsyncHyperliquidSpotOrderBook(self._raw_client, self._server, self._auth)

    @cached_property
    def legacy(self) -> AsyncLegacy:
        return AsyncLegacy(self._raw_client, self._server, self._auth)

    @cached_property
    def lighter_candles(self) -> AsyncLighterCandles:
        return AsyncLighterCandles(self._raw_client, self._server, self._auth)

    @cached_property
    def lighter_convenience(self) -> AsyncLighterConvenience:
        return AsyncLighterConvenience(self._raw_client, self._server, self._auth)

    @cached_property
    def lighter_funding(self) -> AsyncLighterFunding:
        return AsyncLighterFunding(self._raw_client, self._server, self._auth)

    @cached_property
    def lighter_instruments(self) -> AsyncLighterInstruments:
        return AsyncLighterInstruments(self._raw_client, self._server, self._auth)

    @cached_property
    def lighter_l3_order_book(self) -> AsyncLighterL3OrderBook:
        return AsyncLighterL3OrderBook(self._raw_client, self._server, self._auth)

    @cached_property
    def lighter_liquidations(self) -> AsyncLighterLiquidations:
        return AsyncLighterLiquidations(self._raw_client, self._server, self._auth)

    @cached_property
    def lighter_open_interest(self) -> AsyncLighterOpenInterest:
        return AsyncLighterOpenInterest(self._raw_client, self._server, self._auth)

    @cached_property
    def lighter_order_book(self) -> AsyncLighterOrderBook:
        return AsyncLighterOrderBook(self._raw_client, self._server, self._auth)

    @cached_property
    def lighter_positions(self) -> AsyncLighterPositions:
        return AsyncLighterPositions(self._raw_client, self._server, self._auth)

    @cached_property
    def lighter_trades(self) -> AsyncLighterTrades:
        return AsyncLighterTrades(self._raw_client, self._server, self._auth)

    @cached_property
    def lighter_on_robinhood_chain_candles(self) -> AsyncLighterOnRobinhoodChainCandles:
        return AsyncLighterOnRobinhoodChainCandles(self._raw_client, self._server, self._auth)

    @cached_property
    def lighter_on_robinhood_chain_convenience(self) -> AsyncLighterOnRobinhoodChainConvenience:
        return AsyncLighterOnRobinhoodChainConvenience(self._raw_client, self._server, self._auth)

    @cached_property
    def lighter_on_robinhood_chain_funding(self) -> AsyncLighterOnRobinhoodChainFunding:
        return AsyncLighterOnRobinhoodChainFunding(self._raw_client, self._server, self._auth)

    @cached_property
    def lighter_on_robinhood_chain_instruments(self) -> AsyncLighterOnRobinhoodChainInstruments:
        return AsyncLighterOnRobinhoodChainInstruments(self._raw_client, self._server, self._auth)

    @cached_property
    def lighter_on_robinhood_chain_liquidations(self) -> AsyncLighterOnRobinhoodChainLiquidations:
        return AsyncLighterOnRobinhoodChainLiquidations(self._raw_client, self._server, self._auth)

    @cached_property
    def lighter_on_robinhood_chain_open_interest(self) -> AsyncLighterOnRobinhoodChainOpenInterest:
        return AsyncLighterOnRobinhoodChainOpenInterest(self._raw_client, self._server, self._auth)

    @cached_property
    def lighter_on_robinhood_chain_order_book(self) -> AsyncLighterOnRobinhoodChainOrderBook:
        return AsyncLighterOnRobinhoodChainOrderBook(self._raw_client, self._server, self._auth)

    @cached_property
    def lighter_on_robinhood_chain_positions(self) -> AsyncLighterOnRobinhoodChainPositions:
        return AsyncLighterOnRobinhoodChainPositions(self._raw_client, self._server, self._auth)

    @cached_property
    def lighter_on_robinhood_chain_trades(self) -> AsyncLighterOnRobinhoodChainTrades:
        return AsyncLighterOnRobinhoodChainTrades(self._raw_client, self._server, self._auth)

    @cached_property
    def system(self) -> AsyncSystem:
        return AsyncSystem(self._raw_client, self._server)

    @cached_property
    def web3_authentication(self) -> AsyncWeb3Authentication:
        return AsyncWeb3Authentication(self._raw_client, self._server)

    @cached_property
    def webhooks_catalog_and_limits(self) -> AsyncWebhooksCatalogAndLimits:
        return AsyncWebhooksCatalogAndLimits(self._raw_client, self._server, self._auth)

    @cached_property
    def webhooks_deliveries(self) -> AsyncWebhooksDeliveries:
        return AsyncWebhooksDeliveries(self._raw_client, self._server, self._auth)

    @cached_property
    def webhooks_endpoints(self) -> AsyncWebhooksEndpoints:
        return AsyncWebhooksEndpoints(self._raw_client, self._server, self._auth)

    @cached_property
    def webhooks_previews(self) -> AsyncWebhooksPreviews:
        return AsyncWebhooksPreviews(self._raw_client, self._server, self._auth)

    @cached_property
    def webhooks_subscriptions(self) -> AsyncWebhooksSubscriptions:
        return AsyncWebhooksSubscriptions(self._raw_client, self._server, self._auth)

    @cached_property
    def webhooks_watched_addresses(self) -> AsyncWebhooksWatchedAddresses:
        return AsyncWebhooksWatchedAddresses(self._raw_client, self._server, self._auth)

    async def aclose(self) -> None:
        await self._raw_client.http_client.aclose()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        await self.aclose()


AsyncClient = AsyncXarchive0Client
