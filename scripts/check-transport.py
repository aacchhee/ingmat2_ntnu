"""Exercise transport profiles, boundary data and CFL limits in the rendered lessons."""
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
    return {cell["options"]["label"]: cell["code"] for cell in cells}


def run(*cells):
    env = {}
    with contextlib.redirect_stdout(io.StringIO()):
        for code in cells:
            exec(code, env)
            if "animation.FuncAnimation" in code:
                env["fig"].canvas.draw()
            plt.close("all")
    return env


def check_transport(cells):
    for profile in ("2*np.sin(x)", "3"):
        code = cells["pde-at-transport-initial-profile"].replace("return np.sin(x)", f"return {profile}")
        assert code != cells["pde-at-transport-initial-profile"]
        result = run(code, cells["pde-at-transport-exact-animation"])
        u = result["u"]
        assert u.shape == result["X"].shape
        low, high = result["ax"].get_ylim()
        assert low < u.min() <= u.max() < high
        result["animate"](-1)
        np.testing.assert_allclose(result["line"].get_ydata(), u[-1])
        contour = run(code, cells["pde-at-transport-characteristics"])
        line, = contour["ax"].lines
        x0 = line.get_xdata()[0]
        xmin, xmax = contour["ax"].get_xlim()
        assert xmin < x0 < xmax and line.get_ydata()[0] == 0
        np.testing.assert_allclose(line.get_xdata(), x0 + contour["a"] * contour["t"])

    boundary = run(cells["pde-at-transport-boundary-values"])
    values = boundary["randlosning"](0.5, np.array([0.25, 0.5, 0.75]))
    np.testing.assert_allclose(values, [np.sin(0.25), 2, 2+np.sin(0.25)])
    plotted = boundary["kart"].get_array()
    assert np.all((plotted <= np.sin(1)) | (plotted >= 2))

    # At CFL = 1 every time step translates the profile by exactly one mesh interval.
    solver = run(cells["pde-at-transport-lax-friedrichs"], cells["pde-at-transport-numerical-solution"].replace("n = 201", "n = 161"))
    assert solver["k"] == solver["h"]
    # Running both parts of the downloaded lesson must leave the boundary function callable.
    notebook = run(cells["pde-at-transport-boundary-values"], cells["pde-at-transport-lax-friedrichs"], cells["pde-at-transport-numerical-solution"])
    np.testing.assert_allclose(notebook["randlosning"](0.5, 0.75), 2 + np.sin(0.25))
    np.testing.assert_allclose(notebook["u"][100, -1], 0.99314, atol=1e-5)
    np.testing.assert_allclose(solver["u"][80, -1], 1)
    np.testing.assert_allclose(solver["u"][1:, 1:], solver["u"][:-1, :-1], atol=1e-14)
    step = solver["laxfrid"]
    args = (1, solver["fa"], solver["u"][0], solver["h"])
    step(*args, np.nextafter(solver["h"], np.inf), solver["k"])
    with np.testing.assert_raises(ValueError):
        step(*args, 1.01*solver["h"], solver["k"])


def check_burgers(cells):
    step = run(cells["pde-at-waves-flux"])["lax_friedrichs_step"]
    # An integer start array must not round the incoming boundary value.
    np.testing.assert_allclose(step(np.zeros(4, dtype=int), 1, 0.8, 0.5, 0)[0], 0.3)
    for left, right in [(4, 0), (0, -4)]:
        with np.testing.assert_raises(ValueError):
            step(np.zeros(4), 1, 0.8, left, right)
    # The even default grid skips x=0. An odd grid must use the right state there.
    for label, right in [("pde-at-waves-shock-speed", -1), ("pde-at-waves-rarefaction", 0)]:
        result = run(cells[label].replace("nx = 800", "nx = 801"))
        x = result["x_grid"]
        assert x[400] == 0 and result["u0"][400] == right
        result["animate"](125)
        assert result["tid"].get_text() == "t = 1.000"
        if label == "pde-at-waves-shock-speed":
            np.testing.assert_allclose(result["position"].get_xdata(), [-0.5, -0.5])

    # The shorter runs in the two experiments must end at the chosen time.
    for label in ("pde-at-waves-shock-speed", "pde-at-waves-rarefaction"):
        result = run(cells[label].replace("T = 1.6", "T = 0.8"))
        result["animate"](-1)
        assert result["t_grid"][-1] == 0.8
        if label == "pde-at-waves-shock-speed":
            np.testing.assert_allclose(result["position"].get_xdata(), [-0.4, -0.4])
        else:
            assert abs(np.interp(-0.4, result["x_grid"], result["u"][-1]) + 0.5) < 0.03


if __name__ == "__main__":
    check_transport(examples("transport"))
    check_burgers(examples("waves"))
    print("Transport profiles, boundary values, CFL and Burgers checks passed")
