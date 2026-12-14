# Thread 4: Revoking access takes more than disabling an account

- Date: 2026-12-13
- Status: Published; 2026-12-13T19:55:00+05:30
- What is new: Focuses on the gap between disabling a directory account and ending access in connected apps; distinct from the account introduction and other drafts.
- Sources:
  - Microsoft Learn, “Revoke user access in an emergency in Microsoft Entra ID”: https://learn.microsoft.com/entra/identity/users/users-revoke-access
- Account check: Verified in the live Safari X profile; thread published at https://x.com/lukmaannadaf/status/2132119257215553916.

- Published URL: https://x.com/lukmaannadaf/status/2132119257215553916
- Published post count: 4

## Posts

1. Disabling a user account does not always end every active session immediately.

Microsoft explains that an app may have its own session cookie. The app controls that session and may not ask Entra ID to check the user's status again right away.

2. So incident response needs more than one step:

• Block new sign-ins.
• Revoke refresh sessions.
• Check connected apps and revoke their sessions where needed.

3. Tokens also behave differently. Some access lasts until a token expires; some apps can check access changes sooner. The exact timing depends on the app and its configuration.

4. This is also an offboarding lesson. Automate deprovisioning where possible, and keep a clear owner and checklist for apps that need manual cleanup.

IAM is only complete when access is actually removed from the systems that hold the data.

