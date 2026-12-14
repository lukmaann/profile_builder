# Post 3: A service principal can turn one exposed app secret into broad cloud access.

- Date: 2026-12-14
- Status: Parked; not published or part of the selected 2026-12-14 five-post batch
- What is new: Uses a newly reported Microsoft investigation to explain app identity risk; it is distinct from the prior AWS Bedrock workload-key incident.
- Account check: Reviewed the live Safari X timeline; no identical post found.
- Performance reference: Yesterday’s highest-viewed thread opener was the LLMjacking/service identity post (79 views); see [reach review](../analytics/2026-12-14-reach-review.md).
- Sources:
- Microsoft Security Blog, Threat actors use agentic AI tooling to find and abuse exposed secrets, 2026-11-05: https://www.microsoft.com/en-us/security/blog/2026/11/05/threat-actors-use-agentic-ai-tooling-to-find-and-abuse-exposed-secrets/

- Batch decision: Parked to keep today’s set to five and avoid repeating yesterday’s cloud credential/workload identity focus. Revisit only with a distinct new fact or angle.

## Exact post text

A service principal can turn one exposed app secret into broad cloud access. Microsoft saw valid app credentials used to access Entra, Azure, and Microsoft 365, including credentials for AI and machine-learning connections. Deleting a secret from code does not revoke it.
