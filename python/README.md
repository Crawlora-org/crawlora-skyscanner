# crawlora-skyscanner — Skyscanner API client for Python

Python client for Crawlora's hosted Skyscanner API. It exposes 31 API endpoints covering flight and hotel search, flight status, price calendars, car hire, and market settings. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=skyscanner-python-homepage); the package does not run a browser or scrape
Skyscanner locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
Skyscanner or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=skyscanner-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=skyscanner-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=skyscanner-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=skyscanner-python-pricing)

## Install

```sh
python -m pip install crawlora-skyscanner
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=skyscanner-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=skyscanner-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_skyscanner import SkyscannerClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with SkyscannerClient(api_key=api_key) as client:
    result_1 = client.places_autosuggest(query='London')
    print(result_1)
    result_2 = client.markets()
    print(result_2)
```

The package also exports `Client` as an alias for `SkyscannerClient`. Operation
methods are available directly in snake_case and through the `skyscanner`
group. The async package client is `AsyncSkyscannerClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-skyscanner/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-skyscanner/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_skyscanner import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.places_autosuggest(query='London')
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-skyscanner/blob/main/examples/python.py) for a complete usage example.

## Supported Skyscanner API endpoints

This package exposes every route below through direct snake_case methods and the `skyscanner` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-skyscanner/blob/main/docs/usage.md) for complete input details.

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

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
