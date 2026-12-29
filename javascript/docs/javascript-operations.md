# Crawlora Cotopaxi JavaScript Client Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `19`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| cotopaxi | `cotopaxi.collectionDetails` | `cotopaxi-collection-details` | `GET /cotopaxi/collection-details/{collection_id}` | `collection_id` (path string required)<br>`page` (query number)<br>`limit` (query number) | `ApiKeyAuth` | `CotopaxiCollectionDetailsResponse` |  |
| cotopaxi | `cotopaxi.collectionFilters` | `cotopaxi-collection-filters` | `GET /cotopaxi/collection-filters/{collection_id}` | `collection_id` (path string required) | `ApiKeyAuth` | `CotopaxiCollectionFiltersResponse` |  |
| cotopaxi | `cotopaxi.collections` | `cotopaxi-collections` | `GET /cotopaxi/collections` | `page` (query number)<br>`limit` (query number) | `ApiKeyAuth` | `CotopaxiCollectionsResponse` |  |
| cotopaxi | `cotopaxi.collectionProducts` | `cotopaxi-collection-products` | `GET /cotopaxi/collections/{handle}/products` | `handle` (path string required)<br>`page` (query number)<br>`limit` (query number) | `ApiKeyAuth` | `CotopaxiCollectionProductsResponse` |  |
| cotopaxi | `cotopaxi.colors` | `cotopaxi-colors` | `GET /cotopaxi/colors` | none | `ApiKeyAuth` | `CotopaxiColorsResponse` |  |
| cotopaxi | `cotopaxi.navigation` | `cotopaxi-navigation` | `GET /cotopaxi/navigation` | none | `ApiKeyAuth` | `CotopaxiNavigationResponse` |  |
| cotopaxi | `cotopaxi.pages` | `cotopaxi-pages` | `GET /cotopaxi/pages` | `page` (query number)<br>`limit` (query number) | `ApiKeyAuth` | `CotopaxiPagesResponse` |  |
| cotopaxi | `cotopaxi.page` | `cotopaxi-page` | `GET /cotopaxi/pages/{handle}` | `handle` (path string required) | `ApiKeyAuth` | `CotopaxiPageResponse` |  |
| cotopaxi | `cotopaxi.productDetails` | `cotopaxi-product-details` | `GET /cotopaxi/product-details/{product_id}` | `product_id` (path string required) | `ApiKeyAuth` | `CotopaxiProductDetailsResponse` |  |
| cotopaxi | `cotopaxi.products` | `cotopaxi-products` | `GET /cotopaxi/products` | `page` (query number)<br>`limit` (query number) | `ApiKeyAuth` | `CotopaxiProductsResponse` |  |
| cotopaxi | `cotopaxi.product` | `cotopaxi-product` | `GET /cotopaxi/products/{handle}` | `handle` (path string required) | `ApiKeyAuth` | `CotopaxiProductResponse` |  |
| cotopaxi | `cotopaxi.productRecommendations` | `cotopaxi-product-recommendations` | `GET /cotopaxi/products/{handle}/recommendations` | `handle` (path string required)<br>`limit` (query number)<br>`intent` (query "related" \| "complementary") | `ApiKeyAuth` | `CotopaxiProductRecommendationsResponse` |  |
| cotopaxi | `cotopaxi.reviews` | `cotopaxi-reviews` | `GET /cotopaxi/reviews` | `product_id` (query string)<br>`sort` (query "relevance" \| "newest" \| "highest_rating" \| "lowest_rating" \| "with_media" \| "verified")<br>`rating` (query string)<br>`q` (query string)<br>`topics` (query string)<br>`size` (query string)<br>`color` (query string)<br>`with_media` (query boolean)<br>`question_id` (query string)<br>`answer` (query string)<br>`page` (query number)<br>`limit` (query number) | `ApiKeyAuth` | `CotopaxiReviewsResponse` |  |
| cotopaxi | `cotopaxi.reviewFilters` | `cotopaxi-review-filters` | `GET /cotopaxi/reviews/filters` | `product_id` (query string required) | `ApiKeyAuth` | `CotopaxiReviewFiltersResponse` |  |
| cotopaxi | `cotopaxi.search` | `cotopaxi-search` | `GET /cotopaxi/search` | `q` (query string required)<br>`sort` (query "relevance" \| "price_asc" \| "price_desc")<br>`min_price` (query number)<br>`max_price` (query number)<br>`page` (query number)<br>`limit` (query number) | `ApiKeyAuth` | `CotopaxiSearchResponse` |  |
| cotopaxi | `cotopaxi.searchSuggest` | `cotopaxi-search-suggest` | `GET /cotopaxi/search/suggest` | `q` (query string required)<br>`types` (query string)<br>`limit` (query number) | `ApiKeyAuth` | `CotopaxiSearchSuggestResponse` |  |
| cotopaxi | `cotopaxi.sitemapUrls` | `cotopaxi-sitemap-urls` | `GET /cotopaxi/sitemap/urls` | `type` (query "all" \| "products" \| "collections" \| "pages" \| "blogs" \| "agentic_discovery" \| "other")<br>`limit` (query number) | `ApiKeyAuth` | `CotopaxiSitemapUrlsResponse` |  |
| cotopaxi | `cotopaxi.sitemaps` | `cotopaxi-sitemaps` | `GET /cotopaxi/sitemaps` | none | `ApiKeyAuth` | `CotopaxiSitemapsResponse` |  |
| cotopaxi | `cotopaxi.store` | `cotopaxi-store` | `GET /cotopaxi/store` | none | `ApiKeyAuth` | `CotopaxiStoreResponse` |  |
