require "json"
require "net/http"
require "uri"

module Crawlora
  module Cotopaxi
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"cotopaxi-collection-details": {"bodyParam": null, "bodyRequired": false, "id": "cotopaxi-collection-details", "method": "GET", "params": [{"description": "Numeric Shopify collection id, from `/cotopaxi/collections`", "in": "path", "name": "collection_id", "required": true, "type": "string", "x-example": "154691010621"}, {"description": "1-based page, defaults to 1", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Products per page, defaults to 20 and supports up to 50", "in": "query", "name": "limit", "type": "integer", "x-example": 20}], "path": "/cotopaxi/collection-details/{collection_id}", "pathParams": ["collection_id"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "cotopaxi-collection-filters": {"bodyParam": null, "bodyRequired": false, "id": "cotopaxi-collection-filters", "method": "GET", "params": [{"description": "Numeric Shopify collection id, from `/cotopaxi/collections`", "in": "path", "name": "collection_id", "required": true, "type": "string", "x-example": "154691010621"}], "path": "/cotopaxi/collection-filters/{collection_id}", "pathParams": ["collection_id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "cotopaxi-collection-products": {"bodyParam": null, "bodyRequired": false, "id": "cotopaxi-collection-products", "method": "GET", "params": [{"description": "Collection handle", "in": "path", "name": "handle", "required": true, "type": "string", "x-example": "mens-outerwear"}, {"description": "1-based page, defaults to 1", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Maximum products, defaults to 50 and supports up to 250", "in": "query", "name": "limit", "type": "integer", "x-example": 50}], "path": "/cotopaxi/collections/{handle}/products", "pathParams": ["handle"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "cotopaxi-collections": {"bodyParam": null, "bodyRequired": false, "id": "cotopaxi-collections", "method": "GET", "params": [{"description": "1-based page, defaults to 1", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Maximum collections, defaults to 50 and supports up to 250", "in": "query", "name": "limit", "type": "integer", "x-example": 50}], "path": "/cotopaxi/collections", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "cotopaxi-colors": {"bodyParam": null, "bodyRequired": false, "id": "cotopaxi-colors", "method": "GET", "params": [], "path": "/cotopaxi/colors", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "cotopaxi-navigation": {"bodyParam": null, "bodyRequired": false, "id": "cotopaxi-navigation", "method": "GET", "params": [], "path": "/cotopaxi/navigation", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "cotopaxi-page": {"bodyParam": null, "bodyRequired": false, "id": "cotopaxi-page", "method": "GET", "params": [{"description": "Page handle", "in": "path", "name": "handle", "required": true, "type": "string", "x-example": "shipping"}], "path": "/cotopaxi/pages/{handle}", "pathParams": ["handle"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "cotopaxi-pages": {"bodyParam": null, "bodyRequired": false, "id": "cotopaxi-pages", "method": "GET", "params": [{"description": "1-based page, defaults to 1", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Maximum static pages, defaults to 50 and supports up to 250", "in": "query", "name": "limit", "type": "integer", "x-example": 50}], "path": "/cotopaxi/pages", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "cotopaxi-product": {"bodyParam": null, "bodyRequired": false, "id": "cotopaxi-product", "method": "GET", "params": [{"description": "Product handle", "in": "path", "name": "handle", "required": true, "type": "string", "x-example": "rayu-rain-parka-womens"}], "path": "/cotopaxi/products/{handle}", "pathParams": ["handle"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "cotopaxi-product-details": {"bodyParam": null, "bodyRequired": false, "id": "cotopaxi-product-details", "method": "GET", "params": [{"description": "Numeric Shopify product id, from the id field of the other Cotopaxi endpoints", "in": "path", "name": "product_id", "required": true, "type": "string", "x-example": "7761784471613"}], "path": "/cotopaxi/product-details/{product_id}", "pathParams": ["product_id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "cotopaxi-product-recommendations": {"bodyParam": null, "bodyRequired": false, "id": "cotopaxi-product-recommendations", "method": "GET", "params": [{"description": "Product handle", "in": "path", "name": "handle", "required": true, "type": "string", "x-example": "rayu-rain-parka-womens"}, {"description": "Maximum products, defaults to 10 and supports up to 20", "in": "query", "name": "limit", "type": "integer", "x-example": 10}, {"description": "Recommendation intent. Allowed values: related, complementary", "enum": ["related", "complementary"], "in": "query", "name": "intent", "type": "string", "x-example": "related"}], "path": "/cotopaxi/products/{handle}/recommendations", "pathParams": ["handle"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}, {"enum": ["related", "complementary"], "in": "query", "name": "intent", "type": "string"}], "security": ["ApiKeyAuth"]}, "cotopaxi-products": {"bodyParam": null, "bodyRequired": false, "id": "cotopaxi-products", "method": "GET", "params": [{"description": "1-based page, defaults to 1", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Maximum products, defaults to 50 and supports up to 250", "in": "query", "name": "limit", "type": "integer", "x-example": 50}], "path": "/cotopaxi/products", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "cotopaxi-review-filters": {"bodyParam": null, "bodyRequired": false, "id": "cotopaxi-review-filters", "method": "GET", "params": [{"description": "Numeric Shopify product id", "in": "query", "name": "product_id", "required": true, "type": "string", "x-example": "6640205725757"}], "path": "/cotopaxi/reviews/filters", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "product_id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "cotopaxi-reviews": {"bodyParam": null, "bodyRequired": false, "id": "cotopaxi-reviews", "method": "GET", "params": [{"description": "Numeric Shopify product id. Leave out for reviews of the store itself", "in": "query", "name": "product_id", "type": "string", "x-example": "6640205725757"}, {"description": "Sort order, defaults to newest. Allowed values: relevance, newest, highest_rating, lowest_rating, with_media, verified", "enum": ["relevance", "newest", "highest_rating", "lowest_rating", "with_media", "verified"], "in": "query", "name": "sort", "type": "string", "x-example": "newest"}, {"description": "Star ratings to keep, comma-separated. Allowed values: 1, 2, 3, 4, 5", "in": "query", "name": "rating", "type": "string", "x-example": "4,5"}, {"description": "Text the review must contain, up to 200 characters", "in": "query", "name": "q", "type": "string", "x-example": "zipper"}, {"description": "Topics the review must mention, comma-separated, from `/cotopaxi/reviews/filters`", "in": "query", "name": "topics", "type": "string", "x-example": "fit"}, {"description": "Size bought, exactly as in the reviews", "in": "query", "name": "size", "type": "string", "x-example": "M"}, {"description": "Color bought, exactly as in the reviews", "in": "query", "name": "color", "type": "string", "x-example": "All Black"}, {"description": "Keep only reviews with photos or videos", "in": "query", "name": "with_media", "type": "boolean", "x-example": false}, {"description": "Id of a review question, from `/cotopaxi/reviews/filters`. Use with `answer`", "in": "query", "name": "question_id", "type": "string", "x-example": "91708"}, {"description": "Answer to keep for `question_id`: an option value from `/cotopaxi/reviews/filters`", "in": "query", "name": "answer", "type": "string", "x-example": "2"}, {"description": "1-based page, defaults to 1", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Reviews per page, defaults to 20 and supports up to 100", "in": "query", "name": "limit", "type": "integer", "x-example": 20}], "path": "/cotopaxi/reviews", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "product_id", "type": "string"}, {"enum": ["relevance", "newest", "highest_rating", "lowest_rating", "with_media", "verified"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "rating", "type": "string"}, {"in": "query", "name": "q", "type": "string"}, {"in": "query", "name": "topics", "type": "string"}, {"in": "query", "name": "size", "type": "string"}, {"in": "query", "name": "color", "type": "string"}, {"in": "query", "name": "with_media", "type": "boolean"}, {"in": "query", "name": "question_id", "type": "string"}, {"in": "query", "name": "answer", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "cotopaxi-search": {"bodyParam": null, "bodyRequired": false, "id": "cotopaxi-search", "method": "GET", "params": [{"description": "Search text, up to 200 characters", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "rain jacket"}, {"description": "Sort order, defaults to relevance. Allowed values: relevance, price_asc, price_desc", "enum": ["relevance", "price_asc", "price_desc"], "in": "query", "name": "sort", "type": "string", "x-example": "relevance"}, {"description": "Lowest variant price in US dollars", "in": "query", "name": "min_price", "type": "number", "x-example": 50}, {"description": "Highest variant price in US dollars", "in": "query", "name": "max_price", "type": "number", "x-example": 150}, {"description": "1-based page, defaults to 1", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Products per page, defaults to 20 and supports up to 50. page times limit must not exceed 250", "in": "query", "name": "limit", "type": "integer", "x-example": 20}], "path": "/cotopaxi/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}, {"enum": ["relevance", "price_asc", "price_desc"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "min_price", "type": "number"}, {"in": "query", "name": "max_price", "type": "number"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "cotopaxi-search-suggest": {"bodyParam": null, "bodyRequired": false, "id": "cotopaxi-search-suggest", "method": "GET", "params": [{"description": "Search query", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "rain jacket"}, {"description": "Comma-separated suggestion types. Allowed values: product, collection, query", "in": "query", "name": "types", "type": "string", "x-example": "product,collection,query"}, {"description": "Maximum results per type, defaults to 10 and supports up to 20", "in": "query", "name": "limit", "type": "integer", "x-example": 10}], "path": "/cotopaxi/search/suggest", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}, {"in": "query", "name": "types", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "cotopaxi-sitemap-urls": {"bodyParam": null, "bodyRequired": false, "id": "cotopaxi-sitemap-urls", "method": "GET", "params": [{"description": "Sitemap type. Allowed values: all, products, collections, pages, blogs, agentic_discovery, other", "enum": ["all", "products", "collections", "pages", "blogs", "agentic_discovery", "other"], "in": "query", "name": "type", "type": "string", "x-example": "products"}, {"description": "Maximum URL entries, defaults to 50 and supports up to 250", "in": "query", "name": "limit", "type": "integer", "x-example": 50}], "path": "/cotopaxi/sitemap/urls", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["all", "products", "collections", "pages", "blogs", "agentic_discovery", "other"], "in": "query", "name": "type", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "cotopaxi-sitemaps": {"bodyParam": null, "bodyRequired": false, "id": "cotopaxi-sitemaps", "method": "GET", "params": [], "path": "/cotopaxi/sitemaps", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "cotopaxi-store": {"bodyParam": null, "bodyRequired": false, "id": "cotopaxi-store", "method": "GET", "params": [], "path": "/cotopaxi/store", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["cotopaxi-collection-details", "cotopaxi-collection-filters", "cotopaxi-collection-products", "cotopaxi-collections", "cotopaxi-colors", "cotopaxi-navigation", "cotopaxi-page", "cotopaxi-pages", "cotopaxi-product", "cotopaxi-product-details", "cotopaxi-product-recommendations", "cotopaxi-products", "cotopaxi-review-filters", "cotopaxi-reviews", "cotopaxi-search", "cotopaxi-search-suggest", "cotopaxi-sitemap-urls", "cotopaxi-sitemaps", "cotopaxi-store"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-cotopaxi-ruby/0.1.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('collection_details') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('cotopaxi-collection-details', params, response_type: response_type)
      end
      define_method('collection_filters') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('cotopaxi-collection-filters', params, response_type: response_type)
      end
      define_method('collections') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('cotopaxi-collections', params, response_type: response_type)
      end
      define_method('collection_products') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('cotopaxi-collection-products', params, response_type: response_type)
      end
      define_method('colors') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('cotopaxi-colors', params, response_type: response_type)
      end
      define_method('navigation') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('cotopaxi-navigation', params, response_type: response_type)
      end
      define_method('pages') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('cotopaxi-pages', params, response_type: response_type)
      end
      define_method('page') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('cotopaxi-page', params, response_type: response_type)
      end
      define_method('product_details') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('cotopaxi-product-details', params, response_type: response_type)
      end
      define_method('products') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('cotopaxi-products', params, response_type: response_type)
      end
      define_method('product') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('cotopaxi-product', params, response_type: response_type)
      end
      define_method('product_recommendations') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('cotopaxi-product-recommendations', params, response_type: response_type)
      end
      define_method('reviews') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('cotopaxi-reviews', params, response_type: response_type)
      end
      define_method('review_filters') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('cotopaxi-review-filters', params, response_type: response_type)
      end
      define_method('search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('cotopaxi-search', params, response_type: response_type)
      end
      define_method('search_suggest') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('cotopaxi-search-suggest', params, response_type: response_type)
      end
      define_method('sitemap_urls') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('cotopaxi-sitemap-urls', params, response_type: response_type)
      end
      define_method('sitemaps') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('cotopaxi-sitemaps', params, response_type: response_type)
      end
      define_method('store') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('cotopaxi-store', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end
