"""Check the rendered Poisson examples with unequal spacings and nonzero data."""
import contextlib
import io
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def examples(page):
    path = Path(__file__).resolve().parents[1] / "_site" / "pages" / f"{page}.html"
    data = path.read_text(encoding="utf8").split("globalThis.qpyodideCellDetails = ", 1)[1]
    cells, _ = json.JSONDecoder().raw_decode(data)
    return {c["options"]["label"]: c["code"] for c in cells}


def run(code, changes=()):
    for old, new in changes:
        assert old in code, old
        code = code.replace(old, new, 1)
    env = {}
    with contextlib.redirect_stdout(io.StringIO()):
        exec(code, env)
    plt.close("all")
    return env


def check_1d(cells):
    # The nonresonant problem has a unique exact solution.
    errors = []
    for m in (9, 19, 39):
        env = run(cells["pde-at-poisson1d-exact-solution"], [("m = 100", f"m = {m}")])
        x = np.linspace(0, 1, m + 2)
        exact = np.sin(np.pi*x) + 2*x - 1
        np.testing.assert_allclose(env["U_exact"], exact[1:-1])
        np.testing.assert_allclose(env["u_full"][[0, -1]], [-1, 1])
        errors.append(np.max(np.abs(env["u_full"] - exact)))
    # Halving h should reduce this error by a factor close to four.
    np.testing.assert_allclose(np.divide(errors[:-1], errors[1:]), 4, rtol=0.01)


def check_2d(cells):
    loop = run(cells["pde-at-poisson2d-matrix-loop"])
    grid = [("m = 20", "m = 2"), ("n = 20", "n = 3")]
    np.testing.assert_allclose(loop["L_for"], run(cells["pde-at-poisson2d-kronecker"], grid)["L"])

    # Central differences reproduce this quadratic, including all four edges.
    data = [
        ("return 0 * x\n", "return x**2\n"),
        ("return np.sin(np.pi * x)", "return x**2 + x + 2"),
        ("return 0 * y", "return 2*y**2"),
        ("return 0 * y", "return 1 + y + 2*y**2"),
        ("return 0 * x * y", "return 6"),
    ]
    for m, n in [(4, 7), (1, 1)]:
        grid = [("m = 20", f"m = {m}"), ("n = 20", f"n = {n}")]
        env = run(cells["pde-at-poisson2d-numerical"], grid + data)
        x = np.linspace(0, 1, m + 2)[:, None]
        y = np.linspace(0, 1, n + 2)[None, :]
        np.testing.assert_allclose(env["U_full"], x**2 + x*y + 2*y**2, atol=1e-12)


if __name__ == "__main__":
    check_1d(examples("poisson1d"))
    check_2d(examples("poisson2d"))
    print("Poisson examples passed the mesh refinement and boundary checks")
