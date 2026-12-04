# Reasoning

## Problem

SYW lives in a GitHub repo. That suits developers, but not the people SYW is meant for: authorisers, inspectors, H&S and assurance people. They need a plain, readable page they can link to. And a website about showing your working has to show its own.

## Assumptions

| ID | Assumption | If it's wrong |
|---|---|---|
| A1 | One page holding the full code of practice is enough for a first version | Readers get lost; split into pages (roadmap) |
| A2 | GitHub Pages is reliable enough to host it | Move hosting; the build output is plain static files |
| A3 | Readers will trust a page more if it shows what it was built from | Provenance header is noise; keep it anyway, it costs little |

## Alternatives considered

| Option | Why not chosen |
|---|---|
| Hand-written web pages | They drift from the spec, and nothing proves they match |
| A static-site generator (Jekyll, Hugo, MkDocs) | More moving parts and dependencies than one page needs |
| Serving the markdown from GitHub directly | Not readable for non-developers; no control over presentation |
| Committing the built HTML | Two copies of the truth; CI builds it from the pinned source instead |

## Design decisions

| ID | Date | Decision | Reason | Replaces |
|---|---|---|---|---|
| D1 | 2026-12-04 | Content is built from the SYW repo, pinned to a commit and a sha256 | The site can't silently drift from the spec, and a check can prove it | — |
| D2 | 2026-12-04 | Vendor a copy of the pinned source in `source/` | The build works without network access; the pin and the SYW repo both verify it | — |
| D3 | 2026-12-04 | No scripts, trackers or external resources | Privacy, and nothing on the page can change after it's checked | — |
| D4 | 2026-12-04 | Publish with a GitHub Actions workflow that re-runs the gate | Publishing only happens after the checks pass, and only because a person pushed | — |
| D5 | 2026-12-04 | First version is the full spec only | Chosen by James Gilbert; card, templates and evidence pages come later | — |
| D6 | 2026-12-04 | Python with one pinned dependency (`markdown`) | Same language as the SYW tools; small enough to review | — |

## Open questions

- Should the site have its own domain?
- When the card and evidence pages are added, should they also be pinned to the same commit?
