"""Read module definitions and build Quarto overview tables."""
import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
MODULES = ROOT / "modules"


def read_yaml(path):
    return yaml.safe_load(path.read_text(encoding="utf8"))


def module(name, seen=()):
    if not re.fullmatch(r"[a-z]+(?:/[a-z0-9]+)?", name) or name in seen:
        raise ValueError(f"Invalid or circular module reference: {name}")
    directory = MODULES / name
    config = read_yaml(directory / "module.yml")
    parent = config.pop("extends", None)
    if parent:
        base = module(parent, (*seen, name))
        config = {**base, **config, "overview": {**base["overview"], **config.get("overview", {})}}
    ids = config["chapters"]
    if not ids or len(set(ids)) != len(ids) or set(ids) != set(config["overview"]):
        raise ValueError(f"{name}: each chapter needs exactly one overview entry")
    paths = {}
    subject = name.split("/")[0]
    for number, chapter in enumerate(ids, 1):
        if not re.fullmatch("[a-z][a-z0-9-]*", chapter):
            raise ValueError(f"Invalid chapter: {chapter}")
        description = config["overview"][chapter]
        for field in ("question", "summary"):
            if not str(description.get(field) or "").strip():
                raise ValueError(f"{name}/{chapter}: missing {field}")
        source = directory / f"{subject}-{number:02d}-{chapter}.qmd"
        if not source.exists() and parent:
            inherited = base["paths"].get(chapter)
            if inherited and inherited.name == source.name:
                source = inherited
        if not source.is_file():
            raise FileNotFoundError(source)
        paths[chapter] = source
    return {**config, "key": subject, "name": name, "paths": paths}


def anchor(m):
    return "fellesmodul" if m["key"] == "felles" else m["key"]


def tables(modules):
    lines = ["::: {.course-overview}", ""]
    for m in modules:
        lines.extend([f'## {m["title"]} {{#{anchor(m)}}}', ""])
        if m.get("draft"):
            lines.extend(["*Prøveinnhold · Fire korte eksempler viser hvordan modulen kan bygges opp.*", ""])
        lines.extend(["| Nr. | Hva undersøker vi? | Matematisk innhold og anvendelser |",
                      "|:---|:---|:---|"])
        for i, (slug, source) in enumerate(m["paths"].items(), 1):
            meta = yaml.safe_load(source.read_text(encoding="utf8").split("---", 2)[1])
            if not meta["title"].startswith(f"{i} – "):
                raise ValueError(f"Check chapter order in {source}")
            label = m["title"] + " " + meta["title"]
            info = m["overview"][slug]
            lines.append(f'| [{i}](pages/{source.name}){{aria-label="{label}"}} | '
                         f'**{info["question"]}** | {info["summary"]} |')
        lines.append("")
    return "\n".join(lines + [":::", ""])


def reference_overview():
    # The reference render runs all numerical checks on the full original modules.
    dest = ROOT / "_includes/site/overview.md"
    body = tables([module("felles"), module("pde/at")])
    if not dest.exists() or dest.read_text(encoding="utf8") != body:
        dest.write_text(body, encoding="utf8")


if __name__ == "__main__":
    reference_overview()
