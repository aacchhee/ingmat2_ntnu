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
        self.feed(path.read_text(encoding="utf-8"))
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


def verify(site, codes, sources=None):
    """Check every local link of the built courses. `sources` maps a built page to the file a teacher edits."""
    sources = sources or {}
    docs = {site / "index.html": Links(site / "index.html")}
    if not {f"{code}/" for code in codes} <= docs[site / "index.html"].urls:
        raise ValueError("A course is missing from the catalogue")
    for code in codes:
        root = site / code
        for path in [root / "index.html", *(root / "pages").glob("*.html")]:
            docs[path] = Links(path)
    count, broken = 0, []
    for path, doc in docs.items():
        page = path.relative_to(site).as_posix()
        where = f"{sources[page]} i {page.split('/')[0]}" if page in sources else page
        for url in sorted(doc.urls):
            link = urlsplit(url)
            if link.scheme or link.netloc:
                continue
            count += 1
            target = (path.parent / unquote(link.path)).resolve() if link.path else path
            if target.is_dir():
                target /= "index.html"
            if not (target.is_relative_to(site) and target.is_file()):
                broken.append(f"{where}: lenken {url} finnes ikke "
                              "(bruk **Se også** for kapitler som ikke finnes i alle emner)")
            elif link.fragment and target in docs and unquote(link.fragment) not in docs[target].ids:
                shown = target.relative_to(site).as_posix()
                broken.append(f"{where}: lenken {url}: ankeret #{link.fragment} finnes ikke på "
                              f"{sources.get(shown, shown)} (sjekk {{#...}} i fanetittelen eller overskriften)")
            elif path != site / "index.html" and target != site / "index.html" and \
                    target.relative_to(site).parts[0] != path.relative_to(site).parts[0]:
                broken.append(f"{where}: lenken {url} går til et annet emne")
    if broken:
        raise ValueError("Disse lenkene virker ikke:\n" + "\n".join(broken))
    print(f"Checked {count} local references in {len(docs)} documents")
