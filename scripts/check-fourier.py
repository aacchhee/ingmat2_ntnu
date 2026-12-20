"""Run each Fourier example on its own and cross-check results in both domains."""
from contextlib import redirect_stdout
from io import StringIO
import re

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from numpy.testing import assert_allclose

from overview import module
from chapters import lesson_text
from fences import bodies
from check_debugging import check_printed_repair

# Mistake, one-line repair and a line that only the repaired program prints.
REPAIRS = {
    "series": ("return np.mean(", "return 2*np.mean(", "Fra bølgene: 0.6805"),
    "modes": ("np.cos(k*x)", "np.sin(k*x)", "1 -3.0"),
    "spectrum": ("np.exp(1j*omega*tidspunkt))", "np.exp(1j*omega*tidspunkt))/(2*np.pi)",
                 "Tid 0   Verdi 1.0\nTid 0.5   Verdi 1.0\nTid 1   Verdi 0.5\nTid 2   Verdi 0.0"),
    "convolution": ("stottider - lesetid", "lesetid - stottider",
                    "Tid 1   Avlesning 0.865\nTid 2   Avlesning 0.318"),
    "fft": ("d=1/N", "d=1/rate", "Topp ved 440 Hz med høyde 0.5"),
}


def run_example(code, label):
    scope = {}
    with redirect_stdout(StringIO()):
        exec(compile(code, label, "exec"), scope)
    if "plt" in scope:
        assert len(plt.get_fignums()) == 1
        plt.gcf().canvas.draw()
        plt.close("all")
    return scope


def examples():
    data = {}
    for week, (slug, path) in enumerate(module("fourier")["paths"].items(), 1):
        text = lesson_text(path)
        assert text.count("::: {.panel-tabset}") == 1
        assert len(bodies(text, "py-exercise")) == 5
        assert f"## {week}.7 Basic python " in text
        debugging = []
        for code in bodies(text, "pyodide-python"):
            label = re.search(r"^#\| label: (\S+)$", code, re.M)[1]
            if label.startswith("debug-"):
                assert label == f"debug-fourier-{slug}", label
                check_printed_repair(label, code, *REPAIRS[slug])
                debugging.append(label)
                continue
            assert label.startswith("fourier-"), label
            label = label.removeprefix("fourier-")
            assert label not in data, label
            data[label] = run_example(code, label)
            if label == "effekt":
                edited = code.replace("konstant = 0", "konstant = 2")
                changed = run_example(edited, label)
                assert_allclose([changed["maalt_effekt"], changed["fra_rekken"]], 4 + 49/72)
            if label == "toner":
                edited = code.replace("440*t", "440.5*t").replace("(-1600, 1600)", "(435, 446)")
                changed = run_example(edited, label)
                assert_allclose(changed["spekter"].get_xlim(), [435, 446])
                amplitude = abs(changed["F"])/len(changed["lyd"])
                assert_allclose(amplitude[440:442], [0.31848, 0.31814], atol=1e-5)
                # 4800 Hz is above the Nyquist frequency and shows up at ±3200 Hz.
                edited = code.replace("1200*t", "4800*t").replace("(-1600, 1600)", "(-4000, 4000)")
                changed = run_example(edited, label)
                assert_allclose(changed["spekter"].get_xlim(), [-4000, 4000])
                amplitude = abs(changed["F"])/len(changed["lyd"])
                assert_allclose(sorted(changed["hz"][amplitude > 0.1]), [-3200, -440, 440, 3200])
                assert_allclose(amplitude[3200], 0.25)
            if label == "anslag":
                # The jump at t=0 adds about T/2 at all frequencies, which matters most at the edges.
                w, estimate = data[label]["w"], data[label]["anslag"]
                edge = abs(w) > 0.8*np.pi/data[label]["T"]
                assert all(abs(estimate[edge]) > 1.4*abs(1/(2+1j*w[edge])))

                def at_zero(size, step, mean=False):
                    edited = code.replace("N = 16", f"N = {size}").replace("T = 0.1", f"T = {step}")
                    if mean:  # The mean value 1/2 at the jump removes the extra T/2.
                        edited = edited.replace("f = np.exp(-2*t)\n", "f = np.exp(-2*t)\nf[0] = 0.5\n")
                    return run_example(edited, label)["anslag"][0]
                assert_allclose(at_zero(32, 0.1), 0.5507, atol=5e-5)
                assert_allclose(at_zero(64, 0.05) - 0.5, (at_zero(32, 0.1) - 0.5)/2, rtol=0.1)
                assert abs(at_zero(64, 0.05, mean=True) - 0.5) < 1e-3
            if label == "filter":
                # Without copy() both filters change F, and both curves vanish.
                changed = run_example(code.replace(".copy()", ""), label)
                assert max(abs(changed["dyp"])) < 1e-10 and max(abs(changed["lys"])) < 1e-10
        # Each week ends with one debugging task in Basic python.
        assert len(debugging) == 1, slug
    return data


def series(d):
    saw = d["sagtann"]
    assert_allclose(saw["s"][::600], 1, atol=1e-12)
    assert_allclose([d["effekt"]["maalt_effekt"], d["effekt"]["fra_rekken"]], 49/72)
    square = d["firkant"]
    assert_allclose(square["s"], -square["s"][::-1], atol=1e-12)
    triangle = d["trekant"]
    # Integrate the two straight pieces to check the coefficients in the notes.
    x = np.arange(20000)*np.pi/20000
    y = np.minimum(x, (np.pi-x)/3)
    partial = np.zeros_like(triangle["x"])
    for n in range(1, triangle["N"]+1):
        b = 2*np.mean(y*np.sin(n*x))
        assert_allclose(b, 8*np.sin(n*np.pi/4)/(3*np.pi*n**2), atol=3e-9)
        partial += b*np.sin(n*triangle["x"])
    assert_allclose(triangle["s"], partial, atol=2e-8)
    string = d["streng"]
    assert_allclose(string["u"], np.sin(4*np.pi*string["x"]), atol=1e-13)
    rod = d["stav"]
    for line, t in zip(rod["ax"].lines, [0, 0.02, 0.1], strict=True):
        y = line.get_ydata()
        assert_allclose(y[[0, -1]], 0, atol=1e-12)
        assert_allclose(y[200], -3*np.exp(-np.pi**2*t))
    plate = d["plate"]
    u = plate["u"]
    assert_allclose(u[[0, -1]], 0, atol=1e-12)
    assert_allclose(u[:, 0], 0)
    a = np.pi*plate["akse"]
    assert_allclose(u[:, -1], np.sin(4*a)-3*np.sin(a), atol=1e-12)
    # Opposite signs of u_xx and u_yy distinguish equilibrium from the wave equation.
    residual = np.diff(u, n=2, axis=0)[:, 1:-1] + np.diff(u, n=2, axis=1)[1:-1, :]
    assert np.max(abs(residual)) < 1e-5


def transforms(d):
    pulse = d["pulstog"]
    integral = pulse["L"]*pulse["c"]
    w = pulse["wn"]
    assert_allclose(integral[w == 0], 2)
    assert_allclose(integral*w, 2*np.sin(w), atol=1e-12)
    assert_allclose(d["stot"]["snitt"], -1, atol=5e-6)
    delayed = d["forsinkelse"]
    assert_allclose(abs(delayed["F_verdier"]), abs(delayed["G_verdier"]))
    tone = d["baere"]
    assert_allclose(tone["flyttet"], tone["flyttet"][::-1])
    response = d["respons"]
    assert_allclose(response["anslag"], response["y"], atol=response["bredde"]/2)
    assert_allclose(response["tid"][np.argmax(response["y"])], 1)
    assert_allclose(max(response["y"]), 1-np.exp(-2))


def samples(d):
    t = d["prover"]["prover"]
    assert_allclose(np.cos(4*np.pi*t), np.cos(16*np.pi*t), atol=1e-12)
    assert_allclose(d["dft"]["F"], [5, -4-1j*np.sqrt(3), -4+1j*np.sqrt(3)])
    assert_allclose(d["retur"]["tilbake"], [-1, 4, 2])
    a = d["anslag"]
    ratio = np.exp(-(2+1j*a["w"])*a["T"])
    assert_allclose(a["anslag"], a["T"]*(1-ratio**a["N"])/(1-ratio))
    assert_allclose([d["energi"]["tid"], d["energi"]["frekvens"]], 21)
    assert_allclose(d["syklus"]["y"], [-4, 13, -9])
    assert_allclose(d["syklus"]["svar"], d["syklus"]["y"])
    tones = d["toner"]
    peaks = tones["hz"][abs(tones["F"]) > 1]
    assert_allclose(sorted(peaks), [-1200, -440, 440, 1200])
    filtered = d["filter"]
    for label, hz, amplitude in [("dyp", 440, 1), ("lys", 1200, 0.5)]:
        expected = amplitude*np.sin(2*np.pi*hz*filtered["t"])
        assert_allclose(filtered[label], expected, atol=1e-10)
    assert_allclose(filtered["dyp"]+filtered["lys"], tones["lyd"], atol=1e-10)


if __name__ == "__main__":
    data = examples()
    series(data)
    transforms(data)
    samples(data)
    print(f"Checked {len(data)} Fourier examples, including the PDE solutions and both filters, "
          f"and {len(REPAIRS)} debugging tasks.")
