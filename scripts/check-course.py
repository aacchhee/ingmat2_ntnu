"""Check source cells against the rendered CTM pages after quarto render."""
from html.parser import HTMLParser
from pathlib import Path
import json
import re


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.cells = 0

    def handle_starttag(self, tag, attrs):
        if dict(attrs).get("id", "").startswith("qpyodide-insertion-location-"):
            self.cells += 1


def expand(match):
    return (page.parent / match[1]).read_text(encoding="utf8")


root = Path(__file__).resolve().parents[1]
site = root / "_site"
assert (site / "index.html").exists() and (site / "coi-serviceworker.js").exists()
labels = set()
pages = sorted((root / "pages").glob("*.qmd"))
for page in pages:
    source = re.sub(r"\{\{< include (\S+) >\}\}", expand, page.read_text(encoding="utf8"))
    cells = re.findall(r"^```\{pyodide-python\}\n(.*?)^```", source, re.M | re.S)
    html = (site / "pages" / page.with_suffix(".html").name).read_text(encoding="utf8")
    parser = Page()
    parser.feed(html)
    assert parser.cells == len(cells) > 0, (page, parser.cells, len(cells))
    assert "ctm-export.js" in html and "Last ned som Jupyter-notatbok (.ipynb)" in html, page
    for cell in cells:
        compile(cell, str(page), "exec")
        label = re.match(r"#\| label: ([\w-]+)\n", cell)
        assert label and label[1] not in labels, (page, cell[:50])
        labels.add(label[1])
        assert "YOUR_CODE_HERE" not in cell and "to_jshtml(" not in cell, label[1]
        if "animation.FuncAnimation" in cell:
            assert "plt.show()" in cell and "display(ani)" in cell, label[1]

receipt = json.loads((root / ".private-extensions/resolved-repos.json").read_text())
pin = receipt["repositories"]["ctm-assessment"]["commit"]
assert f"ref: {pin}" in (root / "quarto-extensions.yml").read_text()
print(f"{len(pages)} lessons, {len(labels)} Python windows, CTM Assessment {pin}")
