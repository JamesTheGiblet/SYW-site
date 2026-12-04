"""Gate for the SYW website. Every check must pass before a commit or a publish.

Fail closed (P4): a check that can't run counts as a failure, never a skip.
Usage: python check.py [--syw-repo ../SYW]
       python check.py --live     (after a publish: is what's live what was checked?)
"""

import argparse
import hashlib
import re
import subprocess
import sys
import tempfile
import time
import urllib.request
from pathlib import Path

import build

ROOT = Path(__file__).resolve().parent
LIVE_URL = "https://jamesthegiblet.github.io/SYW-site/"
GATED_WORKFLOW = "pages.yml"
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


def deploying_workflows(workflows_dir):
    """Workflows other than the gated one that could publish to Pages (SYW Stage 1, fault 11)."""
    signs = re.compile(r"deploy-pages|upload-pages-artifact|pages:\s*write|jekyll-build-pages|gh-pages", re.I)
    return sorted(f.name for f in Path(workflows_dir).glob("*.y*ml")
                  if f.name != GATED_WORKFLOW and signs.search(f.read_text(encoding="utf-8")))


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

    def one_publisher():
        wf = ROOT / ".github" / "workflows"
        if not (wf / GATED_WORKFLOW).is_file():
            raise FileNotFoundError(f"{GATED_WORKFLOW} missing")
        others = deploying_workflows(wf)
        check("only the gated workflow can publish", not others, ", ".join(others))
    guarded("only the gated workflow can publish", one_publisher)

    def tests():
        r = subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "tests", "-q"],
                           cwd=ROOT, capture_output=True, text=True)
        last = (r.stderr.strip().splitlines() or ["no output"])[-1]
        check("unit tests", r.returncode == 0, last)
    guarded("unit tests", tests)


def live(url, tries=5, wait=30):
    """Fetch the live page and compare it with a fresh checked build (SYW Stage 4)."""
    def compare():
        with tempfile.TemporaryDirectory() as out:
            build.build(out)
            want = hashlib.sha256((Path(out) / "index.html").read_bytes()).hexdigest()
        got = None
        for attempt in range(tries):  # Pages can serve the old copy for a short while
            req = urllib.request.Request(url, headers={"Cache-Control": "no-cache"})
            with urllib.request.urlopen(req, timeout=30) as r:
                got = hashlib.sha256(r.read()).hexdigest()
            if got == want or attempt == tries - 1:
                break
            time.sleep(wait)
        check("live page matches the checked build", got == want, f"live {got[:12]} / built {want[:12]}")
    guarded("live page matches the checked build", compare)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--syw-repo", default=str(ROOT.parent / "SYW"))
    parser.add_argument("--live", nargs="?", const=LIVE_URL, metavar="URL",
                        help="check the published page instead of running the gate")
    args = parser.parse_args(argv)
    if args.live:
        live(args.live)
    else:
        run(args.syw_repo)
    passed = sum(results)
    print(f"\n{passed}/{len(results)} checks passed")
    return 0 if results and all(results) else 1


if __name__ == "__main__":
    sys.exit(main())
