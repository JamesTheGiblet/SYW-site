# Changelog

Forward only: entries are added, never edited or removed. A correction is a new entry that says what it corrects.

## v0.1.0, 2026-12-04: first version

### Good
- The full SYW code of practice (v1.1.0, SYW commit `f8047a1`) rendered as one static page, from a vendored copy checked against its pinned sha256.
- `check.py`: 10 checks, including a reproducible build, every section present, every anchor and SYW link resolving, and no scripts or external resources. It fails closed if it can't run.
- Fault tests for a tampered source, a wrong pin, a missing source, broken anchors and external resources. All caught.
- A GitHub Actions workflow that re-runs the gate against a fresh checkout of SYW at the pinned commit, and publishes only if it passes.
- Project Assurance Framework docs: README, reasoning, roadmap, testing and SYW.

### Bad
- Not published yet. The workflow hasn't run, and GitHub Pages still needs setting to "GitHub Actions" in the repo settings.
- Only the spec is on the site. The card, templates and evidence pages are on the roadmap.

### Ugly
- Built with AI assistance in a single session. Its record is drafted, but not yet in the ledger until James Gilbert confirms it.
