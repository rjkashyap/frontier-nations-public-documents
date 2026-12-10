# Public training library runbook

## Organisation

The organiser uses the filename and a bounded text sample. Markdown and text are read as text, DOCX uses its document XML, and PDF uses text extraction when pdftotext is available. Image-only and unreadable files fall back to the filename. General training is the fallback section. The 25 MB limit bounds files processed by automation. Oversized or unsupported files remain in inbox for manual follow-up. Keep inbox originals. Review classification, public clearance and duplicate proposals before merging.

GitHub Actions needs the repository setting **Allow GitHub Actions to create and approve pull requests**. The workflow creates pull requests only. If the account restricts that setting, the owner can open a PR from the generated automation branch. The workflow runs on main inbox changes and can be dispatched manually.

## Build and deployment

In a fresh checkout run `sh scripts/build.sh` and preview `dist/` with a static server. The build copies the static index, topic pages, assets and category folders. Netlify receives the ZIP by API from main. The upload includes the static response headers and excludes inbox and Git metadata.

Before provisioning, check team ownership, whether the public site already exists, and free capacity. Raj or the approved Netlify owner creates `frontiernations-public` with public production access and sets the repository variable `NETLIFY_SITE_ID`. Raj provisions `NETLIFY_AUTH_TOKEN` via the approved Doppler route. Proposed Doppler home, pending existing-config and access check: `fn-public-publishing/prd_public-documents`, name `NETLIFY_AUTH_TOKEN`. Confirm a supported transfer into the Actions secret before enabling deploys. Dispatch Deploy public training library after setup. Verify the returned deploy becomes ready, then check origin headers, home and each topic URL signed out.

Rollback from Netlify to an approved prior deploy with Raj's approval. Keep the private sibling site and its credentials separate.
