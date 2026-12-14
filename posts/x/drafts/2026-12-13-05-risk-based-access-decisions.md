# Thread 5: User risk and sign-in risk are different signals

- Date: 2026-12-13
- Status: Published; 2026-12-13T19:55:00+05:30
- What is new: A practical comparison of two current Entra risk signals and adaptive remediation; no overlap with the other four thread topics.
- Sources:
  - Microsoft Learn, “Microsoft Entra ID Protection risk-based access policies,” last updated 2026-11-17: https://learn.microsoft.com/en-us/entra/id-protection/concept-identity-protection-policies
- Account check: Verified in the live Safari X profile; thread published at https://x.com/lukmaannadaf/status/2132119489760329879.

- Published URL: https://x.com/lukmaannadaf/status/2132119489760329879
- Published post count: 5

## Posts

1. “Risky user” and “risky sign-in” are not the same thing.

In Microsoft Entra, user risk estimates whether an account may be compromised. Sign-in risk estimates whether a particular login may not be from the real user.

2. That difference can shape the response.

A risky sign-in might call for stronger authentication or a block. A risky user may need account-level remediation, such as a secure password change or session revocation.

3. Entra ID Protection can apply different remediation based on the signal and the user's authentication method. For example, a compromised password can trigger a password change; some passwordless risk events instead require sessions to be revoked and the user to sign in again.

4. Design policies around the risk you intend to reduce. Test policy interactions, make sure users have an eligible recovery method, and verify the remediation actually cleared the targeted risk.

Risk-based access works best when the response is specific, tested, and understandable to the user.

