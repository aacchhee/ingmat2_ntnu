"""Run rendered examples with fresh globals per tab and check numerical landmarks."""
from chapters import PDE_PAGES
import contextlib
import io
import json
import re
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from check_debugging import CASES, check_debugging


def check(label, env):
    if label == "pde-at-transport-numerical-solution":
        t, x, u = env["t"], env["x"], env["u"]
        np.testing.assert_allclose(u[:, 0], np.sin(np.pi*t), atol=1e-12)
        # A linear profile must translate exactly through the outflow.
        next_step = env["laxfrid"](1, lambda t: -1-t, x, env["h"], env["k"], t[1])
        np.testing.assert_allclose(next_step, x-t[1], atol=1e-12)
        assert u[len(t)//2, -1] > 0.8
    if label in ("pde-at-waves-shock-formation", "pde-at-waves-shock-speed", "pde-at-waves-rarefaction"):
        x, t, u = env["x_grid"], env["t_grid"], env["u"]
        np.testing.assert_allclose(u[:, [0, -1]], np.tile(u[0, [0, -1]], (len(t), 1)), atol=1e-5)
        if label == "pde-at-waves-shock-formation":
            assert abs(u[0, 0] - np.exp(-16)) < 1e-12
            assert np.max(-np.diff(u[-1])) > 3 * np.max(-np.diff(u[0]))
        elif label == "pde-at-waves-shock-speed":
            for j in (len(t)//2, -1):
                front = np.interp(-0.5, u[j, ::-1], x[::-1])
                assert abs(front + t[j]/2) < 2*env["dx"], front
        else:
            assert np.min(np.diff(u[-1])) >= -1e-10
            assert abs(np.interp(-t[-1]/2, x, u[-1]) + 0.5) < 0.03
    if label == "pde-at-poisson2d-error":
        assert np.max(env["E"]) < 0.001


def run(path):
    html = path.read_text(encoding="utf8")
    cells, _ = json.JSONDecoder().raw_decode(html.split("globalThis.qpyodideCellDetails = ", 1)[1])
    seen = []
    for pane in re.split(r'<div [^>]*role="tabpanel"[^>]*>', html)[1:]:
        env = {}
        for index in re.findall(r'id="qpyodide-insertion-location-(\d+)"', pane):
            cell = cells[int(index)-1]
            label = cell["options"]["label"]
            seen.append(label)
            code = cell["code"]
            assert "# reuse:" not in code and "# begin:" not in code, label
            if label.startswith("debug-pde-"):
                number = int(label.split("-")[-1])
                assert path.stem == PDE_PAGES[number - 1]
                check_debugging(number, code)
                continue
            with contextlib.redirect_stdout(io.StringIO()):
                exec(compile(code, label, "exec"), env)
                if "animation.FuncAnimation" in code:
                    env["fig"].canvas.draw()
                    env["animate"](0)
                check(label, env)
                if label == "pde-at-poisson2d-source":
                    # Simulate a student's nonzero source and a second click.
                    edited = code.replace("return 0 * x * y", "return 1 + 0 * x * y")
                    assert edited != code
                    for _ in range(2):
                        exec(edited, env)
                        np.testing.assert_allclose(env["F"], env["F_rand"] + 1)
                plt.close("all")
    chapter = PDE_PAGES.index(path.stem) + 1 if path.stem in PDE_PAGES else None
    expected = [f"debug-pde-{chapter}"] if chapter in CASES else []
    assert [label for label in seen if label.startswith("debug-pde-")] == expected
    assert len(seen) == len(cells), path
    return len(seen)


if __name__ == "__main__":
    site = Path(__file__).resolve().parents[1] / "_site" / "pages"
    count = sum(run(path) for path in site.glob("*.html"))
    assert count == 75 + len(CASES), count
    print(f"{count - len(CASES)} examples and {len(CASES)} debugging tasks passed")
