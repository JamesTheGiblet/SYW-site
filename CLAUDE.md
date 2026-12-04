# Working in the SYW-site repo

This repo publishes the SYW code of practice as a website. It is built with AI assistance under SYW section 8, *AI used to build*. This file is the AI's mandate.

## The AI may

- Edit `build.py`, `check.py`, `style.css`, `tests/` and `docs/`.
- Run `python check.py` and `python build.py`.
- Commit, only when James Gilbert asks for a commit.

## The AI must

- Run `python check.py` before every commit. Every check must pass. Never weaken a check to make it pass.
- Bump `VERSION` in `build.py` when the build changes, and add a `CHANGELOG.md` entry (Good / Bad / Ugly) for every change. Never edit an earlier entry.
- Change the site's content only by changing the pin in `site.json` and the vendored copy in `source/`, taken with `git show <commit>:SHOW_YOUR_WORKING.md` from the SYW repo. Never edit `source/` by hand.
- Keep the page free of scripts, trackers and external resources.
- Draft a build-session record for `ledger/` at the end of each session, and append it only after James Gilbert confirms it.

## The AI must never

- Push, publish, deploy, or add or change a git remote. James Gilbert pushes; pushing is what publishes.
- Approve or sign on James Gilbert's behalf.
- Commit anything in `.keys/` or any `*.pem`.
- Write "eliminates", "certified", or claim to trace AI reasoning.
- Use the section sign; write "section 7".
- Let git change line endings (`.gitattributes` has `* -text`).
