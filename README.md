# Agent Eyes

Turn any website into a structured brief an AI agent can act on.

Agents cannot browse like people. They need the page already turned into
something they can reason over. This demo makes one Firecrawl scrape call and
gets back two things at once: the page as clean markdown, and a JSON brief
shaped by a schema (company name, one-liner, products, pricing, target
customer, contact emails). Nothing is invented: fields the page does not
state come back empty.

## Run it

```bash
export FIRECRAWL_API_KEY=fc-...
python3 agent_eyes.py https://firecrawl.dev
python3 agent_eyes.py https://firecrawl.dev/pricing
```

## Real output (run live, December 29, 2026)

`https://firecrawl.dev` — 61,427 characters of markdown, plus this brief:

```json
{
  "company_name": "Firecrawl",
  "one_liner": "Firecrawl is the knowledge infrastructure to make your agents smarter.",
  "products_or_services": [
    "Search: Find information across the web",
    "Scrape: Clean data from any page",
    "Interact: Click, navigate, operate pages",
    "Agent: Autonomous data gathering"
  ],
  "pricing": [],
  "target_customer": "Teams that use Firecrawl for deep research agents, RAG pipelines, lead enrichment, competitive intelligence, content generation, price monitoring, and more.",
  "contact_emails": ["help@firecrawl.com"]
}
```

Pricing is empty above because the homepage does not state pricing. Point it
at the pricing page and the same schema fills it in, verbatim:

```json
"pricing": [
  "Free Plan: $0/month for 500 searches or 1,000 pages scraped",
  "Hobby: $16/month billed yearly",
  "Standard: $83/month billed annually",
  "Growth: $333/month billed annually",
  "Scale: $599/month billed annually",
  "Enterprise: Custom"
]
```

## Why this shape

The markdown is for the model's context window. The JSON is for everything
downstream of the model: CRMs, trackers, follow-up queues, other agents. One
call, both forms, no parser babysitting.

Built by Rene Turcios (CloudCorpRecords) with Firecrawl.
