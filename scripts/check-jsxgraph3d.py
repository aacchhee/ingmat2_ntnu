"""Check the offline WebGL files. With both source trees, also verify the two fork revisions."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
PIN = json.loads((ROOT / "scripts/jsxgraph3d.json").read_text(encoding="utf-8"))
DEST = ROOT / "figures/jsxgraph3d"


def verify_sources(core, quarto):
    for folder, spec in [(core, PIN), (quarto, PIN["quarto"])]:
        revision = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=folder, text=True).strip()
        if revision != spec["commit"]:
            sys.exit(f"Bruk {spec['repository']} ved {spec['commit']}.")
    subprocess.run([sys.executable, "scripts/sync-surface.py", "--core", str(core.resolve()), "--check"],
                   cwd=quarto, check=True)
    if (quarto / "_extensions/jsxgraph/LICENSE").read_bytes() != (DEST / "LICENSE-quarto.txt").read_bytes():
        sys.exit("Kontroller lisensen for Quarto-tillegget.")
    linked = quarto / "_extensions/jsxgraph/resources/linked"
    for name in PIN["sha256"]:
        source = (core if name == "LICENSE.MIT" else linked) / name
        if source.read_bytes() != (DEST / name).read_bytes():
            sys.exit(f"Ulikt innhold i {source} og {DEST / name}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sources", nargs=2, metavar=("JSXGRAPH", "JSXGRAPH_QUARTO"), type=Path)
    args = parser.parse_args()
    for name, digest in PIN["sha256"].items():
        path = DEST / name
        if not path.is_file() or sha256(path.read_bytes()).hexdigest() != digest:
            sys.exit(f"Kontroller {path.relative_to(ROOT)} mot scripts/jsxgraph3d.json.")
    if args.sources:
        verify_sources(*args.sources)
    print("Filene til 3D-figurene stemmer med de valgte versjonene.")
