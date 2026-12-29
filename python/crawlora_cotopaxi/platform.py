"""Platform-specific convenience clients."""
from __future__ import annotations
from typing import Any
from .client import CrawloraClient
from .async_client import AsyncCrawloraClient

class CotopaxiClient(CrawloraClient):
    """Synchronous Cotopaxi API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-cotopaxi-python/0.1.0')
        super().__init__(*args, **kwargs)

    def collection_details(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('cotopaxi-collection-details', params, response_type=response_type, timeout=timeout, headers=headers)

    def collection_filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('cotopaxi-collection-filters', params, response_type=response_type, timeout=timeout, headers=headers)

    def collections(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('cotopaxi-collections', params, response_type=response_type, timeout=timeout, headers=headers)

    def collection_products(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('cotopaxi-collection-products', params, response_type=response_type, timeout=timeout, headers=headers)

    def colors(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('cotopaxi-colors', params, response_type=response_type, timeout=timeout, headers=headers)

    def navigation(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('cotopaxi-navigation', params, response_type=response_type, timeout=timeout, headers=headers)

    def pages(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('cotopaxi-pages', params, response_type=response_type, timeout=timeout, headers=headers)

    def page(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('cotopaxi-page', params, response_type=response_type, timeout=timeout, headers=headers)

    def product_details(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('cotopaxi-product-details', params, response_type=response_type, timeout=timeout, headers=headers)

    def products(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('cotopaxi-products', params, response_type=response_type, timeout=timeout, headers=headers)

    def product(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('cotopaxi-product', params, response_type=response_type, timeout=timeout, headers=headers)

    def product_recommendations(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('cotopaxi-product-recommendations', params, response_type=response_type, timeout=timeout, headers=headers)

    def reviews(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('cotopaxi-reviews', params, response_type=response_type, timeout=timeout, headers=headers)

    def review_filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('cotopaxi-review-filters', params, response_type=response_type, timeout=timeout, headers=headers)

    def search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('cotopaxi-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def search_suggest(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('cotopaxi-search-suggest', params, response_type=response_type, timeout=timeout, headers=headers)

    def sitemap_urls(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('cotopaxi-sitemap-urls', params, response_type=response_type, timeout=timeout, headers=headers)

    def sitemaps(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('cotopaxi-sitemaps', params, response_type=response_type, timeout=timeout, headers=headers)

    def store(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('cotopaxi-store', params, response_type=response_type, timeout=timeout, headers=headers)

class AsyncCotopaxiClient(AsyncCrawloraClient):
    """Asynchronous Cotopaxi API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-cotopaxi-python/0.1.0')
        super().__init__(*args, **kwargs)

    async def collection_details(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('cotopaxi-collection-details', params, response_type=response_type, timeout=timeout, headers=headers)

    async def collection_filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('cotopaxi-collection-filters', params, response_type=response_type, timeout=timeout, headers=headers)

    async def collections(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('cotopaxi-collections', params, response_type=response_type, timeout=timeout, headers=headers)

    async def collection_products(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('cotopaxi-collection-products', params, response_type=response_type, timeout=timeout, headers=headers)

    async def colors(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('cotopaxi-colors', params, response_type=response_type, timeout=timeout, headers=headers)

    async def navigation(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('cotopaxi-navigation', params, response_type=response_type, timeout=timeout, headers=headers)

    async def pages(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('cotopaxi-pages', params, response_type=response_type, timeout=timeout, headers=headers)

    async def page(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('cotopaxi-page', params, response_type=response_type, timeout=timeout, headers=headers)

    async def product_details(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('cotopaxi-product-details', params, response_type=response_type, timeout=timeout, headers=headers)

    async def products(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('cotopaxi-products', params, response_type=response_type, timeout=timeout, headers=headers)

    async def product(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('cotopaxi-product', params, response_type=response_type, timeout=timeout, headers=headers)

    async def product_recommendations(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('cotopaxi-product-recommendations', params, response_type=response_type, timeout=timeout, headers=headers)

    async def reviews(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('cotopaxi-reviews', params, response_type=response_type, timeout=timeout, headers=headers)

    async def review_filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('cotopaxi-review-filters', params, response_type=response_type, timeout=timeout, headers=headers)

    async def search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('cotopaxi-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def search_suggest(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('cotopaxi-search-suggest', params, response_type=response_type, timeout=timeout, headers=headers)

    async def sitemap_urls(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('cotopaxi-sitemap-urls', params, response_type=response_type, timeout=timeout, headers=headers)

    async def sitemaps(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('cotopaxi-sitemaps', params, response_type=response_type, timeout=timeout, headers=headers)

    async def store(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('cotopaxi-store', params, response_type=response_type, timeout=timeout, headers=headers)
