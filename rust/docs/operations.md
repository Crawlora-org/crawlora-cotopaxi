# Crawlora Cotopaxi Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `19`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| cotopaxi | `cotopaxi.collection_details` | `cotopaxi-collection-details` | `GET /cotopaxi/collection-details/{collection_id}` | `collection_id` (path String required)<br>`page` (query i64)<br>`limit` (query i64) | `ApiKeyAuth` | `CotopaxiCollectionDetailsResponse` |  |
| cotopaxi | `cotopaxi.collection_filters` | `cotopaxi-collection-filters` | `GET /cotopaxi/collection-filters/{collection_id}` | `collection_id` (path String required) | `ApiKeyAuth` | `CotopaxiCollectionFiltersResponse` |  |
| cotopaxi | `cotopaxi.collections` | `cotopaxi-collections` | `GET /cotopaxi/collections` | `page` (query i64)<br>`limit` (query i64) | `ApiKeyAuth` | `CotopaxiCollectionsResponse` |  |
| cotopaxi | `cotopaxi.collection_products` | `cotopaxi-collection-products` | `GET /cotopaxi/collections/{handle}/products` | `handle` (path String required)<br>`page` (query i64)<br>`limit` (query i64) | `ApiKeyAuth` | `CotopaxiCollectionProductsResponse` |  |
| cotopaxi | `cotopaxi.colors` | `cotopaxi-colors` | `GET /cotopaxi/colors` | none | `ApiKeyAuth` | `CotopaxiColorsResponse` |  |
| cotopaxi | `cotopaxi.navigation` | `cotopaxi-navigation` | `GET /cotopaxi/navigation` | none | `ApiKeyAuth` | `CotopaxiNavigationResponse` |  |
| cotopaxi | `cotopaxi.pages` | `cotopaxi-pages` | `GET /cotopaxi/pages` | `page` (query i64)<br>`limit` (query i64) | `ApiKeyAuth` | `CotopaxiPagesResponse` |  |
| cotopaxi | `cotopaxi.page` | `cotopaxi-page` | `GET /cotopaxi/pages/{handle}` | `handle` (path String required) | `ApiKeyAuth` | `CotopaxiPageResponse` |  |
| cotopaxi | `cotopaxi.product_details` | `cotopaxi-product-details` | `GET /cotopaxi/product-details/{product_id}` | `product_id` (path String required) | `ApiKeyAuth` | `CotopaxiProductDetailsResponse` |  |
| cotopaxi | `cotopaxi.products` | `cotopaxi-products` | `GET /cotopaxi/products` | `page` (query i64)<br>`limit` (query i64) | `ApiKeyAuth` | `CotopaxiProductsResponse` |  |
| cotopaxi | `cotopaxi.product` | `cotopaxi-product` | `GET /cotopaxi/products/{handle}` | `handle` (path String required) | `ApiKeyAuth` | `CotopaxiProductResponse` |  |
| cotopaxi | `cotopaxi.product_recommendations` | `cotopaxi-product-recommendations` | `GET /cotopaxi/products/{handle}/recommendations` | `handle` (path String required)<br>`limit` (query i64)<br>`intent` (query String enum{related, complementary}) | `ApiKeyAuth` | `CotopaxiProductRecommendationsResponse` |  |
| cotopaxi | `cotopaxi.reviews` | `cotopaxi-reviews` | `GET /cotopaxi/reviews` | `product_id` (query String)<br>`sort` (query String enum{relevance, newest, highest_rating, lowest_rating, with_media, verified})<br>`rating` (query String)<br>`q` (query String)<br>`topics` (query String)<br>`size` (query String)<br>`color` (query String)<br>`with_media` (query bool)<br>`question_id` (query String)<br>`answer` (query String)<br>`page` (query i64)<br>`limit` (query i64) | `ApiKeyAuth` | `CotopaxiReviewsResponse` |  |
| cotopaxi | `cotopaxi.review_filters` | `cotopaxi-review-filters` | `GET /cotopaxi/reviews/filters` | `product_id` (query String required) | `ApiKeyAuth` | `CotopaxiReviewFiltersResponse` |  |
| cotopaxi | `cotopaxi.search` | `cotopaxi-search` | `GET /cotopaxi/search` | `q` (query String required)<br>`sort` (query String enum{relevance, price_asc, price_desc})<br>`min_price` (query f64)<br>`max_price` (query f64)<br>`page` (query i64)<br>`limit` (query i64) | `ApiKeyAuth` | `CotopaxiSearchResponse` |  |
| cotopaxi | `cotopaxi.search_suggest` | `cotopaxi-search-suggest` | `GET /cotopaxi/search/suggest` | `q` (query String required)<br>`types` (query String)<br>`limit` (query i64) | `ApiKeyAuth` | `CotopaxiSearchSuggestResponse` |  |
| cotopaxi | `cotopaxi.sitemap_urls` | `cotopaxi-sitemap-urls` | `GET /cotopaxi/sitemap/urls` | `type` (query String enum{all, products, collections, pages, blogs, agentic_discovery, other})<br>`limit` (query i64) | `ApiKeyAuth` | `CotopaxiSitemapUrlsResponse` |  |
| cotopaxi | `cotopaxi.sitemaps` | `cotopaxi-sitemaps` | `GET /cotopaxi/sitemaps` | none | `ApiKeyAuth` | `CotopaxiSitemapsResponse` |  |
| cotopaxi | `cotopaxi.store` | `cotopaxi-store` | `GET /cotopaxi/store` | none | `ApiKeyAuth` | `CotopaxiStoreResponse` |  |
