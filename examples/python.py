import os

from crawlora_skyscanner import SkyscannerClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with SkyscannerClient(api_key=api_key) as client:
    places_autosuggest = client.places_autosuggest(query='London')
    print('places_autosuggest', places_autosuggest)
    markets = client.markets()
    print('markets', markets)
