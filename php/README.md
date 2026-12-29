# Crawlora Cotopaxi API client for PHP (`crawlora/cotopaxi`)

This PHP package calls Crawlora's hosted Cotopaxi API at `https://api.crawlora.net/api/v1`. It exposes 19 endpoints covering product listings and details, collections, search, recommendations, store pages, and reviews. It does not call or scrape Cotopaxi directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=cotopaxi-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=cotopaxi-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=cotopaxi-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=cotopaxi-php-pricing)

## Install

```sh
composer require crawlora/cotopaxi
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=cotopaxi-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=cotopaxi-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Cotopaxi\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("cotopaxi-products", ['limit' => 2]);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 19 API operations.

## Supported Cotopaxi API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-cotopaxi/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=cotopaxi-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=cotopaxi-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-cotopaxi). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-cotopaxi/blob/main/docs/usage.md).
