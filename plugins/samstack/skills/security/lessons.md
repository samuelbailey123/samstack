# Lessons

One line each, dated. Delete a line once a check enforces it.

- **A secret shown once goes clipboard to file** (2026-10-06). `umask 077; printf 'KEY=%s\n' "$(pbpaste | tr -d '\r\n')" >> ~/.config/<app>/<name>.env`, then `pbcopy </dev/null`; verify with `awk -F= '{print $1, length($2)}'`.
- **A strict CSP kills direct-to-storage uploads** (2026-09-10). `connect-src 'self'` makes a presigned PUT fail as "Failed to fetch" with a clean preflight. Control: `fetch('https://api.github.com/zen')` from the same page; if it fails too, it's CSP. Add the storage origin to `connect-src` (and `img-src` for redirected images).
- **Rotate a Vercel credential after the redeploy** (2026-09-10). Functions read env at deploy time: add the new credential, redeploy, verify with a real request, then revoke the old one.
