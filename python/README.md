# crawlora-cotopaxi — Cotopaxi API client for Python

Python client for Crawlora's hosted Cotopaxi API. It exposes 19 API endpoints covering product listings and details, collections, search, recommendations, store pages, and reviews. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=cotopaxi-python-homepage); the package does not run a browser or scrape
Cotopaxi locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
Cotopaxi or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=cotopaxi-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=cotopaxi-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=cotopaxi-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=cotopaxi-python-pricing)

## Install

```sh
python -m pip install crawlora-cotopaxi
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=cotopaxi-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=cotopaxi-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_cotopaxi import CotopaxiClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with CotopaxiClient(api_key=api_key) as client:
    result_1 = client.products(limit=2)
    print(result_1)
    result_2 = client.product(handle='rayu-rain-parka-womens')
    print(result_2)
```

The package also exports `Client` as an alias for `CotopaxiClient`. Operation
methods are available directly in snake_case and through the `cotopaxi`
group. The async package client is `AsyncCotopaxiClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-cotopaxi/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-cotopaxi/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_cotopaxi import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.products(limit=2)
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-cotopaxi/blob/main/examples/python.py) for a complete usage example.

## Supported Cotopaxi API endpoints

This package exposes every route below through direct snake_case methods and the `cotopaxi` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-cotopaxi/blob/main/docs/usage.md) for complete input details.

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

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
