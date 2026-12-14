# X daily batch — 2026-12-14

- Status: Five drafts ready for exact-wording approval; none published.
- Format: Five standalone posts.
- Style: Plain, conversational English for a broad audience.
- Account timeline: Not checked in this run because browser control is unavailable; compare on X before publication.
- Previous-day published archive reviewed: five IAM posts/threads from 2026-12-13.
- Similar same-day drafts were parked in the parent folder to keep one selected batch and avoid reusing the previous day’s workload-identity angle.

## Selected posts

### 1. 01-entra-connect-cve

- Draft file: `posts/x/drafts/2026-12-14/01-entra-connect-cve.md`
- Character count: 273/280

Entra Connect Sync is on this month’s IAM patch list. CVE-2026-20961 can let an authenticated attacker gain higher privileges over a network. Microsoft has issued a fix. Check whether your sync server is updated, and follow the Microsoft advisory for the right update path.

### 2. 02-entra-backup-recovery

- Draft file: `posts/x/drafts/2026-12-14/02-entra-backup-recovery.md`
- Character count: 266/280

If an identity setting is deleted by mistake, how far back can you recover? Microsoft Entra’s Standard backup keeps up to 7 days; the optional Premium plan is still in preview and can keep up to 30. Recovery has limits, so know your backup window before an incident.

### 3. 03-time-limited-access-packages

- Draft file: `posts/x/drafts/2026-12-14/03-time-limited-access-packages.md`
- Character count: 226/280

Giving a contractor access for one project? Entra access packages can bundle resources, require approval, and set an end date. A policy controls who can request, who approves, and when access expires. Set that expiry up front.

### 4. 04-nested-group-scope

- Draft file: `posts/x/drafts/2026-12-14/04-nested-group-scope.md`
- Character count: 262/280

Nested groups can save admin effort, but check the scope first. In Entra, putting one security group inside another does not automatically give the inner group’s members access to apps or shared resources assigned to the parent. Check what the assignment covers.

### 5. 05-dynamic-group-source-attributes

- Draft file: `posts/x/drafts/2026-12-14/05-dynamic-group-source-attributes.md`
- Character count: 274/280

A dynamic group follows a rule based on user details like department or location. If the detail changes, group membership can change automatically. Handy—but only if the data is right. When someone gets unexpected access, check both the user’s attributes and the group rule.
