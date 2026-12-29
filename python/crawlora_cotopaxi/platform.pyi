from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'error_code': NotRequired[str],
    'msg': NotRequired[Any],
    'retryable': NotRequired[bool],
}, total=False)

ModelShopifybrandsStoreResponseDoc = TypedDict('ModelShopifybrandsStoreResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelShopifyStoreResponse],
    'msg': NotRequired[str],
}, total=False)

ModelShopifyStoreResponse = TypedDict('ModelShopifyStoreResponse', {
    'city': NotRequired[str],
    'country': NotRequired[str],
    'currency': NotRequired[str],
    'description': NotRequired[str],
    'domain': NotRequired[str],
    'myshopify_domain': NotRequired[str],
    'name': NotRequired[str],
    'province': NotRequired[str],
    'published_collections_count': NotRequired[int],
    'published_products_count': NotRequired[int],
    'requested_url': NotRequired[str],
    'source_domain': NotRequired[str],
    'source_url': NotRequired[str],
    'transport_mode': NotRequired[Literal['ssr_embedded']],
}, total=False)

ModelShopifybrandsSitemapIndexResponseDoc = TypedDict('ModelShopifybrandsSitemapIndexResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelShopifySitemapIndexResponse],
    'msg': NotRequired[str],
}, total=False)

ModelShopifySitemapIndexResponse = TypedDict('ModelShopifySitemapIndexResponse', {
    'sitemaps': NotRequired[list[ModelShopifySitemapItem]],
    'source_url': NotRequired[str],
    'store_url': NotRequired[str],
}, total=False)

ModelShopifySitemapItem = TypedDict('ModelShopifySitemapItem', {
    'loc': NotRequired[str],
    'type': NotRequired[str],
}, total=False)

ModelShopifybrandsSitemapUrlsResponseDoc = TypedDict('ModelShopifybrandsSitemapUrlsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelShopifySitemapUrlsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelShopifySitemapUrlsResponse = TypedDict('ModelShopifySitemapUrlsResponse', {
    'limit': NotRequired[int],
    'source_url': NotRequired[str],
    'store_url': NotRequired[str],
    'type': NotRequired[str],
    'urls': NotRequired[list[ModelShopifySitemapUrlitem]],
}, total=False)

ModelShopifySitemapUrlitem = TypedDict('ModelShopifySitemapUrlitem', {
    'changefreq': NotRequired[str],
    'handle': NotRequired[str],
    'images': NotRequired[list[ModelShopifySitemapImage]],
    'lastmod': NotRequired[str],
    'loc': NotRequired[str],
    'type': NotRequired[str],
}, total=False)

ModelShopifySitemapImage = TypedDict('ModelShopifySitemapImage', {
    'caption': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelShopifybrandsSearchSuggestResponseDoc = TypedDict('ModelShopifybrandsSearchSuggestResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelShopifySearchSuggestResponse],
    'msg': NotRequired[str],
}, total=False)

ModelShopifySearchSuggestResponse = TypedDict('ModelShopifySearchSuggestResponse', {
    'collections': NotRequired[list[ModelShopifyCollectionItem]],
    'limit': NotRequired[int],
    'products': NotRequired[list[ModelShopifyProductItem]],
    'queries': NotRequired[list[ModelShopifySearchQueryItem]],
    'query': NotRequired[str],
    'source_url': NotRequired[str],
    'store_url': NotRequired[str],
    'types': NotRequired[list[str]],
}, total=False)

ModelShopifySearchQueryItem = TypedDict('ModelShopifySearchQueryItem', {
    'text': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelShopifyProductItem = TypedDict('ModelShopifyProductItem', {
    'available': NotRequired[bool],
    'body_html': NotRequired[str],
    'canonical_colour': NotRequired[str],
    'collection_tags': NotRequired[list[str]],
    'colour': NotRequired[str],
    'compare_at_price': NotRequired[float],
    'condition': NotRequired[str],
    'created_at': NotRequired[str],
    'currency': NotRequired[str],
    'description': NotRequired[str],
    'discount_percentage': NotRequired[float],
    'featured_image': NotRequired[str],
    'handle': NotRequired[str],
    'id': NotRequired[str],
    'images': NotRequired[list[ModelShopifyImageItem]],
    'labels': NotRequired[list[str]],
    'options': NotRequired[list[ModelShopifyOptionItem]],
    'price': NotRequired[float],
    'product_type': NotRequired[str],
    'published_at': NotRequired[str],
    'rating': NotRequired[float],
    'rating_count': NotRequired[int],
    'tags': NotRequired[list[str]],
    'title': NotRequired[str],
    'updated_at': NotRequired[str],
    'url': NotRequired[str],
    'variants': NotRequired[list[ModelShopifyVariantItem]],
    'vendor': NotRequired[str],
}, total=False)

ModelShopifyVariantItem = TypedDict('ModelShopifyVariantItem', {
    'available': NotRequired[bool],
    'barcode': NotRequired[str],
    'compare_at_price': NotRequired[float],
    'created_at': NotRequired[str],
    'featured_image': NotRequired[str],
    'grams': NotRequired[int],
    'id': NotRequired[str],
    'inventory_quantity': NotRequired[int],
    'option1': NotRequired[str],
    'option2': NotRequired[str],
    'option3': NotRequired[str],
    'position': NotRequired[int],
    'price': NotRequired[float],
    'product_id': NotRequired[str],
    'requires_shipping': NotRequired[bool],
    'sku': NotRequired[str],
    'taxable': NotRequired[bool],
    'title': NotRequired[str],
    'updated_at': NotRequired[str],
}, total=False)

ModelShopifyOptionItem = TypedDict('ModelShopifyOptionItem', {
    'name': NotRequired[str],
    'position': NotRequired[int],
    'values': NotRequired[list[str]],
}, total=False)

ModelShopifyImageItem = TypedDict('ModelShopifyImageItem', {
    'alt': NotRequired[str],
    'created_at': NotRequired[str],
    'height': NotRequired[int],
    'id': NotRequired[str],
    'position': NotRequired[int],
    'updated_at': NotRequired[str],
    'url': NotRequired[str],
    'variant_ids': NotRequired[list[str]],
    'width': NotRequired[int],
}, total=False)

ModelShopifyCollectionItem = TypedDict('ModelShopifyCollectionItem', {
    'body_html': NotRequired[str],
    'created_at': NotRequired[str],
    'description': NotRequired[str],
    'handle': NotRequired[str],
    'id': NotRequired[str],
    'products_count': NotRequired[int],
    'published_at': NotRequired[str],
    'title': NotRequired[str],
    'updated_at': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelShopifybrandsSearchResponseDoc = TypedDict('ModelShopifybrandsSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelShopifySearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelShopifySearchResponse = TypedDict('ModelShopifySearchResponse', {
    'availability': NotRequired[str],
    'condition': NotRequired[str],
    'limit': NotRequired[int],
    'page': NotRequired[int],
    'products': NotRequired[list[ModelShopifyProductItem]],
    'query': NotRequired[str],
    'sort': NotRequired[str],
    'source_url': NotRequired[str],
    'store_url': NotRequired[str],
    'total_items': NotRequired[int],
    'vendor': NotRequired[str],
}, total=False)

ModelShopifybrandsProductReviewFiltersResponseDoc = TypedDict('ModelShopifybrandsProductReviewFiltersResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelShopifyProductReviewFiltersResponse],
    'msg': NotRequired[str],
}, total=False)

ModelShopifyProductReviewFiltersResponse = TypedDict('ModelShopifyProductReviewFiltersResponse', {
    'highlights': NotRequired[list[ModelShopifyProductReviewHighlight]],
    'product_id': NotRequired[str],
    'questions': NotRequired[list[ModelShopifyProductReviewQuestion]],
    'source_url': NotRequired[str],
    'store_url': NotRequired[str],
    'summary': NotRequired[str],
    'topic_summaries': NotRequired[list[ModelShopifyProductReviewTopicSummary]],
    'topics': NotRequired[list[str]],
}, total=False)

ModelShopifyProductReviewTopicSummary = TypedDict('ModelShopifyProductReviewTopicSummary', {
    'average_sentiment': NotRequired[float],
    'coverage': NotRequired[str],
    'summary': NotRequired[str],
    'title': NotRequired[str],
    'topic': NotRequired[str],
}, total=False)

ModelShopifyProductReviewQuestion = TypedDict('ModelShopifyProductReviewQuestion', {
    'id': NotRequired[str],
    'options': NotRequired[list[ModelShopifyProductReviewQuestionOption]],
    'question': NotRequired[str],
    'title': NotRequired[str],
    'type': NotRequired[str],
}, total=False)

ModelShopifyProductReviewQuestionOption = TypedDict('ModelShopifyProductReviewQuestionOption', {
    'label': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelShopifyProductReviewHighlight = TypedDict('ModelShopifyProductReviewHighlight', {
    'review_id': NotRequired[str],
    'reviewer_name': NotRequired[str],
    'text': NotRequired[str],
}, total=False)

ModelShopifybrandsProductReviewsResponseDoc = TypedDict('ModelShopifybrandsProductReviewsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelShopifyProductReviewsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelShopifyProductReviewsResponse = TypedDict('ModelShopifyProductReviewsResponse', {
    'limit': NotRequired[int],
    'page': NotRequired[int],
    'product_id': NotRequired[str],
    'product_name': NotRequired[str],
    'reviews': NotRequired[list[ModelShopifyProductReview]],
    'sort': NotRequired[str],
    'source_url': NotRequired[str],
    'store_url': NotRequired[str],
    'summary': NotRequired[ModelShopifyProductReviewSummary],
    'total_reviews': NotRequired[int],
}, total=False)

ModelShopifyProductReviewSummary = TypedDict('ModelShopifyProductReviewSummary', {
    'average_rating': NotRequired[float],
    'rating_distribution': NotRequired[dict[str, int]],
    'total_reviews': NotRequired[int],
}, total=False)

ModelShopifyProductReview = TypedDict('ModelShopifyProductReview', {
    'answers': NotRequired[list[ModelShopifyProductReviewAnswer]],
    'body': NotRequired[str],
    'country': NotRequired[str],
    'created_at': NotRequired[str],
    'id': NotRequired[str],
    'incentive_type': NotRequired[str],
    'incentivized': NotRequired[bool],
    'is_store_review': NotRequired[bool],
    'language': NotRequired[str],
    'media': NotRequired[list[ModelShopifyProductReviewMedia]],
    'rating': NotRequired[int],
    'reply': NotRequired[ModelShopifyProductReviewReply],
    'reviewer_id': NotRequired[str],
    'reviewer_image': NotRequired[str],
    'reviewer_name': NotRequired[str],
    'reviewer_type': NotRequired[str],
    'sentiment': NotRequired[float],
    'title': NotRequired[str],
    'topics': NotRequired[list[ModelShopifyProductReviewTopic]],
    'variant': NotRequired[dict[str, str]],
    'verified_buyer': NotRequired[bool],
    'votes_down': NotRequired[int],
    'votes_up': NotRequired[int],
}, total=False)

ModelShopifyProductReviewTopic = TypedDict('ModelShopifyProductReviewTopic', {
    'name': NotRequired[str],
    'sentence': NotRequired[str],
}, total=False)

ModelShopifyProductReviewReply = TypedDict('ModelShopifyProductReviewReply', {
    'author': NotRequired[str],
    'body': NotRequired[str],
    'created_at': NotRequired[str],
    'id': NotRequired[str],
}, total=False)

ModelShopifyProductReviewMedia = TypedDict('ModelShopifyProductReviewMedia', {
    'height': NotRequired[int],
    'id': NotRequired[str],
    'thumbnail_url': NotRequired[str],
    'type': NotRequired[str],
    'url': NotRequired[str],
    'width': NotRequired[int],
}, total=False)

ModelShopifyProductReviewAnswer = TypedDict('ModelShopifyProductReviewAnswer', {
    'answer': NotRequired[str],
    'question': NotRequired[str],
    'question_id': NotRequired[str],
    'type': NotRequired[str],
}, total=False)

ModelShopifybrandsProductRecommendationsResponseDoc = TypedDict('ModelShopifybrandsProductRecommendationsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelShopifyProductRecommendationsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelShopifyProductRecommendationsResponse = TypedDict('ModelShopifyProductRecommendationsResponse', {
    'handle': NotRequired[str],
    'intent': NotRequired[str],
    'limit': NotRequired[int],
    'product_id': NotRequired[str],
    'products': NotRequired[list[ModelShopifyProductItem]],
    'source_url': NotRequired[str],
    'store_url': NotRequired[str],
    'transport_mode': NotRequired[Literal['ssr_embedded']],
}, total=False)

ModelShopifybrandsProductResponseDoc = TypedDict('ModelShopifybrandsProductResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelShopifyProductResponse],
    'msg': NotRequired[str],
}, total=False)

ModelShopifyProductResponse = TypedDict('ModelShopifyProductResponse', {
    'product': NotRequired[ModelShopifyProductItem],
    'source_url': NotRequired[str],
    'store_url': NotRequired[str],
    'transport_mode': NotRequired[Literal['ssr_embedded']],
}, total=False)

ModelShopifybrandsProductsResponseDoc = TypedDict('ModelShopifybrandsProductsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelShopifyProductsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelShopifyProductsResponse = TypedDict('ModelShopifyProductsResponse', {
    'facets': NotRequired[dict[str, dict[str, int]]],
    'facets_stats': NotRequired[dict[str, ModelShopifyFacetStat]],
    'filters': NotRequired[dict[str, list[str]]],
    'in_stock_only': NotRequired[bool],
    'limit': NotRequired[int],
    'max_price': NotRequired[float],
    'min_price': NotRequired[float],
    'page': NotRequired[int],
    'product_type': NotRequired[list[str]],
    'products': NotRequired[list[ModelShopifyProductItem]],
    'sort': NotRequired[Literal['sortLTH', 'sortHTL', 'newest']],
    'sort_by': NotRequired[Literal['manual', 'best-selling', 'title-ascending', 'title-descending', 'price-ascending', 'price-descending', 'created-ascending', 'created-descending']],
    'source_url': NotRequired[str],
    'store_url': NotRequired[str],
    'total_items': NotRequired[int],
    'total_pages': NotRequired[int],
    'transport_mode': NotRequired[Literal['ssr_embedded', 'storefront_filtered']],
    'variant_options': NotRequired[dict[str, list[str]]],
}, total=False)

ModelShopifyFacetStat = TypedDict('ModelShopifyFacetStat', {
    'avg': NotRequired[float],
    'max': NotRequired[float],
    'min': NotRequired[float],
}, total=False)

ModelShopifybrandsCotopaxiProductDetailsResponseDoc = TypedDict('ModelShopifybrandsCotopaxiProductDetailsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelShopifyCotopaxiProductDetailsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelShopifyCotopaxiProductDetailsResponse = TypedDict('ModelShopifyCotopaxiProductDetailsResponse', {
    'product': NotRequired[ModelShopifyCotopaxiProductDetails],
    'source_url': NotRequired[str],
    'store_url': NotRequired[str],
}, total=False)

ModelShopifyCotopaxiProductDetails = TypedDict('ModelShopifyCotopaxiProductDetails', {
    'available_quantity': NotRequired[int],
    'badge_color': NotRequired[str],
    'badge_text': NotRequired[str],
    'colorways': NotRequired[list[ModelShopifyCotopaxiColorway]],
    'currency': NotRequired[str],
    'featured_image': NotRequired[str],
    'handle': NotRequired[str],
    'highlights': NotRequired[list[str]],
    'id': NotRequired[str],
    'in_stock': NotRequired[bool],
    'info_tabs': NotRequired[list[ModelShopifyCotopaxiSection]],
    'lifestyle_images': NotRequired[list[str]],
    'max_price': NotRequired[float],
    'min_price': NotRequired[float],
    'product_type': NotRequired[str],
    'sections': NotRequired[list[ModelShopifyCotopaxiSection]],
    'tags': NotRequired[list[str]],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelShopifyCotopaxiSection = TypedDict('ModelShopifyCotopaxiSection', {
    'embed_url': NotRequired[str],
    'html': NotRequired[str],
    'image_url': NotRequired[str],
    'text': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelShopifyCotopaxiColorway = TypedDict('ModelShopifyCotopaxiColorway', {
    'available_quantity': NotRequired[int],
    'back_order_message': NotRequired[str],
    'back_ordered': NotRequired[bool],
    'color_family': NotRequired[str],
    'compare_at_price': NotRequired[float],
    'featured_image': NotRequired[str],
    'hex_code': NotRequired[str],
    'images': NotRequired[list[ModelShopifyCotopaxiImage]],
    'in_stock': NotRequired[bool],
    'name': NotRequired[str],
    'on_sale': NotRequired[bool],
    'position': NotRequired[int],
    'pre_order': NotRequired[bool],
    'price': NotRequired[float],
    'sizes': NotRequired[list[ModelShopifyCotopaxiSize]],
    'slug': NotRequired[str],
    'status': NotRequired[str],
    'tags': NotRequired[list[str]],
}, total=False)

ModelShopifyCotopaxiSize = TypedDict('ModelShopifyCotopaxiSize', {
    'available_quantity': NotRequired[int],
    'barcode': NotRequired[str],
    'in_stock': NotRequired[bool],
    'name': NotRequired[str],
    'price': NotRequired[float],
    'product_id': NotRequired[str],
    'short_name': NotRequired[str],
    'sku': NotRequired[str],
    'slug': NotRequired[str],
    'title': NotRequired[str],
    'variant_id': NotRequired[str],
}, total=False)

ModelShopifyCotopaxiImage = TypedDict('ModelShopifyCotopaxiImage', {
    'alt': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelShopifybrandsPageResponseDoc = TypedDict('ModelShopifybrandsPageResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelShopifyPageResponse],
    'msg': NotRequired[str],
}, total=False)

ModelShopifyPageResponse = TypedDict('ModelShopifyPageResponse', {
    'page': NotRequired[ModelShopifyPageItem],
    'source_url': NotRequired[str],
    'store_url': NotRequired[str],
    'transport_mode': NotRequired[Literal['ssr_embedded']],
}, total=False)

ModelShopifyPageItem = TypedDict('ModelShopifyPageItem', {
    'body_html': NotRequired[str],
    'content': NotRequired[str],
    'created_at': NotRequired[str],
    'handle': NotRequired[str],
    'id': NotRequired[str],
    'published_at': NotRequired[str],
    'title': NotRequired[str],
    'updated_at': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelShopifybrandsPagesResponseDoc = TypedDict('ModelShopifybrandsPagesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelShopifyPagesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelShopifyPagesResponse = TypedDict('ModelShopifyPagesResponse', {
    'limit': NotRequired[int],
    'page': NotRequired[int],
    'pages': NotRequired[list[ModelShopifyPageItem]],
    'source_url': NotRequired[str],
    'store_url': NotRequired[str],
    'transport_mode': NotRequired[Literal['ssr_embedded']],
}, total=False)

ModelShopifybrandsCotopaxiNavigationResponseDoc = TypedDict('ModelShopifybrandsCotopaxiNavigationResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelShopifyCotopaxiNavigationResponse],
    'msg': NotRequired[str],
}, total=False)

ModelShopifyCotopaxiNavigationResponse = TypedDict('ModelShopifyCotopaxiNavigationResponse', {
    'menus': NotRequired[list[ModelShopifyCotopaxiNavigationMenu]],
    'source_url': NotRequired[str],
    'store_url': NotRequired[str],
}, total=False)

ModelShopifyCotopaxiNavigationMenu = TypedDict('ModelShopifyCotopaxiNavigationMenu', {
    'groups': NotRequired[list[ModelShopifyCotopaxiNavigationGroup]],
    'handle': NotRequired[str],
    'id': NotRequired[str],
    'image_url': NotRequired[str],
    'title': NotRequired[str],
    'type': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelShopifyCotopaxiNavigationGroup = TypedDict('ModelShopifyCotopaxiNavigationGroup', {
    'handle': NotRequired[str],
    'image_url': NotRequired[str],
    'links': NotRequired[list[ModelShopifyCotopaxiNavigationLink]],
    'title': NotRequired[str],
    'type': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelShopifyCotopaxiNavigationLink = TypedDict('ModelShopifyCotopaxiNavigationLink', {
    'handle': NotRequired[str],
    'image_url': NotRequired[str],
    'title': NotRequired[str],
    'type': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelShopifybrandsCotopaxiColorsResponseDoc = TypedDict('ModelShopifybrandsCotopaxiColorsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelShopifyCotopaxiColorsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelShopifyCotopaxiColorsResponse = TypedDict('ModelShopifyCotopaxiColorsResponse', {
    'colors': NotRequired[list[ModelShopifyCotopaxiColor]],
    'source_url': NotRequired[str],
    'store_url': NotRequired[str],
    'total_colors': NotRequired[int],
}, total=False)

ModelShopifyCotopaxiColor = TypedDict('ModelShopifyCotopaxiColor', {
    'display_name': NotRequired[str],
    'hex_code': NotRequired[str],
    'name': NotRequired[str],
    'variant_names': NotRequired[list[str]],
}, total=False)

ModelShopifybrandsCollectionProductsResponseDoc = TypedDict('ModelShopifybrandsCollectionProductsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelShopifyCollectionProductsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelShopifyCollectionProductsResponse = TypedDict('ModelShopifyCollectionProductsResponse', {
    'collection': NotRequired[str],
    'facets': NotRequired[dict[str, dict[str, int]]],
    'facets_stats': NotRequired[dict[str, ModelShopifyFacetStat]],
    'filters': NotRequired[dict[str, list[str]]],
    'in_stock_only': NotRequired[bool],
    'limit': NotRequired[int],
    'max_price': NotRequired[float],
    'min_price': NotRequired[float],
    'page': NotRequired[int],
    'product_type': NotRequired[list[str]],
    'products': NotRequired[list[ModelShopifyProductItem]],
    'sort': NotRequired[Literal['sortLTH', 'sortHTL', 'newest']],
    'sort_by': NotRequired[Literal['manual', 'best-selling', 'title-ascending', 'title-descending', 'price-ascending', 'price-descending', 'created-ascending', 'created-descending']],
    'source_url': NotRequired[str],
    'store_url': NotRequired[str],
    'total_items': NotRequired[int],
    'total_pages': NotRequired[int],
    'transport_mode': NotRequired[Literal['ssr_embedded', 'storefront_filtered']],
    'variant_options': NotRequired[dict[str, list[str]]],
}, total=False)

ModelShopifybrandsCollectionsResponseDoc = TypedDict('ModelShopifybrandsCollectionsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelShopifyCollectionsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelShopifyCollectionsResponse = TypedDict('ModelShopifyCollectionsResponse', {
    'collections': NotRequired[list[ModelShopifyCollectionItem]],
    'limit': NotRequired[int],
    'page': NotRequired[int],
    'source_url': NotRequired[str],
    'store_url': NotRequired[str],
    'transport_mode': NotRequired[Literal['ssr_embedded']],
}, total=False)

ModelShopifybrandsCotopaxiCollectionFiltersResponseDoc = TypedDict('ModelShopifybrandsCotopaxiCollectionFiltersResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelShopifyCotopaxiCollectionFiltersResponse],
    'msg': NotRequired[str],
}, total=False)

ModelShopifyCotopaxiCollectionFiltersResponse = TypedDict('ModelShopifyCotopaxiCollectionFiltersResponse', {
    'collection_id': NotRequired[str],
    'filters': NotRequired[list[ModelShopifyCotopaxiFilter]],
    'source_url': NotRequired[str],
    'store_url': NotRequired[str],
}, total=False)

ModelShopifyCotopaxiFilter = TypedDict('ModelShopifyCotopaxiFilter', {
    'description': NotRequired[str],
    'field': NotRequired[str],
    'id': NotRequired[str],
    'level': NotRequired[str],
    'name': NotRequired[str],
    'options': NotRequired[list[ModelShopifyCotopaxiFilterOption]],
    'title': NotRequired[str],
    'type': NotRequired[str],
}, total=False)

ModelShopifyCotopaxiFilterOption = TypedDict('ModelShopifyCotopaxiFilterOption', {
    'hex_code': NotRequired[str],
    'label': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelShopifybrandsCotopaxiCollectionDetailsResponseDoc = TypedDict('ModelShopifybrandsCotopaxiCollectionDetailsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelShopifyCotopaxiCollectionDetailsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelShopifyCotopaxiCollectionDetailsResponse = TypedDict('ModelShopifyCotopaxiCollectionDetailsResponse', {
    'collection': NotRequired[ModelShopifyCotopaxiCollectionDetails],
    'limit': NotRequired[int],
    'page': NotRequired[int],
    'products': NotRequired[list[ModelShopifyCotopaxiCollectionProduct]],
    'source_url': NotRequired[str],
    'store_url': NotRequired[str],
    'total_products': NotRequired[int],
}, total=False)

ModelShopifyCotopaxiCollectionProduct = TypedDict('ModelShopifyCotopaxiCollectionProduct', {
    'alternate_image': NotRequired[str],
    'badge_color': NotRequired[str],
    'badge_text': NotRequired[str],
    'colorways': NotRequired[list[ModelShopifyCotopaxiColorway]],
    'compare_at_price': NotRequired[float],
    'created_at': NotRequired[str],
    'currency': NotRequired[str],
    'featured_image': NotRequired[str],
    'handle': NotRequired[str],
    'has_sale_colorways': NotRequired[bool],
    'id': NotRequired[str],
    'in_stock': NotRequired[bool],
    'main_product_id': NotRequired[str],
    'max_price': NotRequired[float],
    'min_price': NotRequired[float],
    'notice_text': NotRequired[str],
    'notice_title': NotRequired[str],
    'one_of_a_kind': NotRequired[bool],
    'one_of_a_kind_type': NotRequired[str],
    'product_type': NotRequired[str],
    'short_description': NotRequired[str],
    'tags': NotRequired[list[str]],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelShopifyCotopaxiCollectionDetails = TypedDict('ModelShopifyCotopaxiCollectionDetails', {
    'banner': NotRequired[ModelShopifyCotopaxiCollectionBanner],
    'handle': NotRequired[str],
    'id': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelShopifyCotopaxiCollectionBanner = TypedDict('ModelShopifyCotopaxiCollectionBanner', {
    'desktop_image': NotRequired[str],
    'disclaimer': NotRequired[str],
    'logo_image': NotRequired[str],
    'mobile_image': NotRequired[str],
    'note': NotRequired[str],
    'subtitle': NotRequired[str],
    'text': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

CotopaxiCollectionDetailsResponse = ModelShopifybrandsCotopaxiCollectionDetailsResponseDoc
CotopaxiCollectionDetailsParams = TypedDict('CotopaxiCollectionDetailsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'collection_id': Required[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

CotopaxiCollectionFiltersResponse = ModelShopifybrandsCotopaxiCollectionFiltersResponseDoc
CotopaxiCollectionFiltersParams = TypedDict('CotopaxiCollectionFiltersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'collection_id': Required[str],
}, total=False)

CotopaxiCollectionsResponse = ModelShopifybrandsCollectionsResponseDoc
CotopaxiCollectionsParams = TypedDict('CotopaxiCollectionsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

CotopaxiCollectionProductsResponse = ModelShopifybrandsCollectionProductsResponseDoc
CotopaxiCollectionProductsParams = TypedDict('CotopaxiCollectionProductsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'handle': Required[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

CotopaxiColorsResponse = ModelShopifybrandsCotopaxiColorsResponseDoc
CotopaxiColorsParams = TypedDict('CotopaxiColorsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

CotopaxiNavigationResponse = ModelShopifybrandsCotopaxiNavigationResponseDoc
CotopaxiNavigationParams = TypedDict('CotopaxiNavigationParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

CotopaxiPagesResponse = ModelShopifybrandsPagesResponseDoc
CotopaxiPagesParams = TypedDict('CotopaxiPagesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

CotopaxiPageResponse = ModelShopifybrandsPageResponseDoc
CotopaxiPageParams = TypedDict('CotopaxiPageParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'handle': Required[str],
}, total=False)

CotopaxiProductDetailsResponse = ModelShopifybrandsCotopaxiProductDetailsResponseDoc
CotopaxiProductDetailsParams = TypedDict('CotopaxiProductDetailsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'product_id': Required[str],
}, total=False)

CotopaxiProductsResponse = ModelShopifybrandsProductsResponseDoc
CotopaxiProductsParams = TypedDict('CotopaxiProductsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

CotopaxiProductResponse = ModelShopifybrandsProductResponseDoc
CotopaxiProductParams = TypedDict('CotopaxiProductParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'handle': Required[str],
}, total=False)

CotopaxiProductRecommendationsResponse = ModelShopifybrandsProductRecommendationsResponseDoc
CotopaxiProductRecommendationsParams = TypedDict('CotopaxiProductRecommendationsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'handle': Required[str],
    'limit': NotRequired[int],
    'intent': NotRequired[Literal['related', 'complementary']],
}, total=False)

CotopaxiReviewsResponse = ModelShopifybrandsProductReviewsResponseDoc
CotopaxiReviewsParams = TypedDict('CotopaxiReviewsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'product_id': NotRequired[str],
    'sort': NotRequired[Literal['relevance', 'newest', 'highest_rating', 'lowest_rating', 'with_media', 'verified']],
    'rating': NotRequired[str],
    'q': NotRequired[str],
    'topics': NotRequired[str],
    'size': NotRequired[str],
    'color': NotRequired[str],
    'with_media': NotRequired[bool],
    'question_id': NotRequired[str],
    'answer': NotRequired[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

CotopaxiReviewFiltersResponse = ModelShopifybrandsProductReviewFiltersResponseDoc
CotopaxiReviewFiltersParams = TypedDict('CotopaxiReviewFiltersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'product_id': Required[str],
}, total=False)

CotopaxiSearchResponse = ModelShopifybrandsSearchResponseDoc
CotopaxiSearchParams = TypedDict('CotopaxiSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': Required[str],
    'sort': NotRequired[Literal['relevance', 'price_asc', 'price_desc']],
    'min_price': NotRequired[float],
    'max_price': NotRequired[float],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

CotopaxiSearchSuggestResponse = ModelShopifybrandsSearchSuggestResponseDoc
CotopaxiSearchSuggestParams = TypedDict('CotopaxiSearchSuggestParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': Required[str],
    'types': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

CotopaxiSitemapUrlsResponse = ModelShopifybrandsSitemapUrlsResponseDoc
CotopaxiSitemapUrlsParams = TypedDict('CotopaxiSitemapUrlsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'type': NotRequired[Literal['all', 'products', 'collections', 'pages', 'blogs', 'agentic_discovery', 'other']],
    'limit': NotRequired[int],
}, total=False)

CotopaxiSitemapsResponse = ModelShopifybrandsSitemapIndexResponseDoc
CotopaxiSitemapsParams = TypedDict('CotopaxiSitemapsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

CotopaxiStoreResponse = ModelShopifybrandsStoreResponseDoc
CotopaxiStoreParams = TypedDict('CotopaxiStoreParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

class CotopaxiGroup:
    @overload
    def collection_details(self, **params: Unpack[CotopaxiCollectionDetailsStreamParams]) -> BinaryIO: ...
    @overload
    def collection_details(self, **params: Unpack[CotopaxiCollectionDetailsTextResponseParams]) -> str: ...
    @overload
    def collection_details(self, **params: Unpack[CotopaxiCollectionDetailsDefaultParams]) -> CotopaxiCollectionDetailsResponse: ...
    @overload
    def collection_filters(self, **params: Unpack[CotopaxiCollectionFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def collection_filters(self, **params: Unpack[CotopaxiCollectionFiltersTextResponseParams]) -> str: ...
    @overload
    def collection_filters(self, **params: Unpack[CotopaxiCollectionFiltersDefaultParams]) -> CotopaxiCollectionFiltersResponse: ...
    @overload
    def collections(self, **params: Unpack[CotopaxiCollectionsStreamParams]) -> BinaryIO: ...
    @overload
    def collections(self, **params: Unpack[CotopaxiCollectionsTextResponseParams]) -> str: ...
    @overload
    def collections(self, **params: Unpack[CotopaxiCollectionsDefaultParams]) -> CotopaxiCollectionsResponse: ...
    @overload
    def collection_products(self, **params: Unpack[CotopaxiCollectionProductsStreamParams]) -> BinaryIO: ...
    @overload
    def collection_products(self, **params: Unpack[CotopaxiCollectionProductsTextResponseParams]) -> str: ...
    @overload
    def collection_products(self, **params: Unpack[CotopaxiCollectionProductsDefaultParams]) -> CotopaxiCollectionProductsResponse: ...
    @overload
    def colors(self, **params: Unpack[CotopaxiColorsStreamParams]) -> BinaryIO: ...
    @overload
    def colors(self, **params: Unpack[CotopaxiColorsTextResponseParams]) -> str: ...
    @overload
    def colors(self, **params: Unpack[CotopaxiColorsDefaultParams]) -> CotopaxiColorsResponse: ...
    @overload
    def navigation(self, **params: Unpack[CotopaxiNavigationStreamParams]) -> BinaryIO: ...
    @overload
    def navigation(self, **params: Unpack[CotopaxiNavigationTextResponseParams]) -> str: ...
    @overload
    def navigation(self, **params: Unpack[CotopaxiNavigationDefaultParams]) -> CotopaxiNavigationResponse: ...
    @overload
    def pages(self, **params: Unpack[CotopaxiPagesStreamParams]) -> BinaryIO: ...
    @overload
    def pages(self, **params: Unpack[CotopaxiPagesTextResponseParams]) -> str: ...
    @overload
    def pages(self, **params: Unpack[CotopaxiPagesDefaultParams]) -> CotopaxiPagesResponse: ...
    @overload
    def page(self, **params: Unpack[CotopaxiPageStreamParams]) -> BinaryIO: ...
    @overload
    def page(self, **params: Unpack[CotopaxiPageTextResponseParams]) -> str: ...
    @overload
    def page(self, **params: Unpack[CotopaxiPageDefaultParams]) -> CotopaxiPageResponse: ...
    @overload
    def product_details(self, **params: Unpack[CotopaxiProductDetailsStreamParams]) -> BinaryIO: ...
    @overload
    def product_details(self, **params: Unpack[CotopaxiProductDetailsTextResponseParams]) -> str: ...
    @overload
    def product_details(self, **params: Unpack[CotopaxiProductDetailsDefaultParams]) -> CotopaxiProductDetailsResponse: ...
    @overload
    def products(self, **params: Unpack[CotopaxiProductsStreamParams]) -> BinaryIO: ...
    @overload
    def products(self, **params: Unpack[CotopaxiProductsTextResponseParams]) -> str: ...
    @overload
    def products(self, **params: Unpack[CotopaxiProductsDefaultParams]) -> CotopaxiProductsResponse: ...
    @overload
    def product(self, **params: Unpack[CotopaxiProductStreamParams]) -> BinaryIO: ...
    @overload
    def product(self, **params: Unpack[CotopaxiProductTextResponseParams]) -> str: ...
    @overload
    def product(self, **params: Unpack[CotopaxiProductDefaultParams]) -> CotopaxiProductResponse: ...
    @overload
    def product_recommendations(self, **params: Unpack[CotopaxiProductRecommendationsStreamParams]) -> BinaryIO: ...
    @overload
    def product_recommendations(self, **params: Unpack[CotopaxiProductRecommendationsTextResponseParams]) -> str: ...
    @overload
    def product_recommendations(self, **params: Unpack[CotopaxiProductRecommendationsDefaultParams]) -> CotopaxiProductRecommendationsResponse: ...
    @overload
    def reviews(self, **params: Unpack[CotopaxiReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def reviews(self, **params: Unpack[CotopaxiReviewsTextResponseParams]) -> str: ...
    @overload
    def reviews(self, **params: Unpack[CotopaxiReviewsDefaultParams]) -> CotopaxiReviewsResponse: ...
    @overload
    def review_filters(self, **params: Unpack[CotopaxiReviewFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def review_filters(self, **params: Unpack[CotopaxiReviewFiltersTextResponseParams]) -> str: ...
    @overload
    def review_filters(self, **params: Unpack[CotopaxiReviewFiltersDefaultParams]) -> CotopaxiReviewFiltersResponse: ...
    @overload
    def search(self, **params: Unpack[CotopaxiSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[CotopaxiSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[CotopaxiSearchDefaultParams]) -> CotopaxiSearchResponse: ...
    @overload
    def search_suggest(self, **params: Unpack[CotopaxiSearchSuggestStreamParams]) -> BinaryIO: ...
    @overload
    def search_suggest(self, **params: Unpack[CotopaxiSearchSuggestTextResponseParams]) -> str: ...
    @overload
    def search_suggest(self, **params: Unpack[CotopaxiSearchSuggestDefaultParams]) -> CotopaxiSearchSuggestResponse: ...
    @overload
    def sitemap_urls(self, **params: Unpack[CotopaxiSitemapUrlsStreamParams]) -> BinaryIO: ...
    @overload
    def sitemap_urls(self, **params: Unpack[CotopaxiSitemapUrlsTextResponseParams]) -> str: ...
    @overload
    def sitemap_urls(self, **params: Unpack[CotopaxiSitemapUrlsDefaultParams]) -> CotopaxiSitemapUrlsResponse: ...
    @overload
    def sitemaps(self, **params: Unpack[CotopaxiSitemapsStreamParams]) -> BinaryIO: ...
    @overload
    def sitemaps(self, **params: Unpack[CotopaxiSitemapsTextResponseParams]) -> str: ...
    @overload
    def sitemaps(self, **params: Unpack[CotopaxiSitemapsDefaultParams]) -> CotopaxiSitemapsResponse: ...
    @overload
    def store(self, **params: Unpack[CotopaxiStoreStreamParams]) -> BinaryIO: ...
    @overload
    def store(self, **params: Unpack[CotopaxiStoreTextResponseParams]) -> str: ...
    @overload
    def store(self, **params: Unpack[CotopaxiStoreDefaultParams]) -> CotopaxiStoreResponse: ...

OperationId = Literal[
    'cotopaxi-collection-details',
    'cotopaxi-collection-filters',
    'cotopaxi-collections',
    'cotopaxi-collection-products',
    'cotopaxi-colors',
    'cotopaxi-navigation',
    'cotopaxi-pages',
    'cotopaxi-page',
    'cotopaxi-product-details',
    'cotopaxi-products',
    'cotopaxi-product',
    'cotopaxi-product-recommendations',
    'cotopaxi-reviews',
    'cotopaxi-review-filters',
    'cotopaxi-search',
    'cotopaxi-search-suggest',
    'cotopaxi-sitemap-urls',
    'cotopaxi-sitemaps',
    'cotopaxi-store',
]

class CrawloraClient:
    cotopaxi: CotopaxiGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['cotopaxi-collection-details'],
        params: CotopaxiCollectionDetailsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CotopaxiCollectionDetailsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['cotopaxi-collection-filters'],
        params: CotopaxiCollectionFiltersParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CotopaxiCollectionFiltersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['cotopaxi-collections'],
        params: CotopaxiCollectionsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CotopaxiCollectionsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['cotopaxi-collection-products'],
        params: CotopaxiCollectionProductsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CotopaxiCollectionProductsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['cotopaxi-colors'],
        params: CotopaxiColorsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CotopaxiColorsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['cotopaxi-navigation'],
        params: CotopaxiNavigationParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CotopaxiNavigationResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['cotopaxi-pages'],
        params: CotopaxiPagesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CotopaxiPagesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['cotopaxi-page'],
        params: CotopaxiPageParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CotopaxiPageResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['cotopaxi-product-details'],
        params: CotopaxiProductDetailsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CotopaxiProductDetailsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['cotopaxi-products'],
        params: CotopaxiProductsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CotopaxiProductsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['cotopaxi-product'],
        params: CotopaxiProductParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CotopaxiProductResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['cotopaxi-product-recommendations'],
        params: CotopaxiProductRecommendationsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CotopaxiProductRecommendationsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['cotopaxi-reviews'],
        params: CotopaxiReviewsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CotopaxiReviewsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['cotopaxi-review-filters'],
        params: CotopaxiReviewFiltersParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CotopaxiReviewFiltersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['cotopaxi-search'],
        params: CotopaxiSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CotopaxiSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['cotopaxi-search-suggest'],
        params: CotopaxiSearchSuggestParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CotopaxiSearchSuggestResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['cotopaxi-sitemap-urls'],
        params: CotopaxiSitemapUrlsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CotopaxiSitemapUrlsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['cotopaxi-sitemaps'],
        params: CotopaxiSitemapsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CotopaxiSitemapsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['cotopaxi-store'],
        params: CotopaxiStoreParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CotopaxiStoreResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['cotopaxi-collection-details'],
        params: CotopaxiCollectionDetailsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CotopaxiCollectionDetailsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['cotopaxi-collection-filters'],
        params: CotopaxiCollectionFiltersParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CotopaxiCollectionFiltersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['cotopaxi-collections'],
        params: CotopaxiCollectionsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CotopaxiCollectionsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['cotopaxi-collection-products'],
        params: CotopaxiCollectionProductsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CotopaxiCollectionProductsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['cotopaxi-colors'],
        params: CotopaxiColorsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CotopaxiColorsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['cotopaxi-navigation'],
        params: CotopaxiNavigationParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CotopaxiNavigationResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['cotopaxi-pages'],
        params: CotopaxiPagesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CotopaxiPagesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['cotopaxi-page'],
        params: CotopaxiPageParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CotopaxiPageResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['cotopaxi-product-details'],
        params: CotopaxiProductDetailsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CotopaxiProductDetailsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['cotopaxi-products'],
        params: CotopaxiProductsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CotopaxiProductsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['cotopaxi-product'],
        params: CotopaxiProductParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CotopaxiProductResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['cotopaxi-product-recommendations'],
        params: CotopaxiProductRecommendationsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CotopaxiProductRecommendationsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['cotopaxi-reviews'],
        params: CotopaxiReviewsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CotopaxiReviewsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['cotopaxi-review-filters'],
        params: CotopaxiReviewFiltersParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CotopaxiReviewFiltersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['cotopaxi-search'],
        params: CotopaxiSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CotopaxiSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['cotopaxi-search-suggest'],
        params: CotopaxiSearchSuggestParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CotopaxiSearchSuggestResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['cotopaxi-sitemap-urls'],
        params: CotopaxiSitemapUrlsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CotopaxiSitemapUrlsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['cotopaxi-sitemaps'],
        params: CotopaxiSitemapsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CotopaxiSitemapsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['cotopaxi-store'],
        params: CotopaxiStoreParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CotopaxiStoreResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class CotopaxiClient(CrawloraClient):
    def __enter__(self) -> CotopaxiClient: ...
    @overload
    def collection_details(self, **params: Unpack[CotopaxiCollectionDetailsStreamParams]) -> BinaryIO: ...
    @overload
    def collection_details(self, **params: Unpack[CotopaxiCollectionDetailsTextResponseParams]) -> str: ...
    @overload
    def collection_details(self, **params: Unpack[CotopaxiCollectionDetailsDefaultParams]) -> CotopaxiCollectionDetailsResponse: ...
    @overload
    def collection_filters(self, **params: Unpack[CotopaxiCollectionFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def collection_filters(self, **params: Unpack[CotopaxiCollectionFiltersTextResponseParams]) -> str: ...
    @overload
    def collection_filters(self, **params: Unpack[CotopaxiCollectionFiltersDefaultParams]) -> CotopaxiCollectionFiltersResponse: ...
    @overload
    def collections(self, **params: Unpack[CotopaxiCollectionsStreamParams]) -> BinaryIO: ...
    @overload
    def collections(self, **params: Unpack[CotopaxiCollectionsTextResponseParams]) -> str: ...
    @overload
    def collections(self, **params: Unpack[CotopaxiCollectionsDefaultParams]) -> CotopaxiCollectionsResponse: ...
    @overload
    def collection_products(self, **params: Unpack[CotopaxiCollectionProductsStreamParams]) -> BinaryIO: ...
    @overload
    def collection_products(self, **params: Unpack[CotopaxiCollectionProductsTextResponseParams]) -> str: ...
    @overload
    def collection_products(self, **params: Unpack[CotopaxiCollectionProductsDefaultParams]) -> CotopaxiCollectionProductsResponse: ...
    @overload
    def colors(self, **params: Unpack[CotopaxiColorsStreamParams]) -> BinaryIO: ...
    @overload
    def colors(self, **params: Unpack[CotopaxiColorsTextResponseParams]) -> str: ...
    @overload
    def colors(self, **params: Unpack[CotopaxiColorsDefaultParams]) -> CotopaxiColorsResponse: ...
    @overload
    def navigation(self, **params: Unpack[CotopaxiNavigationStreamParams]) -> BinaryIO: ...
    @overload
    def navigation(self, **params: Unpack[CotopaxiNavigationTextResponseParams]) -> str: ...
    @overload
    def navigation(self, **params: Unpack[CotopaxiNavigationDefaultParams]) -> CotopaxiNavigationResponse: ...
    @overload
    def pages(self, **params: Unpack[CotopaxiPagesStreamParams]) -> BinaryIO: ...
    @overload
    def pages(self, **params: Unpack[CotopaxiPagesTextResponseParams]) -> str: ...
    @overload
    def pages(self, **params: Unpack[CotopaxiPagesDefaultParams]) -> CotopaxiPagesResponse: ...
    @overload
    def page(self, **params: Unpack[CotopaxiPageStreamParams]) -> BinaryIO: ...
    @overload
    def page(self, **params: Unpack[CotopaxiPageTextResponseParams]) -> str: ...
    @overload
    def page(self, **params: Unpack[CotopaxiPageDefaultParams]) -> CotopaxiPageResponse: ...
    @overload
    def product_details(self, **params: Unpack[CotopaxiProductDetailsStreamParams]) -> BinaryIO: ...
    @overload
    def product_details(self, **params: Unpack[CotopaxiProductDetailsTextResponseParams]) -> str: ...
    @overload
    def product_details(self, **params: Unpack[CotopaxiProductDetailsDefaultParams]) -> CotopaxiProductDetailsResponse: ...
    @overload
    def products(self, **params: Unpack[CotopaxiProductsStreamParams]) -> BinaryIO: ...
    @overload
    def products(self, **params: Unpack[CotopaxiProductsTextResponseParams]) -> str: ...
    @overload
    def products(self, **params: Unpack[CotopaxiProductsDefaultParams]) -> CotopaxiProductsResponse: ...
    @overload
    def product(self, **params: Unpack[CotopaxiProductStreamParams]) -> BinaryIO: ...
    @overload
    def product(self, **params: Unpack[CotopaxiProductTextResponseParams]) -> str: ...
    @overload
    def product(self, **params: Unpack[CotopaxiProductDefaultParams]) -> CotopaxiProductResponse: ...
    @overload
    def product_recommendations(self, **params: Unpack[CotopaxiProductRecommendationsStreamParams]) -> BinaryIO: ...
    @overload
    def product_recommendations(self, **params: Unpack[CotopaxiProductRecommendationsTextResponseParams]) -> str: ...
    @overload
    def product_recommendations(self, **params: Unpack[CotopaxiProductRecommendationsDefaultParams]) -> CotopaxiProductRecommendationsResponse: ...
    @overload
    def reviews(self, **params: Unpack[CotopaxiReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def reviews(self, **params: Unpack[CotopaxiReviewsTextResponseParams]) -> str: ...
    @overload
    def reviews(self, **params: Unpack[CotopaxiReviewsDefaultParams]) -> CotopaxiReviewsResponse: ...
    @overload
    def review_filters(self, **params: Unpack[CotopaxiReviewFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def review_filters(self, **params: Unpack[CotopaxiReviewFiltersTextResponseParams]) -> str: ...
    @overload
    def review_filters(self, **params: Unpack[CotopaxiReviewFiltersDefaultParams]) -> CotopaxiReviewFiltersResponse: ...
    @overload
    def search(self, **params: Unpack[CotopaxiSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[CotopaxiSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[CotopaxiSearchDefaultParams]) -> CotopaxiSearchResponse: ...
    @overload
    def search_suggest(self, **params: Unpack[CotopaxiSearchSuggestStreamParams]) -> BinaryIO: ...
    @overload
    def search_suggest(self, **params: Unpack[CotopaxiSearchSuggestTextResponseParams]) -> str: ...
    @overload
    def search_suggest(self, **params: Unpack[CotopaxiSearchSuggestDefaultParams]) -> CotopaxiSearchSuggestResponse: ...
    @overload
    def sitemap_urls(self, **params: Unpack[CotopaxiSitemapUrlsStreamParams]) -> BinaryIO: ...
    @overload
    def sitemap_urls(self, **params: Unpack[CotopaxiSitemapUrlsTextResponseParams]) -> str: ...
    @overload
    def sitemap_urls(self, **params: Unpack[CotopaxiSitemapUrlsDefaultParams]) -> CotopaxiSitemapUrlsResponse: ...
    @overload
    def sitemaps(self, **params: Unpack[CotopaxiSitemapsStreamParams]) -> BinaryIO: ...
    @overload
    def sitemaps(self, **params: Unpack[CotopaxiSitemapsTextResponseParams]) -> str: ...
    @overload
    def sitemaps(self, **params: Unpack[CotopaxiSitemapsDefaultParams]) -> CotopaxiSitemapsResponse: ...
    @overload
    def store(self, **params: Unpack[CotopaxiStoreStreamParams]) -> BinaryIO: ...
    @overload
    def store(self, **params: Unpack[CotopaxiStoreTextResponseParams]) -> str: ...
    @overload
    def store(self, **params: Unpack[CotopaxiStoreDefaultParams]) -> CotopaxiStoreResponse: ...

class AsyncCotopaxiClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncCotopaxiClient: ...
    cotopaxi: _AsyncCotopaxiGroup
    @overload
    async def collection_details(self, **params: Unpack[CotopaxiCollectionDetailsStreamParams]) -> BinaryIO: ...
    @overload
    async def collection_details(self, **params: Unpack[CotopaxiCollectionDetailsTextResponseParams]) -> str: ...
    @overload
    async def collection_details(self, **params: Unpack[CotopaxiCollectionDetailsDefaultParams]) -> CotopaxiCollectionDetailsResponse: ...
    @overload
    async def collection_filters(self, **params: Unpack[CotopaxiCollectionFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def collection_filters(self, **params: Unpack[CotopaxiCollectionFiltersTextResponseParams]) -> str: ...
    @overload
    async def collection_filters(self, **params: Unpack[CotopaxiCollectionFiltersDefaultParams]) -> CotopaxiCollectionFiltersResponse: ...
    @overload
    async def collections(self, **params: Unpack[CotopaxiCollectionsStreamParams]) -> BinaryIO: ...
    @overload
    async def collections(self, **params: Unpack[CotopaxiCollectionsTextResponseParams]) -> str: ...
    @overload
    async def collections(self, **params: Unpack[CotopaxiCollectionsDefaultParams]) -> CotopaxiCollectionsResponse: ...
    @overload
    async def collection_products(self, **params: Unpack[CotopaxiCollectionProductsStreamParams]) -> BinaryIO: ...
    @overload
    async def collection_products(self, **params: Unpack[CotopaxiCollectionProductsTextResponseParams]) -> str: ...
    @overload
    async def collection_products(self, **params: Unpack[CotopaxiCollectionProductsDefaultParams]) -> CotopaxiCollectionProductsResponse: ...
    @overload
    async def colors(self, **params: Unpack[CotopaxiColorsStreamParams]) -> BinaryIO: ...
    @overload
    async def colors(self, **params: Unpack[CotopaxiColorsTextResponseParams]) -> str: ...
    @overload
    async def colors(self, **params: Unpack[CotopaxiColorsDefaultParams]) -> CotopaxiColorsResponse: ...
    @overload
    async def navigation(self, **params: Unpack[CotopaxiNavigationStreamParams]) -> BinaryIO: ...
    @overload
    async def navigation(self, **params: Unpack[CotopaxiNavigationTextResponseParams]) -> str: ...
    @overload
    async def navigation(self, **params: Unpack[CotopaxiNavigationDefaultParams]) -> CotopaxiNavigationResponse: ...
    @overload
    async def pages(self, **params: Unpack[CotopaxiPagesStreamParams]) -> BinaryIO: ...
    @overload
    async def pages(self, **params: Unpack[CotopaxiPagesTextResponseParams]) -> str: ...
    @overload
    async def pages(self, **params: Unpack[CotopaxiPagesDefaultParams]) -> CotopaxiPagesResponse: ...
    @overload
    async def page(self, **params: Unpack[CotopaxiPageStreamParams]) -> BinaryIO: ...
    @overload
    async def page(self, **params: Unpack[CotopaxiPageTextResponseParams]) -> str: ...
    @overload
    async def page(self, **params: Unpack[CotopaxiPageDefaultParams]) -> CotopaxiPageResponse: ...
    @overload
    async def product_details(self, **params: Unpack[CotopaxiProductDetailsStreamParams]) -> BinaryIO: ...
    @overload
    async def product_details(self, **params: Unpack[CotopaxiProductDetailsTextResponseParams]) -> str: ...
    @overload
    async def product_details(self, **params: Unpack[CotopaxiProductDetailsDefaultParams]) -> CotopaxiProductDetailsResponse: ...
    @overload
    async def products(self, **params: Unpack[CotopaxiProductsStreamParams]) -> BinaryIO: ...
    @overload
    async def products(self, **params: Unpack[CotopaxiProductsTextResponseParams]) -> str: ...
    @overload
    async def products(self, **params: Unpack[CotopaxiProductsDefaultParams]) -> CotopaxiProductsResponse: ...
    @overload
    async def product(self, **params: Unpack[CotopaxiProductStreamParams]) -> BinaryIO: ...
    @overload
    async def product(self, **params: Unpack[CotopaxiProductTextResponseParams]) -> str: ...
    @overload
    async def product(self, **params: Unpack[CotopaxiProductDefaultParams]) -> CotopaxiProductResponse: ...
    @overload
    async def product_recommendations(self, **params: Unpack[CotopaxiProductRecommendationsStreamParams]) -> BinaryIO: ...
    @overload
    async def product_recommendations(self, **params: Unpack[CotopaxiProductRecommendationsTextResponseParams]) -> str: ...
    @overload
    async def product_recommendations(self, **params: Unpack[CotopaxiProductRecommendationsDefaultParams]) -> CotopaxiProductRecommendationsResponse: ...
    @overload
    async def reviews(self, **params: Unpack[CotopaxiReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def reviews(self, **params: Unpack[CotopaxiReviewsTextResponseParams]) -> str: ...
    @overload
    async def reviews(self, **params: Unpack[CotopaxiReviewsDefaultParams]) -> CotopaxiReviewsResponse: ...
    @overload
    async def review_filters(self, **params: Unpack[CotopaxiReviewFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def review_filters(self, **params: Unpack[CotopaxiReviewFiltersTextResponseParams]) -> str: ...
    @overload
    async def review_filters(self, **params: Unpack[CotopaxiReviewFiltersDefaultParams]) -> CotopaxiReviewFiltersResponse: ...
    @overload
    async def search(self, **params: Unpack[CotopaxiSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[CotopaxiSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[CotopaxiSearchDefaultParams]) -> CotopaxiSearchResponse: ...
    @overload
    async def search_suggest(self, **params: Unpack[CotopaxiSearchSuggestStreamParams]) -> BinaryIO: ...
    @overload
    async def search_suggest(self, **params: Unpack[CotopaxiSearchSuggestTextResponseParams]) -> str: ...
    @overload
    async def search_suggest(self, **params: Unpack[CotopaxiSearchSuggestDefaultParams]) -> CotopaxiSearchSuggestResponse: ...
    @overload
    async def sitemap_urls(self, **params: Unpack[CotopaxiSitemapUrlsStreamParams]) -> BinaryIO: ...
    @overload
    async def sitemap_urls(self, **params: Unpack[CotopaxiSitemapUrlsTextResponseParams]) -> str: ...
    @overload
    async def sitemap_urls(self, **params: Unpack[CotopaxiSitemapUrlsDefaultParams]) -> CotopaxiSitemapUrlsResponse: ...
    @overload
    async def sitemaps(self, **params: Unpack[CotopaxiSitemapsStreamParams]) -> BinaryIO: ...
    @overload
    async def sitemaps(self, **params: Unpack[CotopaxiSitemapsTextResponseParams]) -> str: ...
    @overload
    async def sitemaps(self, **params: Unpack[CotopaxiSitemapsDefaultParams]) -> CotopaxiSitemapsResponse: ...
    @overload
    async def store(self, **params: Unpack[CotopaxiStoreStreamParams]) -> BinaryIO: ...
    @overload
    async def store(self, **params: Unpack[CotopaxiStoreTextResponseParams]) -> str: ...
    @overload
    async def store(self, **params: Unpack[CotopaxiStoreDefaultParams]) -> CotopaxiStoreResponse: ...

class _AsyncCotopaxiGroup:
    @overload
    async def collection_details(self, **params: Unpack[CotopaxiCollectionDetailsStreamParams]) -> BinaryIO: ...
    @overload
    async def collection_details(self, **params: Unpack[CotopaxiCollectionDetailsTextResponseParams]) -> str: ...
    @overload
    async def collection_details(self, **params: Unpack[CotopaxiCollectionDetailsDefaultParams]) -> CotopaxiCollectionDetailsResponse: ...
    @overload
    async def collection_filters(self, **params: Unpack[CotopaxiCollectionFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def collection_filters(self, **params: Unpack[CotopaxiCollectionFiltersTextResponseParams]) -> str: ...
    @overload
    async def collection_filters(self, **params: Unpack[CotopaxiCollectionFiltersDefaultParams]) -> CotopaxiCollectionFiltersResponse: ...
    @overload
    async def collections(self, **params: Unpack[CotopaxiCollectionsStreamParams]) -> BinaryIO: ...
    @overload
    async def collections(self, **params: Unpack[CotopaxiCollectionsTextResponseParams]) -> str: ...
    @overload
    async def collections(self, **params: Unpack[CotopaxiCollectionsDefaultParams]) -> CotopaxiCollectionsResponse: ...
    @overload
    async def collection_products(self, **params: Unpack[CotopaxiCollectionProductsStreamParams]) -> BinaryIO: ...
    @overload
    async def collection_products(self, **params: Unpack[CotopaxiCollectionProductsTextResponseParams]) -> str: ...
    @overload
    async def collection_products(self, **params: Unpack[CotopaxiCollectionProductsDefaultParams]) -> CotopaxiCollectionProductsResponse: ...
    @overload
    async def colors(self, **params: Unpack[CotopaxiColorsStreamParams]) -> BinaryIO: ...
    @overload
    async def colors(self, **params: Unpack[CotopaxiColorsTextResponseParams]) -> str: ...
    @overload
    async def colors(self, **params: Unpack[CotopaxiColorsDefaultParams]) -> CotopaxiColorsResponse: ...
    @overload
    async def navigation(self, **params: Unpack[CotopaxiNavigationStreamParams]) -> BinaryIO: ...
    @overload
    async def navigation(self, **params: Unpack[CotopaxiNavigationTextResponseParams]) -> str: ...
    @overload
    async def navigation(self, **params: Unpack[CotopaxiNavigationDefaultParams]) -> CotopaxiNavigationResponse: ...
    @overload
    async def pages(self, **params: Unpack[CotopaxiPagesStreamParams]) -> BinaryIO: ...
    @overload
    async def pages(self, **params: Unpack[CotopaxiPagesTextResponseParams]) -> str: ...
    @overload
    async def pages(self, **params: Unpack[CotopaxiPagesDefaultParams]) -> CotopaxiPagesResponse: ...
    @overload
    async def page(self, **params: Unpack[CotopaxiPageStreamParams]) -> BinaryIO: ...
    @overload
    async def page(self, **params: Unpack[CotopaxiPageTextResponseParams]) -> str: ...
    @overload
    async def page(self, **params: Unpack[CotopaxiPageDefaultParams]) -> CotopaxiPageResponse: ...
    @overload
    async def product_details(self, **params: Unpack[CotopaxiProductDetailsStreamParams]) -> BinaryIO: ...
    @overload
    async def product_details(self, **params: Unpack[CotopaxiProductDetailsTextResponseParams]) -> str: ...
    @overload
    async def product_details(self, **params: Unpack[CotopaxiProductDetailsDefaultParams]) -> CotopaxiProductDetailsResponse: ...
    @overload
    async def products(self, **params: Unpack[CotopaxiProductsStreamParams]) -> BinaryIO: ...
    @overload
    async def products(self, **params: Unpack[CotopaxiProductsTextResponseParams]) -> str: ...
    @overload
    async def products(self, **params: Unpack[CotopaxiProductsDefaultParams]) -> CotopaxiProductsResponse: ...
    @overload
    async def product(self, **params: Unpack[CotopaxiProductStreamParams]) -> BinaryIO: ...
    @overload
    async def product(self, **params: Unpack[CotopaxiProductTextResponseParams]) -> str: ...
    @overload
    async def product(self, **params: Unpack[CotopaxiProductDefaultParams]) -> CotopaxiProductResponse: ...
    @overload
    async def product_recommendations(self, **params: Unpack[CotopaxiProductRecommendationsStreamParams]) -> BinaryIO: ...
    @overload
    async def product_recommendations(self, **params: Unpack[CotopaxiProductRecommendationsTextResponseParams]) -> str: ...
    @overload
    async def product_recommendations(self, **params: Unpack[CotopaxiProductRecommendationsDefaultParams]) -> CotopaxiProductRecommendationsResponse: ...
    @overload
    async def reviews(self, **params: Unpack[CotopaxiReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def reviews(self, **params: Unpack[CotopaxiReviewsTextResponseParams]) -> str: ...
    @overload
    async def reviews(self, **params: Unpack[CotopaxiReviewsDefaultParams]) -> CotopaxiReviewsResponse: ...
    @overload
    async def review_filters(self, **params: Unpack[CotopaxiReviewFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def review_filters(self, **params: Unpack[CotopaxiReviewFiltersTextResponseParams]) -> str: ...
    @overload
    async def review_filters(self, **params: Unpack[CotopaxiReviewFiltersDefaultParams]) -> CotopaxiReviewFiltersResponse: ...
    @overload
    async def search(self, **params: Unpack[CotopaxiSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[CotopaxiSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[CotopaxiSearchDefaultParams]) -> CotopaxiSearchResponse: ...
    @overload
    async def search_suggest(self, **params: Unpack[CotopaxiSearchSuggestStreamParams]) -> BinaryIO: ...
    @overload
    async def search_suggest(self, **params: Unpack[CotopaxiSearchSuggestTextResponseParams]) -> str: ...
    @overload
    async def search_suggest(self, **params: Unpack[CotopaxiSearchSuggestDefaultParams]) -> CotopaxiSearchSuggestResponse: ...
    @overload
    async def sitemap_urls(self, **params: Unpack[CotopaxiSitemapUrlsStreamParams]) -> BinaryIO: ...
    @overload
    async def sitemap_urls(self, **params: Unpack[CotopaxiSitemapUrlsTextResponseParams]) -> str: ...
    @overload
    async def sitemap_urls(self, **params: Unpack[CotopaxiSitemapUrlsDefaultParams]) -> CotopaxiSitemapUrlsResponse: ...
    @overload
    async def sitemaps(self, **params: Unpack[CotopaxiSitemapsStreamParams]) -> BinaryIO: ...
    @overload
    async def sitemaps(self, **params: Unpack[CotopaxiSitemapsTextResponseParams]) -> str: ...
    @overload
    async def sitemaps(self, **params: Unpack[CotopaxiSitemapsDefaultParams]) -> CotopaxiSitemapsResponse: ...
    @overload
    async def store(self, **params: Unpack[CotopaxiStoreStreamParams]) -> BinaryIO: ...
    @overload
    async def store(self, **params: Unpack[CotopaxiStoreTextResponseParams]) -> str: ...
    @overload
    async def store(self, **params: Unpack[CotopaxiStoreDefaultParams]) -> CotopaxiStoreResponse: ...

CotopaxiCollectionDetailsDefaultParams = TypedDict('CotopaxiCollectionDetailsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'collection_id': Required[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

CotopaxiCollectionDetailsTextResponseParams = TypedDict('CotopaxiCollectionDetailsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'collection_id': Required[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

CotopaxiCollectionDetailsStreamParams = TypedDict('CotopaxiCollectionDetailsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'collection_id': Required[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

CotopaxiCollectionFiltersDefaultParams = TypedDict('CotopaxiCollectionFiltersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'collection_id': Required[str],
}, total=False)

CotopaxiCollectionFiltersTextResponseParams = TypedDict('CotopaxiCollectionFiltersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'collection_id': Required[str],
}, total=False)

CotopaxiCollectionFiltersStreamParams = TypedDict('CotopaxiCollectionFiltersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'collection_id': Required[str],
}, total=False)

CotopaxiCollectionsDefaultParams = TypedDict('CotopaxiCollectionsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

CotopaxiCollectionsTextResponseParams = TypedDict('CotopaxiCollectionsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

CotopaxiCollectionsStreamParams = TypedDict('CotopaxiCollectionsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

CotopaxiCollectionProductsDefaultParams = TypedDict('CotopaxiCollectionProductsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'handle': Required[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

CotopaxiCollectionProductsTextResponseParams = TypedDict('CotopaxiCollectionProductsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'handle': Required[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

CotopaxiCollectionProductsStreamParams = TypedDict('CotopaxiCollectionProductsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'handle': Required[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

CotopaxiColorsDefaultParams = TypedDict('CotopaxiColorsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

CotopaxiColorsTextResponseParams = TypedDict('CotopaxiColorsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

CotopaxiColorsStreamParams = TypedDict('CotopaxiColorsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

CotopaxiNavigationDefaultParams = TypedDict('CotopaxiNavigationDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

CotopaxiNavigationTextResponseParams = TypedDict('CotopaxiNavigationTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

CotopaxiNavigationStreamParams = TypedDict('CotopaxiNavigationStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

CotopaxiPagesDefaultParams = TypedDict('CotopaxiPagesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

CotopaxiPagesTextResponseParams = TypedDict('CotopaxiPagesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

CotopaxiPagesStreamParams = TypedDict('CotopaxiPagesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

CotopaxiPageDefaultParams = TypedDict('CotopaxiPageDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'handle': Required[str],
}, total=False)

CotopaxiPageTextResponseParams = TypedDict('CotopaxiPageTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'handle': Required[str],
}, total=False)

CotopaxiPageStreamParams = TypedDict('CotopaxiPageStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'handle': Required[str],
}, total=False)

CotopaxiProductDetailsDefaultParams = TypedDict('CotopaxiProductDetailsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'product_id': Required[str],
}, total=False)

CotopaxiProductDetailsTextResponseParams = TypedDict('CotopaxiProductDetailsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'product_id': Required[str],
}, total=False)

CotopaxiProductDetailsStreamParams = TypedDict('CotopaxiProductDetailsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'product_id': Required[str],
}, total=False)

CotopaxiProductsDefaultParams = TypedDict('CotopaxiProductsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

CotopaxiProductsTextResponseParams = TypedDict('CotopaxiProductsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

CotopaxiProductsStreamParams = TypedDict('CotopaxiProductsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

CotopaxiProductDefaultParams = TypedDict('CotopaxiProductDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'handle': Required[str],
}, total=False)

CotopaxiProductTextResponseParams = TypedDict('CotopaxiProductTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'handle': Required[str],
}, total=False)

CotopaxiProductStreamParams = TypedDict('CotopaxiProductStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'handle': Required[str],
}, total=False)

CotopaxiProductRecommendationsDefaultParams = TypedDict('CotopaxiProductRecommendationsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'handle': Required[str],
    'limit': NotRequired[int],
    'intent': NotRequired[Literal['related', 'complementary']],
}, total=False)

CotopaxiProductRecommendationsTextResponseParams = TypedDict('CotopaxiProductRecommendationsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'handle': Required[str],
    'limit': NotRequired[int],
    'intent': NotRequired[Literal['related', 'complementary']],
}, total=False)

CotopaxiProductRecommendationsStreamParams = TypedDict('CotopaxiProductRecommendationsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'handle': Required[str],
    'limit': NotRequired[int],
    'intent': NotRequired[Literal['related', 'complementary']],
}, total=False)

CotopaxiReviewsDefaultParams = TypedDict('CotopaxiReviewsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'product_id': NotRequired[str],
    'sort': NotRequired[Literal['relevance', 'newest', 'highest_rating', 'lowest_rating', 'with_media', 'verified']],
    'rating': NotRequired[str],
    'q': NotRequired[str],
    'topics': NotRequired[str],
    'size': NotRequired[str],
    'color': NotRequired[str],
    'with_media': NotRequired[bool],
    'question_id': NotRequired[str],
    'answer': NotRequired[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

CotopaxiReviewsTextResponseParams = TypedDict('CotopaxiReviewsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'product_id': NotRequired[str],
    'sort': NotRequired[Literal['relevance', 'newest', 'highest_rating', 'lowest_rating', 'with_media', 'verified']],
    'rating': NotRequired[str],
    'q': NotRequired[str],
    'topics': NotRequired[str],
    'size': NotRequired[str],
    'color': NotRequired[str],
    'with_media': NotRequired[bool],
    'question_id': NotRequired[str],
    'answer': NotRequired[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

CotopaxiReviewsStreamParams = TypedDict('CotopaxiReviewsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'product_id': NotRequired[str],
    'sort': NotRequired[Literal['relevance', 'newest', 'highest_rating', 'lowest_rating', 'with_media', 'verified']],
    'rating': NotRequired[str],
    'q': NotRequired[str],
    'topics': NotRequired[str],
    'size': NotRequired[str],
    'color': NotRequired[str],
    'with_media': NotRequired[bool],
    'question_id': NotRequired[str],
    'answer': NotRequired[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

CotopaxiReviewFiltersDefaultParams = TypedDict('CotopaxiReviewFiltersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'product_id': Required[str],
}, total=False)

CotopaxiReviewFiltersTextResponseParams = TypedDict('CotopaxiReviewFiltersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'product_id': Required[str],
}, total=False)

CotopaxiReviewFiltersStreamParams = TypedDict('CotopaxiReviewFiltersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'product_id': Required[str],
}, total=False)

CotopaxiSearchDefaultParams = TypedDict('CotopaxiSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': Required[str],
    'sort': NotRequired[Literal['relevance', 'price_asc', 'price_desc']],
    'min_price': NotRequired[float],
    'max_price': NotRequired[float],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

CotopaxiSearchTextResponseParams = TypedDict('CotopaxiSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': Required[str],
    'sort': NotRequired[Literal['relevance', 'price_asc', 'price_desc']],
    'min_price': NotRequired[float],
    'max_price': NotRequired[float],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

CotopaxiSearchStreamParams = TypedDict('CotopaxiSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': Required[str],
    'sort': NotRequired[Literal['relevance', 'price_asc', 'price_desc']],
    'min_price': NotRequired[float],
    'max_price': NotRequired[float],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

CotopaxiSearchSuggestDefaultParams = TypedDict('CotopaxiSearchSuggestDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': Required[str],
    'types': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

CotopaxiSearchSuggestTextResponseParams = TypedDict('CotopaxiSearchSuggestTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': Required[str],
    'types': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

CotopaxiSearchSuggestStreamParams = TypedDict('CotopaxiSearchSuggestStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': Required[str],
    'types': NotRequired[str],
    'limit': NotRequired[int],
}, total=False)

CotopaxiSitemapUrlsDefaultParams = TypedDict('CotopaxiSitemapUrlsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'type': NotRequired[Literal['all', 'products', 'collections', 'pages', 'blogs', 'agentic_discovery', 'other']],
    'limit': NotRequired[int],
}, total=False)

CotopaxiSitemapUrlsTextResponseParams = TypedDict('CotopaxiSitemapUrlsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'type': NotRequired[Literal['all', 'products', 'collections', 'pages', 'blogs', 'agentic_discovery', 'other']],
    'limit': NotRequired[int],
}, total=False)

CotopaxiSitemapUrlsStreamParams = TypedDict('CotopaxiSitemapUrlsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'type': NotRequired[Literal['all', 'products', 'collections', 'pages', 'blogs', 'agentic_discovery', 'other']],
    'limit': NotRequired[int],
}, total=False)

CotopaxiSitemapsDefaultParams = TypedDict('CotopaxiSitemapsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

CotopaxiSitemapsTextResponseParams = TypedDict('CotopaxiSitemapsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

CotopaxiSitemapsStreamParams = TypedDict('CotopaxiSitemapsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

CotopaxiStoreDefaultParams = TypedDict('CotopaxiStoreDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

CotopaxiStoreTextResponseParams = TypedDict('CotopaxiStoreTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

CotopaxiStoreStreamParams = TypedDict('CotopaxiStoreStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)
