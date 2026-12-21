"""Fingerprint the rendered pages and the local assets they actually use."""
from base64 import b64decode, b64encode
from hashlib import sha256
import json
from pathlib import Path
import re
import shutil
from time import time_ns

HERE = Path(__file__).resolve().parent
# One timestamp for the catalogue and all courses, excluded from the content hashes.
BUILD = time_ns() // 1_000_000


def digest(data):
    return sha256(data).hexdigest()[:16]


def page_digest(html):
    # Lua emits CTM's attributes in arbitrary order and gives the sandbox bridge
    # a random board ID. Normalize only for comparison, never in the published HTML.
    def bridge(match):
        code = b64decode(match[1])
        code = re.sub(rb'window\.BOARDID = "JXG[0-9a-f_]+";', b'window.BOARDID = "JXG";', code)
        return 'data-bridge="' + b64encode(code).decode() + '"'

    html = re.sub(r'data-bridge="([A-Za-z0-9+/=]+)"', bridge, html)
    html = re.sub(r'(?: data-ctm-[\w-]+="[^"]*"){2,}',
                  lambda m: ''.join(sorted(re.findall(r' data-ctm-[\w-]+="[^"]*"', m[0]))), html)
    return digest(html.encode())


def package_id(root, files):
    return digest(json.dumps(sorted((p.relative_to(root).as_posix(), digest(p.read_bytes()))
                                    for p in files if p.is_file())).encode())


def version_assets(root):
    """Keep relative imports, worker scripts and lazy iframe loads in the same version."""
    urls = {}
    libs = root / 'site_libs'
    packages = [p for p in libs.iterdir() if p.name != 'quarto-contrib']
    packages.extend((libs / 'quarto-contrib').glob('*'))
    for folder in packages:
        if not folder.is_dir():
            continue
        files = list(folder.rglob('*'))
        target = folder.with_name(folder.name + '-' + package_id(folder, files))
        for file in files:
            urls[file] = (target / file.relative_to(folder)).relative_to(root).as_posix()
        folder.rename(target)

    # The other figures share charts.js but have no dependency on WebGL.
    figures = root / 'figures'
    for script in sorted(figures.glob('*.js')):
        if script.name == 'charts.js':
            continue
        files = [script]
        if './charts.js' in script.read_text(encoding='utf-8'):
            files.append(figures / 'charts.js')
        if script.name == 'felles3d.js':
            files.extend((figures / 'jsxgraph3d').rglob('*'))
        target = figures / package_id(figures, files)
        target.mkdir()
        for file in files:
            if file.is_file():
                dest = target / file.relative_to(figures)
                dest.parent.mkdir(exist_ok=True, parents=True)
                shutil.copyfile(file, dest)
        urls[script] = (target / script.name).relative_to(root).as_posix()

    for file in [root / 'styles.css', root / 'coi-serviceworker.js', *(root / '_includes').rglob('*')]:
        if file.is_file():
            urls[file] = file.relative_to(root).as_posix() + '?v=' + digest(file.read_bytes())
    return {p.relative_to(root).as_posix(): url for p, url in urls.items()}


def stamp_pages(root, *, catalogue=False):
    pages = [root / 'index.html']
    urls = {}
    if not catalogue:
        pages.extend(sorted((root / 'pages').glob('*.html')))
        urls = version_assets(root)

    for name in ('page-update.js', 'page-update.css'):
        shutil.copyfile(HERE / name, root / name)
        urls[name] = name + '?v=' + digest((root / name).read_bytes())

    versions = {}
    for page in pages:
        key = page.relative_to(root).as_posix()
        prefix = '' if page.parent == root else '../'
        text = page.read_text(encoding='utf-8')
        # Only rewrite local resource URLs. Leave navigation, anchors and CDNs alone.
        text = re.sub(r'(?<=\s)(?:src|href)="(?:\.\./)?([^":?#]+)"',
                      lambda m: m[0].replace(m[1], urls[m[1]]) if m[1] in urls else m[0], text)
        css = f'<link rel="stylesheet" href="{prefix}{urls["page-update.css"]}">'
        js = f'<script defer src="{prefix}{urls["page-update.js"]}" data-page="{key}"'
        versions[key] = page_digest(text + css + js)
        js += f' data-version="{versions[key]}" data-build="{BUILD}"></script>'
        text = text.replace('</head>', f'{css}\n{js}\n</head>', 1)
        page.write_text(text, encoding='utf-8')
    (root / 'versions.json').write_text(json.dumps({'build': BUILD, 'pages': versions}, indent=2) + '\n',
                                         encoding='utf-8')
