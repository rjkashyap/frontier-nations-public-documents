# frontier-nations-public-documents
Frontier Nations public training library.

This repository is public. Only material cleared for public training belongs here. Never place personal details, private letters, credentials or unreviewed documents in any folder or branch.

## Add a document
Put your public-ready file in `inbox/` for later manual organisation; once reviewed, copy it into the relevant `site/topics/` folder and add its link to that topic's HTML page.

## CloudCannon
Use a separate Hosted Mode site linked to the review branch; choose Custom static generator, no dependency installation or HTML generation. The static output is `site/` (only publish that folder); use `true` for both install and build commands, and disable Preserve Output so previous cached files cannot carry through. See [SETUP.md](SETUP.md) for the documented settings and approval gates. Confirm the actual build settings/output in CloudCannon before sharing a URL. No GitHub Actions, external publishing automation, or form handlers. The default testing address is for review; indexing stays disabled until release is authorised. Do not commit private information, even in `inbox/`.

Header, menu, logos, shared styles and footer are generated from the actual compiled main website shell. See [MAINTENANCE.md](MAINTENANCE.md) for its pinned source and local refresh command. The footer reproduces the live signup box and button as accessible links to the existing article signup. No editable field, form, email URL parameter, subscription API, tracking or email capture is implemented on this domain.
