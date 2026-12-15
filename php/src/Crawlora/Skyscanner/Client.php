<?php

declare(strict_types=1);

namespace Crawlora\Skyscanner;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'skyscanner';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 31;
    public const OPERATION_IDS = ["skyscanner-carhire-airport-deals", "skyscanner-carhire-autosuggest", "skyscanner-carhire-city-deals", "skyscanner-currencies", "skyscanner-drops", "skyscanner-flight-board", "skyscanner-flight-status", "skyscanner-flights-explore", "skyscanner-flights-options", "skyscanner-flights-price-calendar", "skyscanner-flights-price-calendar-explore", "skyscanner-flights-price-calendar-months", "skyscanner-flights-search", "skyscanner-home-feed", "skyscanner-hotels-autosuggest", "skyscanner-hotels-detail", "skyscanner-hotels-nearby-pois", "skyscanner-hotels-options", "skyscanner-hotels-price-insights", "skyscanner-hotels-prices", "skyscanner-hotels-reviews", "skyscanner-hotels-search", "skyscanner-locales", "skyscanner-markets", "skyscanner-place-entities", "skyscanner-places-autosuggest", "skyscanner-savings-generator-destinations", "skyscanner-savings-generator-insights", "skyscanner-savings-generator-months", "skyscanner-savings-generator-origins", "skyscanner-savings-generator-settings"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"skyscanner-carhire-airport-deals": {"bodyParam": null, "bodyRequired": false, "id": "skyscanner-carhire-airport-deals", "method": "GET", "params": [{"description": "Three-letter IATA code for an airport with a UK car-hire page; discover codes with places autosuggest", "in": "query", "name": "airport_code", "required": true, "type": "string", "x-example": "LHR"}, {"description": "Airport slug from the Skyscanner car hire page", "in": "query", "name": "slug", "required": true, "type": "string", "x-example": "london-heathrow"}], "path": "/skyscanner/carhire/airport-deals", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "airport_code", "required": true, "type": "string"}, {"in": "query", "name": "slug", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "skyscanner-carhire-autosuggest": {"bodyParam": null, "bodyRequired": false, "id": "skyscanner-carhire-autosuggest", "method": "GET", "params": [{"description": "Pick-up or drop-off text: a city, airport, station or district", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "heathrow"}, {"description": "Market code; defaults to UK", "in": "query", "name": "market", "type": "string", "x-example": "UK"}, {"description": "Locale; defaults to en-GB", "in": "query", "name": "locale", "type": "string", "x-example": "en-GB"}], "path": "/skyscanner/carhire/autosuggest", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}, {"in": "query", "name": "market", "type": "string"}, {"in": "query", "name": "locale", "type": "string"}], "security": ["ApiKeyAuth"]}, "skyscanner-carhire-city-deals": {"bodyParam": null, "bodyRequired": false, "id": "skyscanner-carhire-city-deals", "method": "GET", "params": [{"description": "City entity id from the car hire autosuggest endpoint", "in": "query", "name": "entity_id", "required": true, "type": "string", "x-example": "27539793"}, {"description": "City slug for the page URL, e.g. rome", "in": "query", "name": "slug", "type": "string", "x-example": "rome"}], "path": "/skyscanner/carhire/city-deals", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "entity_id", "required": true, "type": "string"}, {"in": "query", "name": "slug", "type": "string"}], "security": ["ApiKeyAuth"]}, "skyscanner-currencies": {"bodyParam": null, "bodyRequired": false, "id": "skyscanner-currencies", "method": "GET", "params": [], "path": "/skyscanner/currencies", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "skyscanner-drops": {"bodyParam": null, "bodyRequired": false, "id": "skyscanner-drops", "method": "GET", "params": [{"description": "Departure city or airport entity id from skyscanner-places-autosuggest", "in": "query", "name": "origin", "required": true, "type": "string", "x-example": "27544008"}, {"description": "Number of adults; 1-8", "enum": [1, 2, 3, 4, 5, 6, 7, 8], "in": "query", "name": "adults", "type": "integer", "x-example": 1}, {"description": "Comma-separated child ages 0-17, up to 8 children", "in": "query", "name": "children_ages", "type": "string", "x-example": "4,7"}, {"description": "Market from skyscanner-markets; defaults to UK", "in": "query", "name": "market", "type": "string", "x-example": "UK"}, {"description": "Locale from skyscanner-locales; defaults to en-GB", "in": "query", "name": "locale", "type": "string", "x-example": "en-GB"}, {"description": "Currency from skyscanner-currencies; defaults to GBP", "in": "query", "name": "currency", "type": "string", "x-example": "GBP"}], "path": "/skyscanner/drops", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "origin", "required": true, "type": "string"}, {"enum": ["1", "2", "3", "4", "5", "6", "7", "8"], "in": "query", "name": "adults", "type": "integer"}, {"in": "query", "name": "children_ages", "type": "string"}, {"in": "query", "name": "market", "type": "string"}, {"in": "query", "name": "locale", "type": "string"}, {"in": "query", "name": "currency", "type": "string"}], "security": ["ApiKeyAuth"]}, "skyscanner-flight-board": {"bodyParam": null, "bodyRequired": false, "id": "skyscanner-flight-board", "method": "GET", "params": [{"description": "Three-letter IATA airport code such as LHR; entity ids are rejected", "in": "query", "name": "airport", "required": true, "type": "string", "x-example": "LHR"}, {"description": "Board direction", "enum": ["arrivals", "departures"], "in": "query", "name": "direction", "required": true, "type": "string", "x-example": "arrivals"}, {"description": "Market from skyscanner-markets; defaults to UK", "in": "query", "name": "market", "type": "string", "x-example": "UK"}, {"description": "Locale from skyscanner-locales; defaults to en-GB", "in": "query", "name": "locale", "type": "string", "x-example": "en-GB"}, {"description": "Whether each row carries the flight-tracker link; defaults to true", "in": "query", "name": "include_flight_tracker_urls", "type": "boolean", "x-example": true}], "path": "/skyscanner/flights/board", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "airport", "required": true, "type": "string"}, {"enum": ["arrivals", "departures"], "in": "query", "name": "direction", "required": true, "type": "string"}, {"in": "query", "name": "market", "type": "string"}, {"in": "query", "name": "locale", "type": "string"}, {"in": "query", "name": "include_flight_tracker_urls", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "skyscanner-flight-status": {"bodyParam": null, "bodyRequired": false, "id": "skyscanner-flight-status", "method": "GET", "params": [{"description": "Airline designator plus flight number, such as BA287, BAW287 or LH400", "in": "query", "name": "flight_number", "required": true, "type": "string", "x-example": "BA287"}], "path": "/skyscanner/flights/status", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "flight_number", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "skyscanner-flights-explore": {"bodyParam": null, "bodyRequired": false, "id": "skyscanner-flights-explore", "method": "GET", "params": [{"description": "Origin entity id (city or airport) from autosuggest", "in": "query", "name": "origin", "required": true, "type": "string", "x-example": "27544008"}, {"description": "Country entity id (autosuggest type country) to list its cities; omit for everywhere", "in": "query", "name": "destination", "type": "string", "x-example": "29475369"}, {"description": "anytime (default), a month YYYY-MM or a date YYYY-MM-DD", "in": "query", "name": "depart", "type": "string", "x-example": "2027-03"}, {"description": "Omit for one way; anytime, YYYY-MM or YYYY-MM-DD for a return trip", "in": "query", "name": "return", "type": "string", "x-example": "2027-03"}, {"description": "Adults 1-8; defaults to 1", "in": "query", "name": "adults", "type": "integer", "x-example": 1}, {"description": "Comma-separated child ages 0-17", "in": "query", "name": "child_ages", "type": "string", "x-example": "6"}, {"description": "Cabin class; defaults to economy", "enum": ["economy", "premium_economy", "business", "first"], "in": "query", "name": "cabin_class", "type": "string", "x-example": "economy"}, {"description": "Return one explore tab, in its own order", "enum": ["CHEAPEST_FLIGHTS", "DIRECT", "POPULAR", "UNDERRATED_DESTINATIONS", "BEACH", "ART_AND_CULTURE", "GREAT_FOOD", "OUTDOOR_ADVENTURES", "NIGHTLIFE_AND_ENTERTAINMENT"], "in": "query", "name": "bucket", "type": "string", "x-example": "BEACH"}, {"description": "Market code; defaults to UK", "in": "query", "name": "market", "type": "string", "x-example": "UK"}, {"description": "Locale; defaults to en-GB", "in": "query", "name": "locale", "type": "string", "x-example": "en-GB"}, {"description": "Currency code; defaults to GBP", "in": "query", "name": "currency", "type": "string", "x-example": "GBP"}, {"description": "Destinations to return, 1-100; defaults to 100", "in": "query", "name": "limit", "type": "integer", "x-example": 50}, {"description": "Zero-based offset", "in": "query", "name": "offset", "type": "integer", "x-example": 0}], "path": "/skyscanner/flights/explore", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "origin", "required": true, "type": "string"}, {"in": "query", "name": "destination", "type": "string"}, {"in": "query", "name": "depart", "type": "string"}, {"in": "query", "name": "return", "type": "string"}, {"in": "query", "name": "adults", "type": "integer"}, {"in": "query", "name": "child_ages", "type": "string"}, {"enum": ["economy", "premium_economy", "business", "first"], "in": "query", "name": "cabin_class", "type": "string"}, {"enum": ["CHEAPEST_FLIGHTS", "DIRECT", "POPULAR", "UNDERRATED_DESTINATIONS", "BEACH", "ART_AND_CULTURE", "GREAT_FOOD", "OUTDOOR_ADVENTURES", "NIGHTLIFE_AND_ENTERTAINMENT"], "in": "query", "name": "bucket", "type": "string"}, {"in": "query", "name": "market", "type": "string"}, {"in": "query", "name": "locale", "type": "string"}, {"in": "query", "name": "currency", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "offset", "type": "integer"}], "security": ["ApiKeyAuth"]}, "skyscanner-flights-options": {"bodyParam": null, "bodyRequired": false, "id": "skyscanner-flights-options", "method": "GET", "params": [], "path": "/skyscanner/flights/options", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "skyscanner-flights-price-calendar": {"bodyParam": null, "bodyRequired": false, "id": "skyscanner-flights-price-calendar", "method": "GET", "params": [{"description": "Origin sky id from autosuggest", "in": "query", "name": "origin", "required": true, "type": "string", "x-example": "LOND"}, {"description": "Destination sky id from autosuggest", "in": "query", "name": "destination", "required": true, "type": "string", "x-example": "NYCA"}, {"description": "First day YYYY-MM-DD", "in": "query", "name": "from", "type": "string", "x-example": "2027-01-01"}, {"description": "Last day YYYY-MM-DD", "in": "query", "name": "to", "type": "string", "x-example": "2027-01-31"}, {"description": "Market code; defaults to UK", "in": "query", "name": "market", "type": "string", "x-example": "UK"}, {"description": "Locale; defaults to en-GB", "in": "query", "name": "locale", "type": "string", "x-example": "en-GB"}, {"description": "Currency code; defaults to GBP", "in": "query", "name": "currency", "type": "string", "x-example": "GBP"}], "path": "/skyscanner/flights/price-calendar", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "origin", "required": true, "type": "string"}, {"in": "query", "name": "destination", "required": true, "type": "string"}, {"in": "query", "name": "from", "type": "string"}, {"in": "query", "name": "to", "type": "string"}, {"in": "query", "name": "market", "type": "string"}, {"in": "query", "name": "locale", "type": "string"}, {"in": "query", "name": "currency", "type": "string"}], "security": ["ApiKeyAuth"]}, "skyscanner-flights-price-calendar-explore": {"bodyParam": null, "bodyRequired": false, "id": "skyscanner-flights-price-calendar-explore", "method": "GET", "params": [{"description": "Origin entity id from autosuggest", "in": "query", "name": "origin", "required": true, "type": "string", "x-example": "27544008"}, {"description": "Destination entity id (city or airport) from autosuggest", "in": "query", "name": "destination", "required": true, "type": "string", "x-example": "27537542"}, {"description": "First day YYYY-MM-DD; defaults to today; with fixed_departure the chosen departure date", "in": "query", "name": "start_date", "type": "string", "x-example": "2027-02-01"}, {"description": "return (default) or one_way", "enum": ["return", "one_way"], "in": "query", "name": "trip_type", "type": "string", "x-example": "return"}, {"description": "Return trips only: price each return day for the departure on start_date", "in": "query", "name": "fixed_departure", "type": "boolean", "x-example": false}, {"description": "Price direct flights only", "in": "query", "name": "direct_only", "type": "boolean", "x-example": false}, {"description": "Market code; prices differ by market; defaults to UK", "in": "query", "name": "market", "type": "string", "x-example": "UK"}, {"description": "Currency code; defaults to GBP", "in": "query", "name": "currency", "type": "string", "x-example": "GBP"}], "path": "/skyscanner/flights/price-calendar/explore", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "origin", "required": true, "type": "string"}, {"in": "query", "name": "destination", "required": true, "type": "string"}, {"in": "query", "name": "start_date", "type": "string"}, {"enum": ["return", "one_way"], "in": "query", "name": "trip_type", "type": "string"}, {"in": "query", "name": "fixed_departure", "type": "boolean"}, {"in": "query", "name": "direct_only", "type": "boolean"}, {"in": "query", "name": "market", "type": "string"}, {"in": "query", "name": "currency", "type": "string"}], "security": ["ApiKeyAuth"]}, "skyscanner-flights-price-calendar-months": {"bodyParam": null, "bodyRequired": false, "id": "skyscanner-flights-price-calendar-months", "method": "GET", "params": [{"description": "Origin entity id from autosuggest", "in": "query", "name": "origin", "required": true, "type": "string", "x-example": "27544008"}, {"description": "Destination entity id from autosuggest", "in": "query", "name": "destination", "required": true, "type": "string", "x-example": "27537542"}, {"description": "Price direct flights only", "in": "query", "name": "direct_only", "type": "boolean", "x-example": false}, {"description": "Market code; defaults to UK", "in": "query", "name": "market", "type": "string", "x-example": "UK"}, {"description": "Locale; defaults to en-GB", "in": "query", "name": "locale", "type": "string", "x-example": "en-GB"}, {"description": "Currency code; defaults to GBP", "in": "query", "name": "currency", "type": "string", "x-example": "GBP"}], "path": "/skyscanner/flights/price-calendar/months", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "origin", "required": true, "type": "string"}, {"in": "query", "name": "destination", "required": true, "type": "string"}, {"in": "query", "name": "direct_only", "type": "boolean"}, {"in": "query", "name": "market", "type": "string"}, {"in": "query", "name": "locale", "type": "string"}, {"in": "query", "name": "currency", "type": "string"}], "security": ["ApiKeyAuth"]}, "skyscanner-flights-search": {"bodyParam": null, "bodyRequired": false, "id": "skyscanner-flights-search", "method": "GET", "params": [{"description": "Origin entity id (city or airport) from autosuggest; required unless legs is set", "in": "query", "name": "origin", "type": "string", "x-example": "27544008"}, {"description": "Destination entity id; required unless legs is set", "in": "query", "name": "destination", "type": "string", "x-example": "27537542"}, {"description": "Outbound date YYYY-MM-DD; required unless legs is set", "in": "query", "name": "depart_date", "type": "string", "x-example": "2027-01-20"}, {"description": "Return date YYYY-MM-DD for a round trip", "in": "query", "name": "return_date", "type": "string", "x-example": "2027-01-27"}, {"description": "Multi-city legs: origin:destination:YYYY-MM-DD items joined by commas, 2-6 legs", "in": "query", "name": "legs", "type": "string", "x-example": "27544008:27539733:2027-03-10,27539733:27539793:2027-03-14"}, {"description": "Adults 1-8; defaults to 1", "in": "query", "name": "adults", "type": "integer", "x-example": 1}, {"description": "Comma-separated child ages 0-17, up to 8 children", "in": "query", "name": "child_ages", "type": "string", "x-example": "4,9"}, {"description": "Cabin class; defaults to economy", "enum": ["economy", "premium_economy", "business", "first"], "in": "query", "name": "cabin_class", "type": "string", "x-example": "economy"}, {"description": "Also search airports near the origin", "in": "query", "name": "nearby_origin_airports", "type": "boolean", "x-example": false}, {"description": "Also search airports near the destination", "in": "query", "name": "nearby_destination_airports", "type": "boolean", "x-example": false}, {"description": "Only fares including these bags, comma-separated: cabin_bag, checked_bag", "in": "query", "name": "bags", "type": "string", "x-example": "checked_bag"}, {"description": "Market code from the markets endpoint; defaults to UK", "in": "query", "name": "market", "type": "string", "x-example": "UK"}, {"description": "Locale from the locales endpoint; defaults to en-GB", "in": "query", "name": "locale", "type": "string", "x-example": "en-GB"}, {"description": "Currency code from the currencies endpoint; defaults to GBP", "in": "query", "name": "currency", "type": "string", "x-example": "GBP"}, {"description": "Result order; defaults to best", "enum": ["best", "cheapest", "fastest", "departure_outbound_asc", "departure_inbound_asc"], "in": "query", "name": "sort", "type": "string", "x-example": "cheapest"}, {"description": "Keep itineraries whose most-stops leg is one of, comma-separated: direct, one, two_plus", "in": "query", "name": "stops", "type": "string", "x-example": "direct,one"}, {"description": "Keep itineraries flown only by these carrier ids from filter_stats.carriers, comma-separated", "in": "query", "name": "airlines", "type": "string", "x-example": "-32090,-31799"}, {"description": "Keep itineraries whose every segment carrier is in these alliance ids from filter_stats.alliances", "in": "query", "name": "alliances", "type": "string", "x-example": "-31999"}, {"description": "Maximum minutes per leg", "in": "query", "name": "max_duration", "type": "integer", "x-example": 900}, {"description": "First-leg departure window HH:MM-HH:MM", "in": "query", "name": "outbound_departure", "type": "string", "x-example": "06:00-12:00"}, {"description": "Last-leg departure window HH:MM-HH:MM (return trips)", "in": "query", "name": "inbound_departure", "type": "string", "x-example": "12:00-23:59"}, {"description": "Allow connections only at these airport codes from filter_stats.layover_airports", "in": "query", "name": "layover_airports", "type": "string", "x-example": "AMS,DUB"}, {"description": "Maximum minutes per connection", "in": "query", "name": "max_layover", "type": "integer", "x-example": 180}, {"description": "Only itineraries with lower than typical CO2 emissions", "in": "query", "name": "greener_only", "type": "boolean", "x-example": false}, {"description": "Itineraries to return, 1-100; defaults to 20", "in": "query", "name": "limit", "type": "integer", "x-example": 20}, {"description": "Zero-based offset into the filtered, sorted itineraries", "in": "query", "name": "offset", "type": "integer", "x-example": 0}], "path": "/skyscanner/flights/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "origin", "type": "string"}, {"in": "query", "name": "destination", "type": "string"}, {"in": "query", "name": "depart_date", "type": "string"}, {"in": "query", "name": "return_date", "type": "string"}, {"in": "query", "name": "legs", "type": "string"}, {"in": "query", "name": "adults", "type": "integer"}, {"in": "query", "name": "child_ages", "type": "string"}, {"enum": ["economy", "premium_economy", "business", "first"], "in": "query", "name": "cabin_class", "type": "string"}, {"in": "query", "name": "nearby_origin_airports", "type": "boolean"}, {"in": "query", "name": "nearby_destination_airports", "type": "boolean"}, {"in": "query", "name": "bags", "type": "string"}, {"in": "query", "name": "market", "type": "string"}, {"in": "query", "name": "locale", "type": "string"}, {"in": "query", "name": "currency", "type": "string"}, {"enum": ["best", "cheapest", "fastest", "departure_outbound_asc", "departure_inbound_asc"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "stops", "type": "string"}, {"in": "query", "name": "airlines", "type": "string"}, {"in": "query", "name": "alliances", "type": "string"}, {"in": "query", "name": "max_duration", "type": "integer"}, {"in": "query", "name": "outbound_departure", "type": "string"}, {"in": "query", "name": "inbound_departure", "type": "string"}, {"in": "query", "name": "layover_airports", "type": "string"}, {"in": "query", "name": "max_layover", "type": "integer"}, {"in": "query", "name": "greener_only", "type": "boolean"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "offset", "type": "integer"}], "security": ["ApiKeyAuth"]}, "skyscanner-home-feed": {"bodyParam": null, "bodyRequired": false, "id": "skyscanner-home-feed", "method": "GET", "params": [{"description": "Market from skyscanner-markets; defaults to UK", "in": "query", "name": "market", "type": "string", "x-example": "UK"}, {"description": "Locale from skyscanner-locales; defaults to en-GB", "in": "query", "name": "locale", "type": "string", "x-example": "en-GB"}, {"description": "Currency from skyscanner-currencies; defaults to GBP", "in": "query", "name": "currency", "type": "string", "x-example": "GBP"}, {"description": "Optional three-letter city or airport code of the last origin searched", "in": "query", "name": "last_origin", "type": "string", "x-example": "LON"}, {"description": "Optional three-letter city or airport code of the last destination searched", "in": "query", "name": "last_destination", "type": "string", "x-example": "AMS"}, {"description": "Whether the feed may use personalisation; defaults to false", "in": "query", "name": "personalised", "type": "boolean", "x-example": false}, {"description": "Optional sponsored preview id from an upstream campaign: 1-64 letters, digits, dots, colons, underscores or hyphens", "in": "query", "name": "sponsored_preview_id", "type": "string"}], "path": "/skyscanner/home-feed", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "market", "type": "string"}, {"in": "query", "name": "locale", "type": "string"}, {"in": "query", "name": "currency", "type": "string"}, {"in": "query", "name": "last_origin", "type": "string"}, {"in": "query", "name": "last_destination", "type": "string"}, {"in": "query", "name": "personalised", "type": "boolean"}, {"in": "query", "name": "sponsored_preview_id", "type": "string"}], "security": ["ApiKeyAuth"]}, "skyscanner-hotels-autosuggest": {"bodyParam": null, "bodyRequired": false, "id": "skyscanner-hotels-autosuggest", "method": "GET", "params": [{"description": "Destination text: a city, district, landmark, airport or hotel", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "london"}, {"description": "Market code from the markets endpoint; defaults to UK", "in": "query", "name": "market", "type": "string", "x-example": "UK"}, {"description": "Locale from the locales endpoint; defaults to en-GB", "in": "query", "name": "locale", "type": "string", "x-example": "en-GB"}], "path": "/skyscanner/hotels/autosuggest", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}, {"in": "query", "name": "market", "type": "string"}, {"in": "query", "name": "locale", "type": "string"}], "security": ["ApiKeyAuth"]}, "skyscanner-hotels-detail": {"bodyParam": null, "bodyRequired": false, "id": "skyscanner-hotels-detail", "method": "GET", "params": [{"description": "Hotel id from the hotels search (hotels[].id) or a Hotel entity from autosuggest", "in": "query", "name": "hotel_id", "required": true, "type": "string", "x-example": "153315038"}, {"description": "Market code; defaults to UK", "in": "query", "name": "market", "type": "string", "x-example": "UK"}, {"description": "Locale (description language); defaults to en-GB", "in": "query", "name": "locale", "type": "string", "x-example": "en-GB"}, {"description": "Currency code; defaults to GBP", "in": "query", "name": "currency", "type": "string", "x-example": "GBP"}], "path": "/skyscanner/hotels/detail", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "hotel_id", "required": true, "type": "string"}, {"in": "query", "name": "market", "type": "string"}, {"in": "query", "name": "locale", "type": "string"}, {"in": "query", "name": "currency", "type": "string"}], "security": ["ApiKeyAuth"]}, "skyscanner-hotels-nearby-pois": {"bodyParam": null, "bodyRequired": false, "id": "skyscanner-hotels-nearby-pois", "method": "GET", "params": [{"description": "Hotel id from the hotels search; give this or latitude and longitude", "in": "query", "name": "hotel_id", "type": "string", "x-example": "153315038"}, {"description": "Latitude -90 to 90 of the point, with longitude, instead of hotel_id", "in": "query", "name": "latitude", "type": "number", "x-example": 51.4945}, {"description": "Longitude -180 to 180 of the point, with latitude, instead of hotel_id", "in": "query", "name": "longitude", "type": "number", "x-example": -0.2277}, {"description": "City entity id the transportation and airport scopes require; read from the hotel when hotel_id is given", "in": "query", "name": "city_id", "type": "string", "x-example": "27544008"}, {"description": "Numeric entity id of a place to put first in the things-to-do list when it is not already there", "in": "query", "name": "poi_id", "type": "string", "x-example": "206569560"}, {"description": "Comma-separated scopes: poi, transportation, airport; defaults to all three, or poi alone when no city is known", "in": "query", "name": "scopes", "type": "string", "x-example": "poi,transportation,airport"}, {"description": "Locale of the place names; defaults to en-GB", "in": "query", "name": "locale", "type": "string", "x-example": "en-GB"}], "path": "/skyscanner/hotels/nearby-pois", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "hotel_id", "type": "string"}, {"in": "query", "name": "latitude", "type": "number"}, {"in": "query", "name": "longitude", "type": "number"}, {"in": "query", "name": "city_id", "type": "string"}, {"in": "query", "name": "poi_id", "type": "string"}, {"in": "query", "name": "scopes", "type": "string"}, {"in": "query", "name": "locale", "type": "string"}], "security": ["ApiKeyAuth"]}, "skyscanner-hotels-options": {"bodyParam": null, "bodyRequired": false, "id": "skyscanner-hotels-options", "method": "GET", "params": [], "path": "/skyscanner/hotels/options", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "skyscanner-hotels-price-insights": {"bodyParam": null, "bodyRequired": false, "id": "skyscanner-hotels-price-insights", "method": "GET", "params": [{"description": "City, district, airport or hotel entity id", "in": "query", "name": "entity_id", "required": true, "type": "string", "x-example": "27544008"}, {"description": "Entity type; defaults to City", "enum": ["City", "District", "Airport", "Hotel"], "in": "query", "name": "entity_type", "type": "string", "x-example": "City"}, {"description": "Check-in date YYYY-MM-DD", "in": "query", "name": "checkin", "required": true, "type": "string", "x-example": "2027-03-10"}, {"description": "Check-out date YYYY-MM-DD", "in": "query", "name": "checkout", "required": true, "type": "string", "x-example": "2027-03-12"}, {"description": "Nightly price to judge; adds the price level and alternative dates", "in": "query", "name": "baseline_price", "type": "number", "x-example": 150}, {"description": "Market code; defaults to UK", "in": "query", "name": "market", "type": "string", "x-example": "UK"}, {"description": "Locale; defaults to en-GB", "in": "query", "name": "locale", "type": "string", "x-example": "en-GB"}, {"description": "Currency code; defaults to GBP", "in": "query", "name": "currency", "type": "string", "x-example": "GBP"}], "path": "/skyscanner/hotels/price-insights", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "entity_id", "required": true, "type": "string"}, {"enum": ["City", "District", "Airport", "Hotel"], "in": "query", "name": "entity_type", "type": "string"}, {"in": "query", "name": "checkin", "required": true, "type": "string"}, {"in": "query", "name": "checkout", "required": true, "type": "string"}, {"in": "query", "name": "baseline_price", "type": "number"}, {"in": "query", "name": "market", "type": "string"}, {"in": "query", "name": "locale", "type": "string"}, {"in": "query", "name": "currency", "type": "string"}], "security": ["ApiKeyAuth"]}, "skyscanner-hotels-prices": {"bodyParam": null, "bodyRequired": false, "id": "skyscanner-hotels-prices", "method": "GET", "params": [{"description": "Hotel id from the hotels search (hotels[].id)", "in": "query", "name": "hotel_id", "required": true, "type": "string", "x-example": "153315038"}, {"description": "Search destination entity id the hotel was found under; defaults to the hotel id", "in": "query", "name": "entity_id", "type": "string", "x-example": "27544008"}, {"description": "Check-in date YYYY-MM-DD", "in": "query", "name": "checkin", "required": true, "type": "string", "x-example": "2027-03-10"}, {"description": "Check-out date YYYY-MM-DD", "in": "query", "name": "checkout", "required": true, "type": "string", "x-example": "2027-03-12"}, {"description": "Adults 1-10; defaults to 2", "in": "query", "name": "adults", "type": "integer", "x-example": 2}, {"description": "Rooms 1-10; defaults to 1", "in": "query", "name": "rooms", "type": "integer", "x-example": 1}, {"description": "Comma-separated ages 0-17 of up to 5 children", "in": "query", "name": "child_ages", "type": "string", "x-example": "6"}, {"description": "Market code; defaults to UK", "in": "query", "name": "market", "type": "string", "x-example": "UK"}, {"description": "Locale; defaults to en-GB", "in": "query", "name": "locale", "type": "string", "x-example": "en-GB"}, {"description": "Currency code; defaults to GBP", "in": "query", "name": "currency", "type": "string", "x-example": "GBP"}, {"description": "Price per night or for the whole stay; defaults to per_night", "enum": ["per_night", "total"], "in": "query", "name": "price_type", "type": "string", "x-example": "per_night"}, {"description": "Provider ids from the OPTION_KEY_PROVIDER filter, comma-separated", "in": "query", "name": "providers", "type": "string", "x-example": "h_xp"}, {"description": "Room groups from the OPTION_KEY_ROOM_TYPE_GROUP filter, comma-separated", "in": "query", "name": "room_types", "type": "string", "x-example": "twin_room"}, {"description": "Bed types from the OPTION_KEY_BED_TYPE filter, comma-separated", "in": "query", "name": "bed_types", "type": "string", "x-example": "bed_type_double"}, {"description": "Meal plans from the OPTION_KEY_MEAL_PLAN filter, comma-separated", "in": "query", "name": "meal_plans", "type": "string", "x-example": "breakfast_included"}, {"description": "Only rates with free cancellation", "in": "query", "name": "free_cancellation", "type": "boolean", "x-example": false}, {"description": "Only family-friendly rooms", "in": "query", "name": "family_friendly", "type": "boolean", "x-example": false}, {"description": "Minimum stay-total price", "in": "query", "name": "price_min", "type": "number", "x-example": 0}, {"description": "Maximum stay-total price", "in": "query", "name": "price_max", "type": "number", "x-example": 300}], "path": "/skyscanner/hotels/prices", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "hotel_id", "required": true, "type": "string"}, {"in": "query", "name": "entity_id", "type": "string"}, {"in": "query", "name": "checkin", "required": true, "type": "string"}, {"in": "query", "name": "checkout", "required": true, "type": "string"}, {"in": "query", "name": "adults", "type": "integer"}, {"in": "query", "name": "rooms", "type": "integer"}, {"in": "query", "name": "child_ages", "type": "string"}, {"in": "query", "name": "market", "type": "string"}, {"in": "query", "name": "locale", "type": "string"}, {"in": "query", "name": "currency", "type": "string"}, {"enum": ["per_night", "total"], "in": "query", "name": "price_type", "type": "string"}, {"in": "query", "name": "providers", "type": "string"}, {"in": "query", "name": "room_types", "type": "string"}, {"in": "query", "name": "bed_types", "type": "string"}, {"in": "query", "name": "meal_plans", "type": "string"}, {"in": "query", "name": "free_cancellation", "type": "boolean"}, {"in": "query", "name": "family_friendly", "type": "boolean"}, {"in": "query", "name": "price_min", "type": "number"}, {"in": "query", "name": "price_max", "type": "number"}], "security": ["ApiKeyAuth"]}, "skyscanner-hotels-reviews": {"bodyParam": null, "bodyRequired": false, "id": "skyscanner-hotels-reviews", "method": "GET", "params": [{"description": "Hotel id from the hotels search (hotels[].id)", "in": "query", "name": "hotel_id", "required": true, "type": "string", "x-example": "153315038"}, {"description": "Locale reviews are shown in; defaults to en-GB", "in": "query", "name": "locale", "type": "string", "x-example": "en-GB"}, {"description": "Review order; defaults to recommended", "enum": ["recommended", "rating_desc", "rating_asc", "most_recent"], "in": "query", "name": "sort", "type": "string", "x-example": "most_recent"}, {"description": "Traveller rating", "enum": ["rating_excellent", "rating_good", "rating_average", "rating_below_average"], "in": "query", "name": "rating", "type": "string", "x-example": "rating_excellent"}, {"description": "Original review language from the FILTER_TYPE_LOCALE group", "in": "query", "name": "language", "type": "string", "x-example": "fr-FR"}, {"description": "Traveller type", "enum": ["family", "couple", "business", "solo", "group", "other"], "in": "query", "name": "guest_type", "type": "string", "x-example": "family"}, {"description": "Provider id from the FILTER_TYPE_DATA_SOURCE group", "in": "query", "name": "source", "type": "string", "x-example": "h_xp"}, {"description": "Topic tag from the FILTER_TYPE_TAG group", "in": "query", "name": "tag", "type": "string", "x-example": "with_images"}, {"description": "Reviews per page, 1-50; defaults to 10", "in": "query", "name": "limit", "type": "integer", "x-example": 10}, {"description": "Zero-based offset", "in": "query", "name": "offset", "type": "integer", "x-example": 0}], "path": "/skyscanner/hotels/reviews", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "hotel_id", "required": true, "type": "string"}, {"in": "query", "name": "locale", "type": "string"}, {"enum": ["recommended", "rating_desc", "rating_asc", "most_recent"], "in": "query", "name": "sort", "type": "string"}, {"enum": ["rating_excellent", "rating_good", "rating_average", "rating_below_average"], "in": "query", "name": "rating", "type": "string"}, {"in": "query", "name": "language", "type": "string"}, {"enum": ["family", "couple", "business", "solo", "group", "other"], "in": "query", "name": "guest_type", "type": "string"}, {"in": "query", "name": "source", "type": "string"}, {"in": "query", "name": "tag", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "offset", "type": "integer"}], "security": ["ApiKeyAuth"]}, "skyscanner-hotels-search": {"bodyParam": null, "bodyRequired": false, "id": "skyscanner-hotels-search", "method": "GET", "params": [{"description": "Destination entity id from the hotels autosuggest endpoint (city, district, landmark, airport or hotel)", "in": "query", "name": "entity_id", "required": true, "type": "string", "x-example": "27544008"}, {"description": "Check-in date YYYY-MM-DD", "in": "query", "name": "checkin", "required": true, "type": "string", "x-example": "2027-03-10"}, {"description": "Check-out date YYYY-MM-DD after checkin and within a year", "in": "query", "name": "checkout", "required": true, "type": "string", "x-example": "2027-03-12"}, {"description": "Adults 1-10; defaults to 2", "in": "query", "name": "adults", "type": "integer", "x-example": 2}, {"description": "Rooms 1-10, not more than adults; defaults to 1", "in": "query", "name": "rooms", "type": "integer", "x-example": 1}, {"description": "Comma-separated ages 0-17 of up to 5 children", "in": "query", "name": "child_ages", "type": "string", "x-example": "4,9"}, {"description": "Market code; defaults to UK", "in": "query", "name": "market", "type": "string", "x-example": "UK"}, {"description": "Locale; defaults to en-GB", "in": "query", "name": "locale", "type": "string", "x-example": "en-GB"}, {"description": "Currency code; defaults to GBP", "in": "query", "name": "currency", "type": "string", "x-example": "GBP"}, {"description": "Result order; defaults to best", "enum": ["best", "price_asc", "price_desc", "distance", "guest_rating", "stars_desc", "stars_asc"], "in": "query", "name": "sort", "type": "string", "x-example": "price_asc"}, {"description": "Price shown per night or for the whole stay; defaults to per_night", "enum": ["per_night", "total"], "in": "query", "name": "price_type", "type": "string", "x-example": "per_night"}, {"description": "Star ratings to keep, comma-separated 0-5 (0 is unrated)", "in": "query", "name": "stars", "type": "string", "x-example": "4,5"}, {"description": "Minimum traveller score", "enum": ["3", "3.5", "4", "4.5", "5"], "in": "query", "name": "guest_rating", "type": "string", "x-example": "4"}, {"description": "Minimum stay-total price in the requested currency", "in": "query", "name": "price_min", "type": "number", "x-example": 0}, {"description": "Maximum stay-total price in the requested currency", "in": "query", "name": "price_max", "type": "number", "x-example": 400}, {"description": "Only rates with free cancellation", "in": "query", "name": "free_cancellation", "type": "boolean", "x-example": true}, {"description": "Only rates with breakfast included", "in": "query", "name": "breakfast_included", "type": "boolean", "x-example": false}, {"description": "Values from filters.accommodationTypeFilter, comma-separated", "in": "query", "name": "accommodation_types", "type": "string", "x-example": "accom_type_hotels"}, {"description": "Values from filters.amenitiesFilter, comma-separated", "in": "query", "name": "amenities", "type": "string", "x-example": "hotel_amenity_pool"}, {"description": "Values from filters.mealPlanFilter, comma-separated", "in": "query", "name": "meal_plans", "type": "string", "x-example": "breakfast_included"}, {"description": "Values from filters.guestTypeFilter, comma-separated", "in": "query", "name": "guest_types", "type": "string", "x-example": "guest_type_family"}, {"description": "Values from filters.roomTypeFilter, comma-separated", "in": "query", "name": "room_types", "type": "string", "x-example": "room_type_family_room"}, {"description": "Chain ids from filters.chainFilter, comma-separated", "in": "query", "name": "chains", "type": "string", "x-example": "90718422"}, {"description": "Neighbourhood ids from filters.districtFilter, comma-separated", "in": "query", "name": "districts", "type": "string", "x-example": "27562650"}, {"description": "Provider ids from filters.partnerFilter, comma-separated", "in": "query", "name": "partners", "type": "string", "x-example": "h_xp"}, {"description": "Values from filters.hotelLabelFilter, comma-separated", "in": "query", "name": "labels", "type": "string", "x-example": "label_key_near_city_center"}, {"description": "Only hotels with discounts", "in": "query", "name": "discounts_only", "type": "boolean", "x-example": false}, {"description": "Hotels per page, 1-50; defaults to 20", "in": "query", "name": "limit", "type": "integer", "x-example": 20}, {"description": "Zero-based offset", "in": "query", "name": "offset", "type": "integer", "x-example": 0}], "path": "/skyscanner/hotels/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "entity_id", "required": true, "type": "string"}, {"in": "query", "name": "checkin", "required": true, "type": "string"}, {"in": "query", "name": "checkout", "required": true, "type": "string"}, {"in": "query", "name": "adults", "type": "integer"}, {"in": "query", "name": "rooms", "type": "integer"}, {"in": "query", "name": "child_ages", "type": "string"}, {"in": "query", "name": "market", "type": "string"}, {"in": "query", "name": "locale", "type": "string"}, {"in": "query", "name": "currency", "type": "string"}, {"enum": ["best", "price_asc", "price_desc", "distance", "guest_rating", "stars_desc", "stars_asc"], "in": "query", "name": "sort", "type": "string"}, {"enum": ["per_night", "total"], "in": "query", "name": "price_type", "type": "string"}, {"in": "query", "name": "stars", "type": "string"}, {"enum": ["3", "3.5", "4", "4.5", "5"], "in": "query", "name": "guest_rating", "type": "string"}, {"in": "query", "name": "price_min", "type": "number"}, {"in": "query", "name": "price_max", "type": "number"}, {"in": "query", "name": "free_cancellation", "type": "boolean"}, {"in": "query", "name": "breakfast_included", "type": "boolean"}, {"in": "query", "name": "accommodation_types", "type": "string"}, {"in": "query", "name": "amenities", "type": "string"}, {"in": "query", "name": "meal_plans", "type": "string"}, {"in": "query", "name": "guest_types", "type": "string"}, {"in": "query", "name": "room_types", "type": "string"}, {"in": "query", "name": "chains", "type": "string"}, {"in": "query", "name": "districts", "type": "string"}, {"in": "query", "name": "partners", "type": "string"}, {"in": "query", "name": "labels", "type": "string"}, {"in": "query", "name": "discounts_only", "type": "boolean"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "offset", "type": "integer"}], "security": ["ApiKeyAuth"]}, "skyscanner-locales": {"bodyParam": null, "bodyRequired": false, "id": "skyscanner-locales", "method": "GET", "params": [], "path": "/skyscanner/locales", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "skyscanner-markets": {"bodyParam": null, "bodyRequired": false, "id": "skyscanner-markets", "method": "GET", "params": [{"description": "Locale for the translated names; defaults to en-GB", "in": "query", "name": "locale", "type": "string", "x-example": "en-GB"}], "path": "/skyscanner/markets", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "locale", "type": "string"}], "security": ["ApiKeyAuth"]}, "skyscanner-place-entities": {"bodyParam": null, "bodyRequired": false, "id": "skyscanner-place-entities", "method": "GET", "params": [{"description": "Comma-separated entity ids from skyscanner-places-autosuggest, up to 50", "in": "query", "name": "entity_ids", "required": true, "type": "string", "x-example": "27544008,95565050"}, {"description": "Locale for the returned names, from skyscanner-locales; defaults to en-GB", "in": "query", "name": "locale", "type": "string", "x-example": "en-GB"}], "path": "/skyscanner/place-entities", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "entity_ids", "required": true, "type": "string"}, {"in": "query", "name": "locale", "type": "string"}], "security": ["ApiKeyAuth"]}, "skyscanner-places-autosuggest": {"bodyParam": null, "bodyRequired": false, "id": "skyscanner-places-autosuggest", "method": "GET", "params": [{"description": "Place text: a city, airport, airport code or country", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "london"}, {"description": "Rank results the way the destination box does; default false ranks like the origin box", "in": "query", "name": "destination", "type": "boolean", "x-example": false}, {"description": "Only cities and airports (drops countries and general places)", "in": "query", "name": "cities_airports_only", "type": "boolean", "x-example": false}, {"description": "Market code from the markets endpoint; defaults to UK", "in": "query", "name": "market", "type": "string", "x-example": "UK"}, {"description": "Locale from the locales endpoint; defaults to en-GB", "in": "query", "name": "locale", "type": "string", "x-example": "en-GB"}], "path": "/skyscanner/places/autosuggest", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}, {"in": "query", "name": "destination", "type": "boolean"}, {"in": "query", "name": "cities_airports_only", "type": "boolean"}, {"in": "query", "name": "market", "type": "string"}, {"in": "query", "name": "locale", "type": "string"}], "security": ["ApiKeyAuth"]}, "skyscanner-savings-generator-destinations": {"bodyParam": null, "bodyRequired": false, "id": "skyscanner-savings-generator-destinations", "method": "GET", "params": [{"description": "Three-letter origin key from skyscanner-savings-generator-origins", "in": "query", "name": "origin", "required": true, "type": "string", "x-example": "LON"}, {"description": "Zero-based month key from skyscanner-savings-generator-months", "enum": ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11"], "in": "query", "name": "month", "required": true, "type": "string", "x-example": "0"}, {"description": "Option-label locale from skyscanner-savings-generator-settings; defaults to en-GB", "enum": ["en-US", "fr-FR", "nl-NL", "de-DE", "es-ES", "it-IT", "ar-AE", "en-GB", "en-CA", "en-AU", "ko-KR", "en-SG", "en-IN"], "in": "query", "name": "locale", "type": "string", "x-example": "en-GB"}], "path": "/skyscanner/savings-generator/destinations", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "origin", "required": true, "type": "string"}, {"enum": ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11"], "in": "query", "name": "month", "required": true, "type": "string"}, {"enum": ["en-US", "fr-FR", "nl-NL", "de-DE", "es-ES", "it-IT", "ar-AE", "en-GB", "en-CA", "en-AU", "ko-KR", "en-SG", "en-IN"], "in": "query", "name": "locale", "type": "string"}], "security": ["ApiKeyAuth"]}, "skyscanner-savings-generator-insights": {"bodyParam": null, "bodyRequired": false, "id": "skyscanner-savings-generator-insights", "method": "GET", "params": [{"description": "Three-letter origin key from skyscanner-savings-generator-origins", "in": "query", "name": "origin", "required": true, "type": "string", "x-example": "LON"}, {"description": "Three-letter destination code from skyscanner-savings-generator-destinations; use the code before $$ in its key", "in": "query", "name": "destination", "required": true, "type": "string", "x-example": "AMS"}, {"description": "Zero-based month key from skyscanner-savings-generator-months", "enum": ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11"], "in": "query", "name": "month", "required": true, "type": "string", "x-example": "0"}, {"description": "Locale from skyscanner-savings-generator-settings; defaults to en-GB", "enum": ["en-US", "fr-FR", "nl-NL", "de-DE", "es-ES", "it-IT", "ar-AE", "en-GB", "en-CA", "en-AU", "ko-KR", "en-SG", "en-IN"], "in": "query", "name": "locale", "type": "string", "x-example": "en-GB"}, {"description": "Currency from skyscanner-savings-generator-settings; defaults to GBP", "enum": ["GBP", "USD", "EUR", "SAR", "CAD", "AED", "KRW", "SGD", "INR", "AUD"], "in": "query", "name": "currency", "type": "string", "x-example": "GBP"}], "path": "/skyscanner/savings-generator/insights", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "origin", "required": true, "type": "string"}, {"in": "query", "name": "destination", "required": true, "type": "string"}, {"enum": ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11"], "in": "query", "name": "month", "required": true, "type": "string"}, {"enum": ["en-US", "fr-FR", "nl-NL", "de-DE", "es-ES", "it-IT", "ar-AE", "en-GB", "en-CA", "en-AU", "ko-KR", "en-SG", "en-IN"], "in": "query", "name": "locale", "type": "string"}, {"enum": ["GBP", "USD", "EUR", "SAR", "CAD", "AED", "KRW", "SGD", "INR", "AUD"], "in": "query", "name": "currency", "type": "string"}], "security": ["ApiKeyAuth"]}, "skyscanner-savings-generator-months": {"bodyParam": null, "bodyRequired": false, "id": "skyscanner-savings-generator-months", "method": "GET", "params": [{"description": "Option-label locale from skyscanner-savings-generator-settings; defaults to en-GB", "enum": ["en-US", "fr-FR", "nl-NL", "de-DE", "es-ES", "it-IT", "ar-AE", "en-GB", "en-CA", "en-AU", "ko-KR", "en-SG", "en-IN"], "in": "query", "name": "locale", "type": "string", "x-example": "en-GB"}], "path": "/skyscanner/savings-generator/months", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["en-US", "fr-FR", "nl-NL", "de-DE", "es-ES", "it-IT", "ar-AE", "en-GB", "en-CA", "en-AU", "ko-KR", "en-SG", "en-IN"], "in": "query", "name": "locale", "type": "string"}], "security": ["ApiKeyAuth"]}, "skyscanner-savings-generator-origins": {"bodyParam": null, "bodyRequired": false, "id": "skyscanner-savings-generator-origins", "method": "GET", "params": [{"description": "Option-label locale from skyscanner-savings-generator-settings; defaults to en-GB", "enum": ["en-US", "fr-FR", "nl-NL", "de-DE", "es-ES", "it-IT", "ar-AE", "en-GB", "en-CA", "en-AU", "ko-KR", "en-SG", "en-IN"], "in": "query", "name": "locale", "type": "string", "x-example": "en-GB"}], "path": "/skyscanner/savings-generator/origins", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["en-US", "fr-FR", "nl-NL", "de-DE", "es-ES", "it-IT", "ar-AE", "en-GB", "en-CA", "en-AU", "ko-KR", "en-SG", "en-IN"], "in": "query", "name": "locale", "type": "string"}], "security": ["ApiKeyAuth"]}, "skyscanner-savings-generator-settings": {"bodyParam": null, "bodyRequired": false, "id": "skyscanner-savings-generator-settings", "method": "GET", "params": [], "path": "/skyscanner/savings-generator/settings", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-skyscanner-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function carhire_airport_deals(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("skyscanner-carhire-airport-deals", $params, $responseType);
    }
    public function carhire_autosuggest(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("skyscanner-carhire-autosuggest", $params, $responseType);
    }
    public function carhire_city_deals(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("skyscanner-carhire-city-deals", $params, $responseType);
    }
    public function currencies(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("skyscanner-currencies", $params, $responseType);
    }
    public function drops(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("skyscanner-drops", $params, $responseType);
    }
    public function flight_board(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("skyscanner-flight-board", $params, $responseType);
    }
    public function flights_explore(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("skyscanner-flights-explore", $params, $responseType);
    }
    public function flights_options(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("skyscanner-flights-options", $params, $responseType);
    }
    public function flights_price_calendar(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("skyscanner-flights-price-calendar", $params, $responseType);
    }
    public function flights_price_calendar_explore(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("skyscanner-flights-price-calendar-explore", $params, $responseType);
    }
    public function flights_price_calendar_months(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("skyscanner-flights-price-calendar-months", $params, $responseType);
    }
    public function flights_search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("skyscanner-flights-search", $params, $responseType);
    }
    public function flight_status(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("skyscanner-flight-status", $params, $responseType);
    }
    public function home_feed(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("skyscanner-home-feed", $params, $responseType);
    }
    public function hotels_autosuggest(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("skyscanner-hotels-autosuggest", $params, $responseType);
    }
    public function hotels_detail(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("skyscanner-hotels-detail", $params, $responseType);
    }
    public function hotels_nearby_pois(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("skyscanner-hotels-nearby-pois", $params, $responseType);
    }
    public function hotels_options(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("skyscanner-hotels-options", $params, $responseType);
    }
    public function hotels_price_insights(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("skyscanner-hotels-price-insights", $params, $responseType);
    }
    public function hotels_prices(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("skyscanner-hotels-prices", $params, $responseType);
    }
    public function hotels_reviews(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("skyscanner-hotels-reviews", $params, $responseType);
    }
    public function hotels_search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("skyscanner-hotels-search", $params, $responseType);
    }
    public function locales(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("skyscanner-locales", $params, $responseType);
    }
    public function markets(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("skyscanner-markets", $params, $responseType);
    }
    public function place_entities(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("skyscanner-place-entities", $params, $responseType);
    }
    public function places_autosuggest(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("skyscanner-places-autosuggest", $params, $responseType);
    }
    public function savings_generator_destinations(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("skyscanner-savings-generator-destinations", $params, $responseType);
    }
    public function savings_generator_insights(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("skyscanner-savings-generator-insights", $params, $responseType);
    }
    public function savings_generator_months(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("skyscanner-savings-generator-months", $params, $responseType);
    }
    public function savings_generator_origins(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("skyscanner-savings-generator-origins", $params, $responseType);
    }
    public function savings_generator_settings(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("skyscanner-savings-generator-settings", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}
