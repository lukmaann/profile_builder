# Post 5: Blocking new service-account keys does not retire the old ones.

- Date: 2026-12-14
- Status: Published; 2026-12-14T09:50:00+05:30
- What is new: Adds a practical policy-migration detail to yesterday's key and workload identity discussion: guardrails for new keys do not clean up existing credentials.
- Account check: Reviewed the live Safari X timeline; no identical post found.
- Performance reference: Yesterday’s highest-viewed thread opener was the LLMjacking/service identity post (79 views); see [reach review](../analytics/2026-12-14-reach-review.md).
- Sources:
- Google Cloud Blog, Practical steps to harden your cloud against machine-speed account takeover, 2026-12-11: https://cloud.google.com/blog/products/identity-security/practical-steps-to-harden-your-cloud-against-machine-speed-account-takeover


## Exact post text

Blocking new service-account keys does not retire old ones. Google Cloud says key-blocking policies are not retroactive. Audit existing keys, remove unused ones, and move third-party workloads to scoped federation.
- Published URL: https://x.com/lukmaannadaf/status/2132329742410174524
- Published character count: 214
