"""Check the standalone examples in IMAG2023 optimisation and IMAG2024 PDE."""
import argparse
from contextlib import redirect_stdout
from io import StringIO
import re

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from numpy.testing import assert_allclose

from overview import module


def run(code, label):
    env = {}
    with redirect_stdout(StringIO()) as output:
        exec(compile(code, label, "exec"), env)
    env["printed"] = output.getvalue()
    if plt.get_fignums():
        plt.gcf().canvas.draw()
    plt.close("all")
    return env


def examples(name, figures=False):
    data = {}
    for path in module(name)["paths"].values():
        for code in re.findall(r"^```\{pyodide-python\}\n(.*?)^```", path.read_text(), re.M | re.S):
            label = re.search(r"^#\| label: (.+)$", code, re.M)[1]
            assert label not in data, label
            env = run(code, label)
            env["source"] = code
            data[label] = env
            if figures and label in ("opti-g-descent-bowl", "opti-g-search-baner"):
                env["fig"].savefig(path.with_suffix(".webp"), dpi=160, bbox_inches="tight",
                                   pil_kwargs={"quality": 93})
    return data


def optimisation(data):
    assert len(data) == 32
    chart = data["opti-g-search-baner"]
    ends = [(line.get_xdata()[-1], line.get_ydata()[-1])
            for line in chart["ax"].lines if line.get_marker() == "*"]
    assert_allclose(ends, [(3, 2), (-2.805, 3.131), (-3.779, -3.283), (3.584, -1.848)],
                    atol=0.001)
    bowl = data["opti-g-descent-bowl"]
    assert_allclose([bowl["nx"], bowl["ny"]], [2, -1])
    n = np.arange(9)
    assert_allclose(bowl["xs"], 2 + 3*0.55**n)
    assert_allclose(bowl["ys"], -1 + (-0.8)**n)
    round_bowl = run(bowl["source"].replace("b = 4", "b = 1"), "round bowl")
    assert_allclose(round_bowl["ys"], -1 + 0.55**n)
    for alpha, factor in [(0.125, 0), (0.25, -1)]:
        trial = run(bowl["source"].replace("alfa = 0.225", f"alfa = {alpha}"), "step size")
        assert_allclose(trial["ys"], -1 + factor**n)

    fit = data["opti-g-fit-linje"]
    assert_allclose([fit["a"], fit["b"]], [0.5, 0.5])
    changed = run(fit["source"].replace("[1, 1, 3, 2, 3]", "[1, 1, 3, 2, 4]"), "measurement")
    assert_allclose([changed["a"], changed["b"]], [0.7, 0.1])
    for label, point in [("models-tilpasning", [0.10002]), ("constraints-skive", [0, 1]),
                         ("linear-linprog", [45, 75]), ("linear-grenser", [-4, 6])]:
        result = data["opti-g-" + label]["svar"]
        assert result.success, label
        assert_allclose(result.x, point, atol=1e-5)
    dual = data["opti-g-dual-kontroll"]
    assert dual["plan_ok"] and dual["priser_ok"]
    assert dual["tilbud"] == dual["inntekt"] == 2625 == -data["opti-g-linear-linprog"]["svar"].fun
    plans = data["opti-g-dual-skruer"]["printed"].splitlines()[1:]
    assert sorted(row for row in plans if row.endswith(" 800")) == ["1 2 800", "2 0 800"]
    assert max(int(row.split()[-1]) for row in plans) == 800


def pde(data):
    assert len(data) == 24
    assert_allclose(data["rod-g-tabell"]["gammel"], data["rod-g-data"]["maaling"][2])
    assert_allclose(data["rod-g-kontroll"]["anslag"], 12.125)
    for label, expected in [("plate-g-to", [40, 40]), ("plate-g-kilde", [44, 41])]:
        assert_allclose([data[label]["a"], data[label]["b"]], expected)
    for name, frames in [("rod", 41), ("flow", 21), ("string", 49)]:
        cell = data[name + "-g-film"]
        assert len(cell["bilder"]) == frames
        for i, frame in enumerate(cell["bilder"]):
            cell["vis"](i)
            assert_allclose(cell["linje"].get_ydata(), frame)

    rod = np.array(data["rod-g-film"]["bilder"])
    assert_allclose(rod[1, 4:7], [35, 50, 35])
    assert_allclose(rod[:, ::-1], rod)
    assert_allclose(rod[:, [0, -1]], 20)
    assert 20 <= rod.min() and rod.max() <= 80
    flow = data["flow-g-film"]["bilder"]
    assert flow[12][16] == flow[16][-1] == 1
    assert_allclose(flow[20], 0)
    string = np.array(data["string-g-film"]["bilder"])
    assert_allclose(string[:, [0, -1]], 0)
    assert_allclose(string[40], -string[0])
    assert string[40, 20] == -2

    # Each debugging task must demonstrate the error before the repair.
    repairs = {
        "readings": ("[sted][tid]", "[tid][sted]", "0 20\n1 30\n2 35"),
        "grid": ("hoyre)/h", "hoyre)/h**2", "1 2.0\n0.5 2.0\n0.25 2.0"),
        "plate": ("[120, 120+varme]", "[120+varme, 120]", "44.0 41.0"),
        "rod": ("ny[i-1]", "u[i-1]", "[20, 35.0, 50.0, 35.0, 20]"),
        "flow": ("[0] + u[:-1]", "u[1:] + [0]", "Steg 3 [1, 0, 0, 0, 0]\nSteg 4 [0, 0, 0, 0, 0]"),
        "string": ("+ forrige[i]", "- forrige[i]", "Steg 4 [0, 0, -2, 0, 0]"),
    }
    for slug, (mistake, repair, expected) in repairs.items():
        cell = data["debug-g24-" + slug]
        assert cell["source"].count(mistake) == 1, slug
        assert expected not in cell["printed"], slug
        assert expected in run(cell["source"].replace(mistake, repair), slug)["printed"], slug


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--figures", action="store_true", help="Regenerate the two reference plots")
    args = parser.parse_args()
    optimisation(examples("optimisation/g", args.figures))
    pde(examples("pde/g2024"))
    print("Checked 32 optimisation examples and 24 PDE cells, including three animations.")
