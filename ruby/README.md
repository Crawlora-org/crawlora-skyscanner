# Crawlora Skyscanner API client for Ruby (`crawlora-skyscanner`)

This Ruby gem calls Crawlora's hosted Skyscanner API at `https://api.crawlora.net/api/v1`. It exposes 31 endpoints covering flight and hotel search, flight status, price calendars, car hire, and market settings; it does not call or scrape Skyscanner directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=skyscanner-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=skyscanner-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=skyscanner-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=skyscanner-ruby-pricing)

## Install

```ruby
gem "crawlora-skyscanner"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=skyscanner-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=skyscanner-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/skyscanner"

client = Crawlora::Skyscanner::Client.new
result = client.request("skyscanner-places-autosuggest", JSON.parse("{\"query\": \"London\"}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 31 API operations.

```ruby
client = Crawlora::Skyscanner::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported Skyscanner API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-skyscanner/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=skyscanner-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=skyscanner-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-skyscanner) for account setup, the API operation reference, and release history.
