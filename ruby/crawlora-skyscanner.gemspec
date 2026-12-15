require_relative "lib/crawlora/skyscanner/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-skyscanner"
  spec.version = Crawlora::Skyscanner::VERSION
  spec.summary = "Skyscanner API client for Crawlora (31 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted Skyscanner API. Access flight and hotel search, flight status, price calendars, car hire, and market settings. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=skyscanner-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-skyscanner", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-skyscanner/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
