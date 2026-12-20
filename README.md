# DataForge APIs — Apify Actor Starters & n8n Workflows

Production-ready Python scripts and plug-and-play n8n workflow templates for the **DataForge APIs** Apify Actor suite. No proxies to manage, no headless browsers to maintain—just clean JSON via API or scheduled automation.

## Available Actors

| Actor | Use Case | Pay-Per-Event | Store Link |
| :--- | :--- | :--- | :--- |
| **SEC EDGAR Recent Filings** | Pull 10-K, 10-Q, 8-K filings & text snippets by ticker or CIK | `$0.005` / filing | [Open on Apify](https://apify.com/dataforge-apis/sec-edgar-filings-extractor) |
| **Shopify Store Product & Pricing** | Monitor competitor Shopify catalogs, variants, prices & availability | `$0.005` / product | [Open on Apify](https://apify.com/dataforge-apis/shopify-store-intel) |
| **ATS Job Board Extractor** | Extract live jobs from Greenhouse, Lever, and Ashby boards | `$0.005` / job | [Open on Apify](https://apify.com/dataforge-apis/ats-jobs-extractor) |
| **B2B Website Intelligence** | Enrich company domains with contacts, social links & site signals | `$0.01` / domain | [Open on Apify](https://apify.com/dataforge-apis/b2b-site-intel) |
| **Podcast Lead & RSS Contact** | Extract podcast host contacts, RSS metadata & outreach leads | `$0.01` / podcast | [Open on Apify](https://apify.com/dataforge-apis/podcast-leads-extractor) |

## Quickstart (Python)

```bash
pip install -r requirements.txt
export APIFY_TOKEN="your_apify_api_token"
python sec-edgar/run_sec_edgar.py
```

## Quickstart (n8n)

1. Open your n8n workspace and click **Workflows -> Import from File**.
2. Select `sec-edgar/n8n-sec-edgar-daily-alert.json`.
3. Replace `YOUR_APIFY_API_TOKEN` in the **Fetch SEC EDGAR Filings** node and add your Slack/Discord/Teams webhook URL.
4. Click **Test Workflow**, then toggle **Active**.

## Included Starters & n8n Templates

- **SEC EDGAR Filings:** `sec-edgar/run_sec_edgar.py` & `sec-edgar/n8n-sec-edgar-daily-alert.json`
- **Shopify Store Intel:** `shopify-intel/run_shopify_intel.py` & `shopify-intel/n8n-shopify-competitor-tracker.json`
- **ATS Job Board Extractor:** `ats-jobs/run_ats_jobs.py` & `ats-jobs/n8n-ats-hiring-signals.json`
- **B2B Website Intelligence:** `b2b-site-intel/run_b2b_site_intel.py` & `b2b-site-intel/n8n-b2b-domain-enrichment.json`
- **Podcast Lead & RSS Contact:** `podcast-leads/run_podcast_leads.py` & `podcast-leads/n8n-podcast-outreach-leads.json`
