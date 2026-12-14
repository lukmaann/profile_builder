# Thread 2: LLMjacking and service identity

- Date: 2026-12-13
- Status: Published; 2026-12-13T19:55:00+05:30
- What is new: Explains a newly reported 2026 attack pattern through the IAM permissions behind it, distinct from a general account-takeover overview.
- Sources:
  - Google Threat Intelligence Group, “The Rise of LLMJacking,” 2026-11-02: https://cloud.google.com/blog/topics/threat-intelligence/llmjacking-monetizing-compromised-cloud-models
  - Google Cloud IAM, “Best practices for using service accounts securely”: https://docs.cloud.google.com/iam/docs/best-practices-service-accounts
- Account check: Verified in the live Safari X profile; thread published at https://x.com/lukmaannadaf/status/2132118938075136133.

- Published URL: https://x.com/lukmaannadaf/status/2132118938075136133
- Published post count: 4

## Posts

1. A cloud service account is an identity too.

In LLMjacking investigations reported by Google in November 2026, attackers used stolen or exposed cloud credentials to access model resources and run up usage.

2. One reported path involved a misconfigured service account key. Another involved credentials that let an attacker create fresh keys or tokens.

The problem is not only “a secret leaked.” It is also what that identity is allowed to do after the leak.

3. Reduce the blast radius:

• Avoid long-lived keys when a safer identity method is available.
• Give each workload only the permissions it needs.
• Alert on new keys, roles, and service accounts.

4. Review service accounts like employee accounts: who owns them, what they can reach, and whether they are still needed?

If a workload identity has broad access, a small credential leak can become a large cloud incident.

