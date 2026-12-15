package net.crawlora.skyscanner;

import net.crawlora.Json;

import java.io.IOException;
import java.net.URI;
import java.net.URLEncoder;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.charset.StandardCharsets;
import java.time.Duration;
import java.util.ArrayList;
import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.Set;
import java.util.TreeSet;

/** Client for the Skyscanner endpoints hosted by Crawlora. */
public final class Client implements AutoCloseable {
    public static final String DEFAULT_BASE_URL = "https://api.crawlora.net/api/v1";
    public static final int OPERATION_COUNT = 31;
    public static final List<String> OPERATION_IDS = List.of(
            "skyscanner-carhire-airport-deals",
            "skyscanner-carhire-autosuggest",
            "skyscanner-carhire-city-deals",
            "skyscanner-currencies",
            "skyscanner-drops",
            "skyscanner-flight-board",
            "skyscanner-flight-status",
            "skyscanner-flights-explore",
            "skyscanner-flights-options",
            "skyscanner-flights-price-calendar",
            "skyscanner-flights-price-calendar-explore",
            "skyscanner-flights-price-calendar-months",
            "skyscanner-flights-search",
            "skyscanner-home-feed",
            "skyscanner-hotels-autosuggest",
            "skyscanner-hotels-detail",
            "skyscanner-hotels-nearby-pois",
            "skyscanner-hotels-options",
            "skyscanner-hotels-price-insights",
            "skyscanner-hotels-prices",
            "skyscanner-hotels-reviews",
            "skyscanner-hotels-search",
            "skyscanner-locales",
            "skyscanner-markets",
            "skyscanner-place-entities",
            "skyscanner-places-autosuggest",
            "skyscanner-savings-generator-destinations",
            "skyscanner-savings-generator-insights",
            "skyscanner-savings-generator-months",
            "skyscanner-savings-generator-origins",
            "skyscanner-savings-generator-settings"
    );

    private static final Map<String, Operation> OPERATIONS;
    static {
        Map<String, Operation> operations = new LinkedHashMap<>();
        operations.put("skyscanner-carhire-airport-deals", new Operation("skyscanner-carhire-airport-deals", "GET", "/skyscanner/carhire/airport-deals", Map.ofEntries(Map.entry("airport_code", new Param("airport_code", "query", true, "string", List.of(), "csv")), Map.entry("slug", new Param("slug", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("skyscanner-carhire-autosuggest", new Operation("skyscanner-carhire-autosuggest", "GET", "/skyscanner/carhire/autosuggest", Map.ofEntries(Map.entry("query", new Param("query", "query", true, "string", List.of(), "csv")), Map.entry("market", new Param("market", "query", false, "string", List.of(), "csv")), Map.entry("locale", new Param("locale", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("skyscanner-carhire-city-deals", new Operation("skyscanner-carhire-city-deals", "GET", "/skyscanner/carhire/city-deals", Map.ofEntries(Map.entry("entity_id", new Param("entity_id", "query", true, "string", List.of(), "csv")), Map.entry("slug", new Param("slug", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("skyscanner-currencies", new Operation("skyscanner-currencies", "GET", "/skyscanner/currencies", Map.of(), List.of("application/json")));
        operations.put("skyscanner-drops", new Operation("skyscanner-drops", "GET", "/skyscanner/drops", Map.ofEntries(Map.entry("origin", new Param("origin", "query", true, "string", List.of(), "csv")), Map.entry("adults", new Param("adults", "query", false, "integer", List.of("1", "2", "3", "4", "5", "6", "7", "8"), "csv")), Map.entry("children_ages", new Param("children_ages", "query", false, "string", List.of(), "csv")), Map.entry("market", new Param("market", "query", false, "string", List.of(), "csv")), Map.entry("locale", new Param("locale", "query", false, "string", List.of(), "csv")), Map.entry("currency", new Param("currency", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("skyscanner-flight-board", new Operation("skyscanner-flight-board", "GET", "/skyscanner/flights/board", Map.ofEntries(Map.entry("airport", new Param("airport", "query", true, "string", List.of(), "csv")), Map.entry("direction", new Param("direction", "query", true, "string", List.of("arrivals", "departures"), "csv")), Map.entry("market", new Param("market", "query", false, "string", List.of(), "csv")), Map.entry("locale", new Param("locale", "query", false, "string", List.of(), "csv")), Map.entry("include_flight_tracker_urls", new Param("include_flight_tracker_urls", "query", false, "boolean", List.of(), "csv"))), List.of("application/json")));
        operations.put("skyscanner-flights-explore", new Operation("skyscanner-flights-explore", "GET", "/skyscanner/flights/explore", Map.ofEntries(Map.entry("origin", new Param("origin", "query", true, "string", List.of(), "csv")), Map.entry("destination", new Param("destination", "query", false, "string", List.of(), "csv")), Map.entry("depart", new Param("depart", "query", false, "string", List.of(), "csv")), Map.entry("return", new Param("return", "query", false, "string", List.of(), "csv")), Map.entry("adults", new Param("adults", "query", false, "integer", List.of(), "csv")), Map.entry("child_ages", new Param("child_ages", "query", false, "string", List.of(), "csv")), Map.entry("cabin_class", new Param("cabin_class", "query", false, "string", List.of("economy", "premium_economy", "business", "first"), "csv")), Map.entry("bucket", new Param("bucket", "query", false, "string", List.of("CHEAPEST_FLIGHTS", "DIRECT", "POPULAR", "UNDERRATED_DESTINATIONS", "BEACH", "ART_AND_CULTURE", "GREAT_FOOD", "OUTDOOR_ADVENTURES", "NIGHTLIFE_AND_ENTERTAINMENT"), "csv")), Map.entry("market", new Param("market", "query", false, "string", List.of(), "csv")), Map.entry("locale", new Param("locale", "query", false, "string", List.of(), "csv")), Map.entry("currency", new Param("currency", "query", false, "string", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("offset", new Param("offset", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("skyscanner-flights-options", new Operation("skyscanner-flights-options", "GET", "/skyscanner/flights/options", Map.of(), List.of("application/json")));
        operations.put("skyscanner-flights-price-calendar", new Operation("skyscanner-flights-price-calendar", "GET", "/skyscanner/flights/price-calendar", Map.ofEntries(Map.entry("origin", new Param("origin", "query", true, "string", List.of(), "csv")), Map.entry("destination", new Param("destination", "query", true, "string", List.of(), "csv")), Map.entry("from", new Param("from", "query", false, "string", List.of(), "csv")), Map.entry("to", new Param("to", "query", false, "string", List.of(), "csv")), Map.entry("market", new Param("market", "query", false, "string", List.of(), "csv")), Map.entry("locale", new Param("locale", "query", false, "string", List.of(), "csv")), Map.entry("currency", new Param("currency", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("skyscanner-flights-price-calendar-explore", new Operation("skyscanner-flights-price-calendar-explore", "GET", "/skyscanner/flights/price-calendar/explore", Map.ofEntries(Map.entry("origin", new Param("origin", "query", true, "string", List.of(), "csv")), Map.entry("destination", new Param("destination", "query", true, "string", List.of(), "csv")), Map.entry("start_date", new Param("start_date", "query", false, "string", List.of(), "csv")), Map.entry("trip_type", new Param("trip_type", "query", false, "string", List.of("return", "one_way"), "csv")), Map.entry("fixed_departure", new Param("fixed_departure", "query", false, "boolean", List.of(), "csv")), Map.entry("direct_only", new Param("direct_only", "query", false, "boolean", List.of(), "csv")), Map.entry("market", new Param("market", "query", false, "string", List.of(), "csv")), Map.entry("currency", new Param("currency", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("skyscanner-flights-price-calendar-months", new Operation("skyscanner-flights-price-calendar-months", "GET", "/skyscanner/flights/price-calendar/months", Map.ofEntries(Map.entry("origin", new Param("origin", "query", true, "string", List.of(), "csv")), Map.entry("destination", new Param("destination", "query", true, "string", List.of(), "csv")), Map.entry("direct_only", new Param("direct_only", "query", false, "boolean", List.of(), "csv")), Map.entry("market", new Param("market", "query", false, "string", List.of(), "csv")), Map.entry("locale", new Param("locale", "query", false, "string", List.of(), "csv")), Map.entry("currency", new Param("currency", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("skyscanner-flights-search", new Operation("skyscanner-flights-search", "GET", "/skyscanner/flights/search", Map.ofEntries(Map.entry("origin", new Param("origin", "query", false, "string", List.of(), "csv")), Map.entry("destination", new Param("destination", "query", false, "string", List.of(), "csv")), Map.entry("depart_date", new Param("depart_date", "query", false, "string", List.of(), "csv")), Map.entry("return_date", new Param("return_date", "query", false, "string", List.of(), "csv")), Map.entry("legs", new Param("legs", "query", false, "string", List.of(), "csv")), Map.entry("adults", new Param("adults", "query", false, "integer", List.of(), "csv")), Map.entry("child_ages", new Param("child_ages", "query", false, "string", List.of(), "csv")), Map.entry("cabin_class", new Param("cabin_class", "query", false, "string", List.of("economy", "premium_economy", "business", "first"), "csv")), Map.entry("nearby_origin_airports", new Param("nearby_origin_airports", "query", false, "boolean", List.of(), "csv")), Map.entry("nearby_destination_airports", new Param("nearby_destination_airports", "query", false, "boolean", List.of(), "csv")), Map.entry("bags", new Param("bags", "query", false, "string", List.of(), "csv")), Map.entry("market", new Param("market", "query", false, "string", List.of(), "csv")), Map.entry("locale", new Param("locale", "query", false, "string", List.of(), "csv")), Map.entry("currency", new Param("currency", "query", false, "string", List.of(), "csv")), Map.entry("sort", new Param("sort", "query", false, "string", List.of("best", "cheapest", "fastest", "departure_outbound_asc", "departure_inbound_asc"), "csv")), Map.entry("stops", new Param("stops", "query", false, "string", List.of(), "csv")), Map.entry("airlines", new Param("airlines", "query", false, "string", List.of(), "csv")), Map.entry("alliances", new Param("alliances", "query", false, "string", List.of(), "csv")), Map.entry("max_duration", new Param("max_duration", "query", false, "integer", List.of(), "csv")), Map.entry("outbound_departure", new Param("outbound_departure", "query", false, "string", List.of(), "csv")), Map.entry("inbound_departure", new Param("inbound_departure", "query", false, "string", List.of(), "csv")), Map.entry("layover_airports", new Param("layover_airports", "query", false, "string", List.of(), "csv")), Map.entry("max_layover", new Param("max_layover", "query", false, "integer", List.of(), "csv")), Map.entry("greener_only", new Param("greener_only", "query", false, "boolean", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("offset", new Param("offset", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("skyscanner-flight-status", new Operation("skyscanner-flight-status", "GET", "/skyscanner/flights/status", Map.ofEntries(Map.entry("flight_number", new Param("flight_number", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("skyscanner-home-feed", new Operation("skyscanner-home-feed", "GET", "/skyscanner/home-feed", Map.ofEntries(Map.entry("market", new Param("market", "query", false, "string", List.of(), "csv")), Map.entry("locale", new Param("locale", "query", false, "string", List.of(), "csv")), Map.entry("currency", new Param("currency", "query", false, "string", List.of(), "csv")), Map.entry("last_origin", new Param("last_origin", "query", false, "string", List.of(), "csv")), Map.entry("last_destination", new Param("last_destination", "query", false, "string", List.of(), "csv")), Map.entry("personalised", new Param("personalised", "query", false, "boolean", List.of(), "csv")), Map.entry("sponsored_preview_id", new Param("sponsored_preview_id", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("skyscanner-hotels-autosuggest", new Operation("skyscanner-hotels-autosuggest", "GET", "/skyscanner/hotels/autosuggest", Map.ofEntries(Map.entry("query", new Param("query", "query", true, "string", List.of(), "csv")), Map.entry("market", new Param("market", "query", false, "string", List.of(), "csv")), Map.entry("locale", new Param("locale", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("skyscanner-hotels-detail", new Operation("skyscanner-hotels-detail", "GET", "/skyscanner/hotels/detail", Map.ofEntries(Map.entry("hotel_id", new Param("hotel_id", "query", true, "string", List.of(), "csv")), Map.entry("market", new Param("market", "query", false, "string", List.of(), "csv")), Map.entry("locale", new Param("locale", "query", false, "string", List.of(), "csv")), Map.entry("currency", new Param("currency", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("skyscanner-hotels-nearby-pois", new Operation("skyscanner-hotels-nearby-pois", "GET", "/skyscanner/hotels/nearby-pois", Map.ofEntries(Map.entry("hotel_id", new Param("hotel_id", "query", false, "string", List.of(), "csv")), Map.entry("latitude", new Param("latitude", "query", false, "number", List.of(), "csv")), Map.entry("longitude", new Param("longitude", "query", false, "number", List.of(), "csv")), Map.entry("city_id", new Param("city_id", "query", false, "string", List.of(), "csv")), Map.entry("poi_id", new Param("poi_id", "query", false, "string", List.of(), "csv")), Map.entry("scopes", new Param("scopes", "query", false, "string", List.of(), "csv")), Map.entry("locale", new Param("locale", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("skyscanner-hotels-options", new Operation("skyscanner-hotels-options", "GET", "/skyscanner/hotels/options", Map.of(), List.of("application/json")));
        operations.put("skyscanner-hotels-price-insights", new Operation("skyscanner-hotels-price-insights", "GET", "/skyscanner/hotels/price-insights", Map.ofEntries(Map.entry("entity_id", new Param("entity_id", "query", true, "string", List.of(), "csv")), Map.entry("entity_type", new Param("entity_type", "query", false, "string", List.of("City", "District", "Airport", "Hotel"), "csv")), Map.entry("checkin", new Param("checkin", "query", true, "string", List.of(), "csv")), Map.entry("checkout", new Param("checkout", "query", true, "string", List.of(), "csv")), Map.entry("baseline_price", new Param("baseline_price", "query", false, "number", List.of(), "csv")), Map.entry("market", new Param("market", "query", false, "string", List.of(), "csv")), Map.entry("locale", new Param("locale", "query", false, "string", List.of(), "csv")), Map.entry("currency", new Param("currency", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("skyscanner-hotels-prices", new Operation("skyscanner-hotels-prices", "GET", "/skyscanner/hotels/prices", Map.ofEntries(Map.entry("hotel_id", new Param("hotel_id", "query", true, "string", List.of(), "csv")), Map.entry("entity_id", new Param("entity_id", "query", false, "string", List.of(), "csv")), Map.entry("checkin", new Param("checkin", "query", true, "string", List.of(), "csv")), Map.entry("checkout", new Param("checkout", "query", true, "string", List.of(), "csv")), Map.entry("adults", new Param("adults", "query", false, "integer", List.of(), "csv")), Map.entry("rooms", new Param("rooms", "query", false, "integer", List.of(), "csv")), Map.entry("child_ages", new Param("child_ages", "query", false, "string", List.of(), "csv")), Map.entry("market", new Param("market", "query", false, "string", List.of(), "csv")), Map.entry("locale", new Param("locale", "query", false, "string", List.of(), "csv")), Map.entry("currency", new Param("currency", "query", false, "string", List.of(), "csv")), Map.entry("price_type", new Param("price_type", "query", false, "string", List.of("per_night", "total"), "csv")), Map.entry("providers", new Param("providers", "query", false, "string", List.of(), "csv")), Map.entry("room_types", new Param("room_types", "query", false, "string", List.of(), "csv")), Map.entry("bed_types", new Param("bed_types", "query", false, "string", List.of(), "csv")), Map.entry("meal_plans", new Param("meal_plans", "query", false, "string", List.of(), "csv")), Map.entry("free_cancellation", new Param("free_cancellation", "query", false, "boolean", List.of(), "csv")), Map.entry("family_friendly", new Param("family_friendly", "query", false, "boolean", List.of(), "csv")), Map.entry("price_min", new Param("price_min", "query", false, "number", List.of(), "csv")), Map.entry("price_max", new Param("price_max", "query", false, "number", List.of(), "csv"))), List.of("application/json")));
        operations.put("skyscanner-hotels-reviews", new Operation("skyscanner-hotels-reviews", "GET", "/skyscanner/hotels/reviews", Map.ofEntries(Map.entry("hotel_id", new Param("hotel_id", "query", true, "string", List.of(), "csv")), Map.entry("locale", new Param("locale", "query", false, "string", List.of(), "csv")), Map.entry("sort", new Param("sort", "query", false, "string", List.of("recommended", "rating_desc", "rating_asc", "most_recent"), "csv")), Map.entry("rating", new Param("rating", "query", false, "string", List.of("rating_excellent", "rating_good", "rating_average", "rating_below_average"), "csv")), Map.entry("language", new Param("language", "query", false, "string", List.of(), "csv")), Map.entry("guest_type", new Param("guest_type", "query", false, "string", List.of("family", "couple", "business", "solo", "group", "other"), "csv")), Map.entry("source", new Param("source", "query", false, "string", List.of(), "csv")), Map.entry("tag", new Param("tag", "query", false, "string", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("offset", new Param("offset", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("skyscanner-hotels-search", new Operation("skyscanner-hotels-search", "GET", "/skyscanner/hotels/search", Map.ofEntries(Map.entry("entity_id", new Param("entity_id", "query", true, "string", List.of(), "csv")), Map.entry("checkin", new Param("checkin", "query", true, "string", List.of(), "csv")), Map.entry("checkout", new Param("checkout", "query", true, "string", List.of(), "csv")), Map.entry("adults", new Param("adults", "query", false, "integer", List.of(), "csv")), Map.entry("rooms", new Param("rooms", "query", false, "integer", List.of(), "csv")), Map.entry("child_ages", new Param("child_ages", "query", false, "string", List.of(), "csv")), Map.entry("market", new Param("market", "query", false, "string", List.of(), "csv")), Map.entry("locale", new Param("locale", "query", false, "string", List.of(), "csv")), Map.entry("currency", new Param("currency", "query", false, "string", List.of(), "csv")), Map.entry("sort", new Param("sort", "query", false, "string", List.of("best", "price_asc", "price_desc", "distance", "guest_rating", "stars_desc", "stars_asc"), "csv")), Map.entry("price_type", new Param("price_type", "query", false, "string", List.of("per_night", "total"), "csv")), Map.entry("stars", new Param("stars", "query", false, "string", List.of(), "csv")), Map.entry("guest_rating", new Param("guest_rating", "query", false, "string", List.of("3", "3.5", "4", "4.5", "5"), "csv")), Map.entry("price_min", new Param("price_min", "query", false, "number", List.of(), "csv")), Map.entry("price_max", new Param("price_max", "query", false, "number", List.of(), "csv")), Map.entry("free_cancellation", new Param("free_cancellation", "query", false, "boolean", List.of(), "csv")), Map.entry("breakfast_included", new Param("breakfast_included", "query", false, "boolean", List.of(), "csv")), Map.entry("accommodation_types", new Param("accommodation_types", "query", false, "string", List.of(), "csv")), Map.entry("amenities", new Param("amenities", "query", false, "string", List.of(), "csv")), Map.entry("meal_plans", new Param("meal_plans", "query", false, "string", List.of(), "csv")), Map.entry("guest_types", new Param("guest_types", "query", false, "string", List.of(), "csv")), Map.entry("room_types", new Param("room_types", "query", false, "string", List.of(), "csv")), Map.entry("chains", new Param("chains", "query", false, "string", List.of(), "csv")), Map.entry("districts", new Param("districts", "query", false, "string", List.of(), "csv")), Map.entry("partners", new Param("partners", "query", false, "string", List.of(), "csv")), Map.entry("labels", new Param("labels", "query", false, "string", List.of(), "csv")), Map.entry("discounts_only", new Param("discounts_only", "query", false, "boolean", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("offset", new Param("offset", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("skyscanner-locales", new Operation("skyscanner-locales", "GET", "/skyscanner/locales", Map.of(), List.of("application/json")));
        operations.put("skyscanner-markets", new Operation("skyscanner-markets", "GET", "/skyscanner/markets", Map.ofEntries(Map.entry("locale", new Param("locale", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("skyscanner-place-entities", new Operation("skyscanner-place-entities", "GET", "/skyscanner/place-entities", Map.ofEntries(Map.entry("entity_ids", new Param("entity_ids", "query", true, "string", List.of(), "csv")), Map.entry("locale", new Param("locale", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("skyscanner-places-autosuggest", new Operation("skyscanner-places-autosuggest", "GET", "/skyscanner/places/autosuggest", Map.ofEntries(Map.entry("query", new Param("query", "query", true, "string", List.of(), "csv")), Map.entry("destination", new Param("destination", "query", false, "boolean", List.of(), "csv")), Map.entry("cities_airports_only", new Param("cities_airports_only", "query", false, "boolean", List.of(), "csv")), Map.entry("market", new Param("market", "query", false, "string", List.of(), "csv")), Map.entry("locale", new Param("locale", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("skyscanner-savings-generator-destinations", new Operation("skyscanner-savings-generator-destinations", "GET", "/skyscanner/savings-generator/destinations", Map.ofEntries(Map.entry("origin", new Param("origin", "query", true, "string", List.of(), "csv")), Map.entry("month", new Param("month", "query", true, "string", List.of("0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11"), "csv")), Map.entry("locale", new Param("locale", "query", false, "string", List.of("en-US", "fr-FR", "nl-NL", "de-DE", "es-ES", "it-IT", "ar-AE", "en-GB", "en-CA", "en-AU", "ko-KR", "en-SG", "en-IN"), "csv"))), List.of("application/json")));
        operations.put("skyscanner-savings-generator-insights", new Operation("skyscanner-savings-generator-insights", "GET", "/skyscanner/savings-generator/insights", Map.ofEntries(Map.entry("origin", new Param("origin", "query", true, "string", List.of(), "csv")), Map.entry("destination", new Param("destination", "query", true, "string", List.of(), "csv")), Map.entry("month", new Param("month", "query", true, "string", List.of("0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11"), "csv")), Map.entry("locale", new Param("locale", "query", false, "string", List.of("en-US", "fr-FR", "nl-NL", "de-DE", "es-ES", "it-IT", "ar-AE", "en-GB", "en-CA", "en-AU", "ko-KR", "en-SG", "en-IN"), "csv")), Map.entry("currency", new Param("currency", "query", false, "string", List.of("GBP", "USD", "EUR", "SAR", "CAD", "AED", "KRW", "SGD", "INR", "AUD"), "csv"))), List.of("application/json")));
        operations.put("skyscanner-savings-generator-months", new Operation("skyscanner-savings-generator-months", "GET", "/skyscanner/savings-generator/months", Map.ofEntries(Map.entry("locale", new Param("locale", "query", false, "string", List.of("en-US", "fr-FR", "nl-NL", "de-DE", "es-ES", "it-IT", "ar-AE", "en-GB", "en-CA", "en-AU", "ko-KR", "en-SG", "en-IN"), "csv"))), List.of("application/json")));
        operations.put("skyscanner-savings-generator-origins", new Operation("skyscanner-savings-generator-origins", "GET", "/skyscanner/savings-generator/origins", Map.ofEntries(Map.entry("locale", new Param("locale", "query", false, "string", List.of("en-US", "fr-FR", "nl-NL", "de-DE", "es-ES", "it-IT", "ar-AE", "en-GB", "en-CA", "en-AU", "ko-KR", "en-SG", "en-IN"), "csv"))), List.of("application/json")));
        operations.put("skyscanner-savings-generator-settings", new Operation("skyscanner-savings-generator-settings", "GET", "/skyscanner/savings-generator/settings", Map.of(), List.of("application/json")));
        OPERATIONS = Collections.unmodifiableMap(operations);
    }

    private final String apiKey;
    private final String baseUrl;
    private final Duration timeout;
    private final HttpClient http;
    private volatile boolean closed;

    /** Create a client using Crawlora's hosted API and the default 30 second timeout. */
    public Client(String apiKey) {
        this(apiKey, DEFAULT_BASE_URL, Duration.ofSeconds(30));
    }

    /** Create a client with an explicit hosted API base URL and request timeout. */
    public Client(String apiKey, String baseUrl, Duration timeout) {
        if (apiKey == null || apiKey.isBlank()) throw new IllegalArgumentException("apiKey is required");
        if (baseUrl == null || baseUrl.isBlank()) throw new IllegalArgumentException("baseUrl is required");
        this.apiKey = apiKey;
        this.baseUrl = baseUrl.replaceAll("/+$", "");
        this.timeout = Objects.requireNonNull(timeout, "timeout");
        if (timeout.isZero() || timeout.isNegative()) throw new IllegalArgumentException("timeout must be positive");
        this.http = HttpClient.newBuilder().connectTimeout(timeout).build();
    }

    public String getBaseUrl() { return baseUrl; }
    public Duration getTimeout() { return timeout; }
    public int getOperationCount() { return OPERATION_COUNT; }
    public List<String> getOperationIds() { return OPERATION_IDS; }
    public static Map<String, Operation> operations() { return OPERATIONS; }

    /** Dispatch a selected operation by id. Parameters use the exact OpenAPI names. */
    public Object request(String operationId, Map<String, ?> params) {
        if (closed) throw new IllegalStateException("client is closed");
        Operation operation = OPERATIONS.get(operationId);
        if (operation == null) throw new IllegalArgumentException("unknown Skyscanner operation: " + operationId);
        Map<String, ?> values = params == null ? Map.of() : params;
        boolean post = operation.method().equals("POST");
        Set<String> unknown = new TreeSet<>(values.keySet());
        unknown.removeAll(operation.params().keySet());
        // POST operations take their JSON body under the body parameter name or "body".
        if (post) {
            unknown.remove("body");
            unknown.remove(operation.bodyParam());
        }
        if (!unknown.isEmpty()) throw new IllegalArgumentException("unknown parameters for " + operationId + ": " + unknown);

        String path = operation.path();
        List<Map.Entry<String, String>> query = new ArrayList<>();
        for (Param param : operation.params().values()) {
            Object value = values.get(param.name());
            if (value == null) {
                if (param.required()) throw new IllegalArgumentException("missing required parameter: " + param.name());
                continue;
            }
            validateEnum(param, value);
            if (param.location().equals("path")) {
                path = path.replace("{" + param.name() + "}", pathEncode(value.toString()));
            } else {
                addQuery(query, param, value);
            }
        }
        if (path.matches(".*\\{[^}]+}.*")) throw new IllegalArgumentException("missing path parameter for " + operationId);
        StringBuilder url = new StringBuilder(baseUrl).append(path);
        for (int i = 0; i < query.size(); i++) {
            url.append(i == 0 ? '?' : '&').append(queryEncode(query.get(i).getKey()))
                    .append('=').append(queryEncode(query.get(i).getValue()));
        }
        HttpRequest.Builder builder = HttpRequest.newBuilder(URI.create(url.toString()))
                .timeout(timeout)
                .header("x-api-key", apiKey)
                .header("Accept", acceptHeader(operation));
        if (post) {
            Object body = values.get(operation.bodyParam());
            if (body == null) body = values.get("body");
            if (body == null) throw new IllegalArgumentException("missing request body for " + operationId);
            String payload = body instanceof String text ? text : Json.write(body);
            builder.header("Content-Type", "application/json")
                    .POST(HttpRequest.BodyPublishers.ofString(payload, StandardCharsets.UTF_8));
        } else {
            builder.GET();
        }
        HttpRequest request = builder.build();
        try {
            HttpResponse<String> response = http.send(request, HttpResponse.BodyHandlers.ofString(StandardCharsets.UTF_8));
            String body = response.body();
            String contentType = response.headers().firstValue("content-type").orElse("").toLowerCase();
            Object parsed = body;
            if (contentType.contains("application/json") && !body.isEmpty()) {
                try { parsed = Json.parse(body); }
                catch (RuntimeException error) { throw new CrawloraException("Crawlora returned invalid JSON", error); }
            }
            if (response.statusCode() < 200 || response.statusCode() >= 300) {
                String message = "Crawlora request failed with HTTP " + response.statusCode();
                if (parsed instanceof Map<?, ?> map && map.get("msg") != null) message = map.get("msg").toString();
                throw new CrawloraException(message, response.statusCode(), parsed);
            }
            return parsed;
        } catch (InterruptedException error) {
            Thread.currentThread().interrupt();
            throw new CrawloraException("Crawlora request interrupted", error);
        } catch (IOException error) {
            throw new CrawloraException("Crawlora network request failed", error);
        }
    }

    public Object carhireAirportDeals(Map<String, ?> params) { return request("skyscanner-carhire-airport-deals", params); }
    public Object carhireAutosuggest(Map<String, ?> params) { return request("skyscanner-carhire-autosuggest", params); }
    public Object carhireCityDeals(Map<String, ?> params) { return request("skyscanner-carhire-city-deals", params); }
    public Object currencies(Map<String, ?> params) { return request("skyscanner-currencies", params); }
    public Object drops(Map<String, ?> params) { return request("skyscanner-drops", params); }
    public Object flightBoard(Map<String, ?> params) { return request("skyscanner-flight-board", params); }
    public Object flightsExplore(Map<String, ?> params) { return request("skyscanner-flights-explore", params); }
    public Object flightsOptions(Map<String, ?> params) { return request("skyscanner-flights-options", params); }
    public Object flightsPriceCalendar(Map<String, ?> params) { return request("skyscanner-flights-price-calendar", params); }
    public Object flightsPriceCalendarExplore(Map<String, ?> params) { return request("skyscanner-flights-price-calendar-explore", params); }
    public Object flightsPriceCalendarMonths(Map<String, ?> params) { return request("skyscanner-flights-price-calendar-months", params); }
    public Object flightsSearch(Map<String, ?> params) { return request("skyscanner-flights-search", params); }
    public Object flightStatus(Map<String, ?> params) { return request("skyscanner-flight-status", params); }
    public Object homeFeed(Map<String, ?> params) { return request("skyscanner-home-feed", params); }
    public Object hotelsAutosuggest(Map<String, ?> params) { return request("skyscanner-hotels-autosuggest", params); }
    public Object hotelsDetail(Map<String, ?> params) { return request("skyscanner-hotels-detail", params); }
    public Object hotelsNearbyPois(Map<String, ?> params) { return request("skyscanner-hotels-nearby-pois", params); }
    public Object hotelsOptions(Map<String, ?> params) { return request("skyscanner-hotels-options", params); }
    public Object hotelsPriceInsights(Map<String, ?> params) { return request("skyscanner-hotels-price-insights", params); }
    public Object hotelsPrices(Map<String, ?> params) { return request("skyscanner-hotels-prices", params); }
    public Object hotelsReviews(Map<String, ?> params) { return request("skyscanner-hotels-reviews", params); }
    public Object hotelsSearch(Map<String, ?> params) { return request("skyscanner-hotels-search", params); }
    public Object locales(Map<String, ?> params) { return request("skyscanner-locales", params); }
    public Object markets(Map<String, ?> params) { return request("skyscanner-markets", params); }
    public Object placeEntities(Map<String, ?> params) { return request("skyscanner-place-entities", params); }
    public Object placesAutosuggest(Map<String, ?> params) { return request("skyscanner-places-autosuggest", params); }
    public Object savingsGeneratorDestinations(Map<String, ?> params) { return request("skyscanner-savings-generator-destinations", params); }
    public Object savingsGeneratorInsights(Map<String, ?> params) { return request("skyscanner-savings-generator-insights", params); }
    public Object savingsGeneratorMonths(Map<String, ?> params) { return request("skyscanner-savings-generator-months", params); }
    public Object savingsGeneratorOrigins(Map<String, ?> params) { return request("skyscanner-savings-generator-origins", params); }
    public Object savingsGeneratorSettings(Map<String, ?> params) { return request("skyscanner-savings-generator-settings", params); }

    private static String acceptHeader(Operation operation) {
        return operation.produces().isEmpty() ? "application/json" : String.join(", ", operation.produces());
    }

    private static void validateEnum(Param param, Object value) {
        if (param.enumValues().isEmpty()) return;
        for (Object item : items(value)) {
            if (!param.enumValues().contains(String.valueOf(item))) {
                throw new IllegalArgumentException("invalid " + param.name() + ": expected one of " + param.enumValues());
            }
        }
    }

    private static void addQuery(List<Map.Entry<String, String>> query, Param param, Object value) {
        List<?> values = items(value);
        String delimiter = switch (param.collectionFormat()) {
            case "ssv" -> " ";
            case "tsv" -> "\t";
            case "pipes" -> "|";
            default -> ",";
        };
        if (value instanceof Iterable<?> || value.getClass().isArray()) {
            String joined = String.join(delimiter, values.stream().map(String::valueOf).toList());
            query.add(Map.entry(param.name(), joined));
        } else {
            query.add(Map.entry(param.name(), String.valueOf(value)));
        }
    }

    private static List<?> items(Object value) {
        if (value instanceof Iterable<?> iterable) {
            List<Object> result = new ArrayList<>();
            iterable.forEach(result::add);
            return result;
        }
        if (value != null && value.getClass().isArray()) {
            int length = java.lang.reflect.Array.getLength(value);
            List<Object> result = new ArrayList<>(length);
            for (int i = 0; i < length; i++) result.add(java.lang.reflect.Array.get(value, i));
            return result;
        }
        return List.of(value);
    }

    private static String pathEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8).replace("+", "%20");
    }

    private static String queryEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8);
    }

    @Override public void close() { closed = true; }
}
