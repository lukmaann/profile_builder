# Thread 4: Revoking access takes more than disabling an account

- Date: 2026-12-13
- Published at: 2026-12-13 19:55 Asia/Kolkata
- Account: @lukmaannadaf
- Thread URL: https://x.com/lukmaannadaf/status/2132119257215553916
- Posts: 4

## Published posts

1. Disabling a user account does not always end every active session immediately.

Microsoft explains that an app may have its own session cookie. The app controls that session and may not ask Entra ID to check the user's status again right away.
   URL: https://x.com/lukmaannadaf/status/2132119257215553916

2. So incident response needs more than one step:

• Block new sign-ins.
• Revoke refresh sessions.
• Check connected apps and revoke their sessions where needed.
   URL: https://x.com/lukmaannadaf/status/2132119259312689180

3. Tokens also behave differently. Some access lasts until a token expires; some apps can check access changes sooner. The exact timing depends on the app and its configuration.
   URL: https://x.com/lukmaannadaf/status/2132119261124727113

4. This is also an offboarding lesson. Automate deprovisioning where possible, and keep a clear owner and checklist for apps that need manual cleanup.

IAM is only complete when access is actually removed from the systems that hold the data.
   URL: https://x.com/lukmaannadaf/status/2132119263133712855

## Sources

  - Microsoft Learn, “Revoke user access in an emergency in Microsoft Entra ID”: https://learn.microsoft.com/entra/identity/users/users-revoke-access
