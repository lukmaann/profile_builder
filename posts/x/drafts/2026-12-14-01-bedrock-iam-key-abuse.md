# Post 1: A leaked AWS IAM key can turn an AI budget into an attacker's compute budget.

- Date: 2026-12-14
- Status: Parked; not published or part of the selected 2026-12-14 five-post batch
- What is new: This is a fresh, specific example of a cloud identity being abused for AI usage, building on yesterday's LLMjacking thread without repeating its Google-reported example.
- Account check: Reviewed the live Safari X timeline; no identical post found.
- Performance reference: Yesterday’s highest-viewed thread opener was the LLMjacking/service identity post (79 views); see [reach review](../analytics/2026-12-14-reach-review.md).
- Sources:
- JPCERT/CC, How Attackers Abuse Your Organization’s AI Resources, 2026-12-10: https://blogs.jpcert.or.jp/en/2026/12/ai_resource_hijacking.html

- Batch decision: Parked to keep today’s set to five and avoid repeating yesterday’s cloud credential/workload identity focus. Revisit only with a distinct new fact or angle.

## Exact post text

A leaked AWS IAM key can turn an AI budget into an attacker’s compute budget. JPCERT/CC found cases where exposed IAM user keys let attackers call Amazon Bedrock models. If that user could invoke them, the bill went to the organization.
