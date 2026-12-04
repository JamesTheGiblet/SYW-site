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

## v0.1.1, 2026-12-04: published

Follows up v0.1.0's Bad entry ("Not published yet"), which stays as written.

### Good
- Live at https://jamesthegiblet.github.io/SYW-site/. The gate passed in GitHub Actions as well as locally. The live page matches the checked build byte-for-byte (sha256 `bad33ac6…b528`).

### Bad
- Pages was first left on "Deploy from a branch", so GitHub's Jekyll builder published the README, unchecked, for about 10 minutes. Fixed by switching the source to GitHub Actions. The gate couldn't have caught it: it checks the build, not the Pages setting.

### Ugly
- Checking that what's live matches what was checked is manual for now. It's on the roadmap to automate.

## v0.1.2, 2026-12-04: first session recorded

Follows up v0.1.0's Ugly entry (record not yet in the ledger), which stays as written.

### Good
- Ledger row 1 records this session: commits `ff0d95b` and `f72e459`, `CLAUDE.md` as the mandate, the gate results, the output hash of the live page and the Jekyll incident. Approved by James Gilbert. The ledger verifies against its checkpoint.
- `docs/SYW.md` now declares conformance to SYW 1.1.0, with its limits.

### Bad
- This commit, which records the session, comes after the row and isn't listed in it. The next session record will cover it.

### Ugly
- Signed with a demo key, and separation is `none`.

## v0.1.3, 2026-12-04: follow-up session recorded

### Good
- Ledger row 2 records commit `df319ef` (row 1 and the conformance statement), approved by James Gilbert. The ledger verifies against its checkpoint.

### Bad
- This commit comes after row 2 and is covered by the next session record.

### Ugly
- Nothing new.

## v0.1.4, 2026-12-04: second publishing workflow removed

### Good
- Removed `.github/workflows/jekyll-gh-pages.yml`. Only the gated "Check and publish" workflow can now deploy.
- Merged GitHub's commit (`7cc16bf`) instead of rebasing, so the commits pinned in ledger rows 1 and 2 keep their hashes.

### Bad
- Second incident of the same kind. When the Pages source was switched to GitHub Actions, GitHub's Jekyll starter workflow was committed directly on GitHub. It published the unchecked repo on every push, alongside the gated workflow. The live page was correct when checked (sha256 `bad33ac6…b528`), but only because the gated workflow ran last.

### Ugly
- Both incidents came from hosting settings outside the gate's view. Nothing yet checks automatically that only one workflow can deploy. It's on the roadmap.

## v0.1.5, 2026-12-04: re-pinned to SYW 1.1.2

### Good
- Content re-pinned from SYW `f8047a1` (spec 1.1.0) to `bccdff3` (spec 1.1.2), with the vendored source re-taken from that commit (sha256 `fe477f07…ce4`). The page now includes Stage 4's live-output check and Stage 1's only-gated-path rule, both found by this site.
- `docs/SYW.md` now declares conformance to 1.1.2.

### Bad
- Both new 1.1.2 requirements are met by hand on this site, not by `check.py` (see the roadmap).

### Ugly
- Earlier ledger rows were recorded under 1.1.0 and stay as they are.

## v0.1.6, 2026-12-04: re-pin session recorded

### Good
- Ledger row 3 covers commits `50b9693`, `7db2a57`, `3891bea` and `b403e6d`: row 2's own commit, the merge, the Jekyll workflow removal and the re-pin. It also notes `7cc16bf` as a commit not made by AI. The gate, the publish workflow, the live-page match (`6d9b4e5e…fbb1`) and the single-workflow review all passed. Approved by James Gilbert.

### Bad
- This commit comes after row 3 and is covered by the next session record.

### Ugly
- Nothing new.

## v0.1.7, 2026-12-04: both manual checks now in check.py

Follows up v0.1.4's Ugly entry and v0.1.1's Ugly entry, which stay as written.

### Good
- The gate has an 11th check: it fails if any workflow other than `pages.yml` can publish to Pages. Fault-tested by adding a Jekyll workflow; the gate failed 10/11.
- `check.py --live` builds the page, fetches the live one and compares their sha256. It passed against the live site (`6d9b4e5e�fbb1`). Fault-tested with the wrong page and a missing page, and both failed rather than skipping.
- New unit test: `test_second_publishing_workflow_is_detected`.

- The publish workflow has a new `verify-live` job that runs `check.py --live` after each deploy, so a mismatch fails the run. James Gilbert approved this change to the workflow, which is outside the AI's standing mandate.

### Bad
- The `verify-live` job hasn't run in GitHub yet; it will on the next push.
- The workflow check matches known Pages actions and permissions, not every possible way to deploy.

### Ugly
- The live check finds a bad page after it's live, but can't stop it going live.

## v0.1.8, 2026-12-04: automation session recorded

### Good
- Ledger row 4 covers commits `9ab10c1` (row 3's own commit) and `16872e7` (the two automated checks). The gate passed 11/11, and Actions run `47421079899` passed check-and-build, deploy and verify-live. The live page matched the checked build (`6d9b4e5e…fbb1`). The row notes that James Gilbert approved the workflow change, which was outside the AI's mandate. Approved by James Gilbert. The ledger verifies against its checkpoint.

### Bad
- This commit comes after row 4 and is covered by the next session record.
- GitHub warns that the actions used target Node 20, which is deprecated.

### Ugly
- Nothing new.

## v0.1.9, 2026-12-04: actions moved off Node 20

Follows up v0.1.8's Bad entry (Node 20 deprecation warning), which stays as written.

### Good
- The publish workflow now uses `checkout@v7`, `setup-python@v7`, `upload-pages-artifact@v5` and `deploy-pages@v5`, which run on Node 24. James Gilbert asked for this change to the workflow.
- `upload-pages-artifact` v4 and later leave out dotfiles. `include-hidden-files: true` keeps `.nojekyll` in the artifact, so the deployed files are the same as before.

### Bad
- Not yet run in GitHub. The next push runs it, and `verify-live` will show whether the live page still matches.

### Ugly
- The actions are still pinned to major versions, not exact commits.

## v0.1.10, 2026-12-04: Node update recorded

Follows up v0.1.9's Bad entry (not yet run in GitHub), which stays as written.

### Good
- The updated workflow ran: Actions run `47433240073` passed check-and-build, deploy and verify-live, and the live page is unchanged (`6d9b4e5e…fbb1`).
- Ledger row 5 records commits `a8ad5a7` (row 4's own commit) and `df81f44` (the Node update), approved by James Gilbert. It's the first row written by ledger 0.2.0, which checks the v1.0 record fields. The ledger verifies against its checkpoint.

### Bad
- This commit comes after row 5 and is covered by the next session record.

### Ugly
- Nothing new.
