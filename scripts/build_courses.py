"""Build one or more standalone courses. Each has its own Quarto project."""
import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from functools import partial
from html import escape
import json
from pathlib import Path
import re
import shutil
import subprocess
import symtable
from tempfile import TemporaryDirectory

import yaml
from chapters import GUIDE, chapter_folder
from course_links import Links, verify
from overview import ROOT, anchor, module, read_yaml, tables

COURSES = ROOT / "courses"
SITE = ROOT / "site"
CAMPUS = {"a": "Ålesund", "t": "Trondheim", "g": "Gjøvik"}
NOINDEX = '<meta name="robots" content="noindex">'


def menu_title(m):
    # Mark draft modules where only the module title is shown.
    return f'{m["title"]} (prøveinnhold)' if m.get("draft") else m["title"]


def storage_key(code, preview):
    return f"ingmat2-preview-{code}" if preview else f"ingmat2-{code}"


def plan(code):
    if not re.fullmatch(r"ima[atg]20\d\d", code):
        raise ValueError(f"Invalid course code: {code}")
    modules = [module(name) for name in read_yaml(COURSES / f"{code}.yml")["modules"]]
    if len(modules) < 2 or modules[0]["name"] != "felles" or len({m["key"] for m in modules}) != len(modules):
        raise ValueError(f"{code}: start with felles and select one variant per subject")
    pages = [GUIDE]
    for m in modules:
        pages.extend(m["paths"].values())
    return modules, pages


def homepage(code, modules):
    note = " Modulene merket *Prøveinnhold* er under utvikling." if any(m.get("draft") for m in modules) else ""
    links = [f"[Python i nettleseren](pages/{GUIDE.name})"]
    links.extend(f'[{m["title"]}](#{anchor(m)})' for m in modules)
    return f"""---
title: "{code.upper()} · Matematikk 2"
subtitle: "{CAMPUS[code[3]]}"
---

[← Alle emner](../){{.all-courses}}

{' · '.join(links)}

Velg et kapittel i tabellene. I **Basic python** kan du prøve deg på oppgavene
og få tilbakemelding.{note}

{tables(modules)}
## Arbeid med Python

Kjør kodevinduene i den valgte fanen ovenfra og ned. Hver oppgave i **Basic python**
kjøres for seg. På sider med kodevinduer kan du laste ned en Jupyter-notatbok med
egne endringer nederst på siden. Du finner også nedlastingen under **Eksporter svarene mine** i innstillingene.

{{{{< include _includes/site/contributors.md >}}}}
"""


def prepare(code, work, modules, pages, preview=False):
    # Keep only selected sources in the render tree, including for Quarto search.
    (work / "pages").mkdir(parents=True)
    for folder in ("_includes/site", "_extensions", "feedback", "figures"):
        shutil.copytree(ROOT / folder, work / folder)
    (work / "scripts").mkdir()
    shutil.copy2(ROOT / "scripts/tab-examples.lua", work / "scripts")
    shutil.copy2(ROOT / "styles.css", work)
    config = read_yaml(ROOT / "_quarto.yml")
    config["project"].pop("pre-render", None)
    config.setdefault("ctm-assessment", {})["storage-key"] = storage_key(code, preview)
    contents = [{"text": "Oversikt", "file": "index.qmd"}, f"pages/{GUIDE.name}"]
    for m in modules:
        chapters = [f"pages/{p.name}" for p in m["paths"].values()]
        contents.append({"section": menu_title(m), "contents": chapters})
    config["website"]["sidebar"]["contents"] = contents
    config["website"]["title"] = f"{code.upper()} · {CAMPUS[code[3]]}"
    if preview:
        config["website"]["title"] += " · Forhåndsvisning"
        config["format"]["html"]["include-in-header"] = [{"text": NOINDEX}]
    (work / "_quarto.yml").write_text(yaml.safe_dump(config, sort_keys=False, allow_unicode=True))
    (work / "index.qmd").write_text(homepage(code, modules))
    drafts = {p for m in modules if m.get("draft") for p in m["paths"].values()}

    selected = {p.stem for p in pages}

    def related(match):
        # Omit optional sister links to chapters excluded from the course.
        parts = match[0].split(" · ")
        keep = []
        for part in parts[1:]:
            target = re.search(r"\(([^()]+)\.qmd", part)
            if not target or target[1] in selected:
                keep.append(part)
        return " · ".join([parts[0], *keep]) if keep else ""

    for source in pages:
        text = source.read_text()
        if source != GUIDE:  # The guide is part of the shared site files.
            folder = chapter_folder(source)
            shutil.copytree(folder, work / folder.relative_to(ROOT))
        text = re.sub(r"^\*\*Se også\*\* · .+$", related, text, flags=re.M)
        if source in drafts:
            text = text.replace("::: {.panel-tabset}", "*Prøveinnhold · Dette kapitlet er under utvikling.*\n\n::: {.panel-tabset}", 1)
        (work / "pages" / source.name).write_text(text)


def build(code, preview=False):
    modules, pages = plan(code)
    # Outside the source tree so a simultaneous quarto preview cannot scan
    # transient notebook files or another course's intermediate HTML.
    with TemporaryDirectory(prefix=f"{code}-") as temp:
        render(code, Path(temp), modules, pages, preview)


def render(code, work, modules, pages, preview):
    prepare(code, work, modules, pages, preview)
    print(f"Rendering {code}", flush=True)
    log = work / "render.log"
    with log.open("w") as out:
        result = subprocess.run(["quarto", "render"], cwd=work, stdout=out, stderr=subprocess.STDOUT)
    if result.returncode:
        raise RuntimeError(f"{code}: {log.read_text()[-3000:]}")
    output = work / "_site"
    check(output, code, modules, pages, preview)
    destination = SITE / code
    if destination.exists():
        shutil.rmtree(destination)
    shutil.move(output, destination)
    print(f"Checked {code}: {len(pages)} lessons", flush=True)


def check_storage(code, slug, manifest, preview=False):
    """Notebook and graded answers share one page within each course."""
    page = f"{code}/{slug}"
    if manifest["course"] != storage_key(code, preview):
        raise ValueError(f"{page}: wrong course key {manifest['course']}")
    entries = manifest["exercises"]
    counts = Counter(item["id"] for item in entries)
    duplicates = sorted(key for key, count in counts.items() if count > 1)
    if duplicates:
        raise ValueError(f"{page}: repeated labels {duplicates}")
    disabled = [item["id"] for item in entries if item.get("save") is not True]
    if disabled:
        raise ValueError(f"{page}: saving disabled for {disabled}")


def check_notebook_names(slug, cells, exercises):
    """In Jupyter the examples and exercise functions share one Python namespace."""
    functions = set()
    for task in exercises:
        name = re.search(r"^def (\w+)\(", task["starter"], re.M)[1]
        if name in functions:
            raise ValueError(f"{slug}: repeated exercise function {name}")
        functions.add(name)
    for cell in cells:
        symbols = symtable.symtable(cell["code"], slug, "exec").get_symbols()
        for symbol in symbols:
            if symbol.get_name() in functions and (symbol.is_assigned() or symbol.is_imported()):
                raise ValueError(f"{slug}: example overwrites exercise function {symbol.get_name()}")


def check_publication(path, preview):
    html = path.read_text(encoding="utf8")
    if ("Forhåndsvisning" in html) != preview or (NOINDEX in html) != preview:
        raise ValueError(f"Wrong publication settings in {path}")
    return html


def check(output, code, modules, pages, preview=False):
    lessons = [f"pages/{p.stem}.html" for p in pages]
    if {p.relative_to(output).as_posix() for p in (output / "pages").glob("*.html")} != set(lessons):
        raise ValueError(f"{code}: wrong lesson set")
    search = json.loads((output / "search.json").read_text())
    if {entry["href"].split("#", 1)[0] for entry in search} != {"index.html", *lessons}:
        raise ValueError(f"{code}: search index does not match the course pages")
    drafts = {p for m in modules if m.get("draft") for p in m["paths"].values()}
    home = output / "index.html"
    check_publication(home, preview)
    links = Links(home)
    assert "../" in links.urls, f"{code}: missing link to the catalogue"
    assert "bidragsytere" in links.ids, code
    assert "https://creativecommons.org/licenses/by-sa/4.0/deed.en" in links.urls, code
    assert links.sidebar == ["./index.html", *["./" + url for url in lessons]], code
    assert links.overview == ["./" + url for url in lessons[1:]], code
    assert all(anchor(m) in links.ids for m in modules), code
    figures = {"surfaces": "level", "partials": "slope", "extrema": "saddle", "taylor": "plane"}
    figures.update(constraints="road", rules="clock", impulse="circuit")
    for filename in ("charts.js", "geometry.js", "signals.js", "tones.js"):
        assert (output / "figures" / filename).read_bytes() == (ROOT / "figures" / filename).read_bytes()
    for source in pages:
        slug = source.stem.split("-", 2)[2]
        text = check_publication(output / "pages" / f"{source.stem}.html", preview)
        expected = [figures[slug]] if slug in figures and source not in drafts else []
        assert re.findall(r'data-explore="([^"]+)"', text) == expected, (code, slug)
        if expected:
            script = "signals" if expected[0] in ("clock", "circuit") else "geometry"
            assert f'src="../figures/{script}.js"' in text, (code, slug)
        if slug == "fft":
            assert 'src="../figures/tones.js"' in text, code
            assert re.findall(r'data-tone="(\w+)"', text) == ["both", "low", "high", "half"], code
        manifest = json.loads(re.search(r'id="ctm-store-manifest">([^<]+)</script>', text)[1])
        check_storage(code, slug, manifest, preview)
        marker = "globalThis.qpyodideCellDetails = "
        cells = json.JSONDecoder().raw_decode(text.split(marker, 1)[1])[0] if marker in text else []
        for cell in cells:
            if "matplotlib" in cell["code"]:
                assert cell["options"]["code-fold"] == "show", (code, slug, cell["options"]["label"])
        if code == "imag2024" and slug == "grid":
            assert any("−u″(x) = 12x²" in cell["options"]["task"] for cell in cells), slug
        graded = [e for e in manifest["exercises"] if e["component"] == "py-exercise"]
        tasks = [json.loads(data) for data in re.findall(r"__pyExercises \|\| \[\]\).push\((.*)\);", text)]
        assert len(tasks) == len(graded), (code, slug)
        check_notebook_names(slug, cells, tasks)
        if source == GUIDE:
            assert "qpyodide-insertion-location-" in text
            continue
        assert len(graded) == (1 if source in drafts else 5), slug
        assert all(e.get("quiz") == "basic-python" for e in graded)
        assert 'id="basicpython"' in text and "py-exercise-feedback.js" in text, slug
        if source in drafts:
            assert "Prøveinnhold" in text and "## RIGHT ##" not in text, slug
            assert text.count('role="tabpanel"') == 4, slug


def catalogue(codes, preview=False):
    groups = []
    for campus, name in CAMPUS.items():
        items = []
        for code in sorted(c for c in codes if c[3] == campus):
            modules, _ = plan(code)
            subjects = [menu_title(m) for m in modules if m["key"] != "felles"]
            label = " og ".join([subjects[0], *[s.lower() for s in subjects[1:]]])
            items.append(f'<li><a href="{code}/"><strong>{code.upper()}</strong>'
                         f'<span>{escape(label)}</span></a></li>')
        if items:
            groups.append(f"<section><h2>{name}</h2><ul>{''.join(items)}</ul></section>")
    template = (ROOT / "scripts/catalogue.html").read_text()
    template = template.replace("<!--ROBOTS-->", NOINDEX if preview else "")
    template = template.replace("<!--BADGE-->", "Forhåndsvisning · " if preview else "")
    (SITE / "index.html").write_text(template.replace("<!--COURSES-->", "\n".join(groups)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("codes", nargs="*")
    parser.add_argument("--jobs", type=int, default=1)
    parser.add_argument("--preview", action="store_true", help="Label the development site and separate saved work")
    parser.add_argument("--check", action="store_true", help="Check an existing build without rendering")
    args = parser.parse_args()
    codes = args.codes or sorted(p.stem for p in COURSES.glob("*.yml"))
    if len(set(codes)) != len(codes):
        parser.error("Duplicate course code")
    SITE.mkdir(exist_ok=True)
    if args.check:
        for code in codes:
            check(SITE / code, code, *plan(code), preview=args.preview)
    else:
        with ThreadPoolExecutor(max_workers=args.jobs) as pool:
            list(pool.map(partial(build, preview=args.preview), codes))
        catalogue(codes, args.preview)
    check_publication(SITE / "index.html", args.preview)
    verify(SITE, codes)


if __name__ == "__main__":
    main()
