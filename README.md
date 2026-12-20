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

## Quickstart (n8n — Recommended 9-Node Templates)

Each `*-creator-hub-template.json` file includes sticky-note documentation, Apify Header Auth, `/v2/actors/` endpoints, per-item error reporting, silent empty runs, and `JSON.stringify`-safe Slack webhook payloads.

1. Open your n8n workspace and click **Workflows → Import from File**.
2. Select any `*-creator-hub-template.json` file listed below.
3. Open the Apify HTTP Request node, choose **Generic Credential Type → Header Auth**, and create a credential with Name `Authorization` and Value `Bearer YOUR_APIFY_TOKEN`.
4. Open the **Set / Configure Parameters** node and replace `https://hooks.slack.com/services/REPLACE_ME/REPLACE_ME/REPLACE_ME` with your Slack incoming webhook URL.
5. Click **Execute workflow** to verify the Slack alert, then toggle **Active**.

## Included Starters & Templates

| Workflow | Python Starter | Recommended n8n Template (9-node) | Legacy Minimal Template (4-node) |
| :--- | :--- | :--- | :--- |
| **SEC EDGAR Filings** | `sec-edgar/run_sec_edgar.py` | `sec-edgar/n8n-sec-edgar-creator-hub-template.json` | `sec-edgar/n8n-sec-edgar-daily-alert.json` |
| **Shopify Store Intel** | `shopify-intel/run_shopify_intel.py` | `shopify-intel/n8n-shopify-intel-creator-hub-template.json` | `shopify-intel/n8n-shopify-competitor-tracker.json` |
| **ATS Job Board Extractor** | `ats-jobs/run_ats_jobs.py` | `ats-jobs/n8n-ats-jobs-creator-hub-template.json` | `ats-jobs/n8n-ats-hiring-signals.json` |
| **B2B Website Intelligence** | `b2b-site-intel/run_b2b_site_intel.py` | `b2b-site-intel/n8n-b2b-site-intel-creator-hub-template.json` | `b2b-site-intel/n8n-b2b-domain-enrichment.json` |
| **Podcast Lead & RSS Contact** | `podcast-leads/run_podcast_leads.py` | `podcast-leads/n8n-podcast-leads-creator-hub-template.json` | `podcast-leads/n8n-podcast-outreach-leads.json` |

*Legacy 4-node templates are kept for backward compatibility only; new setups should use the 9-node templates (and regenerate Shopify, B2B, and Podcast templates via `python3 generate_creator_hub_templates.py`).*
