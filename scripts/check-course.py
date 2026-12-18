"""Check source cells against the rendered CTM pages after quarto render."""
from html.parser import HTMLParser
from pathlib import Path
import json
import re
from urllib.parse import unquote, urlsplit


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.cells = 0
        self.tabs = 0
        self.tabsets = 0
        self.targets = 0
        self.ids = set()
        self.links = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.add(attrs["id"])
        self.tabsets += attrs.get("role") == "tablist"
        self.tabs += attrs.get("role") == "tab"
        self.targets += "ctm-tab-target" in attrs.get("class", "").split()
        if tag == "a" and "href" in attrs:
            self.links.append(attrs["href"])
        if attrs.get("id", "").startswith("qpyodide-insertion-location-"):
            self.cells += 1


def expand(match):
    return (page.parent / match[1]).read_text(encoding="utf8")


root = Path(__file__).resolve().parents[1]
site = root / "_site"
assert (site / "index.html").exists() and (site / "coi-serviceworker.js").exists()
labels = set()
pages = sorted((root / "pages").glob("*.qmd"))
documents = {}
for page in pages:
    source = re.sub(r"\{\{< include (\S+) >\}\}", expand, page.read_text(encoding="utf8"))
    cells = re.findall(r"^```\{pyodide-python\}\n(.*?)^```", source, re.M | re.S)
    html = (site / "pages" / page.with_suffix(".html").name).read_text(encoding="utf8")
    parser = Page()
    parser.feed(html)
    documents[(site / "pages" / page.with_suffix(".html").name).resolve()] = parser
    assert parser.tabsets == 1 and parser.tabs == parser.targets >= 2, page
    assert "lesson-related" in html and "lesson-steps" in html, page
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

home = Page()
home.feed((site / "index.html").read_text(encoding="utf8"))
documents[(site / "index.html").resolve()] = home
for path, document in documents.items():
    for href in document.links:
        link = urlsplit(href)
        if link.scheme or link.netloc or not link.fragment:
            continue
        target = (path.parent / link.path).resolve() if link.path else path
        assert target in documents and unquote(link.fragment) in documents[target].ids, (path, href)

receipt = json.loads((root / ".private-extensions/resolved-repos.json").read_text())
pin = receipt["repositories"]["ctm-assessment"]["commit"]
assert f"ref: {pin}" in (root / "quarto-extensions.yml").read_text()
print(f"{len(pages)} lessons, {len(labels)} Python windows, CTM Assessment {pin}")
