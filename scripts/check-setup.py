"""Stop quarto preview and quarto render with a short message when the local setup is incomplete.

Quarto runs this before every render (project.pre-render in _quarto.yml), with the Python it finds,
which is normally also the Python that checks the exercises. The course builds skip the pre-render;
build_courses.py asks problems() itself. CI runs it with the other checks.
"""
import importlib
import json
import os
from pathlib import Path
import sys

import yaml

ROOT = Path(__file__).resolve().parents[1]


def problems():
    receipt = ROOT / "_extensions/ctm-assessment/resolved-repos.json"
    if not receipt.is_file():
        yield "Quarto-tilleggene mangler (_extensions/). Kjør python scripts/setup.py først."
    else:
        repos = json.loads(receipt.read_text(encoding="utf-8"))["repositories"]
        installed = repos["ctm-assessment"]["commit"]
        config = yaml.safe_load((ROOT / "quarto-extensions.yml").read_text(encoding="utf-8"))
        pin = config["plugins"][0].get("ref", "main")
        expected = pin if len(pin) == 40 else None
        refs = config.get("review-refs", {})
        # Accept explicit CLI overrides until the configured versions change.
        record = ROOT / ".private-extensions/ctm-assessment-install.json"
        if record.is_file():
            setup = json.loads(record.read_text(encoding="utf-8"))
            if setup.get("configured") == pin and setup.get("configured_refs", {}) == refs:
                expected = setup.get("commit") or expected
                refs = setup.get("review_refs", refs)
            elif setup.get("configured_refs", {}) != refs:
                yield "Komponentvalget i quarto-extensions.yml er endret. Kjør python scripts/setup.py på nytt."
                refs = {}  # The local receipt belongs to the previous configuration.
        for name, commit in refs.items():
            if repos.get(name, {}).get("commit") != commit:
                yield f"Feil versjon av {name}. Kjør python scripts/setup.py på nytt."
        if expected and installed != expected:
            chosen = "quarto-extensions.yml velger" if expected == pin else "setup.py --review-refs installerte"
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
