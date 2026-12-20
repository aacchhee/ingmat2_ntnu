"""Locate the chapter materials: the Python guide, the tab folder of each chapter and the files a chapter includes."""
import re

from pathlib import Path
from typing import NamedTuple
from overview import MODULES, ROOT

GUIDE = ROOT / "pages/guide-00-python.qmd"
# A course build copies all of _includes/site/ and, of the other folders in _includes/, only chapter_folder(chapter).
SITE_INCLUDES = ROOT / "_includes/site"
# Quarto reads an include only when the line holds nothing else and has one space after {{< and before >}}:
# {{< include /_includes/laplace/g/04-impulse/03-jumps.md >}}
INCLUDE = re.compile(r"""^\s*\{\{< include\s+("[^"]*"|'[^']*'|[^"'\s]+)\s* >\}\}\s*$""")


_FENCE = re.compile(r"^(`{3,})(.*)$")


class Unclosed(ValueError):
    """A code block without its closing fence. The message names the file, when known, and the line."""


def fenced(text, name=""):
    """(opening index, closing index, info string) of every code block, with lines counted from 0.

    A block opens at the start of a line with three or more backticks and closes
    at the next line of at least as many backticks and nothing else. Blocks
    inside another code block, such as a Markdown example, are not listed.
    `name` is the file named in the message when a block is never closed.
    """
    lines = text.splitlines()
    i = 0
    while i < len(lines):
        match = _FENCE.match(lines[i])
        if not match:
            i += 1
            continue
        ticks = len(match[1])
        end = i + 1
        while end < len(lines) and not re.fullmatch(rf"`{{{ticks},}}[ \t]*", lines[end]):
            end += 1
        if end == len(lines):
            where = f"{name}:{i + 1}" if name else f"linje {i + 1}"
            raise Unclosed(f"{where}: kodeblokken lukkes ikke – legg til {match[1]} etter koden")
        yield i, end, match[2]
        i = end + 1


def relative(path):
    """The path from the repository root, as messages name a file."""
    path = Path(path).resolve()
    return path.relative_to(ROOT).as_posix() if path.is_relative_to(ROOT) else str(path)


class Window(NamedTuple):
    line: int
    body: str


def windows(text, name):
    lines = text.splitlines(keepends=True)
    for start, end, info in fenced(text, name):
        if info.strip() == "{.pyodide-python}":
            yield Window(start + 1, "".join(lines[start + 1:end]))


def chapter_folder(source):
    """Use the source module's campus even when a course uses a chapter from another campus."""
    if source == GUIDE:
        return ROOT / "_includes/site/all/00-python"
    try:
        subject, campus = source.parent.relative_to(MODULES).parts
    except ValueError:  # not modules/<fag>/<sted>/
        raise ValueError(f"{relative(source)}: legg kapitlet i en studiestedsmappe, "
                         "for eksempel modules/<fag>/at/") from None
    return ROOT / "_includes" / subject / campus / source.stem.removeprefix(subject + "-")


def prose(text, name=""):
    """The lines of a file with the inside of every code block left empty. Raises Unclosed."""
    lines = text.splitlines()
    for start, end, _ in fenced(text, name):
        lines[start + 1:end] = [""] * (end - start - 1)
    return lines


def include(line, chapter):
    """(path as written, file) when Quarto reads the line as an include, otherwise None.

    As in Quarto, a path that starts with / is read from the project root and any other path from the
    chapter's folder, also when the line is in a tab file.
    """
    match = INCLUDE.match(line)
    if not match:
        return None
    written = match[1].strip("\"'")
    return written, (ROOT / written[1:] if written.startswith("/") else chapter.parent / written).resolve()
