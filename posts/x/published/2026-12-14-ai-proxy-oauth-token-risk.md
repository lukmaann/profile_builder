# Post 2: An AI proxy can become an identity risk when it holds OAuth tokens.

- Date: 2026-12-14
- Published at: 2026-12-14 09:50 Asia/Kolkata
- Account: @lukmaannadaf
- Post URL: https://x.com/lukmaannadaf/status/2132329390860316977
- Character count: 269

## Published text

An AI proxy can become an identity risk when it holds OAuth tokens. JPCERT/CC reports attackers bypassed authentication on compromised LLM proxies, changed the code, and stole Anthropic OAuth tokens. Treat proxy access as real user access; revoke tokens if compromised.

## What is new

Adds an OAuth-token and connected-tool angle distinct from yesterday's cloud service-account key example.

## Sources
- JPCERT/CC, How Attackers Abuse Your Organization’s AI Resources, 2026-12-10: https://blogs.jpcert.or.jp/en/2026/12/ai_resource_hijacking.html
- Macnica, report on attacks against LLM proxy services (cited by JPCERT/CC): https://www.macnica.co.jp/business/security/manufacturers/llm/146869/

- Batch decision: Parked to keep today’s set to five and avoid repeating yesterday’s cloud credential/workload identity focus. Revisit only with a distinct new fact or angle.
