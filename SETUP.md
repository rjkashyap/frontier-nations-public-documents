# CloudCannon setup (review branch only)

This is a static HTML library. The tracked `site/` directory is the complete public output. No generator, packages, build artifacts, form endpoints or deployment automation are required.

## Initial settings

The repository's `.cloudcannon/initial-site-settings.json` provides these values at creation:

| Setting | Value | Why |
| --- | --- | --- |
| Mode | `hosted` | Enables CloudCannon hosting and the testing domain. |
| SSG | `other` (Custom SSG in the UI) | Uses the documented enum for custom HTML rather than the unsupported `custom` value. |
| Install Command | `true` | Successful no-op; installs nothing. |
| Build Command | `true` | Successful no-op; all HTML is already present. |
| Output Path | `site` | Hosts only the public directory, never the repo root or inbox. |
| Preserve Output | Off | Do not restore previous output; tracked source is authoritative so obsolete pages cannot survive in cache. |
| Include .git | Off | No Git metadata needed in the build. |

All keys and allowed values: [Initial Site settings](https://cloudcannon.com/documentation/developer-articles/configure-your-initial-site-settings/) (updated 6 Aug 2026, checked 24 Dec 2026). Hosting versus headless: [Introduction to Building](https://cloudcannon.com/documentation/developer-articles/introduction-to-building/) (5 Nov 2026). Cache rationale: [Configure caching between builds](https://cloudcannon.com/documentation/developer-articles/configure-caching-between-builds/) (26 Nov 2026). Initial settings are applied on new site creation, not retroactively to existing sites.

## Dashboard checklist — do not execute during this draft job

1. **Owner approval/sign-in:** sign into the existing organization. Do not create another account.
2. Check its plan, existing site list, custom-domain allocation, bandwidth and overages. **Stop if any new charge, trial, upgrade or paid add-on is possible.** See [pricing](https://cloudcannon.com/pricing/) (checked 24 Dec 2026).
3. **Owner approval:** any new GitHub access grant must be separately approved and limited to the intended repository.
4. **Owner approval:** only then use Sites → Create a Site, GitHub source; reuse a matching existing review site instead of creating a duplicate.
5. Choose the existing `tdot/q1693-static-library` branch (draft PR #2), not main. Confirm the reviewed revision. No publish branch, automatic PR workflow or deploy preview automation. [Branch connection](https://cloudcannon.com/documentation/developer-articles/how-do-sites-connect-to-git-branches/) (10 Dec 2026).
6. Confirm Hosted mode, Custom SSG and all settings above in Site Settings → Build configuration. The pipeline must complete despite the no-op commands. Do not save changes to content in the dashboard.
7. Inspect the successful build result and the actual testing domain; default addresses end in `.cloudvent.net`. A testing domain is not necessarily private. [Testing domain](https://cloudcannon.com/documentation/user-articles/what-is-a-testing-domain/) (24 Jun 2026).
8. Verify the five pages, menu/footer, topic links and static assets at desktop/mobile, signed out. Confirm only `site/` is served, including no inbox, configuration or source docs; do not remove noindex until release approval.
9. **Owner approval:** only after independent visual/hosted acceptance and zero extra cost, consider attaching the requested subdomain through Site Settings → Custom Domain. Check existing occupancy and redirects first; do not replace anything. Preserve current DNS provider and mode. [Add custom domain](https://cloudcannon.com/documentation/developer-articles/add-a-custom-domain-to-your-site/) (12 Nov 2026).
10. **Owner approval:** if a DNS edit is genuinely needed, show the exact requested record and current record before any change. Do not change nameservers, wildcard or unrelated records. [Subdomain settings](https://cloudcannon.com/documentation/developer-articles/configure-a-subdomains-hosting-https-and-dns/) (17 Dec 2026).
11. Wait for automatic HTTPS and verify the signed-out site. [Automatic SSL](https://cloudcannon.com/documentation/developer-articles/add-an-auto-generated-ssl-certificate/) (17 Nov 2026). The certificate is usually issued in minutes after DNS recognition; this is not a guarantee.
12. Leave the production website menu, main branch, and independent approval gates unchanged.

Local checks are not CloudCannon build evidence. Hosted setup, permissions, cost, DNS and visual acceptance remain unverified until expressly authorized.
