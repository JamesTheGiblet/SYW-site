# Show Your Working

## Framework

This project follows the Project Assurance Framework and applies the SYW code of practice:

| | |
|---|---|
| **SYW version** | 1.1.2 (draft) |
| **Pinned to** | github.com/JamesTheGiblet/SYW at commit `bccdff3584156ddbfd30301c3cd14ee00afe3d48` |
| **Accountable person** | James Gilbert |
| **Last reviewed** | 2026-12-04 |

If SYW changes, this project keeps to the pinned version until this file is updated and the change is recorded in the [changelog](../CHANGELOG.md). The same commit is the site's content pin in `site.json`.

## AI use

### AI used to build it

One record per session (SYW section 8, *AI used to build*).

| Session | Purpose | Provider / model | Instructions | Class | Commits | Approved by | Record |
|---|---|---|---|---|---|---|---|
| 2026-12-04 | First version of the site | anthropic / claude-opus-5-5 (Claude Code) | `CLAUDE.md` (hash in the record) | C1 | `ff0d95b`, `f72e459` | James Gilbert | [ledger](../ledger/README.md) row 1 |

- **Checks that must pass before merge:** `python check.py --syw-repo ../SYW`, and again in the publish workflow.
- **What stops the AI merging or pushing its own work:** `CLAUDE.md` forbids it, and a local hook blocks pushes. Only a push by James Gilbert publishes.

Class: C1. A public page others may rely on, but it reproduces a pinned document and makes no decisions.

### AI used in the running system

None. The site is static and calls no AI.

## Controls and testing

See [testing.md](testing.md).

## Records and verification

- **Records kept in:** [ledger/](../ledger/README.md), written with the SYW repo's `syw_ledger` tool
- **How to verify them:** `python ../SYW/tools/syw_verify/verify.py --ledger ledger/syw-site-ledger.jsonl --trusted-key-hex <key in ledger/ledger-public-key.txt> --checkpoint <ledger/CHECKPOINT>`
- **Personal data:** none

## Decisions

| Who authorises | Separation | Competence, time and information |
|---|---|---|
| James Gilbert | none (one person holds every role) | Stated in each session record |

## Conformance

This project conforms to SYW 1.1.2, with the limits below. Re-pinned from 1.1.0 on 2026-12-04; work before that was done under 1.1.0. Each build session is gated, recorded in the ledger and approved by James Gilbert; the AI cannot push or publish.

Conformance is self-declared. It is not certification.

## Known limits

- One person holds every role, so separation is `none`.
- The ledger uses a demo key, not a verified identity.
- SYW 1.1.2 requires checking that only the gated path can publish (Stage 1) and that what's live is what was checked (Stage 4). Both are done by hand for now, not by `check.py`.
- The check that what's live matches what was checked is manual (see [testing.md](testing.md#known-limits)).
- Commits made after the last ledger row aren't covered until the next session record.
