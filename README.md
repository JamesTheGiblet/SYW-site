# SYW website

The website for [Show Your Working](https://github.com/JamesTheGiblet/SYW) (SYW), a code of practice for the safe use of AI.

The site shows the full code of practice as one readable page. It is generated from a **pinned** version of the SYW repo, so it can't drift from the source. The page shows which commit it was built from, and the hash of the source it used.

## Scope

**Does:**
- Render `SHOW_YOUR_WORKING.md` from the SYW repo at the commit pinned in `site.json`
- Refuse to build if the source doesn't match its pinned hash
- Link to other SYW documents at the same pinned commit
- Publish to GitHub Pages, only after every check passes

**Doesn't:**
- Host the card, templates or evidence pages (see the [roadmap](docs/roadmap.md))
- Use scripts, cookies, analytics or anything loaded from elsewhere

## Status and limits

First version, live at **https://jamesthegiblet.github.io/SYW-site/**. It is the first real use of SYW v1.1.0 and of the Project Assurance Framework. Built with AI assistance (Claude); every session is recorded in [ledger/](ledger/README.md).

## Quick start

```text
python -m venv .venv
.venv/Scripts/python -m pip install -r requirements.txt     (Windows; use .venv/bin/python elsewhere)
.venv/Scripts/python check.py --syw-repo ../SYW             (must end "11/11 checks passed")
.venv/Scripts/python build.py --out _site                   (open _site/index.html)
```

`check.py` needs a local clone of the SYW repo that contains the pinned commit.

## Evidence

| Question | Where |
|---|---|
| Why does it exist? | [docs/reasoning.md](docs/reasoning.md) |
| How did it get here? | [CHANGELOG.md](CHANGELOG.md) · [docs/roadmap.md](docs/roadmap.md) |
| How do we know it works? | [docs/testing.md](docs/testing.md) |
| How can anyone check it? | [docs/SYW.md](docs/SYW.md) |

## Licence

Code: MIT. Content: the SYW code of practice, CC BY 4.0, by James Gilbert, Giblets Forge.
