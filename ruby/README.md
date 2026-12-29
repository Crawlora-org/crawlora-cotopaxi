# Crawlora Cotopaxi API client for Ruby (`crawlora-cotopaxi`)

This Ruby gem calls Crawlora's hosted Cotopaxi API at `https://api.crawlora.net/api/v1`. It exposes 19 endpoints covering product listings and details, collections, search, recommendations, store pages, and reviews; it does not call or scrape Cotopaxi directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=cotopaxi-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=cotopaxi-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=cotopaxi-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=cotopaxi-ruby-pricing)

## Install

```ruby
gem "crawlora-cotopaxi"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=cotopaxi-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=cotopaxi-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/cotopaxi"

client = Crawlora::Cotopaxi::Client.new
result = client.request("cotopaxi-products", JSON.parse("{\"limit\": 2}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 19 API operations.

```ruby
client = Crawlora::Cotopaxi::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported Cotopaxi API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-cotopaxi/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=cotopaxi-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=cotopaxi-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-cotopaxi) for account setup, the API operation reference, and release history.
