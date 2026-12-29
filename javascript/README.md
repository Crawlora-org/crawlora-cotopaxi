# @crawlora-org/cotopaxi — Cotopaxi API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted Cotopaxi API.
It exposes 19 API endpoints for product listings and details, collections, search, recommendations, store pages, and reviews through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=cotopaxi-javascript-homepage). It does not run a browser or scrape Cotopaxi locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by Cotopaxi or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=cotopaxi-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=cotopaxi-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=cotopaxi-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=cotopaxi-javascript-pricing)

## Install

```sh
npm install @crawlora-org/cotopaxi
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=cotopaxi-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=cotopaxi-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { CotopaxiClient } from "@crawlora-org/cotopaxi";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new CotopaxiClient({ apiKey });
const result1 = await client.products({ limit: 2 });
console.log(result1);
const result2 = await client.product({ handle: "rayu-rain-parka-womens" });
console.log(result2);
```

The client also exports `Client` as an alias for `CotopaxiClient`. Operation
methods are available directly in camelCase and through the `cotopaxi`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-cotopaxi/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-cotopaxi/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported Cotopaxi API endpoints

This package exposes each route below as a direct method and through the `cotopaxi` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-cotopaxi/blob/main/docs/usage.md) for complete input details.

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

## Configuration

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
