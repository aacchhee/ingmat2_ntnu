"""Run the Gjøvik Laplace examples independently and compare the mathematical models."""
from contextlib import redirect_stdout
from io import StringIO
import re

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from numpy.testing import assert_allclose
from scipy import signal
import sympy as sp

from overview import module
from chapters import lesson_text


def run_examples():
    examples = {}
    for path in module("laplace/g")["paths"].values():
        for code in re.findall(r"^```\{pyodide-python\}\n(.*?)^```", lesson_text(path), re.M | re.S):
            label = re.search(r"^#\| label: laplace-(.+)$", code, re.M)[1]
            assert label not in examples, label
            env = {}
            with redirect_stdout(StringIO()):
                exec(compile(code, label, "exec"), env)
            if label != "symbolsk":
                assert len(plt.get_fignums()) == 1, label
                plt.gcf().canvas.draw()
            plt.close("all")
            examples[label] = env
    return examples


def check(data):
    assert len(data) == 16
    for label in ("trekant", "vindu", "rampesvar", "lsim"):
        d = data[label]
        expected = np.interp(d["t"], [0, 1, 4], [0, 3, 0])
        assert_allclose(d["p" if label == "vindu" else "f"], expected, atol=1e-12)
    ramp, simulated = data["rampesvar"], data["lsim"]
    assert_allclose(np.interp(simulated["t"], ramp["t"], ramp["y"]), simulated["y"], atol=1e-12)

    symbolic = data["symbolsk"]
    s = symbolic["s"]
    expected = (3 - 4*sp.exp(-s) + sp.exp(-4*s))/s**2
    assert sp.simplify(symbolic["F"] - expected) == 0
    times = np.arange(1, 8)
    g = sp.lambdify(symbolic["t"], symbolic["g_symbolsk"], modules="numpy")
    assert_allclose(g(times), ramp["g"](times))
    # The next cell uses a SymPy symbol for t. Accept any numerical time grid here.
    assert_allclose(ramp["trekant"](ramp["g"], times), np.interp(times, ramp["t"], ramp["y"]))

    assert_allclose(data["lading"]["i"][0], 1)
    assert_allclose(data["prove"]["avvik"], 0, atol=1e-12)
    assert_allclose(data["komplekse"]["par"], data["komplekse"]["reell"], atol=1e-12)
    rc = data["kondensator"]
    for key, numerator, peak in (("v", [10], np.pi), ("i", [10, 0], np.pi/4)):
        t, calculated = signal.step((numerator, [1, 2, 2]), T=rc["t"])
        assert_allclose(rc[key], calculated, atol=1e-12)
        assert_allclose(data["kretskurver"][key], calculated, atol=1e-12)
        assert abs(t[np.argmax(rc[key])] - peak) < 0.006
    example = data["standard"]
    for key, method in (("h", signal.impulse), ("sprang", signal.step)):
        assert_allclose(example[key], method(example["modell"], T=example["t"])[1], atol=1e-12)
    tone = data["frekvenser"]
    t = tone["t"]
    # Enforce y(0)=y'(0)=0 on the steady response by adding the double-pole transient.
    full = tone["varig_del"] + (-3.4 + 2*t)*np.exp(-2*t)
    assert_allclose(tone["y"], full, atol=4e-4)

    high_pass = data["hoypass"]
    w = high_pass["w"]
    assert_allclose(high_pass["K"], abs((1j*w/(1000+1j*w))**2))
    resonance = data["resonans"]
    w0 = resonance["w0"]
    _, lossless, _ = signal.lsim(([1, 0, 0], [1, 0, w0**2]), U=resonance["x"], T=resonance["t"])
    assert_allclose(resonance["uten"], lossless, atol=5e-4)
    assert_allclose(resonance["uten"][::400], resonance["A"]*np.pi*np.arange(resonance["perioder"]+1))


if __name__ == "__main__":
    check(run_examples())
    print("Checked 16 standalone Laplace examples, including the circuit and lossless resonance.")
