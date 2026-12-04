"""Gate for the SYW website. Every check must pass before a commit or a publish.

Fail closed (P4): a check that can't run counts as a failure, never a skip.
Usage: python check.py [--syw-repo ../SYW]
"""

import argparse
import hashlib
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import build

ROOT = Path(__file__).resolve().parent
results = []


def check(name, ok, detail=""):
    results.append(ok)
    print(f"{'PASS' if ok else 'FAIL'}  {name:<52} {detail}")


def guarded(name, fn):
    try:
        fn()
    except Exception as exc:  # fail closed, never skip
        check(name, False, f"could not run: {exc}")


def ids_and_anchors(page):
    ids = set(re.findall(r'\sid="([^"]+)"', page))
    anchors = set(re.findall(r'href="#([^"]+)"', page))
    return ids, anchors


def external_resources(page):
    """Anything the page would load from elsewhere: scripts, frames, remote styles or images."""
    found = re.findall(r"<(?:script|iframe|object|embed)\b", page, re.I)
    found += re.findall(r'\b(?:src|srcset)="(?!data:)[^"]*"', page, re.I)
    found += re.findall(r'<link\b[^>]*href="https?://[^"]*"', page, re.I)
    found += re.findall(r"@import|url\(\s*['\"]?https?:", page, re.I)
    return found


def pinned_paths(page, pin):
    prefix = re.escape(pin["syw_repo"]) + r"/(?:blob|tree)/" + pin["commit"] + r"/([^\"#]*)"
    return sorted(set(re.findall(prefix, page)))


def run(syw_repo):
    pin = build.load_pin()
    text, digest = None, None

    def source():
        nonlocal text, digest
        text, digest = build.read_pinned_source(pin)
        check("vendored source matches pinned sha256", True, digest[:12])
    guarded("vendored source matches pinned sha256", source)

    def upstream():
        data = subprocess.run(["git", "-C", str(syw_repo), "show", f"{pin['commit']}:{pin['source']['path']}"],
                              capture_output=True, check=True).stdout
        got = hashlib.sha256(data).hexdigest()
        check("pinned commit in SYW repo holds the same source", got == pin["source"]["sha256"], got[:12])
    guarded("pinned commit in SYW repo holds the same source", upstream)

    with tempfile.TemporaryDirectory() as a, tempfile.TemporaryDirectory() as b:
        def reproducible():
            build.build(a)
            build.build(b)
            same = all((Path(a) / f).read_bytes() == (Path(b) / f).read_bytes()
                       for f in ("index.html", "style.css", ".nojekyll"))
            check("build is reproducible (two builds identical)", same)
        guarded("build is reproducible (two builds identical)", reproducible)

        def page_checks():
            page = (Path(a) / "index.html").read_text(encoding="utf-8")
            ids, anchors = ids_and_anchors(page)
            missing = sorted(anchors - ids)
            check("every in-page link has a target", not missing, ", ".join(missing[:5]))
            h2_src = len(re.findall(r"^## ", text, re.M))
            h2_out = len(re.findall(r"<h2\b", page))
            check("every spec section is on the page", h2_src == h2_out, f"{h2_out}/{h2_src} sections")
            check("page shows the spec version", f"v{build.spec_version(text)}" in page, build.spec_version(text))
            check("page shows the pinned commit", pin["commit"] in page and digest[:8] in page)
            ext = external_resources(page) + external_resources((Path(a) / "style.css").read_text(encoding="utf-8"))
            check("no scripts or external resources", not ext, "; ".join(ext[:3]))
            bad = []
            for path in pinned_paths(page, pin):
                r = subprocess.run(["git", "-C", str(syw_repo), "cat-file", "-e", f"{pin['commit']}:{path}"],
                                   capture_output=True)
                if r.returncode:
                    bad.append(path)
            check("links into SYW repo exist at the pinned commit", not bad, ", ".join(bad[:5]))
        guarded("page checks", page_checks)

    def tests():
        r = subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "tests", "-q"],
                           cwd=ROOT, capture_output=True, text=True)
        last = (r.stderr.strip().splitlines() or ["no output"])[-1]
        check("unit tests", r.returncode == 0, last)
    guarded("unit tests", tests)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--syw-repo", default=str(ROOT.parent / "SYW"))
    args = parser.parse_args(argv)
    run(args.syw_repo)
    passed = sum(results)
    print(f"\n{passed}/{len(results)} checks passed")
    return 0 if results and all(results) else 1


if __name__ == "__main__":
    sys.exit(main())
