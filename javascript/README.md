# @crawlora-org/skyscanner — Skyscanner API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted Skyscanner API.
It exposes 31 API endpoints for flight and hotel search, flight status, price calendars, car hire, and market settings through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=skyscanner-javascript-homepage). It does not run a browser or scrape Skyscanner locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by Skyscanner or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=skyscanner-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=skyscanner-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=skyscanner-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=skyscanner-javascript-pricing)

## Install

```sh
npm install @crawlora-org/skyscanner
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=skyscanner-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=skyscanner-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { SkyscannerClient } from "@crawlora-org/skyscanner";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new SkyscannerClient({ apiKey });
const result1 = await client.placesAutosuggest({ query: "London" });
console.log(result1);
const result2 = await client.markets({});
console.log(result2);
```

The client also exports `Client` as an alias for `SkyscannerClient`. Operation
methods are available directly in camelCase and through the `skyscanner`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-skyscanner/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-skyscanner/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported Skyscanner API endpoints

This package exposes each route below as a direct method and through the `skyscanner` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-skyscanner/blob/main/docs/usage.md) for complete input details.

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

## Configuration

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
