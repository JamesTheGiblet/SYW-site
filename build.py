"""Build the SYW website from the pinned code of practice.

Reads site.json, refuses to build unless the vendored source matches its pinned
sha256 (fail closed), and writes a static site with no scripts and no external
resources. The output is byte-for-byte reproducible: no timestamps.
"""

import argparse
import hashlib
import html
import json
import re
import sys
from pathlib import Path

import markdown

VERSION = "syw-site-build/0.1.0"
ROOT = Path(__file__).resolve().parent


class BuildError(RuntimeError):
    pass


def load_pin(root=ROOT):
    return json.loads((root / "site.json").read_text(encoding="utf-8"))


def read_pinned_source(pin, root=ROOT):
    path = root / pin["source"]["local"]
    try:
        data = path.read_bytes()
    except OSError as exc:
        raise BuildError(f"Cannot read pinned source {path}: {exc}") from exc
    digest = hashlib.sha256(data).hexdigest()
    if digest != pin["source"]["sha256"]:
        raise BuildError(f"Source hash {digest} does not match pin {pin['source']['sha256']}")
    return data.decode("utf-8"), digest


def spec_version(text):
    match = re.search(r"^\| \*\*Version\*\* \| (.+?) \|$", text, re.M)
    if not match:
        raise BuildError("No version row found in the spec header")
    return match.group(1).strip()


def repo_url(pin, target):
    """Turn a link to another file in the SYW repo into a link at the pinned commit."""
    path, _, anchor = target.partition("#")
    kind = "tree" if path.endswith("/") else "blob"
    url = f"{pin['syw_repo']}/{kind}/{pin['commit']}/{path.rstrip('/')}"
    return url + (f"#{anchor}" if anchor else "")


def render_body(text, pin):
    text = text.replace("- [ ] ", "- ☐ ")
    body = markdown.markdown(text, extensions=["tables", "toc", "sane_lists", "fenced_code"],
                             output_format="html")

    def fix(match):
        target = html.unescape(match.group(1))
        if target.startswith(("#", "http://", "https://", "mailto:")):
            return match.group(0)
        return f'href="{html.escape(repo_url(pin, target), quote=True)}"'

    return re.sub(r'href="([^"]*)"', fix, body)


PAGE = """<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Show Your Working (SYW): a code of practice for the safe use of AI</title>
<meta name="description" content="Show Your Working (SYW) is a code of practice for the safe use of AI: contain, test, record, verify, decide.">
<link rel="stylesheet" href="style.css">
</head>
<body>
<header class="provenance">
<p><strong>Show Your Working</strong> · v{version}</p>
<p>Built from <a href="{commit_url}">{repo_name} @ <code>{short}</code></a> · source sha256 <code>{digest_short}</code> · {builder}</p>
</header>
<main>
{body}
</main>
<footer class="provenance">
<p>This page is generated from the pinned source above and checked before every publish. To verify it, compare the source sha256 with <code>{path}</code> at that commit.</p>
<p>Method and docs: CC BY 4.0. Show Your Working by James Gilbert, Giblets Forge.</p>
</footer>
</body>
</html>
"""


def build(out, root=ROOT):
    pin = load_pin(root)
    text, digest = read_pinned_source(pin, root)
    body = render_body(text, pin)
    page = PAGE.format(
        version=html.escape(spec_version(text)),
        commit_url=html.escape(f"{pin['syw_repo']}/tree/{pin['commit']}", quote=True),
        repo_name=html.escape(pin["syw_repo"].rstrip("/").rsplit("/", 2)[-2] + "/" + pin["syw_repo"].rstrip("/").rsplit("/", 1)[-1]),
        short=pin["commit"][:7],
        digest_short=f"{digest[:8]}…{digest[-4:]}",
        builder=VERSION,
        path=html.escape(pin["source"]["path"]),
        body=body,
    )
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    (out / "index.html").write_bytes(page.encode("utf-8"))
    (out / "style.css").write_bytes((root / "style.css").read_bytes())
    (out / ".nojekyll").write_bytes(b"")
    return out


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", default="_site", type=Path)
    args = parser.parse_args(argv)
    try:
        out = build(args.out)
    except BuildError as exc:
        print(f"BUILD REFUSED: {exc}")
        return 1
    print(f"Built {out / 'index.html'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
