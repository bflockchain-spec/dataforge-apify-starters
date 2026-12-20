"""Extract competitor Shopify product catalogs & pricing via DataForge APIs on Apify."""

import json
import os
from apify_client import ApifyClient

APIFY_TOKEN = os.environ.get("APIFY_TOKEN")
if not APIFY_TOKEN:
    raise SystemExit("Set APIFY_TOKEN first: export APIFY_TOKEN='apify_api_...'")

client = ApifyClient(APIFY_TOKEN)

run_input = {
    "storeUrls": [
        "https://www.allbirds.com",
        "https://www.brooklinen.com",
    ],
    "keyword": "",
    "maxProductsPerStore": 25,
}

print("Running dataforge-apis/shopify-store-intel...")
run = client.actor("dataforge-apis/shopify-store-intel").call(run_input=run_input)

items = list(client.dataset(run["defaultDatasetId"]).iterate_items())
print(f"Fetched {len(items)} products.")
print(json.dumps(items[:2], indent=2))
