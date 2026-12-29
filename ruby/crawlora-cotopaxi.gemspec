require_relative "lib/crawlora/cotopaxi/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-cotopaxi"
  spec.version = Crawlora::Cotopaxi::VERSION
  spec.summary = "Cotopaxi API client for Crawlora (19 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted Cotopaxi API. Access product listings and details, collections, search, recommendations, store pages, and reviews. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=cotopaxi-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-cotopaxi", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-cotopaxi/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
