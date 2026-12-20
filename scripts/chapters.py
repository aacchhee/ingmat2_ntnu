"""Locate the chapter materials: the Python guide and the tab folder of each chapter."""
from overview import MODULES, ROOT

GUIDE = ROOT / "pages/guide-00-python.qmd"


def chapter_folder(source):
    """Use the source module's campus even when a course inherits the chapter."""
    if source == GUIDE:
        return ROOT / "_includes/site/all/00-python"
    subject, *scope = source.parent.relative_to(MODULES).parts
    return ROOT / "_includes" / subject / (scope[0] if scope else "all") / source.stem.removeprefix(subject + "-")
