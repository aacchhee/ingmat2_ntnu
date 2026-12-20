"""Fast checks of course selection, navigation, module overrides and the lesson sources."""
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
from fences import Unclosed, blocks, fenced
from overview import module, tables

import build_courses as courses


def prose(text, name):
    """The lines of a source with the inside of code blocks, inline code and maths blanked out.

    The opening line of a code block stays, so ```{ojs} or ```{=html} is still seen.
    """
    lines = text.splitlines()
    for start, end, _ in fenced(text, name):
        lines[start + 1:end] = [""] * (end - start - 1)
    blank = lambda match: re.sub(r"[^\n]", " ", match[0])
    return re.sub(r"\$\$.*?\$\$|`[^`\n]+`|\$[^$\n]+\$", blank, "\n".join(lines), flags=re.S).split("\n")


class Courses(unittest.TestCase):
    def test_shared_preview_redirect_and_link_open_the_catalogue(self):
        html = Path(__file__).with_name("shared-preview.html").read_text(encoding="utf-8")
        shared = "/ingmat2_ntnu/previews/ctm-assessment/?v=older"
        for pattern in (r'http-equiv="refresh" content="0; url=([^"]+)"', r'<a href="([^"]+)"'):
            target = re.search(pattern, html)
            self.assertIsNotNone(target)
            self.assertEqual(urljoin(shared, target[1]), "/ingmat2_ntnu/")

    def test_catalogue_and_saved_work_are_separate_for_development(self):
        codes = sorted(p.stem for p in courses.COURSES.glob("*.yml"))
        with TemporaryDirectory() as folder, patch.object(courses, "SITE", Path(folder)):
            for preview in (True, False):
                courses.catalogue(codes, preview)
                path = courses.SITE / "index.html"
                html = path.read_text(encoding="utf-8")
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
        # An exercise without a function, e.g. `n = 0` with `assert n == 4`, has no name to protect.
        courses.check_notebook_names("rod", [{"code": "n = 1"}], [{"starter": "n = 0"}, *exercises])

    def test_catalogue_and_sidebar_mark_draft_modules(self):
        self.assertEqual(courses.menu_title({"title": "Optimering", "draft": True}), "Optimering (prøveinnhold)")
        self.assertEqual(courses.menu_title({"title": "Optimering"}), "Optimering")
        codes = sorted(p.stem for p in courses.COURSES.glob("*.yml"))
        with TemporaryDirectory() as folder, patch.object(courses, "SITE", Path(folder)):
            courses.catalogue(codes)
            html = (courses.SITE / "index.html").read_text(encoding="utf-8")
        for code in codes:
            label = re.search(rf"{code.upper()}</strong><span>([^<]+)</span>", html)[1]
            drafts = any(m.get("draft") for m in courses.plan(code)[0])
            self.assertEqual("(prøveinnhold)" in label, drafts, code)

    def test_one_markdown_file_per_tab(self):
        # Only the introduction, tab titles and chapter links live in the chapter file.
        # File names and their numbers are free: 02b-ny.md is fine as long as the title number is right.
        root = courses.ROOT
        problems, seen = [], {}
        for source in [GUIDE, *sorted(overview.MODULES.rglob("*.qmd"))]:
            chapter = source.relative_to(root).as_posix()
            folder = chapter_folder(source)
            panel = source.read_text(encoding="utf-8").split("::: {.panel-tabset}", 1)[1].split("\n:::", 1)[0]
            before, *parts = re.split(r"^## (.+)\n", panel, flags=re.M)
            if before.strip() or not parts:
                problems.append(f"{chapter}: fanene skal stå rett etter ::: {{.panel-tabset}}, hver med en ## -tittel")
                continue
            titles, tabs = parts[::2], parts[1::2]
            number = int(folder.name.split("-", 1)[0])
            for position, (title, tab) in enumerate(zip(titles, tabs), 1):
                if source != GUIDE and not title.startswith(f"{number}.{position} "):
                    problems.append(f"{chapter}: fanetittelen «{title}» må begynne med «{number}.{position} »")
                ref = re.fullmatch(r"\{\{< include /(_includes/[\w/-]+\.md) >\}\}", tab.strip())
                if not ref:
                    problems.append(f"{chapter}: under «## {title}» skal det stå nøyaktig én linje "
                                    f"{{{{< include /_includes/.../fil.md >}}}}")
                    continue
                path = root / ref[1]
                if path.parent != folder:
                    problems.append(f"{chapter}: fanen «{title}» må ligge i {folder.relative_to(root).as_posix()}/")
                if path in seen:
                    problems.append(f"{chapter}: {ref[1]} er allerede fanen «{seen[path]}». Lag en egen fil for hver fane")
                seen[path] = f"{title}» i «{chapter}"
                if not path.is_file() or not path.read_text(encoding="utf-8").strip():
                    problems.append(f"{chapter}: {ref[1]} finnes ikke eller er tom")
                    continue
                content = path.read_text(encoding="utf-8")
                # Basic python is the last tab of every subject chapter, and graded exercises belong there.
                last = source != GUIDE and position == len(tabs)
                try:
                    exercises = blocks(content, "py-exercise", ref[1])
                except Unclosed as error:
                    problems.append(str(error))
                    continue
                if bool(exercises) != last:
                    problems.append(f"{ref[1]}: py-exercise-oppgaver hører hjemme i Basic python, som er siste fane"
                                    if not last else f"{ref[1]}: Basic python (siste fane) mangler py-exercise-oppgaver")
                for asset in re.findall(r"/(_includes/[\w/-]+\.(?:svg|html|webp))\b", content):
                    if (root / asset).parent != folder or not (root / asset).is_file():
                        problems.append(f"{ref[1]}: {asset} må finnes i {folder.relative_to(root).as_posix()}/")
        if problems:
            self.fail("\n" + "\n".join(problems))

    def test_lesson_sources_keep_html_in_separate_files(self):
        # Code blocks, inline code and maths are skipped: `if a<b and c>d:` and $0<t \le T$ are fine.
        inline = re.compile(r"\{=html\}|^\s*(?:`{3,}|~{3,})\s*\{?(?:jsxgraph|javascript|js|ojs)\b"
                            r"|</?[a-z][\w-]*(?:\s+[^<>]*)?/?>|<!--|\bJXG\.", re.IGNORECASE)
        advice = ("Flytt HTML til en egen .html-fil i fanens mappe og JavaScript til figures/; "
                  "HTML-kommentarer publiseres i sidekilden – skriv notater i commit-meldingen")
        root = courses.ROOT
        sources = [*root.glob("*.qmd"), *root.glob("pages/*.qmd"),
                   *root.glob("modules/**/*.qmd"), *root.glob("_includes/**/*.md")]
        problems, unclosed = [], []
        for path in sorted(sources):
            name = path.relative_to(root).as_posix()
            try:
                lines = prose(path.read_text(encoding="utf-8"), name)
            except Unclosed as error:
                unclosed.append(str(error))
                continue
            for number, line in enumerate(lines, 1):
                match = inline.search(line)
                if match:
                    problems.append(f"{name}:{number}: «{match[0]}»")
        code = sorted(p.stem for p in courses.COURSES.glob("*.yml"))[0]
        match = inline.search(courses.homepage(code, courses.plan(code)[0]))
        if match:
            problems.append(f"build_courses.homepage(): «{match[0]}»")
        if problems:
            problems.append(advice)
        if problems or unclosed:
            self.fail("\n" + "\n".join(unclosed + problems))

    @unittest.skipUnless(shutil.which("node"), "The diagram checks use Node.js")
    def test_figure_models(self):
        version = subprocess.check_output(["node", "-p", "process.versions.node"], text=True, encoding="utf-8")
        if tuple(map(int, version.strip().split(".")[:2])) < (22, 12):
            self.skipTest("Use Node 22.12 or later to import the browser modules")
        subprocess.run(["node", Path(__file__).with_name("test-figures.mjs")], check=True)

    def test_programmes(self):
        # Every course starts with felles, and a subject with campus variants uses the course's campus.
        for config in sorted(courses.COURSES.glob("*.yml")):
            code = config.stem
            with self.subTest(course=code):
                mods, pages = courses.plan(code)
                self.assertEqual(mods[0]["key"], "felles")
                self.assertEqual(pages[0], GUIDE)
                for m in mods[1:]:
                    if "/" in m["name"]:
                        variant = m["name"].split("/", 1)[1]
                        self.assertEqual(variant.startswith("g"), code[3] == "g",
                                         f"{code} bruker {m['name']}: velg varianten for studiestedet")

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
            p.write_text("title: Test\nchapters: [intro]\noverview: {intro: {question: Test}}", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "missing summary"):
                module("sample")
            p.write_text("extends: sample", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "circular"):
                module("sample")


if __name__ == "__main__":
    unittest.main()
