# Refresh the compiled website shell
Source: `rjkashyap/frontier-nations-website` main commit `9524e7a7f6c932405f4dac6c678e3caa01190ca0`, Astro 7.4.2, compiled /get-involved/training/ on 25 December 2026 (NZDT). [Astro build reference](https://docs.astro.build/en/reference/cli-reference/#astro-build) and [static output](https://docs.astro.build/en/reference/configuration-reference/#output), checked 25 December 2026.

In a separate authorized checkout of the website, select the approved exact main commit, install locked dependencies, and generate static files locally. Never deploy or set real provider keys; a dummy public marker makes the footer layout available for conversion.
```sh
npm ci --ignore-scripts --no-audit --no-fund
env -i PATH="$PATH" HOME="$HOME" ASTRO_TELEMETRY_DISABLED=1 PUBLIC_FN_ARTICLE_SUBSCRIBE_ENABLED=true PUBLIC_FN_ARTICLE_TURNSTILE_SITE_KEY=fictional-build-only ./node_modules/.bin/astro build
# In this library checkout:
python3 scripts/refresh-shell.py /path/to/website/dist
```
Review the new exact source commit, compiled CSS and public shell assets, any changed navigation/footer paths, each library body, and the browser view before committing the refreshed shell to a draft. Record the new main SHA here. The refresh script deliberately fails if the compiled markup or CSS family changes unexpectedly.

The five HTML pages preserve their library body, title, description and noindex. Main-site links in the exact compiled navigation/footer are made absolute. The actual public logo, icons, two compiled stylesheets, scoped inline styles and navigation script are copied; font stack is system-ui/Segoe UI (no font files). The page-specific library CSS and footer link-only controls are the only new layout rules. The live signup form, challenge/provider scripts and CloudCannon editor scripts are not cloned; both controls link to the existing main-site signup without collecting data. No main-site content, hidden source data, real keys or provider code is transferred. The CloudCannon build remains no-op (`true`), serving only `site/`.
