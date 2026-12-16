# Thread 1: How device-code phishing steals a sign-in

- Date: 2026-12-14
- Status: Draft for exact wording review; not published
- Format: 4-post thread
- Audience: IAM learners and practitioners; explain terms in simple English
- What is new: Uses Microsoft guidance to explain the device-code flow behind a recent high-engagement phishing lab post. It is a specific sign-in method, distinct from the prior thread defining phishing-resistant MFA.
- Account check: Reviewed the live Safari X timeline and published archive; no identical thread found.
- Comic: ../../images/2026-12-14-device-code-phishing-comic.png (attach to opening post)
- Image alt text: Four comic panels show an attacker requesting a sign-in code and sending it to Sam; Sam enters the code on a real sign-in page; the attacker receives a token and reaches cloud files; a defender blocks the session.
- Research source examples: See [creator analysis](../../creators.md).
- Sources:
- Microsoft Learn, Security guidance: Protect identities and secrets, accessed 2026-12-14: https://learn.microsoft.com/en-us/entra/fundamentals/zero-trust-protect-identities
- Microsoft Learn, Block authentication flows with Conditional Access policy, accessed 2026-12-14: https://learn.microsoft.com/en-us/entra/identity/conditional-access/policy-block-authentication-flows

## Exact story thread

1/4 Sam gets a message: “Use this code to open the shared file.” The page is Microsoft’s real sign-in page, so nothing looks fake.
Character count: 130/280

2/4 But an attacker requested that code for their own sign-in. When Sam enters it and completes MFA, Sam approves the attacker’s sign-in.
Character count: 137/280

3/4 Microsoft sends a token to the attacker’s app. A token is like a pass that can let an app use resources Sam can access.
Character count: 123/280

4/4 Sam’s rule: never enter a device sign-in code someone else sent you. Admins can check whether the flow is needed and test a Conditional Access block in report-only mode.
Character count: 173/280

