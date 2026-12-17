# Microsoft Entra SMS and voice retirement: prepare before Feb 2027

- Date drafted: 2026-12-17
- Status: Draft; not published
- Type: Two-post thread
- Character count(s): 254, 257 (each under 280)
- Source: Microsoft Learn, “What happens when Microsoft-provided SMS and voice retire,” checked 2026-12-17: https://learn.microsoft.com/en-us/entra/identity/authentication/concept-sms-voice-retirement-experience
- What the source supports: The rollout starts February 1, 2027 for users other than Global Administrators and external users, including internal guests; those two groups begin July 1. Users with only Microsoft-provided SMS/voice face a blocking passkey registration prompt. NPS/RADIUS does not support passkeys.
- What is new: Current vendor retirement timeline and a compatibility risk; distinct from general phishing-resistant MFA posts and the Dec 16 authenticator-registration incident.
- Published-history check: Compared with posts published on 2026-12-13 and 2026-12-14; no same central claim or example found.
- X account check: Live timeline and current creator posts unavailable because browser control failed to start; do not claim checked against the live feed.

## Exact thread text

1/2: Microsoft-provided SMS and voice retirement starts Feb 1, 2027 for most Entra users. If someone has no other working method and isn’t moved to a supported phone provider, they’ll need a passkey to sign in. Global admins and external users: July 1. 🧵

2/2: Check VPNs that use NPS/RADIUS too. Microsoft says passkeys aren’t supported in that flow. Test another supported sign-in method or a provider-backed phone option before migrating users. Turning SMS off without a working replacement can disrupt access.

## Inspiration note

The batch follows the account’s saved style guidance: specific opening, one plain-language point, and a useful next step. No wording was copied from creator posts.
