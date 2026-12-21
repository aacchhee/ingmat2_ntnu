"""Stop quarto preview and quarto render with a short message when the local setup is incomplete.

Quarto runs this before every render (project.pre-render in _quarto.yml), with the Python it finds,
which is normally also the Python that checks the exercises. The course builds skip the pre-render;
build_courses.py asks problems() itself. CI runs it with the other checks.
"""
import importlib
import json
import os
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]


def problems():
    receipt = ROOT / "_extensions/ctm-assessment/resolved-repos.json"
    if not receipt.is_file():
        yield "Quarto-tilleggene mangler (_extensions/). Kjør python scripts/setup.py først."
    else:
        installed = json.loads(receipt.read_text(encoding="utf-8"))["repositories"]["ctm-assessment"]["commit"]
        pin = re.search(r"^\s*ref:\s*['\"]?([0-9a-f]{40})\b", (ROOT / "quarto-extensions.yml").read_text(encoding="utf-8"),
                        re.M)
        expected = pin and pin[1]
        # setup.py --review-refs ctm-assessment=<sha> installs another commit; accept it until the pin changes.
        record = ROOT / ".private-extensions/ctm-assessment-install.json"
        if expected and record.is_file():
            setup = json.loads(record.read_text(encoding="utf-8"))
            if setup.get("configured") == expected:
                expected = setup.get("commit") or expected
        if expected and installed != expected:
            chosen = "quarto-extensions.yml velger" if expected == pin[1] else "setup.py --review-refs installerte"
            yield (f"Installert CTM Assessment ({installed[:7]}) er ikke den som {chosen} "
                   f"({expected[:7]}). Kjør python scripts/setup.py på nytt.")
    scenes = ROOT / "_extensions/jsxgraph-scenes/course-pin.json"
    if not scenes.exists() or json.loads(scenes.read_text(encoding="utf-8")) != json.loads(
            (ROOT / "scripts/jsxgraph3d.json").read_text(encoding="utf-8")):
        yield "Tillegget for 3D-figurer mangler eller er utdatert. Kjør python scripts/setup.py på nytt."
    missing = []
    for name in ("numpy", "scipy", "matplotlib"):
        try:
            importlib.import_module(name)
        except Exception:
            missing.append(name)
    if missing:
        yield (f"{', '.join(missing)} mangler for {sys.executable}. Uten dem hopper Quarto over kontrollen av "
               "oppgavene. Kjør python -m pip install -r requirements.txt i det virtuelle miljøet, og start "
               "quarto preview fra det samme miljøet.")


if __name__ == "__main__":
    found = list(problems())
    if found:
        sys.exit("\n".join(found))
    if "QUARTO_PROJECT_OUTPUT_DIR" not in os.environ:  # run by hand or in CI; quiet before each Quarto render
        print("Oppsettet er i orden.")
