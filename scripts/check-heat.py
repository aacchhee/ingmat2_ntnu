"""Check the numerical values and plotted data in the rendered heat lessons."""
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
    payload = path.read_text(encoding="utf8").split("globalThis.qpyodideCellDetails = ", 1)[1]
    cells, _ = json.JSONDecoder().raw_decode(payload)
    return {cell["options"]["label"]: cell["code"] for cell in cells}


def run(code):
    env = {}
    with contextlib.redirect_stdout(io.StringIO()):
        exec(code, env)
        env["fig"].canvas.draw()
    plt.close(env["fig"])
    return env


def check_rod(cells):
    constant = run(cells["pde-at-heat1d-matrix"].replace("return 0.0 * x", "return 1"))
    np.testing.assert_allclose(constant["F"][1:-1], 1)
    rod = run(cells["pde-at-heat1d-euler"])
    x, t, u = rod["x"], rod["t"], rod["u"]
    exact = np.exp(-np.pi**2 * t[:, None]) * np.sin(np.pi * x[1:-1])
    np.testing.assert_allclose(u, exact, atol=0.0012)
    stable, unstable = rod["feil"].lines
    assert stable.get_ydata()[-1] < stable.get_ydata()[0]
    assert unstable.get_ydata()[-1] > unstable.get_ydata()[0]

    # Nonzero boundary data, nonconstant forcing and c != 1 expose sign and index errors.
    edited = cells["pde-at-heat1d-cooling"].replace("a = 0.0", "a = 1.0").replace("b = 0.0", "b = 2.0")
    edited = edited.replace("c = 1.0", "c = 0.5").replace("return 0.0 * x", "return x")
    for m in (20, 1):
        env = run(edited.replace("m = 20", f"m = {m}"))
        x, t, u = env["x"], env["t"], env["u"]
        assert u.shape[1] == m
        initial = np.r_[1, u[0], 2]
        rate = 0.25 * np.diff(initial, n=2) / (x[1] - x[0])**2 - x[1:-1]
        np.testing.assert_allclose(u[1], u[0] + (t[1] - t[0]) * rate)
        for i in (0, env["n_frames"] - 1):
            env["animate"](i)
            np.testing.assert_allclose(env["line"].get_xdata(), x)
            np.testing.assert_allclose(env["line"].get_ydata(), np.r_[1, u[i], 2])


def check_plate(cells):
    constant = run(cells["pde-at-heat2d-matrix"].replace("return np.sin(np.pi * x)", "return 1"))
    np.testing.assert_allclose(constant["F"].reshape(constant["m"], constant["n"])[:, -1],
                               -1 / constant["dy"]**2)
    plate = run(cells["pde-at-heat2d-animation"])
    x, y, t, u = plate["x"], plate["y"], plate["t"], plate["u"]
    m, n = len(x) - 2, len(y) - 2
    dx, dy, dt = x[1] - x[0], y[1] - y[0], t[1] - t[0]
    assert dt * (1 / dx**2 + 1 / dy**2) <= 0.5

    # Compute one step on a full grid independently of the Kronecker products.
    initial = np.zeros((m + 2, n + 2))
    initial[1:-1, 1:-1] = y[1:-1]
    initial[:, -1] = np.sin(np.pi * x)
    interior = initial[1:-1, 1:-1]
    rate = np.diff(initial[:, 1:-1], n=2, axis=0) / dx**2
    rate += np.diff(initial[1:-1], n=2, axis=1) / dy**2
    np.testing.assert_allclose(u[0].reshape(m, n), interior)
    np.testing.assert_allclose(u[1].reshape(m, n), interior + dt * rate)
    steady = np.linalg.solve(plate["L"], plate["F"])
    np.testing.assert_allclose(u[-1], steady, atol=3e-5)

    image = plate["im"]
    np.testing.assert_allclose(image.get_extent(), [dx/2, 1-dx/2, dy/2, 1-dy/2])
    assert image.get_clim() == (0, 1) and image.origin == "lower"
    for i in (0, 1, len(plate["frame_idx"]) - 1):
        j = plate["frame_idx"][i]
        plate["animate"](i)
        np.testing.assert_allclose(image.get_array(), u[j].reshape(m, n).T)
        assert f"{t[j]:.3f}" in plate["ax"].get_title()

    # Changing how often we draw a frame must leave the time grid unchanged.
    fewer = run(cells["pde-at-heat2d-animation"].replace("stride = 100", "stride = 200"))
    assert fewer["frame_idx"] == plate["frame_idx"][::2]
    np.testing.assert_array_equal(fewer["t"], t)
    np.testing.assert_allclose(fewer["u"][-1], u[-1])


if __name__ == "__main__":
    check_rod(examples("heat1d"))
    check_plate(examples("heat2d"))
    print("Heat equation, boundary data, stability and animation checks passed")
