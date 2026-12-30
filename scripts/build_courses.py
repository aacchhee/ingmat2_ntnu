"""Build one or more standalone courses. Each has its own Quarto project."""
import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from functools import partial
from html import escape, unescape
import importlib.util
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import symtable
import sys
from tempfile import TemporaryDirectory
from threading import Lock

import yaml
from chapters import GUIDE, chapter_folder, include
from course_links import Links, verify
from overview import ROOT, module, read_yaml, tables
from page_versions import stamp_pages

COURSES = ROOT / "courses"
SITE = ROOT / "site"
CAMPUS = {"a": "Ålesund", "t": "Trondheim", "g": "Gjøvik"}
NOINDEX = '<meta name="robots" content="noindex">'
ANSI = re.compile(r"\x1b\[[0-9;]*[A-Za-z]")
PRINT = Lock()  # one course log at a time with --jobs


def menu_title(m):
    # Mark draft modules where only the module title is shown.
    return f'{m["title"]} (prøveinnhold)' if m.get("draft") else m["title"]


def storage_key(code, preview):
    return f"ingmat2-preview-{code}" if preview else f"ingmat2-{code}"


def plan(code):
    if not re.fullmatch(r"ima[atg]20\d\d", code):
        raise ValueError(f"Invalid course code: {code}")
    config = read_yaml(COURSES / f"{code}.yml")
    names = config.get("modules") if isinstance(config, dict) else None
    if not isinstance(names, list) or not names:
        raise ValueError(f"courses/{code}.yml: skriv modulene til emnet som en liste under modules:")
    modules = [module(name) for name in names]
    # Two variants of one subject would give two pages with the same name, such as pages/pde-01-....html.
    twice = sorted(key for key, count in Counter(m["key"] for m in modules).items() if count > 1)
    if twice:
        raise ValueError(f"courses/{code}.yml: {', '.join(twice)} står mer enn én gang. "
                         "Velg én variant av hvert fag.")
    pages = [GUIDE]
    for m in modules:
        pages.extend(m["paths"].values())
    return modules, pages


def gjovik_foundation(modules):
    """Pages that use the Gjøvik exercises and local 3D boards."""
    return {path for m in modules if m["name"] in ("felles/g", "felles/g2024")
            for path in m["paths"].values()}


def homepage(code, modules):
    note = " Modulene merket *Prøveinnhold* er under utvikling." if any(m.get("draft") for m in modules) else ""
    practice = ""
    if gjovik_foundation(modules):
        practice = (" I fellesmodulen kan du sjekke svaret underveis. "
                    "I **Regn for hånd** får du åtte oppgaver per kapittel. "
                    "Skriv mellomregningene på papir og sjekk svarene på skjermen.")
    if code == "imag2024":
        practice += """

**Matematikkdagen.** Bruk omtrent en time på en felles start. Tegn et eksempel,
forutsi en verdi og prøv koden sammen. Bruk resten av dagen på prosjektet.
Endre én ting og forklar avviket. Dere kan bruke tallene på siden uten utstyr.
Ukesoppgaver og eksamenstrening er frivillig øving etterpå.

- **Tre prosjektdager i fellesmodulen.** Lag et kart første dag (kapittel 1).
  Velg en sti og let etter topper og bunner andre dag (2 og 3).
  Prøv anslaget mot en ny måling tredje dag (4).
- **To bolker på tre uker i PDE.** Ta ett kapittel i uka. Gå fra temperaturtabell
  til likevekt i en plate (1–3). Følg så varme, transport og bølger i tid (4–6).
- **Fem uker i diskret matematikk.** Start i første fane i ett nytt kapittel
  hver uke. Prøv ukas metode i samme prosjekt før dere går videre til øving.
"""
    links = [f"[Matematikkverksted](pages/{GUIDE.name})"]
    links.extend(f'[{m["title"]}](#{m["key"]})' for m in modules)
    return f"""---
title: "{code.upper()} · Matematikk 2"
subtitle: "{CAMPUS[code[3]]}"
---

[← Alle emner](../){{.all-courses}}

{' · '.join(links)}

Velg et kapittel i tabellene. I **Basic python** kan du prøve deg på oppgavene
og få tilbakemelding.{practice}{note}

{tables(modules)}
## Matematikkverksted {{#arbeid-med-python}}

[Måledata](pages/{GUIDE.name}#measurements) · [Utforsk flater](pages/{GUIDE.name}#surface-explorer) · [Kjør Python](pages/{GUIDE.name}#run) · [Skriv matematiske svar](pages/{GUIDE.name}#math-answers) · [Få KI-hjelp](pages/{GUIDE.name}#ai-help)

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
    shutil.copy2(ROOT / "scripts/figure-scripts.lua", work / "scripts")
    shutil.copy2(ROOT / "scripts/reading-modes.lua", work / "scripts")
    shutil.copy2(ROOT / "styles.css", work)
    config = read_yaml(ROOT / "_quarto.yml")
    if not gjovik_foundation(modules):
        config["project"]["resources"].remove("figures/jsxgraph3d/*")
        config["project"]["resources"].append("figures/jsxgraph3d/LICENSE*")
    # The root project renders modules/ for quarto preview; a course renders its own pages/ copy.
    config["project"]["render"] = ["index.qmd", "pages/*.qmd"]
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
    (work / "_quarto.yml").write_text(yaml.safe_dump(config, sort_keys=False, allow_unicode=True), encoding="utf-8")
    (work / "index.qmd").write_text(homepage(code, modules), encoding="utf-8")
    drafts = {p for m in modules if m.get("draft") for p in m["paths"].values()}

    selected = {p.stem for p in pages}

    # The shared chapters link to a different pair of tabs in the Gjøvik grid lesson.
    gjovik_grid = any(ROOT / "modules/pde" / variant / "pde-02-grid.qmd" in pages for variant in ("g", "g2024"))

    def related(match):
        # Omit optional sister links to chapters excluded from the course.
        parts = match[0].split(" · ")
        keep = []
        for part in parts[1:]:
            target = re.search(r"\(([^()]+)\.qmd", part)
            if not target or target[1] in selected:
                if gjovik_grid:
                    part = part.replace("pde-02-grid.qmd#derivatives", "pde-02-grid.qmd#first-derivative")
                    part = part.replace("pde-02-grid.qmd#differences", "pde-02-grid.qmd#second-derivative")
                keep.append(part)
        return " · ".join([parts[0], *keep]) if keep else ""

    for source in pages:
        text = source.read_text(encoding="utf-8")
        if source != GUIDE:  # The guide is part of the shared site files.
            folder = chapter_folder(source)
            if folder.is_dir():  # a chapter without tab files has no folder; Quarto names a missing include
                shutil.copytree(folder, work / folder.relative_to(ROOT))
        text = re.sub(r"^\*\*Se også\*\* · .+$", related, text, flags=re.M)
        if source in drafts:
            text = text.replace("::: {.panel-tabset}", "*Prøveinnhold · Dette kapitlet er under utvikling.*\n\n::: {.panel-tabset}", 1)
        if preview:
            lines = []
            for line in text.splitlines(keepends=True):
                lines.append(line)
                target = include(line, source)
                if target and target[1].suffix == ".md":
                    path = target[1].relative_to(ROOT).as_posix()
                    lines.append(f"\n[Rediger fanen på GitHub](https://github.com/aacchhee/ingmat2_ntnu/edit/dev/{path})\n\n")
            text = "".join(lines)
        (work / "pages" / source.name).write_text(text, encoding="utf-8")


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
    with log.open("w", encoding="utf-8") as out:
        result = subprocess.run(["quarto", "render"], cwd=work, stdout=out, stderr=subprocess.STDOUT)
    if result.returncode:
        # Name the chapter the teacher edits, not its copy in the temporary course project.
        sources = {f"pages/{p.name}": p.relative_to(ROOT).as_posix() for p in pages}
        log = ANSI.sub("", log.read_text(encoding="utf-8", errors="replace"))
        raise RenderFailed(code, log, work, sources)
    output = work / "_site"
    check(output, code, modules, pages, preview)
    stamp_pages(output)
    destination = SITE / code
    if destination.exists():
        shutil.rmtree(destination)
    shutil.move(output, destination)
    print(f"Checked {code}: {len(pages)} lessons", flush=True)


class RenderFailed(ValueError):
    """Quarto stopped. Print the whole log now; the one-line summary comes last, from main()."""

    def __init__(self, code, log, work, sources):
        page, lines = None, log.splitlines()
        first = next((i for i, line in enumerate(lines) if re.match(r"\s*(ERROR|Error)\b", line)), len(lines))
        for line in lines[:first]:
            started = re.match(r"\s*\[\s*\d+/\d+\]\s+(\S+)", line)
            page = started[1] if started else page
        # The first error line, then the lines it introduces: after a colon, or indented below it.
        message, previous = [], ""
        for raw in lines[first:first + 8]:
            line = raw.strip()
            if not line or line.startswith(("stack traceback", "Stack trace:")):
                break
            if previous and not previous.endswith(":") and not raw[:1].isspace():
                break
            if not line.startswith("Error running filter"):
                message.append(line)
            previous = line
        summary = " ".join(message) or (lines[first].strip() if first < len(lines) else "se loggen over")
        for folder in {f"{work}/", f"{work.resolve()}/"}:
            summary = summary.replace(folder, "")
        named = re.search(r"\bpages/[\w.-]+\.qmd\b", summary)  # e.g. a missing include names its page
        page = page or (named and named[0])
        for copy, source in sources.items():
            summary = re.sub(rf"\b{re.escape(copy)}\b", lambda _, source=source: source, summary)
        with PRINT:
            print(f"\n----- Quarto-loggen for {code} -----\n{log.rstrip()}\n----- slutt på loggen for {code} -----",
                  flush=True)
        if page in sources and sources[page] != page:
            where = f" på {sources[page]} ({page} i emnet)"
        else:
            where = f" på {page}" if page else ""
        super().__init__(f"{code}: Quarto stoppet{where}: {summary}")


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
        match = re.search(r"^def (\w+)\(", task["starter"], re.M)
        if not match:  # an exercise without a function, e.g. `n = 0` tested with `assert n == 4`
            continue
        name = match[1]
        if name in functions:
            raise ValueError(f"{slug}: repeated exercise function {name}")
        functions.add(name)
    for cell in cells:
        try:
            symbols = symtable.symtable(cell["code"], slug, "exec").get_symbols()
        except SyntaxError:  # a window that shows a syntax error on purpose defines no names
            continue
        for symbol in symbols:
            if symbol.get_name() in functions and (symbol.is_assigned() or symbol.is_imported()):
                raise ValueError(f"{slug}: example overwrites exercise function {symbol.get_name()}")


def check_publication(path, preview):
    html = path.read_text(encoding="utf-8")
    if ("Forhåndsvisning" in html) != preview or (NOINDEX in html) != preview:
        raise ValueError(f"Wrong publication settings in {path}")
    return html


def check(output, code, modules, pages, preview=False):
    lessons = [f"pages/{p.stem}.html" for p in pages]
    if {p.relative_to(output).as_posix() for p in (output / "pages").glob("*.html")} != set(lessons):
        raise ValueError(f"{code}: wrong lesson set")
    search = json.loads((output / "search.json").read_text(encoding="utf-8"))
    if {entry["href"].split("#", 1)[0] for entry in search} != {"index.html", *lessons}:
        raise ValueError(f"{code}: search index does not match the course pages")
    drafts = {p for m in modules if m.get("draft") for p in m["paths"].values()}
    home = output / "index.html"
    check_publication(home, preview)
    links = Links(home)
    assert "../" in links.urls, f"{code}: forsiden mangler lenken til alle emnene"
    if "https://creativecommons.org/licenses/by-sa/4.0/deed.en" not in links.urls:
        raise ValueError("_quarto.yml: bunnteksten (page-footer) må lenke til CC BY-SA 4.0, "
                         "https://creativecommons.org/licenses/by-sa/4.0/deed.en")
    assert links.sidebar == ["./index.html", *["./" + url for url in lessons]], code
    assert links.overview == ["./" + url for url in lessons[1:]], code
    assert all(m["key"] in links.ids for m in modules), code
    for script in sorted((ROOT / "figures").glob("*.js")):  # resources in _quarto.yml
        copy = output / "figures" / script.name
        if not copy.is_file() or copy.read_bytes() != script.read_bytes():
            raise ValueError(f"{code}: figures/{script.name} er ikke kopiert til emnet (se resources i _quarto.yml)")
    foundation = gjovik_foundation(modules)
    if foundation:
        # The applets load the board and its local assets at run time.
        for asset in (ROOT / "figures/jsxgraph3d").iterdir():
            copy = output / asset.relative_to(ROOT)
            if asset.is_file() and (not copy.is_file() or copy.read_bytes() != asset.read_bytes()):
                raise ValueError(f"{code}: mangler uendret kopi av {asset.name}")
    # The workshop is shared by all campuses. Quarto installs the lazy scene
    # resources separately from the Gjøvik boards, even in the other courses.
    # The scene filter fingerprints its complete runtime before page stamping.
    loaders = list(output.glob("site_libs/quarto-contrib/jsxgraph-linked-*/linked-loader.js"))
    if len(loaders) != 1:
        raise ValueError(f"{code}: forventet én versjon av flateutforskeren, fant {len(loaders)}")
    linked = loaders[0].parent
    for asset in ("jsxgraphcore.js", "jsxgraph.css", "jsxgraph-surface.js", "explorer.css", "scenes.json"):
        copy = linked / asset
        if not copy.is_file() or copy.read_bytes() != (ROOT / "figures/jsxgraph3d" / asset).read_bytes():
            raise ValueError(f"{code}: kontroller {asset} for flateutforskeren")
    for source in pages:
        slug = source.stem.split("-", 2)[2]
        text = check_publication(output / "pages" / f"{source.stem}.html", preview)
        if source == GUIDE and 'id="qpyodide-data"' not in text:
            raise ValueError(f"{code}: måledata i Matematikkverksted mangler leseren fra ctm_data")
        if code == "imag2024" and source != GUIDE:
            # No optional sister chapters here. A filtered-out link is invisible to verify().
            original = source.read_text(encoding="utf-8")
            for chapter, fragment in re.findall(r"\]\(([\w-]+)\.qmd(#[\w-]+)?\)", original):
                if f'href="../pages/{chapter}.html{fragment}"' not in text:
                    raise ValueError(f"{code}: mangler lenken til {chapter}{fragment} i {source.name}")
        if source in foundation and slug == "surfaces":
            for tag, attr in [("div", "data-probe"), ("circle", "data-tip"), ("button", "data-measure"),
                              ("div", "data-motors"), ("circle", "data-position"), ("button", "data-motor")]:
                if not re.search(rf"<{tag} [^>]*\b{attr}\b", text):
                    raise ValueError(f"{code}: kontroller målespissen i {source.name} ({attr})")
        if source == GUIDE or source in foundation:
            scenes = [json.loads(unescape(data)) for data in re.findall(r'data-linked="([^"]+)"', text)]
            if not any(s["scene"] == "explorer" and s["lang"] == "nb" for s in scenes):
                raise ValueError(f"{code}: mangler norsk flateutforsker i {source.name}")
        manifest = json.loads(re.search(r'id="ctm-store-manifest">([^<]+)</script>', text)[1])
        links = re.findall(r'href="https://github.com/aacchhee/ingmat2_ntnu/edit/dev/([^"]+)"', text)
        expected = [item[1].relative_to(ROOT).as_posix() for line in source.read_text(encoding="utf-8").splitlines()
                    if (item := include(line, source)) and item[1].suffix == ".md"] if preview else []
        if links != expected:
            raise ValueError(f"{code}: kontroller redigeringslenkene i {source.name}")
        check_storage(code, slug, manifest, preview)
        if source in foundation:
            # Debugging windows can belong to a quiz without contributing points.
            counts = Counter(e.get("quiz") for e in manifest["exercises"]
                             if e["component"] in ("math-exercise", "py-exercise"))
            if counts["by-hand"] != 8 or counts["basic-python"] != 5:
                raise ValueError(f"{code}/{slug}: forventet 8 oppgaver for hånd og 5 i Basic python")
        marker = "globalThis.qpyodideCellDetails = "
        cells = json.JSONDecoder().raw_decode(text.split(marker, 1)[1])[0] if marker in text else []
        graded = [e for e in manifest["exercises"] if e["component"] == "py-exercise"]
        tasks = [json.loads(data) for data in re.findall(r"__pyExercises \|\| \[\]\).push\((.*)\);", text)]
        assert len(tasks) == len(graded), (code, slug)
        check_notebook_names(slug, cells, tasks)
        if source in drafts:
            assert "Prøveinnhold" in text and "## RIGHT ##" not in text, slug


def catalogue(codes, preview=False):
    groups = []
    for campus, name in CAMPUS.items():
        items = []
        for code in sorted(c for c in codes if c[3] == campus):
            modules, _ = plan(code)
            subjects = [menu_title(m) for m in modules if m["key"] != "felles"] or [menu_title(m) for m in modules]
            label = " og ".join([subjects[0], *[s.lower() for s in subjects[1:]]])
            items.append(f'<li><a href="{code}/"><strong>{code.upper()}</strong>'
                         f'<span>{escape(label)}</span></a></li>')
        if items:
            groups.append(f"<section><h2>{name}</h2><ul>{''.join(items)}</ul></section>")
    template = (ROOT / "scripts/catalogue.html").read_text(encoding="utf-8")
    template = template.replace("<!--ROBOTS-->", NOINDEX if preview else "")
    template = template.replace("<!--BADGE-->", "Forhåndsvisning · " if preview else "")
    (SITE / "index.html").write_text(template.replace("<!--COURSES-->", "\n".join(groups)), encoding="utf-8")


def setup_problems():
    """What scripts/check-setup.py reports. Course builds skip Quarto's pre-render, so ask it here."""
    spec = importlib.util.spec_from_file_location("check_setup", ROOT / "scripts/check-setup.py")
    check_setup = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(check_setup)
    return list(check_setup.problems())


def stop(message):
    """End with a short message instead of a traceback. DEBUG=1 keeps the traceback."""
    if os.environ.get("GITHUB_ACTIONS"):
        print("::error::" + message.replace("%", "%25").replace("\r", "").replace("\n", "%0A"), flush=True)
    sys.exit(message)


def main():
    try:
        run()
    except (ValueError, AssertionError) as error:
        if os.environ.get("DEBUG") == "1":
            raise
        if isinstance(error, AssertionError):  # the build script's own checks of a built course
            stop(f"{error}: en kontroll av det ferdige emnet feilet (kjør med DEBUG=1 for detaljer)")
        stop(str(error) or f"{type(error).__name__} (kjør med DEBUG=1 for detaljer)")


def run():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("codes", nargs="*")
    parser.add_argument("--jobs", type=int, default=1)
    parser.add_argument("--preview", action="store_true", help="Label the development site and separate saved work")
    args = parser.parse_args()
    codes = args.codes or sorted(p.stem for p in COURSES.glob("*.yml"))
    if len(set(codes)) != len(codes):
        parser.error("Duplicate course code")
    problems = setup_problems()
    if problems:
        raise ValueError("\n".join(problems))
    SITE.mkdir(exist_ok=True)
    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        list(pool.map(partial(build, preview=args.preview), codes))
    catalogue(codes, args.preview)
    check_publication(SITE / "index.html", args.preview)
    stamp_pages(SITE, catalogue=True)
    # Name the chapter a teacher edits next to each built page in the list of broken links.
    sources = {f"{code}/pages/{p.stem}.html": p.relative_to(ROOT).as_posix() for code in codes for p in plan(code)[1]}
    verify(SITE, codes, sources)


if __name__ == "__main__":
    main()
