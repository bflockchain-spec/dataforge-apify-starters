"""Fetch recent SEC EDGAR filings via DataForge APIs on Apify."""

import json
import os
from apify_client import ApifyClient

APIFY_TOKEN = os.environ.get("APIFY_TOKEN")
if not APIFY_TOKEN:
    raise SystemExit("Set APIFY_TOKEN first: export APIFY_TOKEN='apify_api_...'")

client = ApifyClient(APIFY_TOKEN)

run_input = {
    "tickers": ["AAPL", "MSFT", "NVDA"],
    "formTypes": ["10-K", "10-Q", "8-K"],
    "maxFilingsPerCompany": 5,
    "includeTextSnippet": True,
}

print("Running dataforge-apis/sec-edgar-filings-extractor...")
run = client.actor("dataforge-apis/sec-edgar-filings-extractor").call(run_input=run_input)

items = list(client.dataset(run["defaultDatasetId"]).iterate_items())
print(f"Fetched {len(items)} filings.")
print(json.dumps(items[:2], indent=2))
