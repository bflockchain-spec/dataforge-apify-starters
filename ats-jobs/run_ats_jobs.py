"""Extract live jobs from Greenhouse, Lever, and Ashby boards via DataForge APIs on Apify."""

import json
import os
from apify_client import ApifyClient

APIFY_TOKEN = os.environ.get("APIFY_TOKEN")
if not APIFY_TOKEN:
    raise SystemExit("Set APIFY_TOKEN first: export APIFY_TOKEN='apify_api_...'")

client = ApifyClient(APIFY_TOKEN)

run_input = {
    "companies": [
        "stripe",
        "https://boards.greenhouse.io/figma",
        "https://jobs.ashbyhq.com/linear",
    ],
    "keyword": "",  # Optional filter, e.g. "engineer", "sales", or "security"
    "maxJobsPerCompany": 20,
}

print("Running dataforge-apis/ats-jobs-extractor...")
run = client.actor("dataforge-apis/ats-jobs-extractor").call(run_input=run_input)

items = list(client.dataset(run["defaultDatasetId"]).iterate_items())
print(f"Fetched {len(items)} jobs.")
print(json.dumps(items[:2], indent=2))
