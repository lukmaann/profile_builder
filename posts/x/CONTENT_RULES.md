# X IAM research and writing rules

Use this file whenever researching, drafting, or reviewing an X post for Lukmaan. The goal is to share useful, accurate IAM knowledge in clear English and build a consistent professional voice.

## Topic and audience

- Keep every post about identity and access management (IAM) or a directly connected security topic: identity security, authentication, authorization, account lifecycle, directory services, MFA, privileged access, access reviews, federation, identity governance, or identity-related security incidents.
- Use technical terms where they make the explanation accurate. Explain uncommon terms in plain English the first time they appear.
- Write for security practitioners and people learning IAM. Prefer one clear idea per post.
- Keep claims and examples consistent with the verified profile in `state/linkedin-profile.json`. Do not imply experience, access, or incident knowledge that Lukmaan has not supplied.

## Research routine for each new post

1. Check recent posts by credible IAM practitioners and organizations to understand what practitioners are discussing and what explanations readers find useful. Learn the topic and clarity; never copy their wording, structure, or distinctive framing.
2. Find a primary source where possible: vendor security advisories, incident reports, standards, research papers, official product documentation, or statements from the affected organization. Use reputable reporting to add context when a primary source is unavailable.
3. Prefer recent, verifiable developments and practical lessons. Record source title, URL, publication date, and the specific fact each source supports in the draft notes.
4. For a breach or hack, explain only the confirmed identity/access mechanism: what access was abused or misconfigured, how the attacker used it, and what control or lesson matters. Distinguish confirmed facts from estimates and unknowns. Do not speculate about an intrusion path or attribute an attack without reliable evidence.
5. If no meaningful new identity-related information is available, use a fresh, well-sourced IAM concept or practical lesson. Do not invent news to meet a cadence.

## Originality and account-history check

- Before drafting, review `state/x-profile.json`, all files under `posts/x/published/`, and the live X timeline when available.
- Do not reuse a published post's central claim, example, hook, lesson, or thread structure. A related topic is acceptable only when the new post adds a distinct fact, perspective, or practical takeaway.
- Check that the proposed post is not already published on the account. If the account cannot be checked, state that limitation in the draft notes and do not claim the post is new to the timeline.
- Keep a short "What is new" note in each draft describing how it differs from earlier posts.

## Style

- Use simple, direct English and short sentences. Keep paragraphs brief and remove filler.
- Use correct IAM product and protocol names, capitalization, and terminology. Define jargon briefly when needed.
- Make the opening specific and useful. End with a practical takeaway or a genuine question only when it fits.
- Use a thread when the subject needs several connected steps or context. Give the thread a clear opening, one point per post, a logical sequence, and a concise conclusion. Avoid splitting a one-post idea into a thread just to add length.
- Use hashtags sparingly and only when relevant. Avoid engagement bait, sensational claims, and unsupported certainty.

## Draft, review, and publish

- Save each proposed post under `posts/x/drafts/` with the date and a descriptive slug.
- Include the exact post text, source links, source dates, a "What is new" note, and any uncertainty in the draft file.
- Recheck accuracy, readability, identity relevance, originality, and X character limits before presenting the draft.
- Show the exact final wording for review before publishing, as required by `posts/x/README.md`.
- After the user approves and the post is published, verify it appears on the account. Archive the exact published text, publication date, and X URL under `posts/x/published/`; update `state/x-profile.json` so future drafts can avoid repeats.
- Aim for a useful new IAM post when the user requests the daily cycle. Drafting can be done daily; public posting still follows the exact-wording review requirement above.

## Following IAM sources

- When X account access is available, identify active practitioners, researchers, vendors, standards bodies, and incident responders who regularly share IAM material. Prefer sources with attributable expertise and useful technical explanations.
- Review posts as research leads, then verify substantive claims against primary sources. A post on X alone is not sufficient evidence for a breach claim.
- Follow only accounts that are clearly relevant to IAM and whose identity can be verified. Keep a short source list with handles and why each is useful; revisit it periodically for quality and relevance.
