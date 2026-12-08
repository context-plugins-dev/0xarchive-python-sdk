from __future__ import annotations

import os
from collections.abc import Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.data_quality import DataQuality
from .apis.hip3_builder_perps_breadth import Hip3BuilderPerpsBreadth
from .apis.hip3_builder_perps_candles import Hip3BuilderPerpsCandles
from .apis.hip3_builder_perps_convenience import Hip3BuilderPerpsConvenience
from .apis.hip3_builder_perps_full_depth_l2_order_book import Hip3BuilderPerpsFullDepthL2OrderBook
from .apis.hip3_builder_perps_funding import Hip3BuilderPerpsFunding
from .apis.hip3_builder_perps_instruments import Hip3BuilderPerpsInstruments
from .apis.hip3_builder_perps_l4_order_book import Hip3BuilderPerpsL4OrderBook
from .apis.hip3_builder_perps_liquidations import Hip3BuilderPerpsLiquidations
from .apis.hip3_builder_perps_open_interest import Hip3BuilderPerpsOpenInterest
from .apis.hip3_builder_perps_oracle import Hip3BuilderPerpsOracle
from .apis.hip3_builder_perps_order_book import Hip3BuilderPerpsOrderBook
from .apis.hip3_builder_perps_orders import Hip3BuilderPerpsOrders
from .apis.hip3_builder_perps_positions import Hip3BuilderPerpsPositions
from .apis.hip3_builder_perps_trades import Hip3BuilderPerpsTrades
from .apis.hip3_builder_perps_wallets import Hip3BuilderPerpsWallets
from .apis.hip3_liquidations import Hip3Liquidations
from .apis.hip3_orders import Hip3Orders
from .apis.hip4_outcomes_candles import Hip4OutcomesCandles
from .apis.hip4_outcomes_convenience import Hip4OutcomesConvenience
from .apis.hip4_outcomes_instruments import Hip4OutcomesInstruments
from .apis.hip4_outcomes_open_interest import Hip4OutcomesOpenInterest
from .apis.hip4_outcomes_order_book import Hip4OutcomesOrderBook
from .apis.hip4_outcomes_orders import Hip4OutcomesOrders
from .apis.hip4_outcomes_outcomes import Hip4OutcomesOutcomes
from .apis.hip4_outcomes_questions import Hip4OutcomesQuestions
from .apis.hip4_outcomes_trades import Hip4OutcomesTrades
from .apis.hyperliquid_breadth import HyperliquidBreadth
from .apis.hyperliquid_candles import HyperliquidCandles
from .apis.hyperliquid_convenience import HyperliquidConvenience
from .apis.hyperliquid_full_depth_l2_order_book import HyperliquidFullDepthL2OrderBook
from .apis.hyperliquid_funding import HyperliquidFunding
from .apis.hyperliquid_instruments import HyperliquidInstruments
from .apis.hyperliquid_l4_order_book import HyperliquidL4OrderBook
from .apis.hyperliquid_liquidations import HyperliquidLiquidations
from .apis.hyperliquid_open_interest import HyperliquidOpenInterest
from .apis.hyperliquid_order_book import HyperliquidOrderBook
from .apis.hyperliquid_orders import HyperliquidOrders
from .apis.hyperliquid_positions import HyperliquidPositions
from .apis.hyperliquid_spot import HyperliquidSpot
from .apis.hyperliquid_spot_candles import HyperliquidSpotCandles
from .apis.hyperliquid_spot_order_book import HyperliquidSpotOrderBook
from .apis.hyperliquid_trades import HyperliquidTrades
from .apis.hyperliquid_wallets import HyperliquidWallets
from .apis.legacy import Legacy
from .apis.lighter_candles import LighterCandles
from .apis.lighter_convenience import LighterConvenience
from .apis.lighter_funding import LighterFunding
from .apis.lighter_instruments import LighterInstruments
from .apis.lighter_l3_order_book import LighterL3OrderBook
from .apis.lighter_liquidations import LighterLiquidations
from .apis.lighter_on_robinhood_chain_candles import LighterOnRobinhoodChainCandles
from .apis.lighter_on_robinhood_chain_convenience import LighterOnRobinhoodChainConvenience
from .apis.lighter_on_robinhood_chain_funding import LighterOnRobinhoodChainFunding
from .apis.lighter_on_robinhood_chain_instruments import LighterOnRobinhoodChainInstruments
from .apis.lighter_on_robinhood_chain_liquidations import LighterOnRobinhoodChainLiquidations
from .apis.lighter_on_robinhood_chain_open_interest import LighterOnRobinhoodChainOpenInterest
from .apis.lighter_on_robinhood_chain_order_book import LighterOnRobinhoodChainOrderBook
from .apis.lighter_on_robinhood_chain_positions import LighterOnRobinhoodChainPositions
from .apis.lighter_on_robinhood_chain_trades import LighterOnRobinhoodChainTrades
from .apis.lighter_open_interest import LighterOpenInterest
from .apis.lighter_order_book import LighterOrderBook
from .apis.lighter_positions import LighterPositions
from .apis.lighter_trades import LighterTrades
from .apis.system import System
from .apis.web3_authentication import Web3Authentication
from .apis.webhooks_catalog_and_limits import WebhooksCatalogAndLimits
from .apis.webhooks_deliveries import WebhooksDeliveries
from .apis.webhooks_endpoints import WebhooksEndpoints
from .apis.webhooks_previews import WebhooksPreviews
from .apis.webhooks_subscriptions import WebhooksSubscriptions
from .apis.webhooks_watched_addresses import WebhooksWatchedAddresses
from .auth import AuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseXarchive0Client
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    ApiKeyCookieScheme,
    ApiKeyHeaderScheme,
    BearerAuthScheme,
    HttpClient,
    Httpx2Client,
    LoggingOptionsOrDict,
    RawClient,
    RetryOptionsOrDict,
    SdkHook,
    SdkHooksDict,
    UnconfiguredAuthScheme,
    param,
)


class Xarchive0Client(BaseXarchive0Client[RawClient]):
    def __init__(
        self,
        *,
        base_url: str | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[SdkHook] | SdkHooksDict | None = None,
        custom_http_client: HttpClient | None = None,
        api_key_auth: str | Callable[[], str] | None = None,
        bearer_auth: str | Callable[[], str] | None = None,
        browser_session_cookie_auth: str | Callable[[], str] | None = None,
    ) -> None:
        super().__init__(
            base_url=base_url, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = RawClient(
            http_client=custom_http_client if custom_http_client is not None else Httpx2Client(timeout=timeout),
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
        self._auth = AuthSchemes(
            api_key_auth=(
                ApiKeyHeaderScheme("X-API-Key", api_key_auth)
                if api_key_auth is not None
                else UnconfiguredAuthScheme("api_key_auth")
            ),
            bearer_auth=(
                BearerAuthScheme(bearer_auth) if bearer_auth is not None else UnconfiguredAuthScheme("bearer_auth")
            ),
            browser_session_cookie_auth=(
                ApiKeyCookieScheme("ox_access_token", browser_session_cookie_auth)
                if browser_session_cookie_auth is not None
                else UnconfiguredAuthScheme("browser_session_cookie_auth")
            ),
        )

    @cached_property
    def data_quality(self) -> DataQuality:
        return DataQuality(self._raw_client, self._server, self._auth)

    @cached_property
    def hip3_liquidations(self) -> Hip3Liquidations:
        return Hip3Liquidations(self._raw_client, self._server, self._auth)

    @cached_property
    def hip3_orders(self) -> Hip3Orders:
        return Hip3Orders(self._raw_client, self._server, self._auth)

    @cached_property
    def hip3_builder_perps_breadth(self) -> Hip3BuilderPerpsBreadth:
        return Hip3BuilderPerpsBreadth(self._raw_client, self._server, self._auth)

    @cached_property
    def hip3_builder_perps_candles(self) -> Hip3BuilderPerpsCandles:
        return Hip3BuilderPerpsCandles(self._raw_client, self._server, self._auth)

    @cached_property
    def hip3_builder_perps_convenience(self) -> Hip3BuilderPerpsConvenience:
        return Hip3BuilderPerpsConvenience(self._raw_client, self._server, self._auth)

    @cached_property
    def hip3_builder_perps_full_depth_l2_order_book(self) -> Hip3BuilderPerpsFullDepthL2OrderBook:
        return Hip3BuilderPerpsFullDepthL2OrderBook(self._raw_client, self._server, self._auth)

    @cached_property
    def hip3_builder_perps_funding(self) -> Hip3BuilderPerpsFunding:
        return Hip3BuilderPerpsFunding(self._raw_client, self._server, self._auth)

    @cached_property
    def hip3_builder_perps_instruments(self) -> Hip3BuilderPerpsInstruments:
        return Hip3BuilderPerpsInstruments(self._raw_client, self._server, self._auth)

    @cached_property
    def hip3_builder_perps_l4_order_book(self) -> Hip3BuilderPerpsL4OrderBook:
        return Hip3BuilderPerpsL4OrderBook(self._raw_client, self._server, self._auth)

    @cached_property
    def hip3_builder_perps_liquidations(self) -> Hip3BuilderPerpsLiquidations:
        return Hip3BuilderPerpsLiquidations(self._raw_client, self._server, self._auth)

    @cached_property
    def hip3_builder_perps_open_interest(self) -> Hip3BuilderPerpsOpenInterest:
        return Hip3BuilderPerpsOpenInterest(self._raw_client, self._server, self._auth)

    @cached_property
    def hip3_builder_perps_oracle(self) -> Hip3BuilderPerpsOracle:
        return Hip3BuilderPerpsOracle(self._raw_client, self._server, self._auth)

    @cached_property
    def hip3_builder_perps_order_book(self) -> Hip3BuilderPerpsOrderBook:
        return Hip3BuilderPerpsOrderBook(self._raw_client, self._server, self._auth)

    @cached_property
    def hip3_builder_perps_orders(self) -> Hip3BuilderPerpsOrders:
        return Hip3BuilderPerpsOrders(self._raw_client, self._server, self._auth)

    @cached_property
    def hip3_builder_perps_positions(self) -> Hip3BuilderPerpsPositions:
        return Hip3BuilderPerpsPositions(self._raw_client, self._server, self._auth)

    @cached_property
    def hip3_builder_perps_trades(self) -> Hip3BuilderPerpsTrades:
        return Hip3BuilderPerpsTrades(self._raw_client, self._server, self._auth)

    @cached_property
    def hip3_builder_perps_wallets(self) -> Hip3BuilderPerpsWallets:
        return Hip3BuilderPerpsWallets(self._raw_client, self._server, self._auth)

    @cached_property
    def hip4_outcomes_candles(self) -> Hip4OutcomesCandles:
        return Hip4OutcomesCandles(self._raw_client, self._server, self._auth)

    @cached_property
    def hip4_outcomes_convenience(self) -> Hip4OutcomesConvenience:
        return Hip4OutcomesConvenience(self._raw_client, self._server, self._auth)

    @cached_property
    def hip4_outcomes_instruments(self) -> Hip4OutcomesInstruments:
        return Hip4OutcomesInstruments(self._raw_client, self._server, self._auth)

    @cached_property
    def hip4_outcomes_open_interest(self) -> Hip4OutcomesOpenInterest:
        return Hip4OutcomesOpenInterest(self._raw_client, self._server, self._auth)

    @cached_property
    def hip4_outcomes_order_book(self) -> Hip4OutcomesOrderBook:
        return Hip4OutcomesOrderBook(self._raw_client, self._server, self._auth)

    @cached_property
    def hip4_outcomes_orders(self) -> Hip4OutcomesOrders:
        return Hip4OutcomesOrders(self._raw_client, self._server, self._auth)

    @cached_property
    def hip4_outcomes_outcomes(self) -> Hip4OutcomesOutcomes:
        return Hip4OutcomesOutcomes(self._raw_client, self._server, self._auth)

    @cached_property
    def hip4_outcomes_questions(self) -> Hip4OutcomesQuestions:
        return Hip4OutcomesQuestions(self._raw_client, self._server, self._auth)

    @cached_property
    def hip4_outcomes_trades(self) -> Hip4OutcomesTrades:
        return Hip4OutcomesTrades(self._raw_client, self._server, self._auth)

    @cached_property
    def hyperliquid_breadth(self) -> HyperliquidBreadth:
        return HyperliquidBreadth(self._raw_client, self._server, self._auth)

    @cached_property
    def hyperliquid_candles(self) -> HyperliquidCandles:
        return HyperliquidCandles(self._raw_client, self._server, self._auth)

    @cached_property
    def hyperliquid_convenience(self) -> HyperliquidConvenience:
        return HyperliquidConvenience(self._raw_client, self._server, self._auth)

    @cached_property
    def hyperliquid_full_depth_l2_order_book(self) -> HyperliquidFullDepthL2OrderBook:
        return HyperliquidFullDepthL2OrderBook(self._raw_client, self._server, self._auth)

    @cached_property
    def hyperliquid_funding(self) -> HyperliquidFunding:
        return HyperliquidFunding(self._raw_client, self._server, self._auth)

    @cached_property
    def hyperliquid_instruments(self) -> HyperliquidInstruments:
        return HyperliquidInstruments(self._raw_client, self._server, self._auth)

    @cached_property
    def hyperliquid_l4_order_book(self) -> HyperliquidL4OrderBook:
        return HyperliquidL4OrderBook(self._raw_client, self._server, self._auth)

    @cached_property
    def hyperliquid_liquidations(self) -> HyperliquidLiquidations:
        return HyperliquidLiquidations(self._raw_client, self._server, self._auth)

    @cached_property
    def hyperliquid_open_interest(self) -> HyperliquidOpenInterest:
        return HyperliquidOpenInterest(self._raw_client, self._server, self._auth)

    @cached_property
    def hyperliquid_order_book(self) -> HyperliquidOrderBook:
        return HyperliquidOrderBook(self._raw_client, self._server, self._auth)

    @cached_property
    def hyperliquid_orders(self) -> HyperliquidOrders:
        return HyperliquidOrders(self._raw_client, self._server, self._auth)

    @cached_property
    def hyperliquid_positions(self) -> HyperliquidPositions:
        return HyperliquidPositions(self._raw_client, self._server, self._auth)

    @cached_property
    def hyperliquid_trades(self) -> HyperliquidTrades:
        return HyperliquidTrades(self._raw_client, self._server, self._auth)

    @cached_property
    def hyperliquid_wallets(self) -> HyperliquidWallets:
        return HyperliquidWallets(self._raw_client, self._server, self._auth)

    @cached_property
    def hyperliquid_spot(self) -> HyperliquidSpot:
        return HyperliquidSpot(self._raw_client, self._server, self._auth)

    @cached_property
    def hyperliquid_spot_candles(self) -> HyperliquidSpotCandles:
        return HyperliquidSpotCandles(self._raw_client, self._server, self._auth)

    @cached_property
    def hyperliquid_spot_order_book(self) -> HyperliquidSpotOrderBook:
        return HyperliquidSpotOrderBook(self._raw_client, self._server, self._auth)

    @cached_property
    def legacy(self) -> Legacy:
        return Legacy(self._raw_client, self._server, self._auth)

    @cached_property
    def lighter_candles(self) -> LighterCandles:
        return LighterCandles(self._raw_client, self._server, self._auth)

    @cached_property
    def lighter_convenience(self) -> LighterConvenience:
        return LighterConvenience(self._raw_client, self._server, self._auth)

    @cached_property
    def lighter_funding(self) -> LighterFunding:
        return LighterFunding(self._raw_client, self._server, self._auth)

    @cached_property
    def lighter_instruments(self) -> LighterInstruments:
        return LighterInstruments(self._raw_client, self._server, self._auth)

    @cached_property
    def lighter_l3_order_book(self) -> LighterL3OrderBook:
        return LighterL3OrderBook(self._raw_client, self._server, self._auth)

    @cached_property
    def lighter_liquidations(self) -> LighterLiquidations:
        return LighterLiquidations(self._raw_client, self._server, self._auth)

    @cached_property
    def lighter_open_interest(self) -> LighterOpenInterest:
        return LighterOpenInterest(self._raw_client, self._server, self._auth)

    @cached_property
    def lighter_order_book(self) -> LighterOrderBook:
        return LighterOrderBook(self._raw_client, self._server, self._auth)

    @cached_property
    def lighter_positions(self) -> LighterPositions:
        return LighterPositions(self._raw_client, self._server, self._auth)

    @cached_property
    def lighter_trades(self) -> LighterTrades:
        return LighterTrades(self._raw_client, self._server, self._auth)

    @cached_property
    def lighter_on_robinhood_chain_candles(self) -> LighterOnRobinhoodChainCandles:
        return LighterOnRobinhoodChainCandles(self._raw_client, self._server, self._auth)

    @cached_property
    def lighter_on_robinhood_chain_convenience(self) -> LighterOnRobinhoodChainConvenience:
        return LighterOnRobinhoodChainConvenience(self._raw_client, self._server, self._auth)

    @cached_property
    def lighter_on_robinhood_chain_funding(self) -> LighterOnRobinhoodChainFunding:
        return LighterOnRobinhoodChainFunding(self._raw_client, self._server, self._auth)

    @cached_property
    def lighter_on_robinhood_chain_instruments(self) -> LighterOnRobinhoodChainInstruments:
        return LighterOnRobinhoodChainInstruments(self._raw_client, self._server, self._auth)

    @cached_property
    def lighter_on_robinhood_chain_liquidations(self) -> LighterOnRobinhoodChainLiquidations:
        return LighterOnRobinhoodChainLiquidations(self._raw_client, self._server, self._auth)

    @cached_property
    def lighter_on_robinhood_chain_open_interest(self) -> LighterOnRobinhoodChainOpenInterest:
        return LighterOnRobinhoodChainOpenInterest(self._raw_client, self._server, self._auth)

    @cached_property
    def lighter_on_robinhood_chain_order_book(self) -> LighterOnRobinhoodChainOrderBook:
        return LighterOnRobinhoodChainOrderBook(self._raw_client, self._server, self._auth)

    @cached_property
    def lighter_on_robinhood_chain_positions(self) -> LighterOnRobinhoodChainPositions:
        return LighterOnRobinhoodChainPositions(self._raw_client, self._server, self._auth)

    @cached_property
    def lighter_on_robinhood_chain_trades(self) -> LighterOnRobinhoodChainTrades:
        return LighterOnRobinhoodChainTrades(self._raw_client, self._server, self._auth)

    @cached_property
    def system(self) -> System:
        return System(self._raw_client, self._server)

    @cached_property
    def web3_authentication(self) -> Web3Authentication:
        return Web3Authentication(self._raw_client, self._server)

    @cached_property
    def webhooks_catalog_and_limits(self) -> WebhooksCatalogAndLimits:
        return WebhooksCatalogAndLimits(self._raw_client, self._server, self._auth)

    @cached_property
    def webhooks_deliveries(self) -> WebhooksDeliveries:
        return WebhooksDeliveries(self._raw_client, self._server, self._auth)

    @cached_property
    def webhooks_endpoints(self) -> WebhooksEndpoints:
        return WebhooksEndpoints(self._raw_client, self._server, self._auth)

    @cached_property
    def webhooks_previews(self) -> WebhooksPreviews:
        return WebhooksPreviews(self._raw_client, self._server, self._auth)

    @cached_property
    def webhooks_subscriptions(self) -> WebhooksSubscriptions:
        return WebhooksSubscriptions(self._raw_client, self._server, self._auth)

    @cached_property
    def webhooks_watched_addresses(self) -> WebhooksWatchedAddresses:
        return WebhooksWatchedAddresses(self._raw_client, self._server, self._auth)

    def close(self) -> None:
        self._raw_client.http_client.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        self.close()


Client = Xarchive0Client
