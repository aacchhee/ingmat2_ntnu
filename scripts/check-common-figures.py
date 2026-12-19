"""Check the shared examples in fresh namespaces, including the suggested edits."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import re

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

INCLUDES = Path(__file__).resolve().parents[1] / "_includes"


def run(code, label):
    env = {}
    try:
        with redirect_stdout(StringIO()):
            exec(compile(code, label, "exec"), env)
        if "matplotlib" in code:
            assert plt.get_fignums() and "#| code-fold: true" not in code, label
            env["axes"] = plt.gca()
        return env
    finally:
        plt.close("all")


def check():
    count = 0
    cells = {}
    for path in sorted(INCLUDES.glob("module[1-4]/*.md")):
        text = path.read_text()
        for label, code in re.findall(r"^```\{pyodide-python\}\n#\| label: (\S+)\n(.*?)^```", text, re.M | re.S):
            assert label not in cells, label
            cells[label] = code
            env = run(code, label)
            if label == "m1-2-2":
                np.testing.assert_allclose(env["t"][[462, 504, 546]], [-1, 0, 1], atol=1e-12)
            if label == "m2-1-stigning":
                g = env["g"]
                np.testing.assert_allclose((g(0.001)-g(-0.001))/0.002, -3*np.cos(2)/np.sqrt(2), atol=1e-5)
            if label == "m4-3-feil":
                np.testing.assert_allclose([env["hoyde"], env["p2"]], [np.sqrt(7), 8/3])
            count += "axes" in env

    for n in (4, 40):
        code = cells["m1-2-bane"].replace("0, 3, 4)", f"0, 3, {n})")
        x, y = run(code, "parabola")["axes"].lines[0].get_data()
        np.testing.assert_allclose(x, np.linspace(0, 3, n))
        np.testing.assert_allclose(y, x**2)

    code = cells["m1-2-4"].replace("x = t", "x = np.cos(t)").replace("y = t", "y = np.sin(t)")
    x, y = run(code, "semicircle")["axes"].lines[0].get_data()
    np.testing.assert_allclose(x**2 + y**2, 1)
    np.testing.assert_allclose([x[len(x)//2], y[len(y)//2]], [0, 1], atol=1e-12)
    assert y.min() >= 0 and np.isclose(x[0], 1) and np.isclose(x[-1], -1)
    print(f"Checked {len(cells)} standalone Fellesmodul cells including {count} visible plots.")


if __name__ == "__main__":
    check()
