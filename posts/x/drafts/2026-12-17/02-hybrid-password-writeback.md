# When Entra password resets need to reach Active Directory

- Date drafted: 2026-12-17
- Status: Draft; not published
- Type: Single post
- Character count(s): 238 (each under 280)
- Source: Microsoft Learn, “Enable Microsoft Entra Password Writeback,” checked 2026-12-17: https://learn.microsoft.com/en-us/entra/identity/authentication/tutorial-enable-sspr-writeback
- What the source supports: Password writeback sends Microsoft Entra password changes back to on-premises AD DS. It requires configuration in Entra Connect and SSPR, plus correct permissions on the sync account.
- What is new: A hybrid help-desk troubleshooting tip; distinct from earlier posts about session revocation or attacker persistence after a password reset.
- Published-history check: Compared with posts published on 2026-12-13 and 2026-12-14; no same central claim or example found.
- X account check: Live timeline and current creator posts unavailable because browser control failed to start; do not claim checked against the live feed.

## Exact post text

Resetting a hybrid user’s password in Entra doesn’t automatically update on-prem AD. Password Writeback must be enabled and correctly configured. If the new password works in cloud apps but not on-prem, check writeback and AD permissions.

## Inspiration note

The batch follows the account’s saved style guidance: specific opening, one plain-language point, and a useful next step. No wording was copied from creator posts.
