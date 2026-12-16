# Thread 3: Kerberoasting and service accounts, simply explained

- Date: 2026-12-14
- Status: Draft for exact wording review; not published
- Format: 4-post thread
- Audience: IAM learners and practitioners; explain terms in simple English
- What is new: Extends a high-performing Active Directory attack explainer into an original, beginner-friendly walkthrough of the Kerberos ticket mechanism and a practical service-account defense. The existing account posts do not cover Kerberoasting.
- Account check: Reviewed the live Safari X timeline and published archive; no identical thread found.
- Comic: ../../images/2026-12-14-kerberoasting-comic.png (attach to opening post)
- Image alt text: Four comic panels show an employee using a reporting service; an attacker collecting an encrypted service ticket; a weak password lock being guessed offline; and a defender switching to a managed service account with a rotating password and limited access.
- Research source examples: See [creator analysis](../../creators.md).
- Sources:
- Microsoft Defender for Identity, XDR security alerts: Possible Kerberoasting attack, accessed 2026-12-14: https://learn.microsoft.com/en-us/defender-for-identity/alerts-xdr
- Microsoft Learn, Secure group managed service accounts, accessed 2026-12-14: https://learn.microsoft.com/en-us/entra/architecture/service-accounts-group-managed

## Exact story thread

1/4 An old reporting app still runs under a service account. Its Service Principal Name (SPN) tells Kerberos which account runs that service.
Character count: 141/280

2/4 An attacker with a regular domain account can request a Kerberos ticket for a service account. Then they try to crack the ticket offline.
Character count: 141/280

3/4 If the service account has a weak password, cracking the ticket can reveal it. The attacker can then use whatever access that account has.
Character count: 142/280

4/4 Use a group Managed Service Account (gMSA) where supported: Windows generates and rotates its long, random password. Keep permissions narrow and watch for unusual service-ticket requests.
Character count: 191/280

