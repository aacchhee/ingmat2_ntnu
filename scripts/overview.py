"""Read module definitions and build Quarto overview tables."""
import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
MODULES = ROOT / "modules"


def read_yaml(path):
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def module(name, seen=()):
    if not re.fullmatch(r"[a-z]+(?:/[a-z0-9]+)?", name) or name in seen:
        raise ValueError(f"Invalid or circular module reference: {name}")
    directory = MODULES / name
    if not (directory / "module.yml").is_file():
        raise ValueError(f"Finner ikke modules/{name}/module.yml")
    config = read_yaml(directory / "module.yml")
    if not isinstance(config, dict):  # an empty file or one with only comments
        config = {}
    origin = config.pop("chapters-from", None)
    if origin:
        shared = module(origin, (*seen, name))
        config = {**shared, **config, "overview": {**shared["overview"], **config.get("overview", {})}}
    if "chapters" not in config:
        raise ValueError(f"modules/{name}/module.yml: skriv «chapters» eller «chapters-from», "
                         f"for eksempel chapters-from: {name.split('/')[0]}/at")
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
        if not source.exists() and origin:
            shared_path = shared["paths"].get(chapter)
            if shared_path and shared_path.name == source.name:
                source = shared_path
        if not source.is_file():
            raise ValueError(f"modules/{name}/module.yml: kapitlet «{chapter}» trenger filen "
                             f"{source.relative_to(ROOT).as_posix()}")
        paths[chapter] = source
    return {**config, "key": subject, "name": name, "paths": paths}


def anchor(m):
    return "fellesmodul" if m["key"] == "felles" else m["key"]


def tables(modules):
    lines = ["::: {.course-overview}", ""]
    for m in modules:
        lines.extend([f'## {m["title"]} {{#{anchor(m)}}}', ""])
        if m.get("draft"):
            lines.extend(["*Prøveinnhold · Kapitlene er under utvikling og dekker ennå ikke pensum.*", ""])
        lines.extend(["| Nr. | Hva undersøker vi? | Matematisk innhold og anvendelser |",
                      "|:---|:---|:---|"])
        for i, (slug, source) in enumerate(m["paths"].items(), 1):
            meta = yaml.safe_load(source.read_text(encoding="utf-8").split("---", 2)[1])
            label = m["title"] + " " + meta["title"]
            info = m["overview"][slug]
            lines.append(f'| [{i}](pages/{source.name}){{aria-label="{label}"}} | '
                         f'**{info["question"]}** | {info["summary"]} |')
        lines.append("")
    return "\n".join(lines + [":::", ""])
