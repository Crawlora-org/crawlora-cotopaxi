<?php

declare(strict_types=1);

namespace Crawlora\Cotopaxi;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'cotopaxi';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 19;
    public const OPERATION_IDS = ["cotopaxi-collection-details", "cotopaxi-collection-filters", "cotopaxi-collection-products", "cotopaxi-collections", "cotopaxi-colors", "cotopaxi-navigation", "cotopaxi-page", "cotopaxi-pages", "cotopaxi-product", "cotopaxi-product-details", "cotopaxi-product-recommendations", "cotopaxi-products", "cotopaxi-review-filters", "cotopaxi-reviews", "cotopaxi-search", "cotopaxi-search-suggest", "cotopaxi-sitemap-urls", "cotopaxi-sitemaps", "cotopaxi-store"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"cotopaxi-collection-details": {"bodyParam": null, "bodyRequired": false, "id": "cotopaxi-collection-details", "method": "GET", "params": [{"description": "Numeric Shopify collection id, from `/cotopaxi/collections`", "in": "path", "name": "collection_id", "required": true, "type": "string", "x-example": "154691010621"}, {"description": "1-based page, defaults to 1", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Products per page, defaults to 20 and supports up to 50", "in": "query", "name": "limit", "type": "integer", "x-example": 20}], "path": "/cotopaxi/collection-details/{collection_id}", "pathParams": ["collection_id"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "cotopaxi-collection-filters": {"bodyParam": null, "bodyRequired": false, "id": "cotopaxi-collection-filters", "method": "GET", "params": [{"description": "Numeric Shopify collection id, from `/cotopaxi/collections`", "in": "path", "name": "collection_id", "required": true, "type": "string", "x-example": "154691010621"}], "path": "/cotopaxi/collection-filters/{collection_id}", "pathParams": ["collection_id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "cotopaxi-collection-products": {"bodyParam": null, "bodyRequired": false, "id": "cotopaxi-collection-products", "method": "GET", "params": [{"description": "Collection handle", "in": "path", "name": "handle", "required": true, "type": "string", "x-example": "mens-outerwear"}, {"description": "1-based page, defaults to 1", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Maximum products, defaults to 50 and supports up to 250", "in": "query", "name": "limit", "type": "integer", "x-example": 50}], "path": "/cotopaxi/collections/{handle}/products", "pathParams": ["handle"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "cotopaxi-collections": {"bodyParam": null, "bodyRequired": false, "id": "cotopaxi-collections", "method": "GET", "params": [{"description": "1-based page, defaults to 1", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Maximum collections, defaults to 50 and supports up to 250", "in": "query", "name": "limit", "type": "integer", "x-example": 50}], "path": "/cotopaxi/collections", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "cotopaxi-colors": {"bodyParam": null, "bodyRequired": false, "id": "cotopaxi-colors", "method": "GET", "params": [], "path": "/cotopaxi/colors", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "cotopaxi-navigation": {"bodyParam": null, "bodyRequired": false, "id": "cotopaxi-navigation", "method": "GET", "params": [], "path": "/cotopaxi/navigation", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "cotopaxi-page": {"bodyParam": null, "bodyRequired": false, "id": "cotopaxi-page", "method": "GET", "params": [{"description": "Page handle", "in": "path", "name": "handle", "required": true, "type": "string", "x-example": "shipping"}], "path": "/cotopaxi/pages/{handle}", "pathParams": ["handle"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "cotopaxi-pages": {"bodyParam": null, "bodyRequired": false, "id": "cotopaxi-pages", "method": "GET", "params": [{"description": "1-based page, defaults to 1", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Maximum static pages, defaults to 50 and supports up to 250", "in": "query", "name": "limit", "type": "integer", "x-example": 50}], "path": "/cotopaxi/pages", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "cotopaxi-product": {"bodyParam": null, "bodyRequired": false, "id": "cotopaxi-product", "method": "GET", "params": [{"description": "Product handle", "in": "path", "name": "handle", "required": true, "type": "string", "x-example": "rayu-rain-parka-womens"}], "path": "/cotopaxi/products/{handle}", "pathParams": ["handle"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "cotopaxi-product-details": {"bodyParam": null, "bodyRequired": false, "id": "cotopaxi-product-details", "method": "GET", "params": [{"description": "Numeric Shopify product id, from the id field of the other Cotopaxi endpoints", "in": "path", "name": "product_id", "required": true, "type": "string", "x-example": "7761784471613"}], "path": "/cotopaxi/product-details/{product_id}", "pathParams": ["product_id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "cotopaxi-product-recommendations": {"bodyParam": null, "bodyRequired": false, "id": "cotopaxi-product-recommendations", "method": "GET", "params": [{"description": "Product handle", "in": "path", "name": "handle", "required": true, "type": "string", "x-example": "rayu-rain-parka-womens"}, {"description": "Maximum products, defaults to 10 and supports up to 20", "in": "query", "name": "limit", "type": "integer", "x-example": 10}, {"description": "Recommendation intent. Allowed values: related, complementary", "enum": ["related", "complementary"], "in": "query", "name": "intent", "type": "string", "x-example": "related"}], "path": "/cotopaxi/products/{handle}/recommendations", "pathParams": ["handle"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}, {"enum": ["related", "complementary"], "in": "query", "name": "intent", "type": "string"}], "security": ["ApiKeyAuth"]}, "cotopaxi-products": {"bodyParam": null, "bodyRequired": false, "id": "cotopaxi-products", "method": "GET", "params": [{"description": "1-based page, defaults to 1", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Maximum products, defaults to 50 and supports up to 250", "in": "query", "name": "limit", "type": "integer", "x-example": 50}], "path": "/cotopaxi/products", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "cotopaxi-review-filters": {"bodyParam": null, "bodyRequired": false, "id": "cotopaxi-review-filters", "method": "GET", "params": [{"description": "Numeric Shopify product id", "in": "query", "name": "product_id", "required": true, "type": "string", "x-example": "6640205725757"}], "path": "/cotopaxi/reviews/filters", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "product_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "cotopaxi-reviews": {"bodyParam": null, "bodyRequired": false, "id": "cotopaxi-reviews", "method": "GET", "params": [{"description": "Numeric Shopify product id. Leave out for reviews of the store itself", "in": "query", "name": "product_id", "type": "string", "x-example": "6640205725757"}, {"description": "Sort order, defaults to newest. Allowed values: relevance, newest, highest_rating, lowest_rating, with_media, verified", "enum": ["relevance", "newest", "highest_rating", "lowest_rating", "with_media", "verified"], "in": "query", "name": "sort", "type": "string", "x-example": "newest"}, {"description": "Star ratings to keep, comma-separated. Allowed values: 1, 2, 3, 4, 5", "in": "query", "name": "rating", "type": "string", "x-example": "4,5"}, {"description": "Text the review must contain, up to 200 characters", "in": "query", "name": "q", "type": "string", "x-example": "zipper"}, {"description": "Topics the review must mention, comma-separated, from `/cotopaxi/reviews/filters`", "in": "query", "name": "topics", "type": "string", "x-example": "fit"}, {"description": "Size bought, exactly as in the reviews", "in": "query", "name": "size", "type": "string", "x-example": "M"}, {"description": "Color bought, exactly as in the reviews", "in": "query", "name": "color", "type": "string", "x-example": "All Black"}, {"description": "Keep only reviews with photos or videos", "in": "query", "name": "with_media", "type": "boolean", "x-example": false}, {"description": "Id of a review question, from `/cotopaxi/reviews/filters`. Use with `answer`", "in": "query", "name": "question_id", "type": "string", "x-example": "91708"}, {"description": "Answer to keep for `question_id`: an option value from `/cotopaxi/reviews/filters`", "in": "query", "name": "answer", "type": "string", "x-example": "2"}, {"description": "1-based page, defaults to 1", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Reviews per page, defaults to 20 and supports up to 100", "in": "query", "name": "limit", "type": "integer", "x-example": 20}], "path": "/cotopaxi/reviews", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "product_id", "type": "string"}, {"enum": ["relevance", "newest", "highest_rating", "lowest_rating", "with_media", "verified"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "rating", "type": "string"}, {"in": "query", "name": "q", "type": "string"}, {"in": "query", "name": "topics", "type": "string"}, {"in": "query", "name": "size", "type": "string"}, {"in": "query", "name": "color", "type": "string"}, {"in": "query", "name": "with_media", "type": "boolean"}, {"in": "query", "name": "question_id", "type": "string"}, {"in": "query", "name": "answer", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "cotopaxi-search": {"bodyParam": null, "bodyRequired": false, "id": "cotopaxi-search", "method": "GET", "params": [{"description": "Search text, up to 200 characters", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "rain jacket"}, {"description": "Sort order, defaults to relevance. Allowed values: relevance, price_asc, price_desc", "enum": ["relevance", "price_asc", "price_desc"], "in": "query", "name": "sort", "type": "string", "x-example": "relevance"}, {"description": "Lowest variant price in US dollars", "in": "query", "name": "min_price", "type": "number", "x-example": 50}, {"description": "Highest variant price in US dollars", "in": "query", "name": "max_price", "type": "number", "x-example": 150}, {"description": "1-based page, defaults to 1", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Products per page, defaults to 20 and supports up to 50. page times limit must not exceed 250", "in": "query", "name": "limit", "type": "integer", "x-example": 20}], "path": "/cotopaxi/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}, {"enum": ["relevance", "price_asc", "price_desc"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "min_price", "type": "number"}, {"in": "query", "name": "max_price", "type": "number"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "cotopaxi-search-suggest": {"bodyParam": null, "bodyRequired": false, "id": "cotopaxi-search-suggest", "method": "GET", "params": [{"description": "Search query", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "rain jacket"}, {"description": "Comma-separated suggestion types. Allowed values: product, collection, query", "in": "query", "name": "types", "type": "string", "x-example": "product,collection,query"}, {"description": "Maximum results per type, defaults to 10 and supports up to 20", "in": "query", "name": "limit", "type": "integer", "x-example": 10}], "path": "/cotopaxi/search/suggest", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}, {"in": "query", "name": "types", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "cotopaxi-sitemap-urls": {"bodyParam": null, "bodyRequired": false, "id": "cotopaxi-sitemap-urls", "method": "GET", "params": [{"description": "Sitemap type. Allowed values: all, products, collections, pages, blogs, agentic_discovery, other", "enum": ["all", "products", "collections", "pages", "blogs", "agentic_discovery", "other"], "in": "query", "name": "type", "type": "string", "x-example": "products"}, {"description": "Maximum URL entries, defaults to 50 and supports up to 250", "in": "query", "name": "limit", "type": "integer", "x-example": 50}], "path": "/cotopaxi/sitemap/urls", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["all", "products", "collections", "pages", "blogs", "agentic_discovery", "other"], "in": "query", "name": "type", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "cotopaxi-sitemaps": {"bodyParam": null, "bodyRequired": false, "id": "cotopaxi-sitemaps", "method": "GET", "params": [], "path": "/cotopaxi/sitemaps", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "cotopaxi-store": {"bodyParam": null, "bodyRequired": false, "id": "cotopaxi-store", "method": "GET", "params": [], "path": "/cotopaxi/store", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-cotopaxi-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function collection_details(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("cotopaxi-collection-details", $params, $responseType);
    }
    public function collection_filters(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("cotopaxi-collection-filters", $params, $responseType);
    }
    public function collections(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("cotopaxi-collections", $params, $responseType);
    }
    public function collection_products(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("cotopaxi-collection-products", $params, $responseType);
    }
    public function colors(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("cotopaxi-colors", $params, $responseType);
    }
    public function navigation(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("cotopaxi-navigation", $params, $responseType);
    }
    public function pages(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("cotopaxi-pages", $params, $responseType);
    }
    public function page(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("cotopaxi-page", $params, $responseType);
    }
    public function product_details(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("cotopaxi-product-details", $params, $responseType);
    }
    public function products(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("cotopaxi-products", $params, $responseType);
    }
    public function product(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("cotopaxi-product", $params, $responseType);
    }
    public function product_recommendations(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("cotopaxi-product-recommendations", $params, $responseType);
    }
    public function reviews(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("cotopaxi-reviews", $params, $responseType);
    }
    public function review_filters(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("cotopaxi-review-filters", $params, $responseType);
    }
    public function search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("cotopaxi-search", $params, $responseType);
    }
    public function search_suggest(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("cotopaxi-search-suggest", $params, $responseType);
    }
    public function sitemap_urls(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("cotopaxi-sitemap-urls", $params, $responseType);
    }
    public function sitemaps(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("cotopaxi-sitemaps", $params, $responseType);
    }
    public function store(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("cotopaxi-store", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}
