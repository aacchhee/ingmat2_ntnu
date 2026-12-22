"""Check the chapter files: tab title numbers, the files the tabs show, and code blocks that never close.

Reads every chapter under modules/ and the Python guide in pages/, and lists every problem with
file and line:

- a tab title in a subject chapter starts with the chapter and tab number, for example
  «## 4.3 Fra hopp til impulser» for the third tab of chapter 4 (the guide has no numbers);
- a tab file has no ## heading, since Quarto would show it as an extra tab without a number;
- Quarto reads every include line, and every file the chapter includes (in a tab or above or below
  the tabs) and every figure under /_includes/ (.svg, .html, .webp) exists, also when the chapter is
  built in a course;
- those files lie in the chapter's own tab folder or in _includes/site/, the only folders of
  _includes/ a course build copies for the chapter (a chapter copied from at/ to g/ must point to g/);
- every tab file (.md) in a tab folder _includes/<fag>/<sted>/<kapittel>/ is shown by a chapter, so
  that an edit to it reaches the students (a tab folder copied to g/ needs its chapter file in g/ too);
- every code block is closed.

    python scripts/check-chapters.py
"""
import re
import sys

from chapters import GUIDE, SITE_INCLUDES, chapter_folder, include, prose
from chapters import ROOT, Unclosed, fenced, relative
from overview import MODULES

FIGURE = re.compile(r"/(_includes/[\w/-]+\.(?:svg|html|webp))\b")
EXAMPLE = "{{< include /_includes/…/fil.md >}}"


def tabs(lines):
    """(line, title, [(line, text), ...]) for each tab of the chapter's .panel-tabset."""
    found, depth = [], 0
    for number, line in enumerate(lines, 1):
        if depth == 0:
            if found:  # the tabset has closed
                break
            depth = 1 if re.match(r":{3,}\s*\{\.panel-tabset\b", line) else 0
        elif re.fullmatch(r":{3,}\s*", line):
            depth -= 1
        elif line.startswith(":::"):
            depth += 1
        elif depth == 1 and line.startswith("## "):
            found.append((number, line[3:].strip(), []))
        elif found:
            found[-1][2].append((number, line))
    return found


def top_level(lines):
    """(line, text) for the lines of a tab file outside ::: divs: a ## inside a callout is not a tab."""
    depth = 0
    for number, line in enumerate(lines, 1):
        if re.fullmatch(r":{3,}\s*", line):
            depth -= 1
        elif line.startswith(":::"):
            depth += 1
        elif depth <= 0:
            yield number, line


def references(numbered, chapter, name):
    """The files the lines show, as (line, path as written, file), and the problems of their include lines.

    `chapter` is the page Quarto builds, `name` the file the lines come from.
    """
    found, problems = [], []
    for number, line in numbered:
        read = include(line, chapter)
        if read:
            found.append((number, *read))
            # A course copies the chapter to pages/, so only a path from the project root works in both places.
            if not read[0].startswith("/") and chapter.parent != GUIDE.parent:
                problems.append(f"{name}:{number}: skriv stien fra prosjektroten, for eksempel {EXAMPLE} – "
                                f"{read[0]} finnes ikke når kapitlet bygges i et emne")
        elif "{{<" in line and "include" in line and "{{{<" not in line:
            problems.append(f"{name}:{number}: Quarto leser ikke denne include-linjen – skriv {EXAMPLE} "
                            "alene på linjen, med ett mellomrom etter {{< og før >}}")
        found += [(number, "/" + match[1], ROOT / match[1]) for match in FIGURE.finditer(line)
                  if not (read and read[0] == "/" + match[1])]
    return found, problems


def elsewhere(found, source, name, tab):
    """The problems of the files in `found` that a course build does not copy for the chapter `source`."""
    folder = chapter_folder(source)
    return [f"{name}:{at}: {written} ligger utenfor kapitlets fanemappe {relative(folder)}/ ({tab}) – "
            f"et emne tar bare med den og _includes/site/, så skriv for eksempel /{relative(folder / path.name)}"
            for at, written, path in found if not {folder, SITE_INCLUDES} & set(path.parents)]


def check(source):
    """The problems of one chapter, its number of tabs and the files it shows."""
    chapter = relative(source)
    try:
        folder = chapter_folder(source)
    except ValueError as error:  # a chapter outside modules/<fag>/<sted>/
        return [str(error)], 0, set()
    try:  # a ## line inside a code block is not a tab
        lines = prose(source.read_text(encoding="utf-8"), chapter)
    except Unclosed as error:  # its tab files are not reported as unshown as well
        return [str(error)], 0, set(folder.rglob("*.md"))
    number = re.match(r"\d+", folder.name)
    problems, found, seen, parts = [], tabs(lines), set(), []
    for position, (line, title, body) in enumerate(found, 1):
        label = re.sub(r"\s*\{[^{}]*\}$", "", title)  # without {#mål quiz=...}
        if source != GUIDE and number and not title.startswith(f"{int(number[0])}.{position} "):
            problems.append(f"{chapter}:{line}: fanetittelen «{label}» må begynne med «{int(number[0])}.{position} »")
        parts.append((f"fanen «{label}»", body, True))
    # The chapter file can also include a file above or below the tabs, for example an introduction.
    inside = {at for _, body, _ in parts for at, _ in body}
    parts.append(("utenfor fanene", [(at, line) for at, line in enumerate(lines, 1) if at not in inside], False))
    for where, numbered, tab in parts:
        files, wrong = references(numbered, source, chapter)
        problems += wrong + elsewhere(files, source, chapter, where)
        seen.update(path for _, _, path in files)
        for at, written, path in files:
            if not path.is_file():
                problems.append(f"{chapter}:{at}: {written} finnes ikke ({where})")
                continue
            if path.suffix != ".md":
                continue
            name = relative(path)  # an included file: its headings, figures and code blocks
            try:
                content = prose(path.read_text(encoding="utf-8"), name)
            except Unclosed as error:
                problems.append(str(error))
                continue
            problems += [f"{name}:{inner}: «{text.strip()}» blir en egen fane uten nummer – "
                         "bruk ### for overskrifter i en fane"
                         for inner, text in top_level(content) if tab and text.startswith("## ")]
            problems += [f"{name}:{inner}: bruk én kolonne og legg kodevinduet under forklaringen"
                         for inner, text in enumerate(content, 1)
                         if re.match(r":{3,}\s*\{[^}]*\.(?:grid|columns|g-col-\S+)\b", text)]
            shown, wrong = references(enumerate(content, 1), source, name)
            seen.update(figure for _, _, figure in shown)
            problems += wrong + elsewhere(shown, source, name, f"{where} i {chapter}")
            problems += [f"{name}:{inner}: {written} finnes ikke ({where} i {chapter})"
                         for inner, written, figure in shown if not figure.is_file()]
    return problems, len(found), seen


def unshown(chapters, seen):
    """The problems of the tab files that no chapter shows, for example in a tab folder copied to g/ without its chapter."""
    owners = {}
    for source in chapters:
        try:
            owners[chapter_folder(source)] = relative(source)
        except ValueError:  # reported by check()
            pass
    problems = []
    for folder in sorted(path for path in (ROOT / "_includes").glob("*/*/*") if path.is_dir()):
        missing = [path for path in sorted(folder.rglob("*.md")) if path not in seen]
        if folder in owners:
            problems += [f"{relative(path)}: {owners[folder]} viser ikke denne fanefilen – "
                         "skriv en include-linje for den der, eller fjern filen hvis ingen fane skal vise den"
                         for path in missing]
        elif missing:
            subject, campus = folder.relative_to(ROOT / "_includes").parts[:2]
            problems.append(f"{relative(folder)}/: ingen kapitler viser fanene her – kapittelfilen "
                            f"modules/{subject}/{campus}/{subject}-{folder.name}.qmd, som skal vise dem, finnes ikke")
    return problems


def main():
    chapters = [GUIDE, *sorted(MODULES.rglob("*.qmd"))]
    problems, count, seen = [], 0, set()
    for source in chapters:
        found, tabs_in_chapter, shown = check(source)
        problems += found
        count += tabs_in_chapter
        seen |= shown
    problems += unshown(chapters, seen)
    if not problems:
        totals = {"{.py-exercise}": 0, "{.pyodide-python}": 0}
        for path in seen.union(chapters):
            if path.suffix not in (".md", ".qmd"):
                continue
            for _, _, info in fenced(path.read_text(encoding="utf-8"), relative(path)):
                if info.strip() in totals:
                    totals[info.strip()] += 1
                elif info.strip() in ("{py-exercise}", "{pyodide-python}"):
                    problems.append(f"{relative(path)}: bruk punktum foran navnet i {info}")
        for kind, minimum in (("{.py-exercise}", 200), ("{.pyodide-python}", 222)):
            if totals[kind] < minimum:
                problems.append(f"{kind}: fant {totals[kind]} kodeblokker, ventet minst {minimum}")
    if problems:
        print("\n".join(dict.fromkeys(problems)))  # the same message from two chapters is printed once
        sys.exit(1)
    print(f"Fanetitlene og filene i {len(chapters)} kapitler ({count} faner) er i orden.")


if __name__ == "__main__":
    main()
