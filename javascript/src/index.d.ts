import type {
  CrawloraGeneratedGroups,
  OperationId,
  OperationParamsMap,
  OperationRequestArgs,
  OperationResponseMap
} from "./types.js";

export type CrawloraParams = Record<string, unknown>;
export type CrawloraLogEvent = { event: string; [key: string]: unknown };
export interface CrawloraRequestContext { operationId: string; method: string; url: string; headers: Record<string, string> }
export type CrawloraBeforeRequest = (ctx: CrawloraRequestContext) => void | Promise<void>;
export type CrawloraAfterResponse = (operationId: string, status: number, headers: Record<string, string>, body: unknown) => unknown;

export interface CrawloraClientOptions {
  apiKey?: string;
  jwtToken?: string;
  baseUrl?: string;
  timeout?: number;
  retries?: number;
  retryDelay?: number;
  maxRetryDelay?: number;
  retryStatuses?: Iterable<number>;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
  onRetry?: (attempt: number, error: CrawloraError, delay: number) => void;
  requestId?: boolean;
  idempotencyKeys?: boolean;
  rateLimit?: number;
  maxConcurrency?: number;
  logger?: (event: CrawloraLogEvent) => void;
  beforeRequest?: CrawloraBeforeRequest | Iterable<CrawloraBeforeRequest>;
  afterResponse?: CrawloraAfterResponse | Iterable<CrawloraAfterResponse>;
  headers?: Record<string, string>;
  userAgent?: string | false;
  fetch?: typeof globalThis.fetch;
}

export interface CrawloraRequestOptions {
  headers?: Record<string, string>;
  responseType?: "auto" | "json" | "text" | "stream";
  timeout?: number;
  signal?: AbortSignal;
  retries?: number;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
}

export interface OperationDefinition {
  id: string; method: string; path: string; pathParams: string[];
  queryParams: Array<{ name: string; in?: "query"; collectionFormat?: string; type?: string; required?: boolean; enum?: string[] }>;
  formParams: Array<{ name: string; in?: "formData"; type?: string; required?: boolean; enum?: string[] }>;
  bodyParam?: string; bodyRequired?: boolean; consumes: string[]; produces: string[]; security: string[];
  paginatable?: boolean; cursorParams?: string[];
}

export class CrawloraError extends Error {
  status: number; code?: number; body: unknown; headers: Record<string, string>;
  response?: Response; cause?: unknown; retryable?: boolean; requestId?: string;
}
export class CrawloraClientError extends CrawloraError {}
export class CrawloraServerError extends CrawloraError {}
export class CrawloraNetworkError extends CrawloraError {}

export interface CrawloraPaginateOptions extends CrawloraRequestOptions {
  pageParam?: string; cursorParam?: string; nextCursor?: (page: unknown) => unknown;
  start?: unknown; step?: number; maxPages?: number;
}
export interface CrawloraPaginateItemsOptions extends CrawloraPaginateOptions {
  items?: (page: unknown) => Iterable<unknown>;
}

export class CrawloraClient {
  constructor(options?: CrawloraClientOptions);
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  paginate<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateOptions): AsyncGenerator<OperationResponseMap[I], void, unknown>;
  paginateItems<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateItemsOptions): AsyncGenerator<unknown, void, unknown>;
  [group: string]: unknown;
}
export interface CrawloraClient extends CrawloraGeneratedGroups {}

export class SkyscannerClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  carhireAirportDeals(params: OperationParamsMap["skyscanner-carhire-airport-deals"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  carhireAutosuggest(params: OperationParamsMap["skyscanner-carhire-autosuggest"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  carhireCityDeals(params: OperationParamsMap["skyscanner-carhire-city-deals"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  currencies(params?: OperationParamsMap["skyscanner-currencies"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  drops(params: OperationParamsMap["skyscanner-drops"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  flightBoard(params: OperationParamsMap["skyscanner-flight-board"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  flightsExplore(params: OperationParamsMap["skyscanner-flights-explore"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  flightsOptions(params?: OperationParamsMap["skyscanner-flights-options"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  flightsPriceCalendar(params: OperationParamsMap["skyscanner-flights-price-calendar"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  flightsPriceCalendarExplore(params: OperationParamsMap["skyscanner-flights-price-calendar-explore"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  flightsPriceCalendarMonths(params: OperationParamsMap["skyscanner-flights-price-calendar-months"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  flightsSearch(params?: OperationParamsMap["skyscanner-flights-search"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  flightStatus(params: OperationParamsMap["skyscanner-flight-status"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  homeFeed(params?: OperationParamsMap["skyscanner-home-feed"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  hotelsAutosuggest(params: OperationParamsMap["skyscanner-hotels-autosuggest"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  hotelsDetail(params: OperationParamsMap["skyscanner-hotels-detail"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  hotelsNearbyPois(params?: OperationParamsMap["skyscanner-hotels-nearby-pois"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  hotelsOptions(params?: OperationParamsMap["skyscanner-hotels-options"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  hotelsPriceInsights(params: OperationParamsMap["skyscanner-hotels-price-insights"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  hotelsPrices(params: OperationParamsMap["skyscanner-hotels-prices"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  hotelsReviews(params: OperationParamsMap["skyscanner-hotels-reviews"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  hotelsSearch(params: OperationParamsMap["skyscanner-hotels-search"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  locales(params?: OperationParamsMap["skyscanner-locales"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  markets(params?: OperationParamsMap["skyscanner-markets"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  placeEntities(params: OperationParamsMap["skyscanner-place-entities"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  placesAutosuggest(params: OperationParamsMap["skyscanner-places-autosuggest"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  savingsGeneratorDestinations(params: OperationParamsMap["skyscanner-savings-generator-destinations"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  savingsGeneratorInsights(params: OperationParamsMap["skyscanner-savings-generator-insights"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  savingsGeneratorMonths(params?: OperationParamsMap["skyscanner-savings-generator-months"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  savingsGeneratorOrigins(params?: OperationParamsMap["skyscanner-savings-generator-origins"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  savingsGeneratorSettings(params?: OperationParamsMap["skyscanner-savings-generator-settings"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  carhireAirportDeals(params: OperationParamsMap["skyscanner-carhire-airport-deals"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  carhireAutosuggest(params: OperationParamsMap["skyscanner-carhire-autosuggest"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  carhireCityDeals(params: OperationParamsMap["skyscanner-carhire-city-deals"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  currencies(params?: OperationParamsMap["skyscanner-currencies"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  drops(params: OperationParamsMap["skyscanner-drops"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  flightBoard(params: OperationParamsMap["skyscanner-flight-board"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  flightsExplore(params: OperationParamsMap["skyscanner-flights-explore"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  flightsOptions(params?: OperationParamsMap["skyscanner-flights-options"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  flightsPriceCalendar(params: OperationParamsMap["skyscanner-flights-price-calendar"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  flightsPriceCalendarExplore(params: OperationParamsMap["skyscanner-flights-price-calendar-explore"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  flightsPriceCalendarMonths(params: OperationParamsMap["skyscanner-flights-price-calendar-months"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  flightsSearch(params?: OperationParamsMap["skyscanner-flights-search"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  flightStatus(params: OperationParamsMap["skyscanner-flight-status"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  homeFeed(params?: OperationParamsMap["skyscanner-home-feed"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  hotelsAutosuggest(params: OperationParamsMap["skyscanner-hotels-autosuggest"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  hotelsDetail(params: OperationParamsMap["skyscanner-hotels-detail"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  hotelsNearbyPois(params?: OperationParamsMap["skyscanner-hotels-nearby-pois"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  hotelsOptions(params?: OperationParamsMap["skyscanner-hotels-options"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  hotelsPriceInsights(params: OperationParamsMap["skyscanner-hotels-price-insights"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  hotelsPrices(params: OperationParamsMap["skyscanner-hotels-prices"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  hotelsReviews(params: OperationParamsMap["skyscanner-hotels-reviews"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  hotelsSearch(params: OperationParamsMap["skyscanner-hotels-search"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  locales(params?: OperationParamsMap["skyscanner-locales"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  markets(params?: OperationParamsMap["skyscanner-markets"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  placeEntities(params: OperationParamsMap["skyscanner-place-entities"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  placesAutosuggest(params: OperationParamsMap["skyscanner-places-autosuggest"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  savingsGeneratorDestinations(params: OperationParamsMap["skyscanner-savings-generator-destinations"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  savingsGeneratorInsights(params: OperationParamsMap["skyscanner-savings-generator-insights"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  savingsGeneratorMonths(params?: OperationParamsMap["skyscanner-savings-generator-months"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  savingsGeneratorOrigins(params?: OperationParamsMap["skyscanner-savings-generator-origins"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  savingsGeneratorSettings(params?: OperationParamsMap["skyscanner-savings-generator-settings"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  carhireAirportDeals(...args: OperationRequestArgs<"skyscanner-carhire-airport-deals">): Promise<OperationResponseMap["skyscanner-carhire-airport-deals"]>;
  carhireAutosuggest(...args: OperationRequestArgs<"skyscanner-carhire-autosuggest">): Promise<OperationResponseMap["skyscanner-carhire-autosuggest"]>;
  carhireCityDeals(...args: OperationRequestArgs<"skyscanner-carhire-city-deals">): Promise<OperationResponseMap["skyscanner-carhire-city-deals"]>;
  currencies(...args: OperationRequestArgs<"skyscanner-currencies">): Promise<OperationResponseMap["skyscanner-currencies"]>;
  drops(...args: OperationRequestArgs<"skyscanner-drops">): Promise<OperationResponseMap["skyscanner-drops"]>;
  flightBoard(...args: OperationRequestArgs<"skyscanner-flight-board">): Promise<OperationResponseMap["skyscanner-flight-board"]>;
  flightsExplore(...args: OperationRequestArgs<"skyscanner-flights-explore">): Promise<OperationResponseMap["skyscanner-flights-explore"]>;
  flightsOptions(...args: OperationRequestArgs<"skyscanner-flights-options">): Promise<OperationResponseMap["skyscanner-flights-options"]>;
  flightsPriceCalendar(...args: OperationRequestArgs<"skyscanner-flights-price-calendar">): Promise<OperationResponseMap["skyscanner-flights-price-calendar"]>;
  flightsPriceCalendarExplore(...args: OperationRequestArgs<"skyscanner-flights-price-calendar-explore">): Promise<OperationResponseMap["skyscanner-flights-price-calendar-explore"]>;
  flightsPriceCalendarMonths(...args: OperationRequestArgs<"skyscanner-flights-price-calendar-months">): Promise<OperationResponseMap["skyscanner-flights-price-calendar-months"]>;
  flightsSearch(...args: OperationRequestArgs<"skyscanner-flights-search">): Promise<OperationResponseMap["skyscanner-flights-search"]>;
  flightStatus(...args: OperationRequestArgs<"skyscanner-flight-status">): Promise<OperationResponseMap["skyscanner-flight-status"]>;
  homeFeed(...args: OperationRequestArgs<"skyscanner-home-feed">): Promise<OperationResponseMap["skyscanner-home-feed"]>;
  hotelsAutosuggest(...args: OperationRequestArgs<"skyscanner-hotels-autosuggest">): Promise<OperationResponseMap["skyscanner-hotels-autosuggest"]>;
  hotelsDetail(...args: OperationRequestArgs<"skyscanner-hotels-detail">): Promise<OperationResponseMap["skyscanner-hotels-detail"]>;
  hotelsNearbyPois(...args: OperationRequestArgs<"skyscanner-hotels-nearby-pois">): Promise<OperationResponseMap["skyscanner-hotels-nearby-pois"]>;
  hotelsOptions(...args: OperationRequestArgs<"skyscanner-hotels-options">): Promise<OperationResponseMap["skyscanner-hotels-options"]>;
  hotelsPriceInsights(...args: OperationRequestArgs<"skyscanner-hotels-price-insights">): Promise<OperationResponseMap["skyscanner-hotels-price-insights"]>;
  hotelsPrices(...args: OperationRequestArgs<"skyscanner-hotels-prices">): Promise<OperationResponseMap["skyscanner-hotels-prices"]>;
  hotelsReviews(...args: OperationRequestArgs<"skyscanner-hotels-reviews">): Promise<OperationResponseMap["skyscanner-hotels-reviews"]>;
  hotelsSearch(...args: OperationRequestArgs<"skyscanner-hotels-search">): Promise<OperationResponseMap["skyscanner-hotels-search"]>;
  locales(...args: OperationRequestArgs<"skyscanner-locales">): Promise<OperationResponseMap["skyscanner-locales"]>;
  markets(...args: OperationRequestArgs<"skyscanner-markets">): Promise<OperationResponseMap["skyscanner-markets"]>;
  placeEntities(...args: OperationRequestArgs<"skyscanner-place-entities">): Promise<OperationResponseMap["skyscanner-place-entities"]>;
  placesAutosuggest(...args: OperationRequestArgs<"skyscanner-places-autosuggest">): Promise<OperationResponseMap["skyscanner-places-autosuggest"]>;
  savingsGeneratorDestinations(...args: OperationRequestArgs<"skyscanner-savings-generator-destinations">): Promise<OperationResponseMap["skyscanner-savings-generator-destinations"]>;
  savingsGeneratorInsights(...args: OperationRequestArgs<"skyscanner-savings-generator-insights">): Promise<OperationResponseMap["skyscanner-savings-generator-insights"]>;
  savingsGeneratorMonths(...args: OperationRequestArgs<"skyscanner-savings-generator-months">): Promise<OperationResponseMap["skyscanner-savings-generator-months"]>;
  savingsGeneratorOrigins(...args: OperationRequestArgs<"skyscanner-savings-generator-origins">): Promise<OperationResponseMap["skyscanner-savings-generator-origins"]>;
  savingsGeneratorSettings(...args: OperationRequestArgs<"skyscanner-savings-generator-settings">): Promise<OperationResponseMap["skyscanner-savings-generator-settings"]>;
}
export { SkyscannerClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default SkyscannerClient;
