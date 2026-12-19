"""Validate rendered URLs at a subdirectory mount, including Quarto fragments."""
from html.parser import HTMLParser
from urllib.parse import unquote, urlsplit


class Links(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.ids = set()
        self.urls = set()
        self.sidebar = []
        self.overview = []
        self.in_table = False
        self.feed(path.read_text(encoding="utf8"))
        self.close()

    def handle_endtag(self, tag):
        if tag == "table":
            self.in_table = False

    def handle_starttag(self, tag, attrs):
        fields = dict(attrs)
        if tag == "table":
            self.in_table = True
        if fields.get("id"):
            self.ids.add(fields["id"])
        attr = {"a": "href", "link": "href", "script": "src", "img": "src"}.get(tag)
        if fields.get(attr):
            self.urls.add(fields[attr])
            if tag == "a" and self.in_table:
                self.overview.append(fields[attr])
            if "sidebar-link" in fields.get("class", "").split():
                self.sidebar.append(fields[attr])


def verify(site, codes):
    docs = {site / "index.html": Links(site / "index.html")}
    if not {f"{code}/" for code in codes} <= docs[site / "index.html"].urls:
        raise ValueError("A course is missing from the catalogue")
    for code in codes:
        root = site / code
        for path in [root / "index.html", *(root / "pages").glob("*.html")]:
            docs[path] = Links(path)
    count = 0
    for path, doc in docs.items():
        for url in doc.urls:
            link = urlsplit(url)
            if link.scheme or link.netloc:
                continue
            target = (path.parent / unquote(link.path)).resolve() if link.path else path
            if target.is_dir():
                target /= "index.html"
            assert target.is_relative_to(site) and target.is_file(), (path, url)
            if path != site / "index.html" and target != site / "index.html":
                assert target.relative_to(site).parts[0] == path.relative_to(site).parts[0], (path, url)
            if link.fragment and target in docs:
                assert unquote(link.fragment) in docs[target].ids, (path, url)
            count += 1
    print(f"Checked {count} local references in {len(docs)} documents")
