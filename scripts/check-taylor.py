"""Check the six Taylor example cells directly from the lesson sources."""

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from chapters import common_examples

examples = dict(common_examples("taylor"))


def example(label, change=None):
    code = examples[label]
    if change:
        assert change[0] in code
        code = code.replace(*change)
    env = {}
    try:
        exec(compile(code, label, "exec"), env)
        env["ax"] = plt.gca()
        return env
    finally:
        plt.close("all")


def check_taylor():
    # The two approximations of ln(x) must agree to first order at x = 1.
    for change in (None, ("0.2, 3", "0.7, 1.3")):
        ax = example("felles-all-taylor-log-quadratic", change)["ax"]
        exact, linear, quadratic = ax.lines[:3]
        x, y = exact.get_data()
        np.testing.assert_allclose(y, np.log(x))
        np.testing.assert_allclose(linear.get_ydata(), x - 1)
        np.testing.assert_allclose(quadratic.get_ydata(), (-x**2 + 4*x - 3)/2, atol=1e-14)

    # The secant and both tangents have unit slope.
    env = example("felles-all-taylor-mean-value")
    for a in (env["a1"], env["a2"]):
        assert 1 < a < 3
        np.testing.assert_allclose(3*(a - 2)**2, 1)
    assert env["a1"] < env["a2"]
    for index in (0, 2, 3):
        x, y = env["ax"].lines[index].get_data()
        np.testing.assert_allclose(np.diff(y), np.diff(x))

    for a in (0, 2):
        env = example("felles-all-taylor-tangent-plane", ("a = 0", f"a = {a}"))
        x, y = env["X"], env["Y"]
        np.testing.assert_allclose(x**2 + y**2 + env["Z1"]**2, 9)
        np.testing.assert_allclose(env["Z2"], 3 if a == 0 else 9 - 2*x - 2*y)
        assert np.all(env["Z2"] >= env["Z1"] - 1e-14)

    env = example("felles-all-taylor-quadratic-surface")
    # Rationalize the gap between the polynomial and the hemisphere.
    # This detects a missing factor of 1/2 in the Hessian term.
    gap = (3 - env["Z1"])**2 / 6
    np.testing.assert_allclose(env["Z3"] - env["Z1"], gap, atol=1e-14)
    np.testing.assert_allclose(env["absolutt_feil"], gap, atol=1e-14)
    np.testing.assert_allclose(gap.max(), 8/3 - np.sqrt(7))


if __name__ == "__main__":
    check_taylor()
    print("Taylor polynomials, tangents and hemisphere error checked")
