# Post 5: Blocking new service-account keys does not retire the old ones.

- Date: 2026-12-14
- Status: Parked; not published or part of the selected 2026-12-14 five-post batch
- What is new: Adds a practical policy-migration detail to yesterday's key and workload identity discussion: guardrails for new keys do not clean up existing credentials.
- Account check: Reviewed the live Safari X timeline; no identical post found.
- Performance reference: Yesterday’s highest-viewed thread opener was the LLMjacking/service identity post (79 views); see [reach review](../analytics/2026-12-14-reach-review.md).
- Sources:
- Google Cloud Blog, Practical steps to harden your cloud against machine-speed account takeover, 2026-12-11: https://cloud.google.com/blog/products/identity-security/practical-steps-to-harden-your-cloud-against-machine-speed-account-takeover

- Batch decision: Parked to keep today’s set to five and avoid repeating yesterday’s cloud credential/workload identity focus. Revisit only with a distinct new fact or angle.

## Exact post text

Blocking new service-account keys does not retire old ones. Google Cloud says key-blocking policies are not retroactive. Audit existing keys, remove unused ones, and move third-party workloads to scoped federation.
