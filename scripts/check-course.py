"""Check source cells against the rendered CTM pages after quarto render."""
from html.parser import HTMLParser
from pathlib import Path
from chapters import PDE, COMMON
import ast
import json
import re
from urllib.parse import unquote, urlsplit


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.cells = 0
        self.exercises = []
        self.tabs = 0
        self.tabsets = 0
        self.targets = 0
        self.ids = set()
        self.links = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.add(attrs["id"])
        if attrs.get("data-ctm-component") == "py-exercise":
            self.exercises.append(attrs["data-ctm-id"])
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
exercise_ids = set()
pages = sorted((root / "pages").glob("*.qmd"))
documents = {}
for page in pages:
    source = re.sub(r"\{\{< include (\S+) >\}\}", expand, page.read_text(encoding="utf8"))
    output = page.with_suffix(".html").name
    cells = re.findall(r"^```\{pyodide-python\}\n(.*?)^```", source, re.M | re.S)
    html = (site / "pages" / output).read_text(encoding="utf8")
    assert not re.search(r"\bDel\s+\d", html), page
    parser = Page()
    parser.feed(html)
    documents[(site / "pages" / output).resolve()] = parser
    assert parser.tabsets == 1 and parser.tabs == parser.targets >= 2, page
    assert "lesson-related" in html and "lesson-steps" in html, page
    assert parser.cells == len(cells) > 0, (page, parser.cells, len(cells))
    assert "ctm-export.js" in html and "Last ned som Jupyter-notatbok (.ipynb)" in html, page
    if page.stem != "python":
        part = (PDE if page.stem in PDE else COMMON).index(page.stem) + 1
        assert "debug-hint" not in html, page
        assert "Forklaring og kontroll" not in html, page
        assert f'title: "{part} – ' in source, page
        numbers = re.findall(r"^## (\d+\.\d+) ", source, re.M)
        assert numbers == [f"{part}.{i+1}" for i in range(parser.tabs)], page
        assert f"## {numbers[-1]} Basic python {{#basicpython quiz=basic-python}}" in source, page
        practice = source.split("{#basicpython quiz=basic-python}", 1)[1]
        blocks = re.findall(r"^```\{py-exercise\}\n(.*?)^```", practice, re.M | re.S)
        assert len(blocks) == len(parser.exercises) == 5, page
        rendered = [json.loads(row) for row in re.findall(r"__pyExercises \|\| \[\]\).push\((.*)\);", html)]
        assert len(rendered) == len(blocks), page
        config = json.JSONDecoder().raw_decode(html.split("window.__pyExerciseConfig = ")[1])[0]
        assert config["feedback"] is True, page
        policies = json.JSONDecoder().raw_decode(html.split("window.__aiFeedbackPolicies = ")[1])[0]
        assert policies["projectPolicy"] == {"py-exercise": "basic-python"}, page
        policy = policies["layers"][0]["policies"]["basic-python"]
        assert len(policy["steps"]) == 4 and policy["allow-full-solution"] is False, page
        assert policy["reset-on-run"] is False, page
        assert all(item["task"] and item["feedbackContext"]["text"] for item in rendered), page
        notebooks = json.JSONDecoder().raw_decode(html.split("globalThis.qpyodideCellDetails = ")[1])[0]
        for cell in notebooks:
            options = cell["options"]
            if options.get("feedback-policy"):
                assert options["feedback-policy"] == "basic-python" and cell == notebooks[-1], page
                assert options["task"] and "Feilsøking" in options["feedbackContext"]["text"], page
        assert bool(notebooks[-1]["options"].get("feedback-policy")) == (page.stem in PDE), page
        manifest = json.loads(re.search(r'id="ctm-store-manifest">([^<]+)</script>', html)[1])
        assert [q["id"] for q in manifest["quizzes"]] == ["basic-python"], page
        graded = [entry["id"] for entry in manifest["exercises"]
                  if entry.get("quiz") == "basic-python" and entry["component"] == "py-exercise"]
        assert graded == parser.exercises, page
        for i, block in enumerate(blocks):
            label = re.match(r"#\| label: ([\w-]+)\n", block)[1]
            assert label == parser.exercises[i] and label not in exercise_ids, label
            exercise_ids.add(label)
            config = rendered[i]
            assert config["label"] == label
            if label.startswith("felles-"):
                assert "sympy" in config["forbiddenImports"], label
            assert config["starter"].startswith("def "), label
            starter, tests = block.split("## TESTS ##")
            assert "## RIGHT ##" in tests and "## WRONG ##" in tests, label
            # The component checks both answers at render time.
            statements = ast.parse(starter).body
            assert ast.dump(ast.parse(config["starter"])) == ast.dump(ast.parse(starter)), label
            assert len(statements) == 1 and isinstance(statements[0], ast.FunctionDef), label
            fn = statements[0]
            model = ast.parse(tests.split("## RIGHT ##")[1].split("## WRONG ##")[0]).body[0]
            assert fn.name == model.name and ast.dump(fn.args) == ast.dump(model.args), label
            placeholder = len(fn.body) == 1 and isinstance(fn.body[0], ast.Pass)
            assert placeholder == (i < 3), label
    for cell in cells:
        compile(cell, str(page), "exec")
        label = re.match(r"#\| label: ([\w-]+)\n", cell)
        assert label and label[1] not in labels, (page, cell[:50])
        labels.add(label[1])
        assert "YOUR_CODE_HERE" not in cell and "to_jshtml(" not in cell, label[1]
        if "animation.FuncAnimation" in cell:
            assert "plt.show()" in cell and "display(ani)" in cell, label[1]

assert len(exercise_ids) == 60 and not exercise_ids.intersection(labels)
home = Page()
overview = (site / "index.html").read_text(encoding="utf8")
assert not re.search(r"\bDel\s+\d", overview)
home.feed(overview)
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
print(f"{len(pages)} lessons, {len(labels)} Python windows, {len(exercise_ids)} graded tasks, CTM Assessment {pin}")
