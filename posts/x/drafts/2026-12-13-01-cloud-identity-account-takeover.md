# Thread 1: Cloud account takeover is an identity problem

- Date: 2026-12-13
- Status: Published; 2026-12-13T19:55:00+05:30
- What is new: Uses Google Cloud's Dec. 11, 2026 account-takeover write-up, a recent source not covered in the existing account post.
- Sources:
  - Google Cloud, “Practical steps to harden your cloud against machine-speed account takeover,” 2026-12-11: https://cloud.google.com/blog/products/identity-security/practical-steps-to-harden-your-cloud-against-machine-speed-account-takeover
- Account check: Verified in the live Safari X profile; thread published at https://x.com/lukmaannadaf/status/2132118514513395723.

- Published URL: https://x.com/lukmaannadaf/status/2132118514513395723
- Published post count: 5

## Posts

1. Cloud account takeover can start with an identity problem: a stolen credential, session, or API key.

Google Cloud says identity compromise underpinned 83% of cloud and SaaS intrusions in its Mandiant investigations. The number is from those investigations, not every incident everywhere.

2. That matters because attackers can use valid access and look like normal users or workloads.

The first signs may be a new credential, an unusual login, or a sudden change in cloud usage—not malware on a laptop.

3. A useful IAM response starts with visibility:

• Know which people and workloads can access important resources.
• Review new keys, roles, and service accounts.
• Alert on unusual changes and usage spikes.

4. MFA helps protect human logins. Workload identities need their own controls: short-lived credentials, narrow permissions, and monitoring.

Strong IAM makes stolen access harder to reuse and easier to spot.

