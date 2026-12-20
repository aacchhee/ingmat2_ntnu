"""Fast checks of course selection, navigation and module overrides."""
from pathlib import Path
import re
import shutil
import subprocess
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
from urllib.parse import urljoin

import overview
from chapters import GUIDE, chapter_folder
from fences import blocks
from overview import module, tables

import build_courses as courses


class Courses(unittest.TestCase):
    def test_shared_preview_redirect_and_link_open_the_catalogue(self):
        html = Path(__file__).with_name("shared-preview.html").read_text()
        shared = "/ingmat2_ntnu/previews/ctm-assessment/?v=older"
        for pattern in (r'http-equiv="refresh" content="0; url=([^"]+)"', r'<a href="([^"]+)"'):
            target = re.search(pattern, html)
            self.assertIsNotNone(target)
            self.assertEqual(urljoin(shared, target[1]), "/ingmat2_ntnu/")

    def test_catalogue_and_saved_work_are_separate_for_development(self):
        codes = sorted(p.stem for p in courses.COURSES.glob("*.yml"))
        self.assertEqual(len(codes), 12)
        with TemporaryDirectory() as folder, patch.object(courses, "SITE", Path(folder)):
            for preview in (True, False):
                courses.catalogue(codes, preview)
                path = courses.SITE / "index.html"
                html = path.read_text()
                self.assertEqual("Forhåndsvisning" in html, preview)
                self.assertEqual("noindex" in html, preview)
                self.assertEqual(courses.Links(path).urls, {f"{code}/" for code in codes})
                with self.assertRaisesRegex(ValueError, "publication settings"):
                    courses.check_publication(path, not preview)
        for code in codes:
            self.assertEqual(courses.storage_key(code, False), f"ingmat2-{code}")
            self.assertNotEqual(courses.storage_key(code, True), courses.storage_key(code, False))

    def test_storage_labels_are_scoped_to_a_course_page(self):
        cell = {"id": "shared", "component": "pyodide-interaktiv", "save": True}
        task = dict(cell, component="py-exercise")
        for code in ("imaa2012", "imat2012"):
            manifest = {"course": f"ingmat2-{code}", "exercises": [cell]}
            courses.check_storage(code, "python", manifest)
            courses.check_storage(code, "fit", manifest)
        manifest["exercises"] = [cell, task]
        with self.assertRaisesRegex(ValueError, "imat2012/fit: repeated labels .*shared"):
            courses.check_storage("imat2012", "fit", manifest)
        manifest["exercises"] = [dict(task, save=False)]
        with self.assertRaisesRegex(ValueError, "saving disabled"):
            courses.check_storage("imat2012", "fit", manifest)
        with self.assertRaisesRegex(ValueError, "wrong course key"):
            courses.check_storage("imag2012", "fit", manifest)

    def test_notebook_functions_survive_rerunning_examples(self):
        exercises = [{"starter": "def ny(x):\n    pass"}]
        courses.check_notebook_names("rod", [{"code": "def f():\n    ny = 1"}], exercises)
        with self.assertRaisesRegex(ValueError, "overwrites exercise function ny"):
            courses.check_notebook_names("rod", [{"code": "for i in range(3):\n    ny = i"}], exercises)
        with self.assertRaisesRegex(ValueError, "repeated exercise function"):
            courses.check_notebook_names("rod", [], exercises * 2)

    def test_only_courses_with_drafts_explain_the_marker(self):
        for code in ("imag2012", "imaa2022", "imat2022", "imag2023"):
            modules, _ = courses.plan(code)
            self.assertEqual("Prøveinnhold" in courses.homepage(code, modules), code == "imag2023")

    def test_catalogue_and_sidebar_mark_draft_modules(self):
        self.assertEqual(courses.menu_title({"title": "Optimering", "draft": True}), "Optimering (prøveinnhold)")
        self.assertEqual(courses.menu_title({"title": "Optimering"}), "Optimering")
        codes = sorted(p.stem for p in courses.COURSES.glob("*.yml"))
        with TemporaryDirectory() as folder, patch.object(courses, "SITE", Path(folder)):
            courses.catalogue(codes)
            html = (courses.SITE / "index.html").read_text()
        for code in codes:
            label = re.search(rf"{code.upper()}</strong><span>([^<]+)</span>", html)[1]
            drafts = any(m.get("draft") for m in courses.plan(code)[0])
            self.assertEqual("(prøveinnhold)" in label, drafts, code)

    def test_one_markdown_file_per_tab(self):
        # Only the introduction, tab titles and chapter links live in the QMD.
        root = courses.ROOT
        seen = set()
        for source in [GUIDE, *overview.MODULES.rglob("*.qmd")]:
            with self.subTest(chapter=source.relative_to(root)):
                folder = chapter_folder(source)
                self.assertEqual(folder.name, source.stem.split("-", 1)[1])
                panel = source.read_text().split("::: {.panel-tabset}", 1)[1].split("\n:::", 1)[0]
                before, *parts = re.split(r"^## (.+)\n", panel, flags=re.M)
                self.assertFalse(before.strip())
                self.assertTrue(parts)
                titles, tabs = parts[::2], parts[1::2]
                chapter = int(folder.name.split("-", 1)[0])
                for number, (title, tab) in enumerate(zip(titles, tabs), 1):
                    if source != GUIDE:
                        self.assertTrue(title.startswith(f"{chapter}.{number} "), title)
                    ref = re.fullmatch(r"\{\{< include /(_includes/[\w/-]+\.md) >\}\}", tab.strip())
                    self.assertIsNotNone(ref, tab[:120])
                    path = root / ref[1]
                    self.assertRegex(path.name, rf"^{number:02d}-[a-z][a-z0-9-]*\.md$")
                    self.assertEqual(path.parent, folder)
                    self.assertNotIn(path, seen)
                    content = path.read_text()
                    self.assertTrue(content.strip(), path)
                    if source != GUIDE and number == len(tabs):
                        self.assertEqual(path.name, f"{number:02d}-basic-python.md")
                        self.assertTrue(blocks(content, "py-exercise"), path)
                    else:
                        self.assertFalse(blocks(content, "py-exercise"), path)
                    seen.add(path)
                    for asset in re.findall(r"/(_includes/[\w/-]+\.(?:svg|html|webp))\b", content):
                        self.assertEqual((root / asset).parent, folder)
                        self.assertTrue((root / asset).is_file(), asset)
                        seen.add(root / asset)
        includes = root / "_includes"
        site_files = {includes / "site" / name for name in
                      ("contributors.md", "overview.md", "navigation.html", "toolbar.html", "notebook.html")}
        files = {p for p in includes.rglob("*") if p.is_file() and p.suffix in (".md", ".html", ".svg", ".webp")}
        self.assertEqual(files - site_files, seen)

    def test_reference_pages_use_the_same_chapters(self):
        for name in ("felles", "pde/at"):
            for path in module(name)["paths"].values():
                self.assertEqual(path.parent, overview.MODULES / name)
                reference = courses.ROOT / "pages" / path.name
                self.assertEqual(reference.read_text().strip(),
                                 "{{< include /" + path.relative_to(courses.ROOT).as_posix() + " >}}")

    def test_lesson_sources_keep_figures_in_separate_files(self):
        # Leave comparisons in equations alone, e.g. 0<a<b.
        inline = re.compile(
            r"\{=html\}|^\s*(?:`{3,}|~{3,})\s*\{?(?:jsxgraph|javascript|js|ojs)\b"
            r"|</?[a-z][\w-]*(?:\s+[^<>]*)?/?>|<!--|\bJXG\.",
            re.IGNORECASE | re.MULTILINE,
        )
        root = courses.ROOT
        sources = [*root.glob("*.qmd"), *root.glob("pages/*.qmd"),
                   *root.glob("modules/**/*.qmd"), *root.glob("_includes/**/*.md")]
        for path in sources:
            with self.subTest(path=path.relative_to(root)):
                self.assertNotRegex(path.read_text(), inline)
        self.assertNotRegex(courses.homepage("imag2023", courses.plan("imag2023")[0]), inline)

    @unittest.skipUnless(shutil.which("node"), "The diagram checks use Node.js")
    def test_figure_models(self):
        version = subprocess.check_output(["node", "-p", "process.versions.node"], text=True)
        if tuple(map(int, version.strip().split(".")[:2])) < (22, 12):
            self.skipTest("Use Node 22.12 or later to import the browser modules")
        subprocess.run(["node", Path(__file__).with_name("test-figures.mjs")], check=True)

    def test_programmes(self):
        choices = {"2012": ("laplace", "fourier"), "2022": ("pde", "fourier"),
                   "2023": ("pde", "optimisation"), "2024": ("pde", "discrete")}
        for campus in "atg":
            for year, pair in choices.items():
                code = "ima" + campus + year
                with self.subTest(course=code):
                    mods, pages = courses.plan(code)
                    self.assertEqual([m["key"] for m in mods], ["felles", *pair])
                    for m in mods[1:]:
                        variant = "at" if campus != "g" else "g"
                        if code == "imag2024" and m["key"] == "pde":
                            variant = "g2024"
                        if m["key"] == "fourier":
                            self.assertEqual(m["name"], "fourier")
                            self.assertFalse(m.get("draft"))
                            self.assertEqual(m["chapters"], [
                                "series", "modes", "spectrum", "convolution", "fft"])
                            for path in m["paths"].values():
                                self.assertEqual(path.parent, overview.MODULES / "fourier")
                        else:
                            self.assertEqual(m["name"], f'{m["key"]}/{variant}')
                    self.assertEqual(pages[0], courses.ROOT / "pages/guide-00-python.qmd")
                    counts = {"fourier": 5, "pde/at": 8, "pde/g2024": 6, "laplace/g": 6, "optimisation/g": 7}
                    self.assertEqual(len(pages), 1 + sum(counts.get(m["name"], 4) for m in mods))
                    if campus == "g" and "laplace" in pair:
                        self.assertFalse(mods[1].get("draft"))
                        self.assertEqual(mods[1]["chapters"], [
                            "transform", "rules", "inverse", "impulse", "response", "filters"])
                    if code == "imag2023":
                        self.assertFalse(mods[-1].get("draft"))
                        self.assertEqual(mods[-1]["chapters"], [
                            "search", "descent", "fit", "models", "constraints", "linear", "dual"])
                    if code == "imag2024":
                        self.assertEqual(mods[1]["chapters"], [
                            "readings", "grid", "plate", "rod", "flow", "string"])
                        for path in mods[1]["paths"].values():
                            self.assertEqual(path.parent, overview.MODULES / "pde/g2024")
                    self.assertEqual(mods[0]["chapters"], ["surfaces", "partials", "extrema", "taylor"])
                    expected = [f"{m['key']}-{i:02d}-{slug}.qmd"
                                for m in mods for i, slug in enumerate(m["chapters"], 1)]
                    self.assertEqual([p.name for p in pages[1:]], expected)
                    self.assertEqual(re.findall(r"\(pages/([\w-]+\.qmd)\)", tables(mods)), expected)
                    self.assertEqual(tables(mods).count("| Nr."), 3)

    def test_overview_uses_local_description(self):
        m = module("pde/g2024")
        m["overview"]["grid"]["question"] = "Et nytt spørsmål?"
        self.assertIn("Et nytt spørsmål?", tables([m]))
        self.assertNotIn("Et nytt spørsmål?", tables([module("pde/at")]))

    def test_missing_description_and_circular_module(self):
        with TemporaryDirectory() as folder, patch.object(overview, "MODULES", Path(folder)):
            d = Path(folder) / "sample"
            d.mkdir()
            p = d / "module.yml"
            p.write_text("title: Test\nchapters: [intro]\noverview: {intro: {question: Test}}")
            with self.assertRaisesRegex(ValueError, "missing summary"):
                module("sample")
            p.write_text("extends: sample")
            with self.assertRaisesRegex(ValueError, "circular"):
                module("sample")


if __name__ == "__main__":
    unittest.main()
