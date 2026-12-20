"""Read the exercise and Python-window blocks of a lesson in both fence forms.

The lessons write a graded exercise as ```{py-exercise} and a Python window as
```{pyodide-python}. The dot form ```{.py-exercise} / ```{.pyodide-python} gives
the same exercise and window and is an ordinary code block for every Quarto
version, but pyodide-interaktiv reads ```{.pyodide-python} only from a newer CTM
Assessment pin than b5b607f. Every check reads blocks through this module
instead of matching one spelling.

  python scripts/fences.py            # count the blocks of each form in the lessons
  python scripts/fences.py --migrate  # maintainers, once the pin reads the dot form

A migration rewrites older openings to the dot form. Only the opening line
changes. Labels, options, code and every other fence stay as they are.
"""
import argparse
import re
import sys
from collections import Counter
from pathlib import Path
from typing import NamedTuple

KINDS = ("py-exercise", "pyodide-python")
ROOT = Path(__file__).resolve().parents[1]
_FENCE = re.compile(r"^(`{3,})(.*)$")


class Block(NamedTuple):
    kind: str     # "py-exercise" or "pyodide-python"
    form: str     # "dot" or "bare"
    opening: str  # the opening line without its newline
    body: str     # the lines between the fences, each ending with a newline
    line: int     # line number of the opening fence, from 1


def kind_of(info):
    """(kind, form) of a fence's info string, or (None, None) for any other block."""
    info = info.strip()
    if not (info.startswith("{") and info.endswith("}")):
        return None, None
    inner = info[1:-1].strip()
    if inner in KINDS:
        return inner, "bare"
    classes = [token[1:] for token in inner.split() if token.startswith(".")]
    for kind in KINDS:
        if kind in classes:
            return kind, "dot"
    return None, None


class Unclosed(ValueError):
    """A code block without its closing fence. The message names the file, when known, and the line."""


def fenced(text, name=""):
    """(opening index, closing index, info string) of every code block, with lines counted from 0.

    A block opens at the start of a line with three or more backticks and closes
    at the next line of at least as many backticks and nothing else. Blocks
    inside another code block, such as a Markdown example, are not listed.
    `name` is the file named in the message when a block is never closed.
    """
    lines = text.splitlines()
    i = 0
    while i < len(lines):
        match = _FENCE.match(lines[i])
        if not match:
            i += 1
            continue
        ticks = len(match[1])
        end = i + 1
        while end < len(lines) and not re.fullmatch(rf"`{{{ticks},}}[ \t]*", lines[end]):
            end += 1
        if end == len(lines):
            where = f"{name}:{i + 1}" if name else f"linje {i + 1}"
            raise Unclosed(f"{where}: kodeblokken lukkes ikke – legg til {match[1]} etter koden")
        yield i, end, match[2]
        i = end + 1


def blocks(text, kind=None, name=""):
    """The exercise and window blocks of a lesson, in order. `name` is the file, for messages."""
    found = []
    lines = text.splitlines(keepends=True)
    for start, end, info in fenced(text, name):
        block_kind, form = kind_of(info)
        if block_kind and (kind is None or block_kind == kind):
            found.append(Block(block_kind, form, lines[start].rstrip("\n"), "".join(lines[start + 1:end]), start + 1))
    return found


def bodies(text, kind, name=""):
    """The text inside each block of one kind, as the older regular expressions gave it."""
    return [block.body for block in blocks(text, kind, name)]


def labelled(text, kind="pyodide-python"):
    """(label, code after the label line) for blocks that start with a #| label: line."""
    pairs = []
    for block in blocks(text, kind):
        match = re.match(r"#\| label: (\S+)\n", block.body)
        if match:
            pairs.append((match[1], block.body[match.end():]))
    return pairs


def to_dot(text):
    """The same text with every older opening written in the dot form."""
    lines = text.splitlines(keepends=True)
    for block in blocks(text):
        if block.form == "bare":
            index = block.line - 1
            ending = lines[index][len(block.opening):]
            ticks = len(block.opening) - len(block.opening.lstrip("`"))
            lines[index] = "`" * ticks + "{." + block.kind + "}" + ending
    return "".join(lines)


def relative(path):
    """The path from the repository root, as messages name a file."""
    path = Path(path).resolve()
    return path.relative_to(ROOT).as_posix() if path.is_relative_to(ROOT) else str(path)


def sources(root=ROOT):
    """Every lesson source that can hold an exercise or a Python window."""
    paths = [*sorted((root / "_includes").rglob("*.md")), *sorted((root / "modules").rglob("*.qmd")),
             *sorted((root / "pages").glob("*.qmd")), root / "index.qmd"]
    return [path for path in paths if path.is_file()]


def inventory(paths):
    """Counter of (kind, form) and the files that hold each kind."""
    counts, files = Counter(), {kind: set() for kind in KINDS}
    for path in paths:
        for block in blocks(path.read_text(encoding="utf-8"), name=relative(path)):
            counts[block.kind, block.form] += 1
            files[block.kind].add(path)
    return counts, files


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--migrate", action="store_true", help="rewrite older openings to the dot form")
    args = parser.parse_args()
    paths = [path for path in sources() if not path.is_relative_to(ROOT / "pages")]
    try:
        counts, files = inventory(paths)  # stops with the file and line of a block that is never closed
    except Unclosed as error:
        sys.exit(str(error))
    if args.migrate:
        for path in paths:
            text = path.read_text(encoding="utf-8")
            new = to_dot(text)
            if new != text:
                assert [b._replace(form="dot", opening="") for b in blocks(new)] == \
                       [b._replace(form="dot", opening="") for b in blocks(text)], path
                path.write_text(new, encoding="utf-8")
        counts, files = inventory(paths)
    for kind in KINDS:
        print(f"{kind}: {counts[kind, 'dot']} dot form, {counts[kind, 'bare']} older form, "
              f"in {len(files[kind])} files")


if __name__ == "__main__":
    main()
