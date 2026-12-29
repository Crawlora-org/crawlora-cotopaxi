package net.crawlora.cotopaxi;

import net.crawlora.Json;

import java.io.IOException;
import java.net.URI;
import java.net.URLEncoder;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.charset.StandardCharsets;
import java.time.Duration;
import java.util.ArrayList;
import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.Set;
import java.util.TreeSet;

/** Client for the Cotopaxi endpoints hosted by Crawlora. */
public final class Client implements AutoCloseable {
    public static final String DEFAULT_BASE_URL = "https://api.crawlora.net/api/v1";
    public static final int OPERATION_COUNT = 19;
    public static final List<String> OPERATION_IDS = List.of(
            "cotopaxi-collection-details",
            "cotopaxi-collection-filters",
            "cotopaxi-collection-products",
            "cotopaxi-collections",
            "cotopaxi-colors",
            "cotopaxi-navigation",
            "cotopaxi-page",
            "cotopaxi-pages",
            "cotopaxi-product",
            "cotopaxi-product-details",
            "cotopaxi-product-recommendations",
            "cotopaxi-products",
            "cotopaxi-review-filters",
            "cotopaxi-reviews",
            "cotopaxi-search",
            "cotopaxi-search-suggest",
            "cotopaxi-sitemap-urls",
            "cotopaxi-sitemaps",
            "cotopaxi-store"
    );

    private static final Map<String, Operation> OPERATIONS;
    static {
        Map<String, Operation> operations = new LinkedHashMap<>();
        operations.put("cotopaxi-collection-details", new Operation("cotopaxi-collection-details", "GET", "/cotopaxi/collection-details/{collection_id}", Map.ofEntries(Map.entry("collection_id", new Param("collection_id", "path", true, "string", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("cotopaxi-collection-filters", new Operation("cotopaxi-collection-filters", "GET", "/cotopaxi/collection-filters/{collection_id}", Map.ofEntries(Map.entry("collection_id", new Param("collection_id", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("cotopaxi-collections", new Operation("cotopaxi-collections", "GET", "/cotopaxi/collections", Map.ofEntries(Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("cotopaxi-collection-products", new Operation("cotopaxi-collection-products", "GET", "/cotopaxi/collections/{handle}/products", Map.ofEntries(Map.entry("handle", new Param("handle", "path", true, "string", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("cotopaxi-colors", new Operation("cotopaxi-colors", "GET", "/cotopaxi/colors", Map.of(), List.of("application/json")));
        operations.put("cotopaxi-navigation", new Operation("cotopaxi-navigation", "GET", "/cotopaxi/navigation", Map.of(), List.of("application/json")));
        operations.put("cotopaxi-pages", new Operation("cotopaxi-pages", "GET", "/cotopaxi/pages", Map.ofEntries(Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("cotopaxi-page", new Operation("cotopaxi-page", "GET", "/cotopaxi/pages/{handle}", Map.ofEntries(Map.entry("handle", new Param("handle", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("cotopaxi-product-details", new Operation("cotopaxi-product-details", "GET", "/cotopaxi/product-details/{product_id}", Map.ofEntries(Map.entry("product_id", new Param("product_id", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("cotopaxi-products", new Operation("cotopaxi-products", "GET", "/cotopaxi/products", Map.ofEntries(Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("cotopaxi-product", new Operation("cotopaxi-product", "GET", "/cotopaxi/products/{handle}", Map.ofEntries(Map.entry("handle", new Param("handle", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("cotopaxi-product-recommendations", new Operation("cotopaxi-product-recommendations", "GET", "/cotopaxi/products/{handle}/recommendations", Map.ofEntries(Map.entry("handle", new Param("handle", "path", true, "string", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("intent", new Param("intent", "query", false, "string", List.of("related", "complementary"), "csv"))), List.of("application/json")));
        operations.put("cotopaxi-reviews", new Operation("cotopaxi-reviews", "GET", "/cotopaxi/reviews", Map.ofEntries(Map.entry("product_id", new Param("product_id", "query", false, "string", List.of(), "csv")), Map.entry("sort", new Param("sort", "query", false, "string", List.of("relevance", "newest", "highest_rating", "lowest_rating", "with_media", "verified"), "csv")), Map.entry("rating", new Param("rating", "query", false, "string", List.of(), "csv")), Map.entry("q", new Param("q", "query", false, "string", List.of(), "csv")), Map.entry("topics", new Param("topics", "query", false, "string", List.of(), "csv")), Map.entry("size", new Param("size", "query", false, "string", List.of(), "csv")), Map.entry("color", new Param("color", "query", false, "string", List.of(), "csv")), Map.entry("with_media", new Param("with_media", "query", false, "boolean", List.of(), "csv")), Map.entry("question_id", new Param("question_id", "query", false, "string", List.of(), "csv")), Map.entry("answer", new Param("answer", "query", false, "string", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("cotopaxi-review-filters", new Operation("cotopaxi-review-filters", "GET", "/cotopaxi/reviews/filters", Map.ofEntries(Map.entry("product_id", new Param("product_id", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("cotopaxi-search", new Operation("cotopaxi-search", "GET", "/cotopaxi/search", Map.ofEntries(Map.entry("q", new Param("q", "query", true, "string", List.of(), "csv")), Map.entry("sort", new Param("sort", "query", false, "string", List.of("relevance", "price_asc", "price_desc"), "csv")), Map.entry("min_price", new Param("min_price", "query", false, "number", List.of(), "csv")), Map.entry("max_price", new Param("max_price", "query", false, "number", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("cotopaxi-search-suggest", new Operation("cotopaxi-search-suggest", "GET", "/cotopaxi/search/suggest", Map.ofEntries(Map.entry("q", new Param("q", "query", true, "string", List.of(), "csv")), Map.entry("types", new Param("types", "query", false, "string", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("cotopaxi-sitemap-urls", new Operation("cotopaxi-sitemap-urls", "GET", "/cotopaxi/sitemap/urls", Map.ofEntries(Map.entry("type", new Param("type", "query", false, "string", List.of("all", "products", "collections", "pages", "blogs", "agentic_discovery", "other"), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("cotopaxi-sitemaps", new Operation("cotopaxi-sitemaps", "GET", "/cotopaxi/sitemaps", Map.of(), List.of("application/json")));
        operations.put("cotopaxi-store", new Operation("cotopaxi-store", "GET", "/cotopaxi/store", Map.of(), List.of("application/json")));
        OPERATIONS = Collections.unmodifiableMap(operations);
    }

    private final String apiKey;
    private final String baseUrl;
    private final Duration timeout;
    private final HttpClient http;
    private volatile boolean closed;

    /** Create a client using Crawlora's hosted API and the default 30 second timeout. */
    public Client(String apiKey) {
        this(apiKey, DEFAULT_BASE_URL, Duration.ofSeconds(30));
    }

    /** Create a client with an explicit hosted API base URL and request timeout. */
    public Client(String apiKey, String baseUrl, Duration timeout) {
        if (apiKey == null || apiKey.isBlank()) throw new IllegalArgumentException("apiKey is required");
        if (baseUrl == null || baseUrl.isBlank()) throw new IllegalArgumentException("baseUrl is required");
        this.apiKey = apiKey;
        this.baseUrl = baseUrl.replaceAll("/+$", "");
        this.timeout = Objects.requireNonNull(timeout, "timeout");
        if (timeout.isZero() || timeout.isNegative()) throw new IllegalArgumentException("timeout must be positive");
        this.http = HttpClient.newBuilder().connectTimeout(timeout).build();
    }

    public String getBaseUrl() { return baseUrl; }
    public Duration getTimeout() { return timeout; }
    public int getOperationCount() { return OPERATION_COUNT; }
    public List<String> getOperationIds() { return OPERATION_IDS; }
    public static Map<String, Operation> operations() { return OPERATIONS; }

    /** Dispatch a selected operation by id. Parameters use the exact OpenAPI names. */
    public Object request(String operationId, Map<String, ?> params) {
        if (closed) throw new IllegalStateException("client is closed");
        Operation operation = OPERATIONS.get(operationId);
        if (operation == null) throw new IllegalArgumentException("unknown Cotopaxi operation: " + operationId);
        Map<String, ?> values = params == null ? Map.of() : params;
        boolean post = operation.method().equals("POST");
        boolean hasBodyParam = !operation.bodyParam().isEmpty();
        Set<String> unknown = new TreeSet<>(values.keySet());
        unknown.removeAll(operation.params().keySet());
        // POST operations take their JSON body under the body parameter name or "body".
        if (hasBodyParam) {
            unknown.remove("body");
            unknown.remove(operation.bodyParam());
        }
        if (!unknown.isEmpty()) throw new IllegalArgumentException("unknown parameters for " + operationId + ": " + unknown);

        String path = operation.path();
        List<Map.Entry<String, String>> query = new ArrayList<>();
        for (Param param : operation.params().values()) {
            Object value = values.get(param.name());
            if (value == null) {
                if (param.required()) throw new IllegalArgumentException("missing required parameter: " + param.name());
                continue;
            }
            validateEnum(param, value);
            if (param.location().equals("path")) {
                path = path.replace("{" + param.name() + "}", pathEncode(value.toString()));
            } else {
                addQuery(query, param, value);
            }
        }
        if (path.matches(".*\\{[^}]+}.*")) throw new IllegalArgumentException("missing path parameter for " + operationId);
        StringBuilder url = new StringBuilder(baseUrl).append(path);
        for (int i = 0; i < query.size(); i++) {
            url.append(i == 0 ? '?' : '&').append(queryEncode(query.get(i).getKey()))
                    .append('=').append(queryEncode(query.get(i).getValue()));
        }
        HttpRequest.Builder builder = HttpRequest.newBuilder(URI.create(url.toString()))
                .timeout(timeout)
                .header("x-api-key", apiKey)
                .header("Accept", acceptHeader(operation));
        if (hasBodyParam) {
            Object body = values.get(operation.bodyParam());
            if (body == null) body = values.get("body");
            if (body == null) throw new IllegalArgumentException("missing request body for " + operationId);
            String payload = body instanceof String text ? text : Json.write(body);
            builder.header("Content-Type", "application/json")
                    .POST(HttpRequest.BodyPublishers.ofString(payload, StandardCharsets.UTF_8));
        } else if (post) {
            builder.POST(HttpRequest.BodyPublishers.noBody());
        } else {
            builder.GET();
        }
        HttpRequest request = builder.build();
        try {
            HttpResponse<String> response = http.send(request, HttpResponse.BodyHandlers.ofString(StandardCharsets.UTF_8));
            String body = response.body();
            String contentType = response.headers().firstValue("content-type").orElse("").toLowerCase();
            Object parsed = body;
            if (contentType.contains("application/json") && !body.isEmpty()) {
                try { parsed = Json.parse(body); }
                catch (RuntimeException error) { throw new CrawloraException("Crawlora returned invalid JSON", error); }
            }
            if (response.statusCode() < 200 || response.statusCode() >= 300) {
                String message = "Crawlora request failed with HTTP " + response.statusCode();
                if (parsed instanceof Map<?, ?> map && map.get("msg") != null) message = map.get("msg").toString();
                throw new CrawloraException(message, response.statusCode(), parsed);
            }
            return parsed;
        } catch (InterruptedException error) {
            Thread.currentThread().interrupt();
            throw new CrawloraException("Crawlora request interrupted", error);
        } catch (IOException error) {
            throw new CrawloraException("Crawlora network request failed", error);
        }
    }

    public Object collectionDetails(Map<String, ?> params) { return request("cotopaxi-collection-details", params); }
    public Object collectionFilters(Map<String, ?> params) { return request("cotopaxi-collection-filters", params); }
    public Object collections(Map<String, ?> params) { return request("cotopaxi-collections", params); }
    public Object collectionProducts(Map<String, ?> params) { return request("cotopaxi-collection-products", params); }
    public Object colors(Map<String, ?> params) { return request("cotopaxi-colors", params); }
    public Object navigation(Map<String, ?> params) { return request("cotopaxi-navigation", params); }
    public Object pages(Map<String, ?> params) { return request("cotopaxi-pages", params); }
    public Object page(Map<String, ?> params) { return request("cotopaxi-page", params); }
    public Object productDetails(Map<String, ?> params) { return request("cotopaxi-product-details", params); }
    public Object products(Map<String, ?> params) { return request("cotopaxi-products", params); }
    public Object product(Map<String, ?> params) { return request("cotopaxi-product", params); }
    public Object productRecommendations(Map<String, ?> params) { return request("cotopaxi-product-recommendations", params); }
    public Object reviews(Map<String, ?> params) { return request("cotopaxi-reviews", params); }
    public Object reviewFilters(Map<String, ?> params) { return request("cotopaxi-review-filters", params); }
    public Object search(Map<String, ?> params) { return request("cotopaxi-search", params); }
    public Object searchSuggest(Map<String, ?> params) { return request("cotopaxi-search-suggest", params); }
    public Object sitemapUrls(Map<String, ?> params) { return request("cotopaxi-sitemap-urls", params); }
    public Object sitemaps(Map<String, ?> params) { return request("cotopaxi-sitemaps", params); }
    public Object store(Map<String, ?> params) { return request("cotopaxi-store", params); }

    private static String acceptHeader(Operation operation) {
        return operation.produces().isEmpty() ? "application/json" : String.join(", ", operation.produces());
    }

    private static void validateEnum(Param param, Object value) {
        if (param.enumValues().isEmpty()) return;
        for (Object item : items(value)) {
            if (!param.enumValues().contains(String.valueOf(item))) {
                throw new IllegalArgumentException("invalid " + param.name() + ": expected one of " + param.enumValues());
            }
        }
    }

    private static void addQuery(List<Map.Entry<String, String>> query, Param param, Object value) {
        List<?> values = items(value);
        String delimiter = switch (param.collectionFormat()) {
            case "ssv" -> " ";
            case "tsv" -> "\t";
            case "pipes" -> "|";
            default -> ",";
        };
        if (value instanceof Iterable<?> || value.getClass().isArray()) {
            String joined = String.join(delimiter, values.stream().map(String::valueOf).toList());
            query.add(Map.entry(param.name(), joined));
        } else {
            query.add(Map.entry(param.name(), String.valueOf(value)));
        }
    }

    private static List<?> items(Object value) {
        if (value instanceof Iterable<?> iterable) {
            List<Object> result = new ArrayList<>();
            iterable.forEach(result::add);
            return result;
        }
        if (value != null && value.getClass().isArray()) {
            int length = java.lang.reflect.Array.getLength(value);
            List<Object> result = new ArrayList<>(length);
            for (int i = 0; i < length; i++) result.add(java.lang.reflect.Array.get(value, i));
            return result;
        }
        return List.of(value);
    }

    private static String pathEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8).replace("+", "%20");
    }

    private static String queryEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8);
    }

    @Override public void close() { closed = true; }
}
