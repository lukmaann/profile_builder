# Thread 2: LLMjacking and service identity

- Date: 2026-12-13
- Published at: 2026-12-13 19:55 Asia/Kolkata
- Account: @lukmaannadaf
- Thread URL: https://x.com/lukmaannadaf/status/2132118938075136133
- Posts: 4

## Published posts

1. A cloud service account is an identity too.

In LLMjacking investigations reported by Google in November 2026, attackers used stolen or exposed cloud credentials to access model resources and run up usage.
   URL: https://x.com/lukmaannadaf/status/2132118938075136133

2. One reported path involved a misconfigured service account key. Another involved credentials that let an attacker create fresh keys or tokens.

The problem is not only “a secret leaked.” It is also what that identity is allowed to do after the leak.
   URL: https://x.com/lukmaannadaf/status/2132118939845136592

3. Reduce the blast radius:

• Avoid long-lived keys when a safer identity method is available.
• Give each workload only the permissions it needs.
• Alert on new keys, roles, and service accounts.
   URL: https://x.com/lukmaannadaf/status/2132118941648757164

4. Review service accounts like employee accounts: who owns them, what they can reach, and whether they are still needed?

If a workload identity has broad access, a small credential leak can become a large cloud incident.
   URL: https://x.com/lukmaannadaf/status/2132118943817220213

## Sources

  - Google Threat Intelligence Group, “The Rise of LLMJacking,” 2026-11-02: https://cloud.google.com/blog/topics/threat-intelligence/llmjacking-monetizing-compromised-cloud-models
  - Google Cloud IAM, “Best practices for using service accounts securely”: https://docs.cloud.google.com/iam/docs/best-practices-service-accounts
