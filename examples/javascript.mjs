import { SkyscannerClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new SkyscannerClient({ apiKey });

  const placesAutosuggest = await client.placesAutosuggest({ query: "London" });
  console.log("placesAutosuggest", placesAutosuggest);
  const markets = await client.markets({  });
  console.log("markets", markets);
