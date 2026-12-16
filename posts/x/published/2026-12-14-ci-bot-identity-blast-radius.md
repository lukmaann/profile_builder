# Post 4: A trusted CI bot can become a path to secrets across many repositories.

- Date: 2026-12-14
- Published at: 2026-12-14 09:50 Asia/Kolkata
- Account: @lukmaannadaf
- Post URL: https://x.com/lukmaannadaf/status/2132329661179064614
- Character count: 252

## Published text

A trusted CI bot can expose secrets across repositories. HashiCorp confirmed malicious activity in its CI systems; Aikido reported bot accounts pushed workflows to 12 repositories and secrets left at least six CI environments. Scope bot access tightly.

## What is new

A recent CI incident brings machine identities and access scope into focus; the wording separates HashiCorp's confirmed statement from Aikido's technical findings.

## Sources
- HashiCorp security bulletin HCSEC-2026-64, 2026-12-07, updated 2026-12-09: https://discuss.hashicorp.com/t/hcsec-2026-64-security-update-regarding-hashicorp-ci-systems-updated-december-9-2026/78844/1
- Aikido Security, Stolen HashiCorp release keys put Terraform and Vault users at risk, 2026-12-07: https://www.aikido.dev/blog/stolen-hashicorp-release-keys-users-at-risk

- Batch decision: Parked to keep today’s set to five and avoid repeating yesterday’s cloud credential/workload identity focus. Revisit only with a distinct new fact or angle.
