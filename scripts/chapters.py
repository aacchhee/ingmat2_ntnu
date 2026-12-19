"""Shared chapter order for numerical tests of the complete teaching material."""
from pathlib import Path
import yaml

MODULES = Path(__file__).resolve().parents[1] / "modules"
COMMON = yaml.safe_load((MODULES / "felles/module.yml").read_text())["chapters"]
PDE = yaml.safe_load((MODULES / "pde/at/module.yml").read_text())["chapters"]
