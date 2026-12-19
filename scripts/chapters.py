"""Locate chapter materials and read the same tab sources as Quarto."""
import re

from overview import MODULES, ROOT, module

COMMON = module("felles")["paths"]
PDE = module("pde/at")["paths"]
COMMON_PAGES = [p.stem for p in COMMON.values()]
PDE_PAGES = [p.stem for p in PDE.values()]
GUIDE = ROOT / "pages/guide-00-python.qmd"


def chapter_folder(source):
    """Use the source module's campus even when a course inherits the chapter."""
    if source == GUIDE:
        return ROOT / "_includes/site/all/00-python"
    subject, *scope = source.parent.relative_to(MODULES).parts
    return ROOT / "_includes" / subject / (scope[0] if scope else "all") / source.stem.removeprefix(subject + "-")


def lesson_text(source):
    """Expand text includes for source checks, leaving interactive figures alone."""
    def include(match):
        return lesson_text(ROOT / match[1]).rstrip("\n")

    return re.sub(r"^\{\{< include /(\S+\.(?:qmd|md)) >\}\}$", include,
                  source.read_text(encoding="utf8"), flags=re.M)


def common_examples(chapter):
    text = lesson_text(COMMON[chapter])
    return re.findall(r"^```\{pyodide-python\}\n#\| label: (\S+)\n(.*?)^```", text, re.M | re.S)
