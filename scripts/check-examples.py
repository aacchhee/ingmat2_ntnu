"""Run every Python window, tab by tab, the way a student does: top to bottom in a fresh namespace.

Reads the lesson sources, so no render is needed. A window that stops with an error is reported
with its file, line and label, and so is a window without `#| label:`. A window with the line
`# forventet feil` is meant to show an error: it is run, but its error is not reported.
Graded exercises are checked by Quarto itself when the page is built.

    python scripts/check-examples.py                                  # every chapter
    python scripts/check-examples.py _includes/laplace/g/04-impulse   # the tabs of one chapter
    python scripts/check-examples.py modules/laplace/g/laplace-04-impulse.qmd   # the same tabs
    python scripts/check-examples.py _includes/pde/at/03-transport/02-upwind.md
"""
import contextlib
import io
from pathlib import Path
import re
import sys
import traceback
import warnings

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from chapters import GUIDE
from fences import ROOT, Unclosed, blocks, bodies
from overview import MODULES, module

# Animations are built but not played here.
warnings.filterwarnings("ignore", message="Animation was deleted")
INCLUDE = re.compile(r"^\{\{< include /(_includes/\S+\.md) >\}\}$", re.M)
EXPECTED = re.compile(r"^\s*#\s*forventet feil\b", re.M | re.I)
NO_LABEL = "kodevinduet mangler #| label: (uten etikett mister studentene lagret kode når koden endres)"
EXAMPLE = "Bruk mappen med fanene, for eksempel _includes/laplace/g/04-impulse"


def chapters():
    """Each chapter source once, also when a campus variant reuses it."""
    found = {GUIDE}
    for config in sorted(MODULES.rglob("module.yml")):
        found.update(module(config.parent.relative_to(MODULES).as_posix())["paths"].values())
    return sorted(found)


def expand(code, parts):
    """Expand `# begin:`/`# reuse:` setup blocks like scripts/tab-examples.lua does on the page.

    Returns the code and, for each of its lines, the line of the window it comes from.
    """
    output, origin, name, body = [], [], None, None
    for number, line in enumerate(code.splitlines(), 1):
        start = re.fullmatch(r"# begin: ([\w-]+)", line)
        use = re.fullmatch(r"# reuse: ([\w-]+)", line)
        if start:
            name, body = start[1], []
        elif line == "# end" and name:
            parts[name] = body
            name = None
        elif use:
            if use[1] not in parts:
                raise NameError(f"# reuse: {use[1]} comes before its # begin: block")
            output += parts[use[1]]
            origin += [number] * len(parts[use[1]])
            continue
        elif name is not None:
            body.append(line)
        output.append(line)
        origin.append(number)
    return "\n".join(output), origin


def run_tab(path, parts):
    """Run the windows of one tab in order, as a student does. Return the number run and the problems."""
    scope = {"__name__": "__main__"}
    file = path.relative_to(ROOT).as_posix()
    if not path.is_file():
        return 0, [f"{file}: filen finnes ikke (se include-linjen i kapitlet)"]
    try:
        windows = blocks(path.read_text(encoding="utf-8"), "pyodide-python", file)
    except Unclosed as error:
        return 0, [str(error)]
    lines, problems = {}, []  # compiled name -> file line of the window's opening fence, source lines
    for number, block in enumerate(windows, 1):
        label = re.search(r"^#\|\s*label:\s*(\S+)", block.body, re.M)
        if not label:
            problems.append(f"{file}:{block.line}: {NO_LABEL}")
        tag = label[1] if label else f"vindu {number}"
        name = f"{file} [{tag}]"
        try:
            source, origin = expand(block.body, parts)
            lines[name] = (block.line, origin)
            with contextlib.redirect_stdout(io.StringIO()), warnings.catch_warnings():
                warnings.simplefilter("ignore")
                exec(compile(source, name, "exec"), scope)
        except BaseException as error:  # a window that calls exit() or raises anything
            if isinstance(error, KeyboardInterrupt):
                raise
            if EXPECTED.search(block.body):
                continue
            # The deepest line inside a window; a syntax error has no frame there but knows its line.
            frames = [(f.filename, f.lineno) for f in traceback.extract_tb(error.__traceback__)]
            if isinstance(error, SyntaxError):
                frames.append((error.filename, error.lineno))
            where = block.line
            for filename, lineno in frames:
                if filename in lines and lineno and lines[filename][1]:
                    start, origin = lines[filename]
                    where = start + origin[min(lineno, len(origin)) - 1]
            detail = error.msg if isinstance(error, SyntaxError) else error
            problems.append(f"{file}:{where} [{tag}]: {type(error).__name__}: {detail}")
            return number, problems
        finally:
            plt.close("all")
    return len(windows), problems


def selection(arguments):
    """The files and folders given on the command line, from the current folder or the repository root."""
    wanted = []
    for argument in arguments:
        path = Path(argument).resolve()
        if not path.exists() and (ROOT / argument).exists():
            path = (ROOT / argument).resolve()
        if not path.exists():
            sys.exit(f"Finner ingen faner i {argument}. {EXAMPLE}")
        wanted.append(path)
    return wanted


def main(arguments):
    wanted = selection(arguments)
    try:
        pages = chapters()
    except ValueError as error:  # e.g. a chapter in module.yml without its .qmd file
        sys.exit(str(error))
    count, tabs, problems = 0, 0, []
    for chapter in pages:
        parts = {}  # setup blocks are shared by the tabs of one page
        for tab in INCLUDE.findall(chapter.read_text(encoding="utf-8")):
            path = ROOT / tab
            if wanted and not any(p in (path, chapter) or p in path.parents or p in chapter.parents for p in wanted):
                # Earlier tabs may define setup that a selected tab reuses.
                try:
                    for code in bodies(path.read_text(encoding="utf-8"), "pyodide-python", tab):
                        expand(code, parts)
                except (Unclosed, NameError, OSError):
                    pass  # only the selected tabs are reported
                continue
            ran, found = run_tab(path, parts)
            count, tabs = count + ran, tabs + 1
            problems += found
    if wanted and not tabs:
        sys.exit(f"Finner ingen faner i {' '.join(arguments)}. {EXAMPLE}")
    if problems:
        print("\n".join(problems))
        if any(re.search(r":\d+ \[", problem) for problem in problems):  # a window stopped with an error
            print("Kjør fanen ovenfra i forhåndsvisningen for å se feilen. "
                  "Skal et vindu vise en feil, skriver du linjen # forventet feil i vinduet.")
        sys.exit(1)
    print(f"{count} kodevinduer kjørte uten feil.")


if __name__ == "__main__":
    main(sys.argv[1:])
