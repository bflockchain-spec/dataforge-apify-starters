import json
from pathlib import Path

PLACEHOLDER_SLACK = "https://hooks.slack.com/services/REPLACE_ME/REPLACE_ME/REPLACE_ME"


def make_workflow(
    *,
    name,
    overview_md,
    sec1_md,
    sec2_md,
    sec3_md,
    trigger_name,
    cron_expr,
    set_node_name,
    assignments,
    apify_node_name,
    apify_node_id,
    actor_slug,
    apify_json_body,
    code_node_name,
    code_node_id,
    js_code,
    slack_json_body,
):
    return {
        "name": name,
        "nodes": [
            {
                "parameters": {
                    "content": overview_md,
                    "height": 600,
                    "width": 490,
                },
                "id": "sticky-overview-1",
                "name": "Sticky Note - Overview",
                "type": "n8n-nodes-base.stickyNote",
                "typeVersion": 1,
                "position": [-340, 120],
            },
            {
                "parameters": {
                    "content": sec1_md,
                    "height": 320,
                    "width": 470,
                    "color": 7,
                },
                "id": "sticky-sec-1",
                "name": "Sticky Note - Config",
                "type": "n8n-nodes-base.stickyNote",
                "typeVersion": 1,
                "position": [190, 140],
            },
            {
                "parameters": {
                    "content": sec2_md,
                    "height": 320,
                    "width": 470,
                    "color": 7,
                },
                "id": "sticky-sec-2",
                "name": "Sticky Note - Fetch",
                "type": "n8n-nodes-base.stickyNote",
                "typeVersion": 1,
                "position": [710, 140],
            },
            {
                "parameters": {
                    "content": sec3_md,
                    "height": 320,
                    "width": 360,
                    "color": 7,
                },
                "id": "sticky-sec-3",
                "name": "Sticky Note - Alert",
                "type": "n8n-nodes-base.stickyNote",
                "typeVersion": 1,
                "position": [1230, 140],
            },
            {
                "parameters": {
                    "rule": {
                        "interval": [
                            {
                                "field": "cronExpression",
                                "expression": cron_expr,
                            }
                        ]
                    }
                },
                "id": "schedule-trigger-1",
                "name": trigger_name,
                "type": "n8n-nodes-base.scheduleTrigger",
                "typeVersion": 1.2,
                "position": [240, 290],
            },
            {
                "parameters": {
                    "assignments": {"assignments": assignments},
                    "options": {},
                },
                "id": "config-set-2",
                "name": set_node_name,
                "type": "n8n-nodes-base.set",
                "typeVersion": 3.4,
                "position": [480, 290],
            },
            {
                "parameters": {
                    "method": "POST",
                    "url": f"https://api.apify.com/v2/actors/dataforge-apis~{actor_slug}/run-sync-get-dataset-items",
                    "authentication": "genericCredentialType",
                    "genericAuthType": "httpHeaderAuth",
                    "sendBody": True,
                    "specifyBody": "json",
                    "jsonBody": apify_json_body,
                    "options": {},
                },
                "id": apify_node_id,
                "name": apify_node_name,
                "type": "n8n-nodes-base.httpRequest",
                "typeVersion": 4.2,
                "position": [760, 290],
            },
            {
                "parameters": {
                    "jsCode": js_code,
                },
                "id": code_node_id,
                "name": code_node_name,
                "type": "n8n-nodes-base.code",
                "typeVersion": 2,
                "position": [1000, 290],
            },
            {
                "parameters": {
                    "method": "POST",
                    "url": f"={{{{ $('{set_node_name}').first().json.slackWebhookUrl }}}}",
                    "sendBody": True,
                    "specifyBody": "json",
                    "jsonBody": slack_json_body,
                    "options": {},
                },
                "id": "send-alert-5",
                "name": "Alert by Slack API Post",
                "type": "n8n-nodes-base.httpRequest",
                "typeVersion": 4.2,
                "position": [1280, 290],
            },
        ],
        "connections": {
            trigger_name: {
                "main": [[{"node": set_node_name, "type": "main", "index": 0}]]
            },
            set_node_name: {
                "main": [[{"node": apify_node_name, "type": "main", "index": 0}]]
            },
            apify_node_name: {
                "main": [[{"node": code_node_name, "type": "main", "index": 0}]]
            },
            code_node_name: {
                "main": [[{"node": "Alert by Slack API Post", "type": "main", "index": 0}]]
            },
        },
        "active": False,
        "settings": {
            "executionOrder": "v1",
        },
    }


TEMPLATES = {
    "shopify-intel/n8n-shopify-intel-creator-hub-template.json": make_workflow(
        name="Weekly Shopify Competitor Product & Price Tracker to Slack (Apify)",
        overview_md=(
            "### How it works\n"
            "This workflow helps ecommerce, merchandising, and competitive intelligence teams track "
            "competitor Shopify product catalogs and pricing without brittle scrapers. Every Monday at "
            "09:00, it loads your store URLs from Set Store Parameters, calls the DataForge APIs Shopify "
            "Store Intel Actor on Apify, separates store error records from valid products, groups matches "
            "by store, and posts one compact summary to Slack. If no products match and no store errors "
            "occur, the run stops quietly.\n\n"
            "### Setup\n"
            "1. Open **Post to Shopify Intel API**, choose **Generic Credential Type → Header Auth**, "
            "and add a credential with Name `Authorization` and Value `Bearer YOUR_APIFY_TOKEN`.\n"
            "2. Open **Set Store Parameters** and enter comma-separated Shopify storefront URLs in "
            "`storeUrls`, an optional `keyword` filter, `maxProductsPerStore` (default 25), and your "
            "`slackWebhookUrl`.\n"
            "3. Test-run the workflow and verify the Slack message before activating.\n\n"
            "### Customization\n"
            "Set `keyword` to watch specific categories or collections, or change the cron schedule to "
            "run daily. Swap **Alert by Slack API Post** for Discord, Microsoft Teams, or Google Sheets "
            "to keep a rolling price history."
        ),
        sec1_md=(
            "## 1. Trigger & store settings\n"
            "Runs Monday at 09:00 and holds your editable store URL list, optional keyword filter, "
            "per-store product cap, and Slack webhook placeholder."
        ),
        sec2_md=(
            "## 2. Fetch & group products\n"
            "Calls the Apify Shopify Store Intel Actor via Header Auth, separates store errors from "
            "valid products, and groups matches by store."
        ),
        sec3_md=(
            "## 3. Send Slack digest\n"
            "Posts one summary message per run (up to 10 stores, 5 products each). Stops quietly when "
            "nothing matches."
        ),
        trigger_name="Monday 9 AM Start",
        cron_expr="0 9 * * 1",
        set_node_name="Set Store Parameters",
        assignments=[
            {
                "id": "cfg-store-urls",
                "name": "storeUrls",
                "value": "https://www.allbirds.com,https://www.brooklinen.com",
                "type": "string",
            },
            {
                "id": "cfg-keyword",
                "name": "keyword",
                "value": "",
                "type": "string",
            },
            {
                "id": "cfg-max-products",
                "name": "maxProductsPerStore",
                "value": 25,
                "type": "number",
            },
            {
                "id": "cfg-slack-url",
                "name": "slackWebhookUrl",
                "value": PLACEHOLDER_SLACK,
                "type": "string",
            },
        ],
        apify_node_name="Post to Shopify Intel API",
        apify_node_id="apify-shopify-3",
        actor_slug="shopify-store-intel",
        apify_json_body=(
            r"={{ JSON.stringify({ storeUrls: String($('Set Store Parameters').first().json.storeUrls || '')"
            r".split(',').map(s => s.trim()).filter(Boolean), "
            r"keyword: String($('Set Store Parameters').first().json.keyword || '').trim(), "
            r"maxProductsPerStore: Math.max(1, Number($('Set Store Parameters').first().json.maxProductsPerStore) || 25) }) }}"
        ),
        code_node_name="Group Store Products",
        code_node_id="group-products-4",
        js_code=r"""const byStore = {};
const errors = [];
let totalProducts = 0;

for (const item of $input.all()) {
  const p = item.json || {};
  if (p.status === 'error' || p.error || p.errorMessage) {
    errors.push(`• ${p.storeDomain || p.storeUrl || p.store || p.domain || 'Store'}: ${p.errorMessage || p.error || 'fetch failed'}`);
    continue;
  }
  if (!p.title) continue;
  const store = p.storeDomain || p.storeUrl || p.store || p.vendor || 'Shopify Store';
  if (!byStore[store]) byStore[store] = [];

  const category = p.productType ? ` [${p.productType}]` : '';
  const minP = p.priceMin ?? p.minPrice ?? p.price;
  const maxP = p.priceMax ?? p.maxPrice;
  const curr = p.currency ? `${p.currency} ` : '';
  let priceText = '';
  if (minP !== undefined && minP !== null && minP !== '') {
    priceText = maxP !== undefined && maxP !== null && maxP !== '' && Number(maxP) !== Number(minP)
      ? ` · ${curr}${minP}–${maxP}`
      : ` · ${curr}${minP}`;
    if (p.compareAtPrice !== null && p.compareAtPrice !== undefined && Number(p.compareAtPrice) > Number(minP)) {
      priceText += ` (was ${curr}${p.compareAtPrice})`;
    }
  }
  const stock = p.available === false ? ' · Out of stock' : '';
  const productUrl = p.productUrl || p.url || '';
  const link = productUrl ? `\n  ${productUrl}` : '';
  byStore[store].push(`• ${p.title}${category}${priceText}${stock}${link}`);
  totalProducts += 1;
}

if (!totalProducts && !errors.length) {
  return [];
}

const entries = Object.entries(byStore);
const sections = entries.slice(0, 10).map(([store, list]) => {
  const preview = list.slice(0, 5).join('\n');
  const extra = list.length > 5 ? `\n  …and ${list.length - 5} more.` : '';
  return `*${store}* (${list.length} products)\n${preview}${extra}`;
});

if (entries.length > 10) {
  sections.push(`…and ${entries.length - 10} more stores.`);
}
if (errors.length) {
  sections.push(`_Store errors (${errors.length}):_\n` + errors.slice(0, 5).join('\n'));
}

const text = sections.join('\n\n').slice(0, 3800);
return [{ json: { count: totalProducts, errorCount: errors.length, summary: text } }];""",
        slack_json_body=(
            r'={{ JSON.stringify({ text: "Weekly Shopify Competitor Snapshot (" + $json.count + " products):\n\n" + $json.summary }) }}'
        ),
    ),
    "b2b-site-intel/n8n-b2b-site-intel-creator-hub-template.json": make_workflow(
        name="Weekly B2B Domain & Contact Enrichment to Slack (Apify)",
        overview_md=(
            "### How it works\n"
            "This workflow helps SDR, RevOps, and partnership teams enrich target company domains with "
            "published contact emails, social links, and site metadata. Every Monday at 10:00, it reads "
            "your domains from Set Domain Parameters, calls the DataForge APIs B2B Site Intel Actor on "
            "Apify, separates domain error records from valid results, and posts one compact summary to "
            "Slack. If no domains return data and no errors occur, the run stops quietly.\n\n"
            "### Setup\n"
            "1. Open **Post to B2B Site Intel API**, choose **Generic Credential Type → Header Auth**, "
            "and add a credential with Name `Authorization` and Value `Bearer YOUR_APIFY_TOKEN`.\n"
            "2. Open **Set Domain Parameters** and enter comma-separated domains in `domains`, "
            "`maxSubpages` (0 = homepage only, up to 5), and your `slackWebhookUrl`.\n"
            "3. Test-run the workflow and verify the Slack message before activating.\n\n"
            "### Customization\n"
            "Raise `maxSubpages` up to 5 to inspect pricing, about, and contact pages, or lower it to 0 "
            "for fast homepage-only scans. Swap **Alert by Slack API Post** for HubSpot, Airtable, or "
            "Google Sheets to feed your outbound pipeline."
        ),
        sec1_md=(
            "## 1. Trigger & domain settings\n"
            "Runs Monday at 10:00 and holds your editable domain list, subpage crawl depth (0–5), "
            "and Slack webhook placeholder."
        ),
        sec2_md=(
            "## 2. Enrich & format domains\n"
            "Calls the Apify B2B Site Intel Actor via Header Auth, separates domain errors from valid "
            "profiles, and formats contact signals."
        ),
        sec3_md=(
            "## 3. Send Slack digest\n"
            "Posts one summary message per run (up to 10 domains). Stops quietly when nothing matches."
        ),
        trigger_name="Monday 10 AM Start",
        cron_expr="0 10 * * 1",
        set_node_name="Set Domain Parameters",
        assignments=[
            {
                "id": "cfg-domains",
                "name": "domains",
                "value": "stripe.com,linear.app",
                "type": "string",
            },
            {
                "id": "cfg-max-subpages",
                "name": "maxSubpages",
                "value": 3,
                "type": "number",
            },
            {
                "id": "cfg-slack-url",
                "name": "slackWebhookUrl",
                "value": PLACEHOLDER_SLACK,
                "type": "string",
            },
        ],
        apify_node_name="Post to B2B Site Intel API",
        apify_node_id="apify-b2b-3",
        actor_slug="b2b-site-intel",
        apify_json_body=(
            r"={{ JSON.stringify({ domains: String($('Set Domain Parameters').first().json.domains || '')"
            r".split(',').map(s => s.trim()).filter(Boolean), "
            r"maxSubpages: Math.min(5, Math.max(0, $('Set Domain Parameters').first().json.maxSubpages === '' || "
            r"$('Set Domain Parameters').first().json.maxSubpages == null ? 3 : "
            r"Number($('Set Domain Parameters').first().json.maxSubpages) || 0)) }) }}"
        ),
        code_node_name="Format Domain Signals",
        code_node_id="format-domains-4",
        js_code=r"""const enriched = [];
const errors = [];

for (const item of $input.all()) {
  const d = item.json || {};
  if (d.status === 'error' || d.error || d.errorMessage) {
    errors.push(`• ${d.domain || d.url || d.company || 'Domain'}: ${d.errorMessage || d.error || 'fetch failed'}`);
    continue;
  }
  const host = d.domain || d.url || d.company || '';
  const title = d.title || d.siteTitle || d.companyName || '';
  if (!host && !title) continue;

  const emails = Array.isArray(d.emails) ? d.emails.filter(Boolean).slice(0, 3).join(', ') : (d.email || '');
  const phones = Array.isArray(d.phones) ? d.phones.filter(Boolean).slice(0, 2).join(', ') : (d.phone || '');
  const tech = Array.isArray(d.techSignals)
    ? d.techSignals.map(t => (typeof t === 'string' ? t : t?.name)).filter(Boolean).slice(0, 5).join(', ')
    : '';
  const socialCount = Array.isArray(d.socialLinks)
    ? d.socialLinks.length
    : (d.socials && typeof d.socials === 'object' ? Object.keys(d.socials).length : 0);
  const pagesCount = Array.isArray(d.pagesChecked) ? d.pagesChecked.length : 0;
  const sectionsFound = [
    d.pricingText ? 'pricing' : '',
    d.aboutText ? 'about' : '',
  ].filter(Boolean);

  const parts = [`*${host || 'Domain'}*` + (title ? ` — ${title}` : '')];
  if (emails) parts.push(`  • Emails: ${emails}`);
  if (phones) parts.push(`  • Phones: ${phones}`);
  if (tech) parts.push(`  • Tech signals: ${tech}`);
  if (socialCount) parts.push(`  • Social links: ${socialCount}`);
  if (pagesCount) {
    const signals = sectionsFound.length ? ` (${sectionsFound.join(', ')})` : '';
    parts.push(`  • Pages checked: ${pagesCount}${signals}`);
  }
  enriched.push(parts.join('\n'));
}

if (!enriched.length && !errors.length) {
  return [];
}

const sections = enriched.slice(0, 10);
if (enriched.length > 10) {
  sections.push(`…and ${enriched.length - 10} more domains.`);
}
if (errors.length) {
  sections.push(`_Domain errors (${errors.length}):_\n` + errors.slice(0, 5).join('\n'));
}

const text = sections.join('\n\n').slice(0, 3800);
return [{ json: { count: enriched.length, errorCount: errors.length, summary: text } }];""",
        slack_json_body=(
            r'={{ JSON.stringify({ text: "Weekly B2B Domain Intelligence Snapshot (" + $json.count + " domains):\n\n" + $json.summary }) }}'
        ),
    ),
    "podcast-leads/n8n-podcast-leads-creator-hub-template.json": make_workflow(
        name="Weekly Podcast Guest & RSS Outreach Leads to Slack (Apify)",
        overview_md=(
            "### How it works\n"
            "This workflow helps PR, founder marketing, and sponsorship teams discover niche podcasts "
            "and pull published RSS contact emails automatically. Every Monday at 11:00, it loads your "
            "search terms from Set Podcast Parameters, calls the DataForge APIs Podcast Leads Extractor "
            "Actor on Apify, separates feed errors from valid leads, and posts one compact digest to "
            "Slack. If no leads match and no errors occur, the run stops quietly.\n\n"
            "### Setup\n"
            "1. Open **Post to Podcast Leads API**, choose **Generic Credential Type → Header Auth**, "
            "and add a credential with Name `Authorization` and Value `Bearer YOUR_APIFY_TOKEN`.\n"
            "2. Open **Set Podcast Parameters** and configure comma-separated `queries`, optional direct "
            "`rssUrls`, two-letter Apple storefront `country` code, `maxPodcastsPerQuery`, `requireEmail`, "
            "and your `slackWebhookUrl`.\n"
            "3. Test-run the workflow and verify the Slack message before activating.\n\n"
            "### Customization\n"
            "Toggle `requireEmail` to `false` to include shows without a public contact email, or add "
            "direct feeds in `rssUrls`. Swap **Alert by Slack API Post** for Google Sheets, Airtable, "
            "or a CRM node to track guest outreach status."
        ),
        sec1_md=(
            "## 1. Trigger & search settings\n"
            "Runs Monday at 11:00 and holds your search queries, optional RSS URLs, storefront country, "
            "email filter, and Slack webhook placeholder."
        ),
        sec2_md=(
            "## 2. Fetch & format leads\n"
            "Calls the Apify Podcast Leads Actor via Header Auth, separates feed errors from valid "
            "shows, and formats contact emails and RSS links."
        ),
        sec3_md=(
            "## 3. Send Slack digest\n"
            "Posts one summary message per run (up to 15 leads). Stops quietly when nothing matches."
        ),
        trigger_name="Monday 11 AM Start",
        cron_expr="0 11 * * 1",
        set_node_name="Set Podcast Parameters",
        assignments=[
            {
                "id": "cfg-queries",
                "name": "queries",
                "value": "SaaS marketing,AI startups",
                "type": "string",
            },
            {
                "id": "cfg-rss-urls",
                "name": "rssUrls",
                "value": "",
                "type": "string",
            },
            {
                "id": "cfg-country",
                "name": "country",
                "value": "US",
                "type": "string",
            },
            {
                "id": "cfg-max-podcasts",
                "name": "maxPodcastsPerQuery",
                "value": 20,
                "type": "number",
            },
            {
                "id": "cfg-require-email",
                "name": "requireEmail",
                "value": True,
                "type": "boolean",
            },
            {
                "id": "cfg-slack-url",
                "name": "slackWebhookUrl",
                "value": PLACEHOLDER_SLACK,
                "type": "string",
            },
        ],
        apify_node_name="Post to Podcast Leads API",
        apify_node_id="apify-podcast-3",
        actor_slug="podcast-leads-extractor",
        apify_json_body=(
            r"={{ JSON.stringify({ queries: String($('Set Podcast Parameters').first().json.queries || '')"
            r".split(',').map(s => s.trim()).filter(Boolean), "
            r"rssUrls: String($('Set Podcast Parameters').first().json.rssUrls || '')"
            r".split(',').map(s => s.trim()).filter(Boolean), "
            r"country: (String($('Set Podcast Parameters').first().json.country || '').trim().toUpperCase() || 'US'), "
            r"maxPodcastsPerQuery: Math.max(1, Number($('Set Podcast Parameters').first().json.maxPodcastsPerQuery) || 20), "
            r"requireEmail: ($('Set Podcast Parameters').first().json.requireEmail === true || "
            r"String($('Set Podcast Parameters').first().json.requireEmail).toLowerCase() === 'true') }) }}"
        ),
        code_node_name="Format Podcast Leads",
        code_node_id="format-podcasts-4",
        js_code=r"""const MONTHS = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
const clean = (s) => String(s || '')
  .replace(/&amp;/g, '&')
  .replace(/&#39;|&apos;/g, "'")
  .replace(/&quot;/g, '"')
  .trim();

const formatMonthYear = (ts) => {
  if (!Number.isFinite(ts)) return '';
  const d = new Date(ts);
  return `${MONTHS[d.getUTCMonth()]} ${d.getUTCFullYear()}`;
};

const leads = [];
const errors = [];

for (const item of $input.all()) {
  const p = item.json || {};
  if (p.status === 'error' || p.error || p.errorMessage) {
    errors.push(`• ${clean(p.title || p.podcastTitle || p.feedUrl || p.rssUrl || 'Feed')}: ${p.errorMessage || p.error || 'fetch failed'}`);
    continue;
  }
  const title = clean(p.title || p.podcastTitle || p.name || 'Untitled podcast').replace(/\*/g, '');
  const host = clean(p.hostName || '');
  const email = p.contactEmail || p.email || p.ownerEmail || (Array.isArray(p.emails) ? p.emails[0] : '') || '';
  const feed = p.feedUrl || p.rssUrl || p.websiteUrl || p.url || '';
  if (!email && !feed) continue;

  const latestTs = p.latestEpisodeDate ? Date.parse(p.latestEpisodeDate) : NaN;
  const meta = [];
  if (host && host.toLowerCase() !== title.toLowerCase()) meta.push(host);
  if (p.episodeCount !== undefined && p.episodeCount !== null && p.episodeCount !== '') {
    const n = Number(p.episodeCount);
    if (Number.isFinite(n)) meta.push(`${n} ${n === 1 ? 'ep' : 'eps'}`);
  }
  const lastDate = formatMonthYear(latestTs);
  if (lastDate) meta.push(`last ${lastDate}`);

  const metaPart = meta.length ? ` (${meta.join(' · ')})` : '';
  const emailPart = email ? ` — ${email}` : '';
  const feedPart = feed ? `\n  ${feed}` : '';
  leads.push({
    ts: Number.isFinite(latestTs) ? latestTs : 0,
    line: `• *${title}*${metaPart}${emailPart}${feedPart}`,
  });
}

if (!leads.length && !errors.length) {
  return [];
}

leads.sort((a, b) => b.ts - a.ts);

const maxPreview = 15;
const sections = [];
const previewLines = [];
let used = 0;
for (const entry of leads.slice(0, maxPreview)) {
  const addLen = entry.line.length + (previewLines.length ? 1 : 0);
  if (previewLines.length && used + addLen > 3400) break;
  previewLines.push(entry.line);
  used += addLen;
}
if (previewLines.length) {
  sections.push(previewLines.join('\n'));
}
if (leads.length > previewLines.length) {
  sections.push(`…and ${leads.length - previewLines.length} more.`);
}
if (errors.length) {
  sections.push(`_Feed errors (${errors.length}):_\n` + errors.slice(0, 5).join('\n'));
}

const text = sections.join('\n\n').slice(0, 3800);
return [{ json: { count: leads.length, errorCount: errors.length, summary: text } }];""",
        slack_json_body=(
            r'={{ JSON.stringify({ text: "Weekly Podcast Outreach Leads (" + $json.count + " found):\n\n" + $json.summary }) }}'
        ),
    ),
}

for rel_path, wf in TEMPLATES.items():
    out = Path(rel_path)
    out.write_text(json.dumps(wf, indent=2) + "\n", encoding="utf-8")

    parsed = json.loads(out.read_text(encoding="utf-8"))
    raw = out.read_text(encoding="utf-8")
    names = {n["name"] for n in parsed["nodes"]}
    assert parsed["active"] is False, f"{rel_path}: active must be False"
    assert PLACEHOLDER_SLACK in raw, f"{rel_path}: missing REPLACE_ME placeholder"
    assert "/v2/actors/" in raw and "/v2/acts/" not in raw, f"{rel_path}: bad Apify path"
    assert "YOUR_APIFY_API_TOKEN" not in raw and "apify_api_" not in raw, f"{rel_path}: token leaked"
    assert "JSON.stringify" in parsed["nodes"][-1]["parameters"]["jsonBody"], f"{rel_path}: Slack body not escaped"
    for src, conn in parsed["connections"].items():
        assert src in names, f"{rel_path}: unknown source node {src}"
        for edge in conn["main"][0]:
            assert edge["node"] in names, f"{rel_path}: unknown target node {edge['node']}"
    print(f"OK  {rel_path} ({len(parsed['nodes'])} nodes)")
