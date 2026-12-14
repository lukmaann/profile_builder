# Thread 3: What phishing-resistant MFA means

- Date: 2026-12-13
- Status: Published; 2026-12-13T19:55:00+05:30
- What is new: A plain-language explanation of NIST's 2025 phishing-resistance definition; the existing account post did not discuss MFA.
- Sources:
  - NIST SP 800-63B-4, “Authentication and Authenticator Management,” July 2025: https://pages.nist.gov/800-63-4/sp800-63b.html
  - NIST authenticator examples: https://pages.nist.gov/800-63-4-Implementation-Resources/authenticator/
- Account check: Verified in the live Safari X profile; thread published at https://x.com/lukmaannadaf/status/2132119142002254194.

- Published URL: https://x.com/lukmaannadaf/status/2132119142002254194
- Published post count: 4

## Posts

1. MFA is not automatically phishing-resistant.

NIST's 2025 guidance says manually entered one-time codes are not phishing-resistant: a fake sign-in page can capture and relay the code.

2. Phishing-resistant authentication binds the login to the real service.

That makes it much harder for an attacker to take a response from a fake site and reuse it at the real one.

3. NIST lists WebAuthn/FIDO2 as an example of verifier name binding. The authenticator uses the real website's domain as part of the check.

This is why passkeys and security keys can stop many credential-phishing attacks that passwords and OTP codes cannot.

4. Practical IAM takeaway: prioritize phishing-resistant MFA for administrators and other high-impact accounts, then expand coverage as applications support it.

Keep backup and recovery paths in scope too. A strong login method cannot protect an account if recovery is much weaker.

