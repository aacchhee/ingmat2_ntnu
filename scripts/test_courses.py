"""Fast checks of course selection, navigation and module overrides."""
from pathlib import Path
import re
import shutil
import subprocess
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import overview
from overview import module, tables

import build_courses as courses


class Courses(unittest.TestCase):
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
        choices = {"2012": ("fourier", "laplace"), "2022": ("pde", "laplace"),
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
                    self.assertEqual(pages["python"], courses.ROOT / "pages/python.qmd")
                    counts = {"fourier": 5, "pde/at": 8, "pde/g2024": 6, "laplace/g": 6, "optimisation/g": 7}
                    self.assertEqual(len(pages), 1 + sum(counts.get(m["name"], 4) for m in mods))
                    if campus == "g" and "laplace" in pair:
                        self.assertFalse(mods[-1].get("draft"))
                        self.assertEqual(mods[-1]["chapters"], [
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
                    for slug in ("surfaces", "partials", "extrema", "taylor"):
                        self.assertEqual(pages[slug], courses.ROOT / f"pages/{slug}.qmd")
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
