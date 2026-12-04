# Roadmap

Plans, not promises. When something ships or is dropped, record it in the [changelog](../CHANGELOG.md) and update this page.

## Now

- First version: the full code of practice on one page, published to GitHub Pages

## Next

- A short landing section: what SYW is, the core principle, the five stages, the four classes
- The induction card and templates as pages
- Re-pin to the stable SYW version once it's settled

## Later

- Evidence pages: the ledger, inspection reports and worked example, so the site shows SYW's working as well as describing it
- A printable PDF built from the same source
- Own domain

## Dropped

| Item | Date | Why |
|---|---|---|
| — | — | — |

## Done

| Item | Date |
|---|---|
| `check.py` fails if any workflow other than `pages.yml` can deploy to Pages | 2026-12-04 |
| `check.py --live`: fetch the live page and compare its hash with the checked build | 2026-12-04 |
| The publish workflow runs `check.py --live` after each deploy (approved by James Gilbert) | 2026-12-04 |
