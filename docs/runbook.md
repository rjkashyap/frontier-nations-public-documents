# Public training library runbook

## Organisation

The organiser uses the filename and a bounded text sample. Markdown and text are read as text, DOCX uses its document XML, and PDF uses text extraction when pdftotext is available. Image-only and unreadable files fall back to the filename. General training is the fallback section. The 25 MB limit bounds files processed by automation. Oversized or unsupported files remain in inbox for manual follow-up. Keep inbox originals. Review classification, public clearance and duplicate proposals before merging.

GitHub Actions needs the repository setting **Allow GitHub Actions to create and approve pull requests**. The workflow creates pull requests only. If the account restricts that setting, the owner can open a PR from the generated automation branch. The workflow runs on main inbox changes and can be dispatched manually.

## Build and deployment

In a fresh checkout, run `sh scripts/build.sh` and preview `dist/` with a static server. The build copies the static index, topic pages, assets, headers and category folders. It excludes the inbox and Git metadata.

Once bootstrap PR #1 is merged, verify the Netlify team and available capacity, then look for an existing `frontiernations-public` project. Import `rjkashyap/frontier-nations-public-documents` from GitHub in the approved team, with `main` as the production branch. Read back the build command `sh scripts/build.sh` and publish directory `dist` from `netlify.toml`. Leave the repository root as the base directory. Set visitor access to Public. The Netlify GitHub integration builds pushes to main and requires no repository deployment secret.

Verify the production deploy identifies the expected main commit, then open the homepage and topic pages signed out and confirm there is no password or SSO prompt. Check the response headers and confirm the inbox is excluded. Record the live URL and verification in issue #143 and the Resource Ledger.

Rollback from Netlify to an approved prior deploy with Raj's approval. Keep the private sibling site and its credentials separate.
