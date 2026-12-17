# IAM X daily batch — 2026-12-17

- Status: Five tweets drafted; awaiting exact-wording approval. None published or scheduled.
- Format: One two-post thread plus three standalone posts (five tweets total).
- Style: Natural, plain English for a broad audience.
- Published archive reviewed through 2026-12-14. Dec 16 unapproved batch also checked for distinct angles.
- Live X timeline and new influencer posts could not be checked because browser control is unavailable.

## Exact posts

### 1. 01-sms-voice-retirement-thread — 254/280 characters

1/2: Microsoft-provided SMS and voice retirement starts Feb 1, 2027 for most Entra users. If someone has no other working method and isn’t moved to a supported phone provider, they’ll need a passkey to sign in. Global admins and external users: July 1. 🧵

### 2. 01-sms-voice-retirement-thread — 257/280 characters

2/2: Check VPNs that use NPS/RADIUS too. Microsoft says passkeys aren’t supported in that flow. Test another supported sign-in method or a provider-backed phone option before migrating users. Turning SMS off without a working replacement can disrupt access.

### 3. 02-hybrid-password-writeback — 238/280 characters

Resetting a hybrid user’s password in Entra doesn’t automatically update on-prem AD. Password Writeback must be enabled and correctly configured. If the new password works in cloud apps but not on-prem, check writeback and AD permissions.

### 4. 03-group-license-assignment — 212/280 characters

Group-based licensing can make onboarding easier: assign a license to a group, then add users who need it. One catch: Microsoft 365 group licensing doesn’t support nested groups. Only direct members get licenses.

### 5. 04-pim-eligible-vs-active — 208/280 characters

PIM has two assignment types: Eligible admins activate a role when they need it; Active admins can use it without activation. Review permanent active assignments and ask whether each needs to stay on all day.
