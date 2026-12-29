# Cotopaxi API endpoint reference and client usage

This reference lists all 19 public Cotopaxi API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/cotopaxi`, `crawlora-cotopaxi`, and `crawlora-cotopaxi` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape Cotopaxi locally; Crawlora is independent from and not endorsed by Cotopaxi or its owners.

The package tracks the public API contract revision `sha256:e54861ea8068cbea37afc82c9c14daa2db7e242a5ae25630be8ead1fe710a785` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `cotopaxi`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `collectionDetails` | `collection_details` | `cotopaxi.collection_details` | `GET /cotopaxi/collection-details/{collection_id}` | `collection_id` (path, required), `page` (query, optional), `limit` (query, optional) | List Cotopaxi collection stock |
| `collectionFilters` | `collection_filters` | `cotopaxi.collection_filters` | `GET /cotopaxi/collection-filters/{collection_id}` | `collection_id` (path, required) | List Cotopaxi collection filters |
| `collectionProducts` | `collection_products` | `cotopaxi.collection_products` | `GET /cotopaxi/collections/{handle}/products` | `handle` (path, required), `page` (query, optional), `limit` (query, optional) | List Cotopaxi collection products |
| `collections` | `collections` | `cotopaxi.collections` | `GET /cotopaxi/collections` | `page` (query, optional), `limit` (query, optional) | List Cotopaxi collections |
| `colors` | `colors` | `cotopaxi.colors` | `GET /cotopaxi/colors` | — | List Cotopaxi colors |
| `navigation` | `navigation` | `cotopaxi.navigation` | `GET /cotopaxi/navigation` | — | Get the Cotopaxi store menu |
| `page` | `page` | `cotopaxi.page` | `GET /cotopaxi/pages/{handle}` | `handle` (path, required) | Get a Cotopaxi static page |
| `pages` | `pages` | `cotopaxi.pages` | `GET /cotopaxi/pages` | `page` (query, optional), `limit` (query, optional) | List Cotopaxi static pages |
| `product` | `product` | `cotopaxi.product` | `GET /cotopaxi/products/{handle}` | `handle` (path, required) | Get a Cotopaxi product |
| `productDetails` | `product_details` | `cotopaxi.product_details` | `GET /cotopaxi/product-details/{product_id}` | `product_id` (path, required) | Get Cotopaxi stock and fabric details |
| `productRecommendations` | `product_recommendations` | `cotopaxi.product_recommendations` | `GET /cotopaxi/products/{handle}/recommendations` | `handle` (path, required), `limit` (query, optional), `intent` (query, optional; values: `related`, `complementary`) | List Cotopaxi product recommendations |
| `products` | `products` | `cotopaxi.products` | `GET /cotopaxi/products` | `page` (query, optional), `limit` (query, optional) | List Cotopaxi products |
| `reviewFilters` | `review_filters` | `cotopaxi.review_filters` | `GET /cotopaxi/reviews/filters` | `product_id` (query, required) | List Cotopaxi review filters |
| `reviews` | `reviews` | `cotopaxi.reviews` | `GET /cotopaxi/reviews` | `product_id` (query, optional), `sort` (query, optional; values: `relevance`, `newest`, `highest_rating`, `lowest_rating`, `with_media`, `verified`), `rating` (query, optional), `q` (query, optional), `topics` (query, optional), `size` (query, optional), `color` (query, optional), `with_media` (query, optional), `question_id` (query, optional), `answer` (query, optional), `page` (query, optional), `limit` (query, optional) | List Cotopaxi reviews |
| `search` | `search` | `cotopaxi.search` | `GET /cotopaxi/search` | `q` (query, required), `sort` (query, optional; values: `relevance`, `price_asc`, `price_desc`), `min_price` (query, optional), `max_price` (query, optional), `page` (query, optional), `limit` (query, optional) | Search Cotopaxi products |
| `searchSuggest` | `search_suggest` | `cotopaxi.search_suggest` | `GET /cotopaxi/search/suggest` | `q` (query, required), `types` (query, optional), `limit` (query, optional) | Get Cotopaxi search suggestions |
| `sitemaps` | `sitemaps` | `cotopaxi.sitemaps` | `GET /cotopaxi/sitemaps` | — | List Cotopaxi sitemaps |
| `sitemapUrls` | `sitemap_urls` | `cotopaxi.sitemap_urls` | `GET /cotopaxi/sitemap/urls` | `type` (query, optional; values: `all`, `products`, `collections`, `pages`, `blogs`, `agentic_discovery`, `other`), `limit` (query, optional) | List Cotopaxi sitemap URLs |
| `store` | `store` | `cotopaxi.store` | `GET /cotopaxi/store` | — | Get Cotopaxi store metadata |

## Client forms

- JavaScript: import `CotopaxiClient` (also exported as `Client`) from `@crawlora-org/cotopaxi`; use `new CotopaxiClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `CotopaxiClient` (also exported as `Client`) from `crawlora_cotopaxi`; use `with CotopaxiClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncCotopaxiClient`, used with `async with` and `await`.
- Rust: add `crawlora-cotopaxi` with Cargo; import `Client` and the generated operation parameter struct, then call `client.cotopaxi.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-cotopaxi/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
