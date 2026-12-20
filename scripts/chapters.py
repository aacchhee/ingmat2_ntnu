"""Locate the chapter materials: the Python guide, the tab folder of each chapter and the files a chapter includes."""
import re

from fences import fenced, relative
from overview import MODULES, ROOT

GUIDE = ROOT / "pages/guide-00-python.qmd"
# A course build copies all of _includes/site/ and, of the other folders in _includes/, only chapter_folder(chapter).
SITE_INCLUDES = ROOT / "_includes/site"
# Quarto reads an include only when the line holds nothing else and has one space after {{< and before >}}:
# {{< include /_includes/laplace/g/04-impulse/03-jumps.md >}}
INCLUDE = re.compile(r"""^\s*\{\{< include\s+("[^"]*"|'[^']*'|[^"'\s]+)\s* >\}\}\s*$""")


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
    """The lines of a file with the inside of every code block left empty. Raises fences.Unclosed."""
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
