# Crawlora Skyscanner API client for PHP (`crawlora/skyscanner`)

This PHP package calls Crawlora's hosted Skyscanner API at `https://api.crawlora.net/api/v1`. It exposes 31 endpoints covering flight and hotel search, flight status, price calendars, car hire, and market settings. It does not call or scrape Skyscanner directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=skyscanner-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=skyscanner-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=skyscanner-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=skyscanner-php-pricing)

## Install

```sh
composer require crawlora/skyscanner
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=skyscanner-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=skyscanner-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Skyscanner\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("skyscanner-places-autosuggest", ['query' => 'London']);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 31 API operations.

## Supported Skyscanner API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-skyscanner/blob/main/docs/usage.md) includes parameter and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/skyscanner/carhire/airport-deals` | `skyscanner-carhire-airport-deals` | Get Skyscanner car hire deals for an airport |
| `GET` | `/skyscanner/carhire/autosuggest` | `skyscanner-carhire-autosuggest` | Look up Skyscanner car hire locations |
| `GET` | `/skyscanner/carhire/city-deals` | `skyscanner-carhire-city-deals` | Get Skyscanner car hire deals for a city |
| `GET` | `/skyscanner/currencies` | `skyscanner-currencies` | List Skyscanner currencies |
| `GET` | `/skyscanner/drops` | `skyscanner-drops` | List today's just-dropped fares from a city |
| `GET` | `/skyscanner/flights/board` | `skyscanner-flight-board` | Get an airport's arrivals or departures board |
| `GET` | `/skyscanner/flights/explore` | `skyscanner-flights-explore` | Explore Skyscanner destinations with indicative fares |
| `GET` | `/skyscanner/flights/options` | `skyscanner-flights-options` | List the accepted Skyscanner values |
| `GET` | `/skyscanner/flights/price-calendar` | `skyscanner-flights-price-calendar` | Get a Skyscanner route's daily price calendar |
| `GET` | `/skyscanner/flights/price-calendar/explore` | `skyscanner-flights-price-calendar-explore` | Get a Skyscanner route's return-trip or one-way fares by day |
| `GET` | `/skyscanner/flights/price-calendar/months` | `skyscanner-flights-price-calendar-months` | Get a Skyscanner route's cheapest fare per month |
| `GET` | `/skyscanner/flights/search` | `skyscanner-flights-search` | Search live Skyscanner flight fares |
| `GET` | `/skyscanner/flights/status` | `skyscanner-flight-status` | Track a flight number |
| `GET` | `/skyscanner/home-feed` | `skyscanner-home-feed` | Get the Skyscanner app home-feed components |
| `GET` | `/skyscanner/hotels/autosuggest` | `skyscanner-hotels-autosuggest` | Look up Skyscanner hotel destinations |
| `GET` | `/skyscanner/hotels/detail` | `skyscanner-hotels-detail` | Get a Skyscanner hotel's details |
| `GET` | `/skyscanner/hotels/nearby-pois` | `skyscanner-hotels-nearby-pois` | Get places near a Skyscanner hotel |
| `GET` | `/skyscanner/hotels/options` | `skyscanner-hotels-options` | List the accepted Skyscanner hotel values |
| `GET` | `/skyscanner/hotels/price-insights` | `skyscanner-hotels-price-insights` | Get Skyscanner hotel price insights and cheaper dates |
| `GET` | `/skyscanner/hotels/prices` | `skyscanner-hotels-prices` | Get a Skyscanner hotel's room prices from every partner |
| `GET` | `/skyscanner/hotels/reviews` | `skyscanner-hotels-reviews` | Get a Skyscanner hotel's guest reviews |
| `GET` | `/skyscanner/hotels/search` | `skyscanner-hotels-search` | Search Skyscanner hotels with live prices |
| `GET` | `/skyscanner/locales` | `skyscanner-locales` | List Skyscanner locales |
| `GET` | `/skyscanner/markets` | `skyscanner-markets` | List Skyscanner markets |
| `GET` | `/skyscanner/place-entities` | `skyscanner-place-entities` | Resolve Skyscanner place entity ids |
| `GET` | `/skyscanner/places/autosuggest` | `skyscanner-places-autosuggest` | Look up Skyscanner airports, cities and countries |
| `GET` | `/skyscanner/savings-generator/destinations` | `skyscanner-savings-generator-destinations` | List Savings Generator destinations |
| `GET` | `/skyscanner/savings-generator/insights` | `skyscanner-savings-generator-insights` | Get Savings Generator route insights |
| `GET` | `/skyscanner/savings-generator/months` | `skyscanner-savings-generator-months` | List Savings Generator travel months |
| `GET` | `/skyscanner/savings-generator/origins` | `skyscanner-savings-generator-origins` | List Savings Generator origin choices |
| `GET` | `/skyscanner/savings-generator/settings` | `skyscanner-savings-generator-settings` | List Savings Generator language and currency choices |

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=skyscanner-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=skyscanner-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-skyscanner). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-skyscanner/blob/main/docs/usage.md).
