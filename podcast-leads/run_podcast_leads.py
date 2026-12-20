"""Discover podcasts & extract RSS contact emails via DataForge APIs on Apify."""

import json
import os
from apify_client import ApifyClient

APIFY_TOKEN = os.environ.get("APIFY_TOKEN")
if not APIFY_TOKEN:
    raise SystemExit("Set APIFY_TOKEN first: export APIFY_TOKEN='apify_api_...'")

client = ApifyClient(APIFY_TOKEN)

run_input = {
    "queries": ["SaaS marketing", "AI startups"],
    "rssUrls": [],  # Optional direct HTTP/HTTPS RSS feeds to merge with search results
    "country": "US",  # Two-letter Apple storefront country code
    "maxPodcastsPerQuery": 20,
    "requireEmail": True,  # Set False to include feeds without a published contact email
}

print("Running dataforge-apis/podcast-leads-extractor...")
run = client.actor("dataforge-apis/podcast-leads-extractor").call(run_input=run_input)

items = list(client.dataset(run["defaultDatasetId"]).iterate_items())
print(f"Fetched {len(items)} podcast records.")
print(json.dumps(items[:2], indent=2))
