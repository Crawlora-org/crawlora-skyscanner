import { SkyscannerClient } from "../src/index.js";

const client = new SkyscannerClient({ apiKey: "test-key" });
void client.carhireAirportDeals({"airport_code": "sample", "slug": "sample"});
void client.request("skyscanner-carhire-airport-deals", {"airport_code": "sample", "slug": "sample"});
const streamResponse: Promise<Response> = client.request("skyscanner-carhire-airport-deals", {"airport_code": "sample", "slug": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("skyscanner-carhire-airport-deals", {"airport_code": "sample", "slug": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.carhireAirportDeals({"airport_code": "sample", "slug": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("skyscanner-carhire-airport-deals", {"airport_code": "sample", "slug": "sample"}, { responseType: "text" });
const rawText: Promise<string> = client.request("skyscanner-carhire-airport-deals", {"airport_code": "sample", "slug": "sample"}, { responseType: "text" });
void rawText;


void client.currencies();
void client.request("skyscanner-currencies");
// @ts-expect-error The selected operation requires its documented params.
void client.carhireAirportDeals();
