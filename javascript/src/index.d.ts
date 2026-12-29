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

export class CotopaxiClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  collectionDetails(params: OperationParamsMap["cotopaxi-collection-details"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  collectionFilters(params: OperationParamsMap["cotopaxi-collection-filters"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  collections(params?: OperationParamsMap["cotopaxi-collections"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  collectionProducts(params: OperationParamsMap["cotopaxi-collection-products"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  colors(params?: OperationParamsMap["cotopaxi-colors"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  navigation(params?: OperationParamsMap["cotopaxi-navigation"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  pages(params?: OperationParamsMap["cotopaxi-pages"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  page(params: OperationParamsMap["cotopaxi-page"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  productDetails(params: OperationParamsMap["cotopaxi-product-details"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  products(params?: OperationParamsMap["cotopaxi-products"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  product(params: OperationParamsMap["cotopaxi-product"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  productRecommendations(params: OperationParamsMap["cotopaxi-product-recommendations"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  reviews(params?: OperationParamsMap["cotopaxi-reviews"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  reviewFilters(params: OperationParamsMap["cotopaxi-review-filters"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  search(params: OperationParamsMap["cotopaxi-search"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  searchSuggest(params: OperationParamsMap["cotopaxi-search-suggest"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  sitemapUrls(params?: OperationParamsMap["cotopaxi-sitemap-urls"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  sitemaps(params?: OperationParamsMap["cotopaxi-sitemaps"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  store(params?: OperationParamsMap["cotopaxi-store"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  collectionDetails(params: OperationParamsMap["cotopaxi-collection-details"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  collectionFilters(params: OperationParamsMap["cotopaxi-collection-filters"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  collections(params?: OperationParamsMap["cotopaxi-collections"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  collectionProducts(params: OperationParamsMap["cotopaxi-collection-products"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  colors(params?: OperationParamsMap["cotopaxi-colors"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  navigation(params?: OperationParamsMap["cotopaxi-navigation"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  pages(params?: OperationParamsMap["cotopaxi-pages"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  page(params: OperationParamsMap["cotopaxi-page"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  productDetails(params: OperationParamsMap["cotopaxi-product-details"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  products(params?: OperationParamsMap["cotopaxi-products"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  product(params: OperationParamsMap["cotopaxi-product"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  productRecommendations(params: OperationParamsMap["cotopaxi-product-recommendations"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  reviews(params?: OperationParamsMap["cotopaxi-reviews"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  reviewFilters(params: OperationParamsMap["cotopaxi-review-filters"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  search(params: OperationParamsMap["cotopaxi-search"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  searchSuggest(params: OperationParamsMap["cotopaxi-search-suggest"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  sitemapUrls(params?: OperationParamsMap["cotopaxi-sitemap-urls"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  sitemaps(params?: OperationParamsMap["cotopaxi-sitemaps"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  store(params?: OperationParamsMap["cotopaxi-store"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  collectionDetails(...args: OperationRequestArgs<"cotopaxi-collection-details">): Promise<OperationResponseMap["cotopaxi-collection-details"]>;
  collectionFilters(...args: OperationRequestArgs<"cotopaxi-collection-filters">): Promise<OperationResponseMap["cotopaxi-collection-filters"]>;
  collections(...args: OperationRequestArgs<"cotopaxi-collections">): Promise<OperationResponseMap["cotopaxi-collections"]>;
  collectionProducts(...args: OperationRequestArgs<"cotopaxi-collection-products">): Promise<OperationResponseMap["cotopaxi-collection-products"]>;
  colors(...args: OperationRequestArgs<"cotopaxi-colors">): Promise<OperationResponseMap["cotopaxi-colors"]>;
  navigation(...args: OperationRequestArgs<"cotopaxi-navigation">): Promise<OperationResponseMap["cotopaxi-navigation"]>;
  pages(...args: OperationRequestArgs<"cotopaxi-pages">): Promise<OperationResponseMap["cotopaxi-pages"]>;
  page(...args: OperationRequestArgs<"cotopaxi-page">): Promise<OperationResponseMap["cotopaxi-page"]>;
  productDetails(...args: OperationRequestArgs<"cotopaxi-product-details">): Promise<OperationResponseMap["cotopaxi-product-details"]>;
  products(...args: OperationRequestArgs<"cotopaxi-products">): Promise<OperationResponseMap["cotopaxi-products"]>;
  product(...args: OperationRequestArgs<"cotopaxi-product">): Promise<OperationResponseMap["cotopaxi-product"]>;
  productRecommendations(...args: OperationRequestArgs<"cotopaxi-product-recommendations">): Promise<OperationResponseMap["cotopaxi-product-recommendations"]>;
  reviews(...args: OperationRequestArgs<"cotopaxi-reviews">): Promise<OperationResponseMap["cotopaxi-reviews"]>;
  reviewFilters(...args: OperationRequestArgs<"cotopaxi-review-filters">): Promise<OperationResponseMap["cotopaxi-review-filters"]>;
  search(...args: OperationRequestArgs<"cotopaxi-search">): Promise<OperationResponseMap["cotopaxi-search"]>;
  searchSuggest(...args: OperationRequestArgs<"cotopaxi-search-suggest">): Promise<OperationResponseMap["cotopaxi-search-suggest"]>;
  sitemapUrls(...args: OperationRequestArgs<"cotopaxi-sitemap-urls">): Promise<OperationResponseMap["cotopaxi-sitemap-urls"]>;
  sitemaps(...args: OperationRequestArgs<"cotopaxi-sitemaps">): Promise<OperationResponseMap["cotopaxi-sitemaps"]>;
  store(...args: OperationRequestArgs<"cotopaxi-store">): Promise<OperationResponseMap["cotopaxi-store"]>;
}
export { CotopaxiClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default CotopaxiClient;
