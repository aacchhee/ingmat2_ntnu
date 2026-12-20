"""Check that lessons read the same with the dot form, the older form and a mix of both.

The dot form ```{.py-exercise} / ```{.pyodide-python} and the older ```{py-exercise} /
```{pyodide-python} must give the same exercises and Python windows: the same code,
labels and options, the same setup expansion, and therefore the same saved work.
"""
from pathlib import Path
import re
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

from fences import KINDS, ROOT, Unclosed, blocks, bodies, inventory, labelled, relative, sources, to_dot

F = "```"
CELLS = [
    ("pyodide-python", "#| label: oppsett\n# begin: grunnlag\nimport numpy as np\nx = np.linspace(0, 1, 5)\n# end\n"),
    ("pyodide-python", "#| label: bruk\n#| task: \"Skriv ut x.\"\n# reuse: grunnlag\nprint(x)\n"),
    ("py-exercise", "#| label: oppgave\n#| show-test-hints: true\ndef dobbel(x):\n    pass\n\n## TESTS ##\n"
                    "assert dobbel(2) == 4, \"dobbel(2) skal gi 4.\"\n## RIGHT ##\ndef dobbel(x):\n    return 2*x\n"
                    "## WRONG ##\ndef dobbel(x):\n    return x + 2\n"),
    ("pyodide-python", "#| label: igjen\n# reuse: grunnlag\nprint(x.sum())\n"),
]
OTHER = (f"{F}python\nprint('vanlig kode')\n{F}\n\n{F}{{.python}}\nprint('også vanlig')\n{F}\n\n"
         f"{F}`markdown\n{F}{{pyodide-python}}\n#| label: bare-et-eksempel\n{F}\n{F}`\n")


def page(forms):
    parts = [f"{F}{opening.format(kind)}\n{body}{F}\n" for opening, (kind, body) in zip(forms, CELLS)]
    return "# Side\n\nTekst.\n\n" + "\n".join(parts) + "\n" + OTHER


BARE = page(["{{{}}}"] * len(CELLS))
DOT = page(["{{.{}}}"] * len(CELLS))
MIXED = page(["{{{}}}", "{{.{}}}", "{{.{}}}", "{{{}}}"])


class Reading(unittest.TestCase):
    def test_both_forms_give_the_same_blocks(self):
        expected = [(kind, body) for kind, body in CELLS]
        for name, text in (("older", BARE), ("dot", DOT), ("mixed", MIXED)):
            with self.subTest(name):
                found = blocks(text)
                self.assertEqual([(b.kind, b.body) for b in found], expected)
                self.assertEqual(labelled(text), [("oppsett", CELLS[0][1].split("\n", 1)[1]),
                                                  ("bruk", CELLS[1][1].split("\n", 1)[1]),
                                                  ("igjen", CELLS[3][1].split("\n", 1)[1])])
        self.assertEqual({b.form for b in blocks(BARE)}, {"bare"})
        self.assertEqual({b.form for b in blocks(DOT)}, {"dot"})
        self.assertEqual([b.form for b in blocks(MIXED)], ["bare", "dot", "dot", "bare"])

    def test_other_blocks_are_not_read(self):
        # Ordinary Python and a Markdown example that shows a window are not windows.
        self.assertEqual(len(bodies(BARE, "pyodide-python")), 3)
        self.assertEqual(len(bodies(BARE, "py-exercise")), 1)
        self.assertEqual(blocks(f"{F}{{.pyodide-python #vindu .ekstra}}\nprint(1)\n{F}\n")[0].kind, "pyodide-python")
        self.assertEqual(blocks(f"{F}{{.python}}\nprint(1)\n{F}\n"), [])
        with self.assertRaisesRegex(Unclosed, "^fane.md:1: kodeblokken lukkes ikke"):
            blocks(f"{F}{{pyodide-python}}\nprint(1)\n", name="fane.md")

    def test_migration_changes_only_the_openings(self):
        self.assertEqual(to_dot(BARE), DOT)
        self.assertEqual(to_dot(MIXED), DOT)
        self.assertEqual(to_dot(DOT), DOT)
        changed = [(a, b) for a, b in zip(BARE.splitlines(), DOT.splitlines()) if a != b]
        self.assertEqual(len(changed), len(CELLS))
        self.assertTrue(all(b == a.replace("{", "{.", 1) for a, b in changed))
        # The Markdown example keeps the form it shows.
        self.assertIn(f"{F}{{pyodide-python}}\n#| label: bare-et-eksempel", to_dot(BARE))

    def test_every_lesson_reads_the_same_after_migration(self):
        unclosed = []
        for path in sources():
            text = path.read_text(encoding="utf-8")
            try:
                blocks(text, name=relative(path))
            except Unclosed as error:
                unclosed.append(str(error))
                continue
            dot = to_dot(text)
            self.assertEqual(len(dot.splitlines()), len(text.splitlines()), path)
            for kind in KINDS:
                self.assertEqual(bodies(dot, kind), bodies(text, kind), path)
        if unclosed:
            self.fail("\n" + "\n".join(unclosed))


@unittest.skipUnless(shutil.which("quarto"), "Quarto required")
class Rendering(unittest.TestCase):
    def test_setup_expansion_is_the_same_in_both_forms(self):
        with TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            shutil.copy(ROOT / "scripts/tab-examples.lua", tmp)
            (tmp / "_quarto.yml").write_text("project:\n  type: default\nengine: markdown\nfilters:\n"
                                             "  - path: tab-examples.lua\n    at: pre-ast\nformat: native\n",
                                             encoding="utf-8")
            for name, text in (("older", BARE), ("dot", DOT), ("mixed", MIXED)):
                (tmp / f"{name}.qmd").write_text(text, encoding="utf-8")
            done = subprocess.run(["quarto", "render"], cwd=tmp, capture_output=True, text=True, encoding="utf-8")
            self.assertEqual(done.returncode, 0, done.stderr)
            native = {name: (tmp / f"{name}.native").read_text(encoding="utf-8") for name in ("older", "dot", "mixed")}

        def windows(text):
            # (label, code) of every block the Pyodide filter will see, in order.
            found = re.findall(r'CodeBlock\s*\(\s*""\s*,\s*\[\s*"\{?\.?(?:pyodide-python|py-exercise)\}?"\s*\]'
                               r'\s*,\s*\[\s*\]\s*\)\s*"((?:[^"\\]|\\.)*)"', text)
            return [code.encode().decode("unicode_escape") for code in found]

        expected = windows(native["older"])
        self.assertEqual(len(expected), len(CELLS))
        self.assertIn("x = np.linspace(0, 1, 5)\nprint(x)", expected[1])
        self.assertIn("x = np.linspace(0, 1, 5)\nprint(x.sum())", expected[3])
        self.assertEqual(windows(native["dot"]), expected)
        self.assertEqual(windows(native["mixed"]), expected)


class Installed(unittest.TestCase):
    def test_installed_notebook_reads_the_forms_the_lessons_use(self):
        # A lesson with ```{.pyodide-python} needs a pyodide-interaktiv that reads the dot form;
        # otherwise its windows would quietly become plain code. The pin b5b607f reads only {pyodide-python}.
        filters = sorted(ROOT.glob("_extensions/**/qpyodide.lua"))
        if not filters:
            self.skipTest("CTM Assessment is not installed")
        try:
            counts, files = inventory([p for p in sources() if not p.is_relative_to(ROOT / "pages")])
        except Unclosed:
            self.skipTest("en kodeblokk lukkes ikke; filen og linjen står i en annen test")
        for path in filters:
            text = path.read_text(encoding="utf-8")
            name = relative(path)
            if counts["pyodide-python", "dot"]:
                dotted = sorted(relative(p) for p in files["pyodide-python"]
                                if any(b.form == "dot" for b in blocks(p.read_text(encoding="utf-8"), "pyodide-python")))
                self.assertTrue('classes:includes("pyodide-python")' in text,
                                f"{name}: installert pyodide-interaktiv leser ikke ```{{.pyodide-python}}. "
                                f"Skriv ```{{pyodide-python}} uten punktum i {', '.join(dotted)}")
            if counts["pyodide-python", "bare"]:
                self.assertTrue('classes:includes("{pyodide-python}")' in text,
                                f"{name}: installert pyodide-interaktiv leser ikke ```{{pyodide-python}}")


if __name__ == "__main__":
    result = unittest.main(exit=False, verbosity=1).result
    sys.exit(not result.wasSuccessful())
