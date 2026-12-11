---
name: security
description: The post-merge security pass and its trigger surfaces. Use when a diff touches auth, secrets, storage, uploads, headers, CORS, raw SQL or user-controlled URLs.
---

# Security

## The pass

A change that adds or rewrites a trigger surface gets a security pass **after it merges**, as the last step of its own work: call the Skill tool with "samstack:interrogate". It is not a PR gate. A change that only deletes code skips it.

### Trigger surfaces

- **Data exposure:** buckets and CDN (public vs signed URLs), uploads, publicly fetchable URLs, PII in responses or logs, `NEXT_PUBLIC_` and other client-shipped values.
- **AuthN / AuthZ:** new or changed routes, ownership checks (IDOR), admin gates, session/cookie/JWT config, proxy trust, cron and webhook secrets.
- **Secrets, signing, billing, updaters, crypto, migrations of stored data.**
- **CI and hooks**, which run with the repo's credentials.
- **Injection:** `$queryRawUnsafe`, `dangerouslySetInnerHTML`, user URLs reaching `fetch` (SSRF), deserialization, shell calls.
- **Security config:** CSP and headers, CORS, cookie flags, rate limits, dependency bumps with known CVEs.

### Running it

- **Brief the auditors on designed behaviour** (what the system deliberately collects and stores), so intent isn't reported as a leak.
- **A finding's proof is a loop** on a scratch home showing the exposure before the fix and its absence after, with made-up data and throwaway keys (`samstack:testing`, "Core loops on a scratch home").
- **Findings are fixed in the work that found them**, severe ones before anything else ships; the rest land in that work's PRs or are dropped, never filed for later.
- **Pre-existing debt you see is a finding**, though you didn't introduce it.

## Lessons

[`lessons.md`](lessons.md), one line each. Grep it for the tool or symptom in front of you.
