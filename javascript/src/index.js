import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class CotopaxiClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-cotopaxi-js/0.1.0" });
    this["collectionDetails"] = (...args) => this.request("cotopaxi-collection-details", ...args);
    this["collectionFilters"] = (...args) => this.request("cotopaxi-collection-filters", ...args);
    this["collections"] = (...args) => this.request("cotopaxi-collections", ...args);
    this["collectionProducts"] = (...args) => this.request("cotopaxi-collection-products", ...args);
    this["colors"] = (...args) => this.request("cotopaxi-colors", ...args);
    this["navigation"] = (...args) => this.request("cotopaxi-navigation", ...args);
    this["pages"] = (...args) => this.request("cotopaxi-pages", ...args);
    this["page"] = (...args) => this.request("cotopaxi-page", ...args);
    this["productDetails"] = (...args) => this.request("cotopaxi-product-details", ...args);
    this["products"] = (...args) => this.request("cotopaxi-products", ...args);
    this["product"] = (...args) => this.request("cotopaxi-product", ...args);
    this["productRecommendations"] = (...args) => this.request("cotopaxi-product-recommendations", ...args);
    this["reviews"] = (...args) => this.request("cotopaxi-reviews", ...args);
    this["reviewFilters"] = (...args) => this.request("cotopaxi-review-filters", ...args);
    this["search"] = (...args) => this.request("cotopaxi-search", ...args);
    this["searchSuggest"] = (...args) => this.request("cotopaxi-search-suggest", ...args);
    this["sitemapUrls"] = (...args) => this.request("cotopaxi-sitemap-urls", ...args);
    this["sitemaps"] = (...args) => this.request("cotopaxi-sitemaps", ...args);
    this["store"] = (...args) => this.request("cotopaxi-store", ...args);
  }
}

export { CotopaxiClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default CotopaxiClient;
