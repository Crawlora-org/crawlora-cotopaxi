# Cotopaxi clients for Crawlora

Official Crawlora client packages for the hosted Cotopaxi API. Access 19 API endpoints covering product listings and details, collections, search, recommendations, store pages, and reviews from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape Cotopaxi locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by Cotopaxi or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=cotopaxi-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=cotopaxi-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=cotopaxi-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=cotopaxi-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/cotopaxi`](javascript/README.md)
- Python: [`crawlora-cotopaxi`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-cotopaxi`](go.mod)
- Ruby: [`crawlora-cotopaxi`](ruby/README.md)
- Java: [`net.crawlora:crawlora-cotopaxi:0.1.0`](java/README.md)
- PHP: [`crawlora/cotopaxi`](php/README.md)
- Rust: [`crawlora-cotopaxi`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=cotopaxi-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=cotopaxi-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=cotopaxi-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 19 selected public Cotopaxi API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/cotopaxi/collection-details/{collection_id}` | `cotopaxi-collection-details` | List Cotopaxi collection stock |
| `GET` | `/cotopaxi/collection-filters/{collection_id}` | `cotopaxi-collection-filters` | List Cotopaxi collection filters |
| `GET` | `/cotopaxi/collections` | `cotopaxi-collections` | List Cotopaxi collections |
| `GET` | `/cotopaxi/collections/{handle}/products` | `cotopaxi-collection-products` | List Cotopaxi collection products |
| `GET` | `/cotopaxi/colors` | `cotopaxi-colors` | List Cotopaxi colors |
| `GET` | `/cotopaxi/navigation` | `cotopaxi-navigation` | Get the Cotopaxi store menu |
| `GET` | `/cotopaxi/pages` | `cotopaxi-pages` | List Cotopaxi static pages |
| `GET` | `/cotopaxi/pages/{handle}` | `cotopaxi-page` | Get a Cotopaxi static page |
| `GET` | `/cotopaxi/product-details/{product_id}` | `cotopaxi-product-details` | Get Cotopaxi stock and fabric details |
| `GET` | `/cotopaxi/products` | `cotopaxi-products` | List Cotopaxi products |
| `GET` | `/cotopaxi/products/{handle}` | `cotopaxi-product` | Get a Cotopaxi product |
| `GET` | `/cotopaxi/products/{handle}/recommendations` | `cotopaxi-product-recommendations` | List Cotopaxi product recommendations |
| `GET` | `/cotopaxi/reviews` | `cotopaxi-reviews` | List Cotopaxi reviews |
| `GET` | `/cotopaxi/reviews/filters` | `cotopaxi-review-filters` | List Cotopaxi review filters |
| `GET` | `/cotopaxi/search` | `cotopaxi-search` | Search Cotopaxi products |
| `GET` | `/cotopaxi/search/suggest` | `cotopaxi-search-suggest` | Get Cotopaxi search suggestions |
| `GET` | `/cotopaxi/sitemap/urls` | `cotopaxi-sitemap-urls` | List Cotopaxi sitemap URLs |
| `GET` | `/cotopaxi/sitemaps` | `cotopaxi-sitemaps` | List Cotopaxi sitemaps |
| `GET` | `/cotopaxi/store` | `cotopaxi-store` | Get Cotopaxi store metadata |

## License

MIT. See [LICENSE](LICENSE).
