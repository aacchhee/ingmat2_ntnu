"""Run every Python window, tab by tab, the way a student does: top to bottom in a fresh namespace.

Reads the lesson sources, so no render is needed. A tab's windows are the ones on the page under
its title: those in the files the chapter includes there and those written in the chapter file
itself, in page order. A window that stops with an error is reported with its file, line and label,
and so is a window without `#| label:`. A window with the line `# forventet feil` is meant to show
an error: it is run, but its error is not reported. Graded exercises are checked by Quarto itself
when the page is built.

    python scripts/check-examples.py                                  # every chapter
    python scripts/check-examples.py _includes/laplace/g/04-impulse   # the tabs of one chapter
    python scripts/check-examples.py modules/laplace/g/laplace-04-impulse.qmd   # the same tabs
    python scripts/check-examples.py _includes/pde/at/03-transport/02-boundaries.md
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

from chapters import GUIDE, chapter_folder, include, prose
from fences import ROOT, Unclosed, blocks, relative
from overview import MODULES, module

# Animations are built but not played here.
warnings.filterwarnings("ignore", message="Animation was deleted")
EXPECTED = re.compile(r"^\s*#\s*forventet feil\b", re.M | re.I)
NO_LABEL = "kodevinduet mangler #| label: (uten etikett mister studentene lagret kode når koden endres)"
EXAMPLE = "Bruk mappen med fanene, for eksempel _includes/laplace/g/04-impulse"


def chapters():
    """Each chapter source once, also when a campus variant reuses it."""
    found = {GUIDE}
    for config in sorted(MODULES.rglob("module.yml")):
        found.update(module(config.parent.relative_to(MODULES).as_posix())["paths"].values())
    return sorted(found)


def page(chapter):
    """The windows on the chapter's page, tab by tab, as [(files, windows, problems), ...].

    Quarto pastes an included file into the page where the include line stands, so a tab's windows
    come from the chapter file and the files it includes there, in page order: (file, window) pairs.
    The text before the first tab counts as a tab of its own. `files` are the files the tab includes,
    `problems` an included file that is missing or has a code block that never closes.
    Raises fences.Unclosed for the chapter file itself.
    """
    tabs = [([], [], [])]
    depth = [0]  # ::: divs open on the page so far; Quarto starts a tab only at the tabset's own level

    def read(path, text, inside):
        file = relative(path)
        own = {block.line: block for block in blocks(text, "pyodide-python", file)}
        for number, line in enumerate(prose(text, file), 1):  # an include or ## inside a code block does nothing
            found = include(line, chapter)
            if re.fullmatch(r":{3,}\s*", line):
                depth[0] -= 1
            elif line.startswith(":::"):
                depth[0] += 1
            elif line.startswith("## ") and depth[0] <= 1:  # a new tab, not a heading inside a callout
                tabs.append(([], [], []))
            if number in own:
                tabs[-1][1].append((file, own[number]))
            elif found and found[1].suffix in (".md", ".qmd") and found[1] not in inside:
                tabs[-1][0].append(found[1])
                try:
                    read(found[1], found[1].read_text(encoding="utf-8"), (*inside, found[1]))
                except OSError:
                    tabs[-1][2].append(f"{relative(found[1])}: filen finnes ikke (se include-linjen i {file})")
                except Unclosed as error:
                    tabs[-1][2].append(str(error))

    read(chapter, chapter.read_text(encoding="utf-8"), (chapter,))
    return tabs


def run_tab(windows):
    """Run the windows of one tab in order, as a student does. Return the number run and the problems."""
    scope = {"__name__": "__main__"}
    starts, problems = {}, []  # compiled name -> (file, line of the window's opening fence, number of lines)
    for number, (file, block) in enumerate(windows, 1):
        label = re.search(r"^#\|\s*label:\s*(\S+)", block.body, re.M)
        if not label:
            problems.append(f"{file}:{block.line}: {NO_LABEL}")
        tag = label[1] if label else f"vindu {number}"
        name = f"{file}:{block.line} [{tag}]"
        starts[name] = (file, block.line, block.body.count("\n"))
        try:
            with contextlib.redirect_stdout(io.StringIO()), warnings.catch_warnings():
                warnings.simplefilter("ignore")
                exec(compile(block.body, name, "exec"), scope)
        except BaseException as error:  # a window that calls exit() or raises anything
            if isinstance(error, KeyboardInterrupt):
                raise
            if EXPECTED.search(block.body):
                continue
            # The deepest line inside a window; a syntax error has no frame there but knows its line.
            frames = [(f.filename, f.lineno) for f in traceback.extract_tb(error.__traceback__)]
            if isinstance(error, SyntaxError):
                frames.append((error.filename, error.lineno))
            at, where = file, block.line
            for filename, lineno in frames:
                if filename in starts and lineno:
                    at, start, count = starts[filename]
                    where = start + min(lineno, count)
            detail = error.msg if isinstance(error, SyntaxError) else error
            problems.append(f"{at}:{where} [{tag}]: {type(error).__name__}: {detail}")
            return number, problems
        finally:
            plt.close("all")
    return len(windows), problems


def chosen(wanted, places):
    """True when nothing is selected, or when a selected file or folder is one of the places or holds one."""
    return not wanted or any(p == place or p in place.parents for p in wanted for place in places)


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
        whole = (chapter, chapter_folder(chapter))  # the chapter file or its tab folder selects every tab
        try:
            tabs_on_page = page(chapter)
        except Unclosed as error:
            if chosen(wanted, whole):
                tabs += 1
                problems.append(str(error))
            continue
        for files, windows, missing in tabs_on_page:
            if not chosen(wanted, (*whole, *files)):
                continue
            tabs += 1
            problems += missing
            if missing:  # the tab cannot run as a student sees it
                continue
            ran, found = run_tab(windows)
            count += ran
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
