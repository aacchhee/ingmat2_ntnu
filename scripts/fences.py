"""Read the exercise and Python-window blocks of a lesson in both fence forms.

Lessons write a graded exercise as ```{.py-exercise} and a Python window as
```{.pyodide-python}. This dot form is an ordinary code block for every Quarto
version. Older lessons write ```{py-exercise} and ```{pyodide-python}. The two
forms give the same exercise and window, so every check reads blocks through
this module instead of matching one spelling.

  python scripts/fences.py            # count the blocks of each form in the lessons
  python scripts/fences.py --migrate  # rewrite older openings to the dot form

Only the opening line changes in a migration. Labels, options, code and every
other fence stay as they are.
"""
import argparse
import re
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


def blocks(text, kind=None):
    """The exercise and window blocks of a lesson, in order.

    A block opens at the start of a line with three or more backticks and closes
    at the next line of at least as many backticks and nothing else. Blocks
    inside another code block, such as a Markdown example, are not counted.
    """
    found = []
    lines = text.splitlines(keepends=True)
    i = 0
    while i < len(lines):
        match = _FENCE.match(lines[i].rstrip("\n"))
        if not match:
            i += 1
            continue
        ticks = len(match[1])
        end = i + 1
        while end < len(lines) and not re.fullmatch(rf"`{{{ticks},}}[ \t]*", lines[end].rstrip("\n")):
            end += 1
        if end == len(lines):
            raise ValueError(f"Unclosed code block at line {i + 1}")
        block_kind, form = kind_of(match[2])
        if block_kind and (kind is None or block_kind == kind):
            found.append(Block(block_kind, form, lines[i].rstrip("\n"), "".join(lines[i + 1:end]), i + 1))
        i = end + 1
    return found


def bodies(text, kind):
    """The text inside each block of one kind, as the older regular expressions gave it."""
    return [block.body for block in blocks(text, kind)]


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


def sources(root=ROOT):
    """Every lesson source that can hold an exercise or a Python window."""
    paths = [*sorted((root / "_includes").rglob("*.md")), *sorted((root / "modules").rglob("*.qmd")),
             *sorted((root / "pages").glob("*.qmd")), root / "index.qmd"]
    return [path for path in paths if path.is_file()]


def inventory(paths):
    """Counter of (kind, form) and the files that hold each kind."""
    counts, files = Counter(), {kind: set() for kind in KINDS}
    for path in paths:
        for block in blocks(path.read_text(encoding="utf8")):
            counts[block.kind, block.form] += 1
            files[block.kind].add(path)
    return counts, files


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--migrate", action="store_true", help="rewrite older openings to the dot form")
    args = parser.parse_args()
    paths = [path for path in sources() if not path.is_relative_to(ROOT / "pages")]
    if args.migrate:
        for path in paths:
            text = path.read_text(encoding="utf8")
            new = to_dot(text)
            if new != text:
                assert [b._replace(form="dot", opening="") for b in blocks(new)] == \
                       [b._replace(form="dot", opening="") for b in blocks(text)], path
                path.write_text(new, encoding="utf8")
    counts, files = inventory(paths)
    for kind in KINDS:
        print(f"{kind}: {counts[kind, 'dot']} dot form, {counts[kind, 'bare']} older form, "
              f"in {len(files[kind])} files")


if __name__ == "__main__":
    main()
