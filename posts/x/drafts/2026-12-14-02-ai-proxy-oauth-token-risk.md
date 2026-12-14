# Post 2: An AI proxy can become an identity risk when it holds OAuth tokens.

- Date: 2026-12-14
- Status: Parked; not published or part of the selected 2026-12-14 five-post batch
- What is new: Adds an OAuth-token and connected-tool angle distinct from yesterday's cloud service-account key example.
- Account check: Reviewed the live Safari X timeline; no identical post found.
- Performance reference: Yesterday’s highest-viewed thread opener was the LLMjacking/service identity post (79 views); see [reach review](../analytics/2026-12-14-reach-review.md).
- Sources:
- JPCERT/CC, How Attackers Abuse Your Organization’s AI Resources, 2026-12-10: https://blogs.jpcert.or.jp/en/2026/12/ai_resource_hijacking.html
- Macnica, report on attacks against LLM proxy services (cited by JPCERT/CC): https://www.macnica.co.jp/business/security/manufacturers/llm/146869/

- Batch decision: Parked to keep today’s set to five and avoid repeating yesterday’s cloud credential/workload identity focus. Revisit only with a distinct new fact or angle.

## Exact post text

An AI proxy can become an identity risk when it holds OAuth tokens. JPCERT/CC reports attackers bypassed authentication on compromised LLM proxies, changed the code, and stole Anthropic OAuth tokens. Treat proxy access as real user access; revoke tokens if compromised.
