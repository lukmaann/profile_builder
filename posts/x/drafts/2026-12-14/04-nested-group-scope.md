# A Microsoft Entra nested-group access gotcha

- Date drafted: 2026-12-14
- Status: Draft; not published
- Type: Single post
- Character count: 262 (including spaces and punctuation; excluding source URL)
- Source: Microsoft Learn, How to manage groups: https://learn.microsoft.com/en-us/entra/fundamentals/how-to-manage-groups
- Source date: Last updated 2026-06-23; checked 2026-12-14.
- Source supports: Nesting a security group inside another does not give the inner group's users access to apps and shared resources assigned to the parent group.
- What is new: A precise group nesting behavior that can prevent mistaken assumptions; no group nesting topic appears in yesterday's published posts.
- Originality check: Compared with published posts dated 2026-12-13; no nested-group discussion found.
- X timeline check: Not available during this draft run; do not claim verified absent from live timeline.

## Exact post

Nested groups can save admin effort, but check the scope first. In Entra, putting one security group inside another does not automatically give the inner group’s members access to apps or shared resources assigned to the parent. Check what the assignment covers.
