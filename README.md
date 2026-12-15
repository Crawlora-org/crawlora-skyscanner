# Skyscanner clients for Crawlora

Official Crawlora client packages for the hosted Skyscanner API. Access 31 API endpoints covering flight and hotel search, flight status, price calendars, car hire, and market settings from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape Skyscanner locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by Skyscanner or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=skyscanner-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=skyscanner-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=skyscanner-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=skyscanner-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/skyscanner`](javascript/README.md)
- Python: [`crawlora-skyscanner`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-skyscanner`](go.mod)
- Ruby: [`crawlora-skyscanner`](ruby/README.md)
- Java: [`net.crawlora:crawlora-skyscanner:0.1.0`](java/README.md)
- PHP: [`crawlora/skyscanner`](php/README.md)
- Rust: [`crawlora-skyscanner`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=skyscanner-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=skyscanner-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=skyscanner-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 31 selected public Skyscanner API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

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

## License

MIT. See [LICENSE](LICENSE).
