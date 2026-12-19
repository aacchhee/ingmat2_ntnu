"""Locate chapter materials and read the same tab sources as Quarto."""
import re

from overview import MODULES, ROOT, read_yaml

COMMON = read_yaml(MODULES / "felles/module.yml")["chapters"]
PDE = read_yaml(MODULES / "pde/at/module.yml")["chapters"]
GUIDE = ROOT / "pages/python.qmd"


def chapter_folder(source):
    """Use the source module's campus even when a course inherits the chapter."""
    if source == GUIDE:
        return ROOT / "_includes/site/all/python"
    subject, *scope = source.parent.relative_to(MODULES).parts
    return ROOT / "_includes" / subject / (scope[0] if scope else "all") / source.stem


def lesson_text(source):
    """Expand text includes for source checks, leaving interactive figures alone."""
    def include(match):
        return lesson_text(ROOT / match[1]).rstrip("\n")

    return re.sub(r"^\{\{< include /(\S+\.(?:qmd|md)) >\}\}$", include,
                  source.read_text(encoding="utf8"), flags=re.M)


def common_examples(chapter):
    text = lesson_text(MODULES / "felles" / f"{chapter}.qmd")
    return re.findall(r"^```\{pyodide-python\}\n#\| label: (\S+)\n(.*?)^```", text, re.M | re.S)
