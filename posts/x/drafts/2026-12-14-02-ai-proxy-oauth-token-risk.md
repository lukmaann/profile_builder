# Post 2: An AI proxy can become an identity risk when it holds OAuth tokens.

- Date: 2026-12-14
- Status: Published; 2026-12-14T09:50:00+05:30
- What is new: Adds an OAuth-token and connected-tool angle distinct from yesterday's cloud service-account key example.
- Account check: Reviewed the live Safari X timeline; no identical post found.
- Performance reference: Yesterday’s highest-viewed thread opener was the LLMjacking/service identity post (79 views); see [reach review](../analytics/2026-12-14-reach-review.md).
- Sources:
- JPCERT/CC, How Attackers Abuse Your Organization’s AI Resources, 2026-12-10: https://blogs.jpcert.or.jp/en/2026/12/ai_resource_hijacking.html
- Macnica, report on attacks against LLM proxy services (cited by JPCERT/CC): https://www.macnica.co.jp/business/security/manufacturers/llm/146869/


## Exact post text

An AI proxy can become an identity risk when it holds OAuth tokens. JPCERT/CC reports attackers bypassed authentication on compromised LLM proxies, changed the code, and stole Anthropic OAuth tokens. Treat proxy access as real user access; revoke tokens if compromised.
- Published URL: https://x.com/lukmaannadaf/status/2132329390860316977
- Published character count: 269
