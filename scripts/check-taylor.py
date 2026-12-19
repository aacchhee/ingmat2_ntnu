"""Check the five Taylor example cells directly from the lesson sources."""
import re
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def examples(tab):
    path = Path(__file__).resolve().parents[1] / "_includes" / "module4" / f"m4_{tab}.md"
    cells = re.findall(r"^```\{pyodide-python\}\n(.*?)^```", path.read_text(encoding="utf8"), re.M | re.S)
    env = {}
    for code in cells:
        exec(compile(code, str(path), "exec"), env)
        plt.close(env["fig"])
    return env


def check_taylor():
    # The two approximations of ln(x) must agree to first order at x = 1.
    for ax in examples(1)["fig"].axes:
        exact, linear, quadratic = ax.lines[:3]
        x, y = exact.get_data()
        np.testing.assert_allclose(y, np.log(x))
        np.testing.assert_allclose(linear.get_ydata(), x - 1)
        np.testing.assert_allclose(quadratic.get_ydata(), (-x**2 + 4*x - 3)/2, atol=1e-14)

    # The secant and both tangents have unit slope.
    env = examples(2)
    for a in (env["a1"], env["a2"]):
        assert 1 < a < 3
        np.testing.assert_allclose(3*(a - 2)**2, 1)
    assert env["a1"] < env["a2"]
    for index in (0, 2, 3):
        x, y = env["ax"].lines[index].get_data()
        np.testing.assert_allclose(np.diff(y), np.diff(x))

    env = examples(3)
    np.testing.assert_allclose(env["X"]**2 + env["Y"]**2 + env["Z1"]**2, 9)
    np.testing.assert_allclose(env["XX"]**2 + env["YY"]**2 + env["ZZ1"]**2, 9)
    np.testing.assert_allclose(env["Z2"], 3)
    np.testing.assert_allclose(env["ZZ2"], 9 - 2*env["XX"] - 2*env["YY"])

    # Rationalize the gap between the polynomial and the hemisphere.
    # This detects a missing factor of 1/2 in the Hessian term.
    gap = (3 - env["Z1"])**2 / 6
    np.testing.assert_allclose(env["Z3"] - env["Z1"], gap, atol=1e-14)
    np.testing.assert_allclose(env["feil"], gap, atol=1e-14)
    np.testing.assert_allclose(gap.max(), 8/3 - np.sqrt(7))


if __name__ == "__main__":
    check_taylor()
    print("Taylor polynomials, tangents and hemisphere error checked")
