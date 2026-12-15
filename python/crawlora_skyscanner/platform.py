"""Platform-specific convenience clients."""
from __future__ import annotations
from typing import Any
from .client import CrawloraClient
from .async_client import AsyncCrawloraClient

class SkyscannerClient(CrawloraClient):
    """Synchronous Skyscanner API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-skyscanner-python/0.1.0')
        super().__init__(*args, **kwargs)

    def carhire_airport_deals(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('skyscanner-carhire-airport-deals', params, response_type=response_type, timeout=timeout, headers=headers)

    def carhire_autosuggest(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('skyscanner-carhire-autosuggest', params, response_type=response_type, timeout=timeout, headers=headers)

    def carhire_city_deals(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('skyscanner-carhire-city-deals', params, response_type=response_type, timeout=timeout, headers=headers)

    def currencies(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('skyscanner-currencies', params, response_type=response_type, timeout=timeout, headers=headers)

    def drops(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('skyscanner-drops', params, response_type=response_type, timeout=timeout, headers=headers)

    def flight_board(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('skyscanner-flight-board', params, response_type=response_type, timeout=timeout, headers=headers)

    def flights_explore(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('skyscanner-flights-explore', params, response_type=response_type, timeout=timeout, headers=headers)

    def flights_options(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('skyscanner-flights-options', params, response_type=response_type, timeout=timeout, headers=headers)

    def flights_price_calendar(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('skyscanner-flights-price-calendar', params, response_type=response_type, timeout=timeout, headers=headers)

    def flights_price_calendar_explore(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('skyscanner-flights-price-calendar-explore', params, response_type=response_type, timeout=timeout, headers=headers)

    def flights_price_calendar_months(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('skyscanner-flights-price-calendar-months', params, response_type=response_type, timeout=timeout, headers=headers)

    def flights_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('skyscanner-flights-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def flight_status(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('skyscanner-flight-status', params, response_type=response_type, timeout=timeout, headers=headers)

    def home_feed(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('skyscanner-home-feed', params, response_type=response_type, timeout=timeout, headers=headers)

    def hotels_autosuggest(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('skyscanner-hotels-autosuggest', params, response_type=response_type, timeout=timeout, headers=headers)

    def hotels_detail(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('skyscanner-hotels-detail', params, response_type=response_type, timeout=timeout, headers=headers)

    def hotels_nearby_pois(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('skyscanner-hotels-nearby-pois', params, response_type=response_type, timeout=timeout, headers=headers)

    def hotels_options(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('skyscanner-hotels-options', params, response_type=response_type, timeout=timeout, headers=headers)

    def hotels_price_insights(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('skyscanner-hotels-price-insights', params, response_type=response_type, timeout=timeout, headers=headers)

    def hotels_prices(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('skyscanner-hotels-prices', params, response_type=response_type, timeout=timeout, headers=headers)

    def hotels_reviews(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('skyscanner-hotels-reviews', params, response_type=response_type, timeout=timeout, headers=headers)

    def hotels_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('skyscanner-hotels-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def locales(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('skyscanner-locales', params, response_type=response_type, timeout=timeout, headers=headers)

    def markets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('skyscanner-markets', params, response_type=response_type, timeout=timeout, headers=headers)

    def place_entities(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('skyscanner-place-entities', params, response_type=response_type, timeout=timeout, headers=headers)

    def places_autosuggest(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('skyscanner-places-autosuggest', params, response_type=response_type, timeout=timeout, headers=headers)

    def savings_generator_destinations(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('skyscanner-savings-generator-destinations', params, response_type=response_type, timeout=timeout, headers=headers)

    def savings_generator_insights(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('skyscanner-savings-generator-insights', params, response_type=response_type, timeout=timeout, headers=headers)

    def savings_generator_months(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('skyscanner-savings-generator-months', params, response_type=response_type, timeout=timeout, headers=headers)

    def savings_generator_origins(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('skyscanner-savings-generator-origins', params, response_type=response_type, timeout=timeout, headers=headers)

    def savings_generator_settings(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('skyscanner-savings-generator-settings', params, response_type=response_type, timeout=timeout, headers=headers)

class AsyncSkyscannerClient(AsyncCrawloraClient):
    """Asynchronous Skyscanner API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-skyscanner-python/0.1.0')
        super().__init__(*args, **kwargs)

    async def carhire_airport_deals(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('skyscanner-carhire-airport-deals', params, response_type=response_type, timeout=timeout, headers=headers)

    async def carhire_autosuggest(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('skyscanner-carhire-autosuggest', params, response_type=response_type, timeout=timeout, headers=headers)

    async def carhire_city_deals(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('skyscanner-carhire-city-deals', params, response_type=response_type, timeout=timeout, headers=headers)

    async def currencies(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('skyscanner-currencies', params, response_type=response_type, timeout=timeout, headers=headers)

    async def drops(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('skyscanner-drops', params, response_type=response_type, timeout=timeout, headers=headers)

    async def flight_board(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('skyscanner-flight-board', params, response_type=response_type, timeout=timeout, headers=headers)

    async def flights_explore(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('skyscanner-flights-explore', params, response_type=response_type, timeout=timeout, headers=headers)

    async def flights_options(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('skyscanner-flights-options', params, response_type=response_type, timeout=timeout, headers=headers)

    async def flights_price_calendar(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('skyscanner-flights-price-calendar', params, response_type=response_type, timeout=timeout, headers=headers)

    async def flights_price_calendar_explore(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('skyscanner-flights-price-calendar-explore', params, response_type=response_type, timeout=timeout, headers=headers)

    async def flights_price_calendar_months(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('skyscanner-flights-price-calendar-months', params, response_type=response_type, timeout=timeout, headers=headers)

    async def flights_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('skyscanner-flights-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def flight_status(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('skyscanner-flight-status', params, response_type=response_type, timeout=timeout, headers=headers)

    async def home_feed(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('skyscanner-home-feed', params, response_type=response_type, timeout=timeout, headers=headers)

    async def hotels_autosuggest(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('skyscanner-hotels-autosuggest', params, response_type=response_type, timeout=timeout, headers=headers)

    async def hotels_detail(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('skyscanner-hotels-detail', params, response_type=response_type, timeout=timeout, headers=headers)

    async def hotels_nearby_pois(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('skyscanner-hotels-nearby-pois', params, response_type=response_type, timeout=timeout, headers=headers)

    async def hotels_options(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('skyscanner-hotels-options', params, response_type=response_type, timeout=timeout, headers=headers)

    async def hotels_price_insights(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('skyscanner-hotels-price-insights', params, response_type=response_type, timeout=timeout, headers=headers)

    async def hotels_prices(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('skyscanner-hotels-prices', params, response_type=response_type, timeout=timeout, headers=headers)

    async def hotels_reviews(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('skyscanner-hotels-reviews', params, response_type=response_type, timeout=timeout, headers=headers)

    async def hotels_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('skyscanner-hotels-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def locales(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('skyscanner-locales', params, response_type=response_type, timeout=timeout, headers=headers)

    async def markets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('skyscanner-markets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def place_entities(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('skyscanner-place-entities', params, response_type=response_type, timeout=timeout, headers=headers)

    async def places_autosuggest(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('skyscanner-places-autosuggest', params, response_type=response_type, timeout=timeout, headers=headers)

    async def savings_generator_destinations(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('skyscanner-savings-generator-destinations', params, response_type=response_type, timeout=timeout, headers=headers)

    async def savings_generator_insights(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('skyscanner-savings-generator-insights', params, response_type=response_type, timeout=timeout, headers=headers)

    async def savings_generator_months(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('skyscanner-savings-generator-months', params, response_type=response_type, timeout=timeout, headers=headers)

    async def savings_generator_origins(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('skyscanner-savings-generator-origins', params, response_type=response_type, timeout=timeout, headers=headers)

    async def savings_generator_settings(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('skyscanner-savings-generator-settings', params, response_type=response_type, timeout=timeout, headers=headers)
