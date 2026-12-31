# Deploying 3d.islam.museum

## Current state (checked 2026-12-31)
- `islam.museum` uses Cloudflare nameservers (edna/pete.ns.cloudflare.com). `3d.islam.museum` already resolves through Cloudflare's proxy (A 104.26.14.162 / 104.26.15.162 / 172.67.68.59) and returns **GitHub's "Site not found · GitHub Pages" 404**. So the DNS record already points at GitHub Pages (proxied) and only the Pages site is missing.
- `future.islam.museum` is served the same way (Cloudflare proxy, same IPs). It sends a strict CSP (`script-src 'self'`), which is why model-viewer is vendored in `site/vendor/` and not loaded from a CDN.
- The repo `amado2k5/3d-islam` is public, so Pages is available on the free plan.

## Steps (owner)
1. In repo **Settings → Pages**, set Source to **GitHub Actions**. Set Custom domain to `3d.islam.museum` (`site/CNAME` already contains it). Tick **Enforce HTTPS** once the certificate is issued.
2. Copy `docs/deploy/pages.yml` to `.github/workflows/pages.yml`. My token lacks the `workflow` scope, so GitHub refused to let me push it. Commit it through the GitHub web UI or with your own git.
3. **Actions → "Deploy site to GitHub Pages" → Run workflow.** It runs `tests/test_site.py` (Playwright + axe) and deploys only if the tests pass. Deploys are manual until you add the `push` trigger shown in the file.
4. In Cloudflare DNS, check that the `3d` record is a CNAME to `amado2k5.github.io`. It currently resolves, but I cannot see the record type from outside. If Pages fails to issue a certificate, set the record to *DNS only* (grey cloud) until HTTPS is issued, then re-enable the proxy. Keep SSL mode **Full**.
5. Optional: add the same security headers as future.islam.museum via a Cloudflare Transform Rule. Use CSP `default-src 'self'; img-src 'self' data:; style-src 'self' 'unsafe-inline'; script-src 'self'; connect-src 'self'; frame-ancestors 'none'`. The site needs no third-party scripts. Note that submit.html navigates to github.com, which is allowed because it is a navigation, not a fetch.
