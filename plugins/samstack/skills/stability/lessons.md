# Lessons

One line each, dated. Delete a line once a check enforces it.

- **A Mac-built Vercel deploy ships Mac binaries** (2026-09-10). `vercel build` on a Mac bundles only darwin-arm64 natives (sharp), so a runtime import 500s on Linux. Keep native deps build-time only, or vendor `@img/sharp-linux-x64` and `@img/sharp-libvips-linux-x64` with `outputFileTracingIncludes` and assert the bundle has them.
- **Vercel sensitive vars are `[SENSITIVE]` at prebuilt build time** (2026-09-10). Trust a build-time env value only if it parses as what it claims; after a deploy adding one, grep the live header or HTML for `SENSITIVE`.
- **Vercel CLI 53.1.1 `env add` writes empty values** (2026-05-05). Use the REST API, or read the value back.
- **Tight polling trips the Vercel firewall** (2026-08-31); later checks 403 like deployment protection. `sleep 2` and a cap in wait loops; check status with `vercel ls`; verify locally with `next start`.
- **Vercel cron is best-effort** (2026-07-27); it dropped an invocation with no log line.
- **Vercel cost: read the bill, not request counts** (2026-10-02). Start at Usage → Consumption Breakdown by product, ranked by dollars; 353K crawler requests were $13.
- **Never `dig` a Cloudflare name before creating it** (2026-09-10). The empty answer is cached for the SOA minimum (30 min). Read the API or zone export instead; if you already did, wait and check `dig @<zone NS>`.
- **A stale override holds the old major** (2026-10-07). Compare every npm override or yarn resolution with each consumer's lockfile range; check `git log -S` before removing one.
- **Yarn 1 can't replay a Dependabot lock** (2026-10-07): carets take newer patches, exact pins drop carets, transitive ranges stay old, peers never install. Flag the drift; replay on `git archive <base-sha>` and diff manifests.
- **Prisma 7 generate needs `DATABASE_URL`** (2026-09-09). `DATABASE_URL=postgresql://ci:ci@localhost:5432/ci npx prisma generate` for generate/typecheck/tests; source `.env.local` only for `db push`/`migrate diff` after checking it isn't production, and preview with `migrate diff --script`.
- **Apple's portal capability summary omits entitlements** (2026-08-09); decode the profile.
- **`colima delete` leaves qcow2 disks** (2026-05-29); remove them by hand.
