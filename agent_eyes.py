#!/usr/bin/env python3
"""Agent Eyes: turn any website into a structured brief an AI agent can act on.

One Firecrawl scrape call returns clean markdown plus a schema-shaped JSON
brief (company, one-liner, products, pricing, target customer, contacts).

Usage:
    export FIRECRAWL_API_KEY=fc-...
    python3 agent_eyes.py https://example.com
"""
import json, os, sys, urllib.request

BASE = "https://api.firecrawl.dev/v2"

SCHEMA = {
    "type": "object",
    "properties": {
        "company_name": {"type": "string"},
        "one_liner": {"type": "string",
                      "description": "What the company does, in one sentence, from the page itself"},
        "products_or_services": {"type": "array", "items": {"type": "string"}},
        "pricing": {"type": "array", "items": {"type": "string"},
                    "description": "Pricing tiers or prices stated on the page, verbatim where possible"},
        "target_customer": {"type": "string"},
        "contact_emails": {"type": "array", "items": {"type": "string"}},
    },
    "required": ["company_name", "one_liner"],
}

def main():
    if len(sys.argv) != 2:
        print(__doc__); sys.exit(2)
    key = os.environ.get("FIRECRAWL_API_KEY")
    if not key:
        print("Set FIRECRAWL_API_KEY first."); sys.exit(2)
    url = sys.argv[1]
    body = {"url": url, "onlyMainContent": True, "timeout": 60000,
            "formats": ["markdown", {"type": "json",
                "prompt": "Extract the company brief exactly as stated on the page. "
                          "Do not invent pricing or features that are not on the page.",
                "schema": SCHEMA}]}
    req = urllib.request.Request(BASE + "/scrape", data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json",
                 "Authorization": f"Bearer {key}"}, method="POST")
    with urllib.request.urlopen(req, timeout=180) as resp:
        res = json.loads(resp.read().decode())
    if not res.get("success"):
        print(json.dumps({"error": res.get("error", "scrape failed")})); sys.exit(1)
    data = res.get("data", {})
    out = {"url": url, "title": data.get("metadata", {}).get("title"),
           "markdown_chars": len(data.get("markdown", "")),
           "brief": data.get("json") or {"extract_error": "no json block returned"}}
    print(json.dumps(out, indent=2))

if __name__ == "__main__":
    main()
