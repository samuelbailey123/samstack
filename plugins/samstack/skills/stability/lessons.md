# Lessons

One line each, dated. Delete a line once a check enforces it.

- **A Mac-built Vercel deploy ships Mac binaries** (2026-09-10). `vercel build` on a Mac bundles only darwin-arm64 natives (sharp), so a runtime import 500s on Linux. Keep native deps build-time only, or vendor `@img/sharp-linux-x64` and `@img/sharp-libvips-linux-x64` with `outputFileTracingIncludes` and assert the bundle has them.
- **Vercel sensitive vars are `[SENSITIVE]` at prebuilt build time** (2026-09-10). Trust a build-time env value only if it parses as what it claims; after a deploy adding one, grep the live header or HTML for `SENSITIVE`.
- **Vercel CLI 53.1.1 `env add` writes empty values** (2026-05-05). Use the REST API, or read the value back.
- **Tight polling trips the Vercel firewall** (2026-08-31); later checks 403 like deployment protection. `sleep 2` and a cap in wait loops; check status with `vercel ls`; verify locally with `next start`.
- **Vercel cron is best-effort** (2026-07-27); it dropped an invocation with no log line.
- **Vercel cost: read the bill, not request counts** (2026-10-02). Start at Usage → Consumption Breakdown by product, ranked by dollars; 353K crawler requests were $13.
- **Never `dig` a Cloudflare name before creating it** (2026-09-10). The empty answer is cached for the SOA minimum (30 min). Read the API or zone export instead; if you already did, wait, then check over HTTPS (`curl 'https://dns.google/resolve?name=HOST&type=A'`), since some networks answer every port 53 query themselves, `dig @<server>` included.
- **A stale override holds the old major** (2026-10-07). Compare every npm override or yarn resolution with each consumer's lockfile range; check `git log -S` before removing one.
- **Yarn 1 can't replay a Dependabot lock** (2026-10-07): carets take newer patches, exact pins drop carets, transitive ranges stay old, peers never install. Flag the drift; replay on `git archive <base-sha>` and diff manifests.
- **Prisma 7 generate needs `DATABASE_URL`** (2026-09-09). `DATABASE_URL=postgresql://ci:ci@localhost:5432/ci npx prisma generate` for generate/typecheck/tests; source `.env.local` only for `db push`/`migrate diff` after checking it isn't production, and preview with `migrate diff --script`.
- **Apple's portal capability summary omits entitlements** (2026-08-09); decode the profile.
- **`colima delete` leaves qcow2 disks** (2026-05-29); remove them by hand.
- **A secret shown once goes clipboard to file** (2026-10-06). `umask 077; printf 'KEY=%s\n' "$(pbpaste | tr -d '\r\n')" >> ~/.config/<app>/<name>.env`, then `pbcopy </dev/null`; verify with `awk -F= '{print $1, length($2)}'`.
- **A strict CSP kills direct-to-storage uploads** (2026-09-10). `connect-src 'self'` makes a presigned PUT fail as "Failed to fetch" with a clean preflight. Control: `fetch('https://api.github.com/zen')` from the same page; if it fails too, it's CSP. Add the storage origin to `connect-src` (and `img-src` for redirected images).
- **Rotate a Vercel credential after the redeploy** (2026-09-10). Functions read env at deploy time: add the new credential, redeploy, verify with a real request, then revoke the old one.
