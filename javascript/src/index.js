import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class SkyscannerClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-skyscanner-js/0.1.0" });
    this["carhireAirportDeals"] = (...args) => this.request("skyscanner-carhire-airport-deals", ...args);
    this["carhireAutosuggest"] = (...args) => this.request("skyscanner-carhire-autosuggest", ...args);
    this["carhireCityDeals"] = (...args) => this.request("skyscanner-carhire-city-deals", ...args);
    this["currencies"] = (...args) => this.request("skyscanner-currencies", ...args);
    this["drops"] = (...args) => this.request("skyscanner-drops", ...args);
    this["flightBoard"] = (...args) => this.request("skyscanner-flight-board", ...args);
    this["flightsExplore"] = (...args) => this.request("skyscanner-flights-explore", ...args);
    this["flightsOptions"] = (...args) => this.request("skyscanner-flights-options", ...args);
    this["flightsPriceCalendar"] = (...args) => this.request("skyscanner-flights-price-calendar", ...args);
    this["flightsPriceCalendarExplore"] = (...args) => this.request("skyscanner-flights-price-calendar-explore", ...args);
    this["flightsPriceCalendarMonths"] = (...args) => this.request("skyscanner-flights-price-calendar-months", ...args);
    this["flightsSearch"] = (...args) => this.request("skyscanner-flights-search", ...args);
    this["flightStatus"] = (...args) => this.request("skyscanner-flight-status", ...args);
    this["homeFeed"] = (...args) => this.request("skyscanner-home-feed", ...args);
    this["hotelsAutosuggest"] = (...args) => this.request("skyscanner-hotels-autosuggest", ...args);
    this["hotelsDetail"] = (...args) => this.request("skyscanner-hotels-detail", ...args);
    this["hotelsNearbyPois"] = (...args) => this.request("skyscanner-hotels-nearby-pois", ...args);
    this["hotelsOptions"] = (...args) => this.request("skyscanner-hotels-options", ...args);
    this["hotelsPriceInsights"] = (...args) => this.request("skyscanner-hotels-price-insights", ...args);
    this["hotelsPrices"] = (...args) => this.request("skyscanner-hotels-prices", ...args);
    this["hotelsReviews"] = (...args) => this.request("skyscanner-hotels-reviews", ...args);
    this["hotelsSearch"] = (...args) => this.request("skyscanner-hotels-search", ...args);
    this["locales"] = (...args) => this.request("skyscanner-locales", ...args);
    this["markets"] = (...args) => this.request("skyscanner-markets", ...args);
    this["placeEntities"] = (...args) => this.request("skyscanner-place-entities", ...args);
    this["placesAutosuggest"] = (...args) => this.request("skyscanner-places-autosuggest", ...args);
    this["savingsGeneratorDestinations"] = (...args) => this.request("skyscanner-savings-generator-destinations", ...args);
    this["savingsGeneratorInsights"] = (...args) => this.request("skyscanner-savings-generator-insights", ...args);
    this["savingsGeneratorMonths"] = (...args) => this.request("skyscanner-savings-generator-months", ...args);
    this["savingsGeneratorOrigins"] = (...args) => this.request("skyscanner-savings-generator-origins", ...args);
    this["savingsGeneratorSettings"] = (...args) => this.request("skyscanner-savings-generator-settings", ...args);
  }
}

export { SkyscannerClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default SkyscannerClient;
