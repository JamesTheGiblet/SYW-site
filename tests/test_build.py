"""Fault tests: each one breaks something on purpose and confirms it's caught."""

import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import build  # noqa: E402
import check  # noqa: E402


def copy_project(tmp):
    for name in ("site.json", "style.css"):
        shutil.copy(ROOT / name, tmp / name)
    (tmp / "source").mkdir()
    shutil.copy(ROOT / "source/SHOW_YOUR_WORKING.md", tmp / "source/SHOW_YOUR_WORKING.md")
    return tmp


class Faults(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        copy_project(self.tmp)
        self.pin = build.load_pin(self.tmp)

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def test_clean_build_works(self):
        build.build(self.tmp / "out", root=self.tmp)
        self.assertTrue((self.tmp / "out/index.html").exists())

    def test_tampered_source_refuses_to_build(self):
        src = self.tmp / "source/SHOW_YOUR_WORKING.md"
        src.write_bytes(src.read_bytes().replace(b"never \"eliminates\"", b"\"eliminates\""))
        with self.assertRaises(build.BuildError):
            build.build(self.tmp / "out", root=self.tmp)

    def test_missing_source_refuses_to_build(self):
        (self.tmp / "source/SHOW_YOUR_WORKING.md").unlink()
        with self.assertRaises(build.BuildError):
            build.build(self.tmp / "out", root=self.tmp)

    def test_wrong_pin_refuses_to_build(self):
        pin = json.loads((self.tmp / "site.json").read_text())
        pin["source"]["sha256"] = "0" * 64
        (self.tmp / "site.json").write_text(json.dumps(pin))
        with self.assertRaises(build.BuildError):
            build.build(self.tmp / "out", root=self.tmp)

    def test_broken_anchor_is_detected(self):
        ids, anchors = check.ids_and_anchors('<h2 id="a">A</h2><a href="#b">b</a>')
        self.assertEqual(anchors - ids, {"b"})

    def test_external_resources_are_detected(self):
        for bad in ('<script>x</script>', '<img src="https://x/y.png">',
                    '<link rel="stylesheet" href="https://x/y.css">', "body{background:url(https://x)}"):
            self.assertTrue(check.external_resources(bad), bad)
        self.assertFalse(check.external_resources('<link rel="stylesheet" href="style.css">'))

    def test_repo_links_point_at_pinned_commit(self):
        url = build.repo_url(self.pin, "templates/use-record.md#x")
        self.assertIn(f"/blob/{self.pin['commit']}/templates/use-record.md#x", url)
        self.assertIn(f"/tree/{self.pin['commit']}/templates", build.repo_url(self.pin, "templates/"))
        self.assertIn(f"/blob/{self.pin['commit']}/LICENSE", build.repo_url(self.pin, "LICENSE"))

    def test_second_publishing_workflow_is_detected(self):
        wf = self.tmp / "workflows"
        wf.mkdir()
        (wf / "pages.yml").write_text("permissions:\n  pages: write\n")
        self.assertEqual(check.deploying_workflows(wf), [])
        (wf / "jekyll-gh-pages.yml").write_text("steps:\n  - uses: actions/deploy-pages@v4\n")
        (wf / "lint.yml").write_text("steps:\n  - run: echo ok\n")
        self.assertEqual(check.deploying_workflows(wf), ["jekyll-gh-pages.yml"])

    def test_no_version_row_is_refused(self):
        with self.assertRaises(build.BuildError):
            build.spec_version("# no header table")


if __name__ == "__main__":
    unittest.main()
