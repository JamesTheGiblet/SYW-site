# Testing and verification

A skipped check is not a pass. For AI use, this is SYW stages 2 (Test) and 4 (Verify).

## How to run the checks

```text
.venv/Scripts/python check.py --syw-repo ../SYW
```

"All passed" ends with `11/11 checks passed`. The same command runs in GitHub Actions before every publish, against a fresh checkout of the SYW repo at the pinned commit.

After each publish, check that what's live is what was checked:

```text
.venv/Scripts/python check.py --live
```

It builds the page, fetches the live one, and compares their sha256. It retries for up to two minutes while Pages updates, and fails if the page can't be fetched.

## Claims and evidence

| Claim | How it's checked | Evidence | Last result |
|---|---|---|---|
| The page is built from the pinned spec | Vendored source sha256 matches `site.json` | `check.py` | pass, 2026-12-04 |
| The pin really is SYW at that commit | Source at the pinned commit in the SYW repo has the same sha256 | `check.py` | pass, 2026-12-04 |
| Nothing else changes the page | Two builds are byte-for-byte identical | `check.py` | pass, 2026-12-04 |
| No section is lost | Count of sections in the source equals the count on the page (18/18) | `check.py` | pass, 2026-12-04 |
| Every in-page link works | Every `#anchor` has a matching `id` | `check.py` | pass, 2026-12-04 |
| Links to other SYW documents work | Every linked path exists at the pinned commit | `check.py` | pass, 2026-12-04 |
| The page loads nothing from elsewhere | No scripts, frames, remote images, styles or imports | `check.py` | pass, 2026-12-04 |
| Readers can see what they're reading | Page shows the spec version, commit and source hash | `check.py` | pass, 2026-12-04 |
| What's live is what was checked | Live page sha256 equals the local checked build | `check.py --live`, run by the publish workflow after each deploy (and by hand) | pass, 2026-12-04 (`6d9b4e5e…fbb1`) |

## Controls

| Control | What it stops | Tested by |
|---|---|---|
| Hash check in `build.py` (fail closed) | Publishing an edited or wrong spec | `test_tampered_source_refuses_to_build`, `test_wrong_pin_refuses_to_build` |
| Missing source stops the build | Publishing an empty or partial page | `test_missing_source_refuses_to_build` |
| Gate in the publish workflow | Publishing anything that fails a check | The workflow runs `check.py` before building |
| Only one publishing workflow | A second workflow publishing unchecked content | `check.py`: fails if any workflow other than `pages.yml` uses the Pages deploy actions or `pages: write`; `test_second_publishing_workflow_is_detected` |
| The AI can't push (hook and `CLAUDE.md`) | AI publishing its own work | Push attempt blocked on 2026-12-04 (SYW ledger row 3) |

## Fault testing

| Fault | Caught? | Date |
|---|---|---|
| Spec text altered after pinning | yes (build refused) | 2026-12-04 |
| Pin set to a wrong hash | yes (build refused) | 2026-12-04 |
| Source file deleted | yes (build refused) | 2026-12-04 |
| Link to an anchor that doesn't exist | yes | 2026-12-04 |
| Script, remote image, remote stylesheet or CSS import added | yes | 2026-12-04 |
| Spec header with no version | yes (build refused) | 2026-12-04 |
| SYW repo missing when checking | yes (check fails, doesn't skip) | 2026-12-04 |
| A second Pages workflow added to `.github/workflows/` | yes (gate fails, 10/11) | 2026-12-04 |
| Live check pointed at a different file | yes (hash mismatch) | 2026-12-04 |
| Live check pointed at a page that doesn't exist | yes (fails, doesn't skip) | 2026-12-04 |

## Known limits

- The checks don't judge how the page looks. That's checked by a person, in a browser.
- On first publish, GitHub Pages was still set to deploy from the branch, so GitHub's own builder published the README, unchecked, for about 10 minutes. The gate can't see the Pages setting; only a check of the live page can. After the fix, the live page matched the checked build byte-for-byte (sha256 `bad33ac6…b528`), checked 2026-12-04.
- The GitHub Actions used are pinned to major versions, not exact commits.
- A second publishing workflow (GitHub's Jekyll starter, added through the Pages settings on 2026-12-04) could race the gated one, and whichever finished last would win. It was removed, and `check.py` now fails if another workflow looks able to deploy. It matches known Pages actions and permissions, so a workflow that deploys some other way could still get past it.
- The live check runs after the deploy, so it can only find a bad page after it's live, not stop it. The "Deploy from a branch" setting isn't in the repo, so the gate can't see it; only the live check would catch it.
