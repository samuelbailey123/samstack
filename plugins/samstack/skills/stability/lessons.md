# Lessons

One line each. Delete a line once a check enforces it.

- **A Mac-built Vercel deploy ships Mac binaries**, so a native import (sharp) 500s on Linux. Keep native deps build-time only, or vendor the `linux-x64` packages and assert the bundle has them.
- **Vercel sensitive vars are `[SENSITIVE]` at prebuilt build time.** After a deploy adding one, grep the live header or HTML for `SENSITIVE`.
- **Tight polling trips the Vercel firewall**; later checks 403 like deployment protection. Check status with `vercel ls`.
- **Vercel cron is best-effort**; it dropped an invocation with no log line.
- **Vercel cost: read the bill, not request counts.** Start at Usage, Consumption Breakdown, ranked by dollars; 353K crawler requests were $13.
- **Rotate a Vercel credential after the redeploy.** Functions read env at deploy time: add the new one, redeploy, verify with a real request, then revoke the old one.
- **Never `dig` a Cloudflare name before creating it.** The empty answer is cached for 30 minutes. If you already did, wait, then check over HTTPS (`https://dns.google/resolve?name=HOST&type=A`).
- **Yarn 1 can't replay a Dependabot lock**: carets take newer patches and peers never install. Replay on `git archive <base-sha>` and diff manifests.
- **Prisma 7 generate needs `DATABASE_URL`**; a made-up local one will do. Check `.env.local` isn't production before `db push` or `migrate diff`.
- **Apple's portal capability summary omits entitlements**; decode the profile.
- **A secret shown once goes clipboard to file** under `umask 077`, then clear the clipboard; verify the name and length, never the value.
- **A strict CSP kills direct-to-storage uploads** as "Failed to fetch" with a clean preflight. Add the storage origin to `connect-src`, and to `img-src` for redirected images.
