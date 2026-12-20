"""Enrich company domains with contacts, social links & site signals via DataForge APIs on Apify."""

import json
import os
from apify_client import ApifyClient

APIFY_TOKEN = os.environ.get("APIFY_TOKEN")
if not APIFY_TOKEN:
    raise SystemExit("Set APIFY_TOKEN first: export APIFY_TOKEN='apify_api_...'")

client = ApifyClient(APIFY_TOKEN)

run_input = {
    "domains": [
        "stripe.com",
        "linear.app",
    ],
    "maxSubpages": 3,  # 0 = homepage only; up to 5 (checks pricing, about, contact)
}

print("Running dataforge-apis/b2b-site-intel...")
run = client.actor("dataforge-apis/b2b-site-intel").call(run_input=run_input)

items = list(client.dataset(run["defaultDatasetId"]).iterate_items())
print(f"Enriched {len(items)} domains.")
print(json.dumps(items[:2], indent=2))
