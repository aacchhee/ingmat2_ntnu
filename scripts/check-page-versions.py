"""Regression checks for rendered page versions. Runs with the other course checks."""
from base64 import b64encode
import json
from pathlib import Path
import re
from tempfile import TemporaryDirectory

from page_versions import page_digest, stamp_pages


def bridge(board, code):
    source = f'window.BOARDID = "JXG{board}";\n{code}'
    return f'data-bridge="{b64encode(source.encode()).decode()}"'


def render(root, core, chart):
    def write(path, text):
        dest = root / path
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(text, encoding="utf-8")

    loader = "site_libs/quarto-contrib/jsxgraph-linked-1/"
    write(loader + "linked-loader.js", "load()")
    write(loader + "jsxgraphcore.js", core)
    write("figures/charts.js", chart)
    write("figures/geometry.js", 'import "./charts.js"')
    write("figures/felles3d.js", 'import "./charts.js"')
    write("figures/jsxgraph3d/board.html", '<script src="jsxgraphcore.js"></script>')
    write("figures/jsxgraph3d/jsxgraphcore.js", core)
    write("index.html", '<head></head><a href="pages/map.html#start">Kart</a>')
    for page, script in [("workshop", loader + "linked-loader.js"),
                         ("map", "figures/felles3d.js"), ("plane", "figures/geometry.js")]:
        write(f"pages/{page}.html", f'<head><script src="../{script}"></script></head>')
    stamp_pages(root)
    manifest = json.loads((root / "versions.json").read_text(encoding="utf-8"))
    for key, version in manifest["pages"].items():
        page = root / key
        html = page.read_text(encoding="utf-8")
        assert f'data-page="{key}" data-version="{version}" data-build="{manifest["build"]}"' in html
        for url in re.findall(r'(?:src|href)="([^"?#]+)', html):
            assert (page.parent / url).is_file(), url
        if key in ("pages/workshop.html", "pages/map.html"):
            assets = (page.parent / re.search(r'src="([^"]+)"', html)[1]).parent
            if key == "pages/map.html":
                assets /= "jsxgraph3d"
                assert (assets / "board.html").is_file()
            assert (assets / "jsxgraphcore.js").read_text(encoding="utf-8") == core
    return manifest["pages"]


def main():
    a = '<div data-ctm-id="x" data-ctm-save="true">'
    b = '<div data-ctm-save="true" data-ctm-id="x">'
    assert page_digest(a + bridge("a4_12", "x")) == page_digest(b + bridge("bad2", "x"))
    assert page_digest(a) != page_digest(a.replace("true", "false"))
    assert page_digest(bridge("a4", "x")) != page_digest(bridge("a4", "y"))
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        old = render(root / "old", "core1", "chart1")
        assert old == render(root / "same", "core1", "chart1")
        new = render(root / "core", "core2", "chart1")
        assert {k for k in old if old[k] != new[k]} == {"pages/workshop.html", "pages/map.html"}
        new = render(root / "chart", "core1", "chart2")
        assert {k for k in old if old[k] != new[k]} == {"pages/map.html", "pages/plane.html"}
    print("Sideversjoner og lenker til lokale ressurser er kontrollert.")


if __name__ == "__main__":
    main()
