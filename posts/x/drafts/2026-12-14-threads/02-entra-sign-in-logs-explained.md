# Thread 2: Four kinds of Microsoft Entra sign-in logs

- Date: 2026-12-14
- Status: Draft for exact wording review; not published
- Format: 4-post thread
- Audience: IAM learners and practitioners; explain terms in simple English
- What is new: Builds on a recent high-engagement Entra log explainer, with original wording and a practical four-part definition. The account has not published a thread explaining the four log categories.
- Account check: Reviewed the live Safari X timeline and published archive; no identical thread found.
- Comic: ../../images/2026-12-14-entra-sign-in-logs-comic.png (attach to opening post)
- Image alt text: Four comic panels show an interactive user login with MFA; a background token refresh; an app signing in as a service principal; and an Azure workload using a managed identity.
- Research source examples: See [creator analysis](../../creators.md).
- Sources:
- Microsoft Learn, Sign-in logs in Microsoft Entra ID, accessed 2026-12-14: https://learn.microsoft.com/en-us/entra/identity/monitoring-health/concept-sign-ins
- Microsoft Learn, Customize and filter activity logs in Microsoft Entra ID, accessed 2026-12-14: https://learn.microsoft.com/en-us/entra/identity/monitoring-health/howto-customize-filter-logs

## Exact story thread

1/4 Maya checks a report after someone says, “I was asleep.” She still sees cloud access. A person isn’t the only identity that can sign in.
Character count: 140/280

2/4 Interactive sign-in: a person enters a password or completes MFA. Non-interactive: an app acts for that person in the background, often refreshing a token.
Character count: 159/280

3/4 Service principal: an app signs in with its own credential. Managed identity: an Azure resource uses an identity whose credential Azure manages.
Character count: 148/280

4/4 Maya checks the log type that matches the activity. Ask: who signed in, which app did it, and what resource did it reach? The old view shows interactive user sign-ins only.
Character count: 176/280

