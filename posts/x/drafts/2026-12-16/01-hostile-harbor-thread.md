# Hostile Harbor: attacker-added authenticator thread

- Date drafted: 2026-12-16
- Status: Draft; not published
- Type: Three-post thread
- Character counts, in order: 219, 248, 242
- Source: Huntress, “Hostile Harbor Phishing Kit: Scripted Account Takeover,” checked 2026-12-16: https://www.huntress.com/blog/hostile-harbor-phishing-kit
- What the source supports: Huntress reports the kit relays Microsoft 365 sign-ins and can enroll its own authenticator within about 18 seconds. It ties activity to 2,890+ successful logins across 286 identities in 265 partner organizations. The counts are Huntress telemetry, not a global estimate.
- What is new: New incident and persistence method: attacker-added authentication method; prior posts covered general phishing resistance and disabling accounts, not this kit or enrollment sequence.
- Published-history check: Compared with the published posts dated 2026-12-13 and 2026-12-14; no same core claim or example found.
- X account check: Live X timeline and influencer posts were not accessible during this run; verify no intervening post before publishing.

## Exact thread text

1/3: A password reset may still leave an attacker a way back in. Huntress says the Hostile Harbor phishing kit can relay a Microsoft 365 sign-in, then add its own authenticator in about 18 seconds. Here’s why that matters. 🧵

2/3: The attacker’s new authenticator is the key detail. Changing the password doesn’t remove it. Huntress recommends revoking sessions, removing the attacker’s authenticator, and resetting the password. Include method changes in the response checklist.

3/3: Huntress linked Hostile Harbor to 2,890+ successful logins across 286 identities in 265 of its partner organizations. That’s Huntress telemetry, not a global count. Protect authenticator registration and check for methods the user didn’t add.

## Inspiration note

Used a situation-first hook, one plain-language identity mechanism, and one practical takeaway. No creator wording or distinctive structure was copied.
