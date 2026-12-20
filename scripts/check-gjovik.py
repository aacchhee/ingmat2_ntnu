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

from overview import ROOT, module
from chapters import chapter_folder, lesson_text
from fences import bodies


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
    for slug, path in module(name)["paths"].items():
        text = lesson_text(path)
        for code in bodies(text, "pyodide-python"):
            label = re.search(r"^#\| label: (.+)$", code, re.M)[1]
            assert label not in data, label
            env = run(code, label)
            env["source"] = code
            data[label] = env
            if name == "optimisation/g" and "matplotlib" in code:
                stem = label.removeprefix(f"opti-g-{slug}-")
                assert "#| code-fold: true" not in code, label
                assert "plt.show()" in code, label
                large = stem in ("bowl", "baner")
                image = chapter_folder(path) / f"{stem}.webp"
                if f"](/{image.relative_to(ROOT).as_posix()})" in text:
                    if figures:
                        env["fig"].savefig(image, dpi=160 if large else 125, bbox_inches="tight",
                                           pil_kwargs={"quality": 93 if large else 87})
                    assert image.is_file(), image
    return data


def optimisation(data):
    assert len(data) == 47
    profile = data["opti-g-search-profil"]
    assert profile["i"] == 4
    changed = run(profile["source"].replace("[2, 0, 1", "[-2, 0, 1"), "new low")
    assert changed["i"] == 0
    for short, plot in [("gittertall", "rutenett"), ("tilfeldige", "trekk")]:
        assert_allclose(data["opti-g-search-"+short]["best"], data["opti-g-search-"+plot]["best"])
    for name in ("gittertall", "rutenett"):
        grid = data["opti-g-search-" + name]
        assert_allclose(grid["best"], 2/9)
        assert run(grid["source"].replace("n = 4", "n = 5"), name)["best"] == 0
    assert data["opti-g-descent-toleranse"]["k"] == 10
    assert_allclose(data["opti-g-descent-tall"]["ny"], data["opti-g-descent-snitt"]["ny"])
    assert_allclose(data["opti-g-fit-tall"]["avvikene"], [0, 0.5, -1, 0.5, 0])
    assert_allclose(data["opti-g-fit-avvik"]["avvikene"]**2, [0.25, 0, 2.25, 0, 0.25])
    shifted = run(data["opti-g-fit-avvik"]["source"].replace("b = 0", "b = 0.5"), "intercept")
    assert_allclose(shifted["avvikene"], data["opti-g-fit-tall"]["avvikene"])
    assert_allclose(data["opti-g-models-rate"]["avvikene"], data["opti-g-models-kopp"]["avvikene"])
    assert_allclose([data["opti-g-fit-beregn"][k] for k in ("a", "b")], [0.5, 0.5])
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
                         ("linear-linprog", [45, 75]), ("linear-grenser", [120, 0, -600])]:
        result = data["opti-g-" + label]["svar"]
        assert result.success, label
        assert_allclose(result.x, point, atol=1e-5)
    trade = data["opti-g-linear-grenser"]
    assert_allclose(-trade["svar"].fun, 2700)
    sell_only = run(trade["source"].replace("(None, None)]", "(0, None)]"), "sell only")["svar"]
    assert_allclose([*sell_only.x, -sell_only.fun], [45, 75, 0, 2625], atol=1e-5)
    cooling = data["opti-g-models-tilpasning"]
    residuals = cooling["svar"].fun
    assert_allclose(residuals, cooling["avvik"](cooling["svar"].x))
    assert_allclose(sum(residuals**2), 2*cooling["svar"].cost)
    together = run(cooling["source"] + "\n" + data["opti-g-models-parabel"]["source"], "models")
    assert_allclose(together["avvik"]([0.1]), cooling["avvik"]([0.1]))
    rerun = run(cooling["source"].replace("[0.05]", "[0.15]"), "second start")
    assert_allclose(rerun["svar"].x, cooling["svar"].x)
    dual = data["opti-g-dual-kontroll"]
    assert dual["plan_ok"] and dual["priser_ok"]
    assert dual["tilbudssum"] == dual["inntekt"] == 2625 == -data["opti-g-linear-linprog"]["svar"].fun
    plans = data["opti-g-dual-skruer"]["printed"].splitlines()[1:]
    assert sorted(row for row in plans if row.endswith(" 800")) == ["1 2 800", "2 0 800"]
    assert max(int(row.split()[-1]) for row in plans) == 800

    # The solver's marginals are the shadow prices, valid while both resources are used up.
    shadow = data["opti-g-dual-skyggepris"]

    def resources(places, plastic):
        code = shadow["source"].replace("plasser = 120", f"plasser = {places}")
        return run(code.replace("plasser, 1800]", f"plasser, {plastic}]"), "shadow prices")["svar"]

    prices = [dual["u"], dual["v"]]
    assert_allclose(-shadow["svar"].ineqlin.marginals, prices)
    extra = resources(121, 1800)
    assert_allclose([*extra.x, -extra.fun], [43.5, 77.5, 2625 + dual["u"]])
    for places, plastic in [(90, 1800), (150, 1800), (120, 1440), (120, 2400)]:
        edge = resources(places, plastic)
        assert_allclose(-edge.fun, 2625 + np.dot(prices, [places - 120, plastic - 1800]))
        assert_allclose([edge.x.sum(), np.dot(edge.x, [20, 12])], [places, plastic], atol=1e-6)
    for places, plastic in [(89, 1800), (151, 1800), (120, 1439), (120, 2401)]:
        assert not np.allclose(-resources(places, plastic).ineqlin.marginals, prices)
    full = resources(151, 1800)
    assert_allclose([-full.fun, full.ineqlin.marginals[0]], [3000, 0], atol=1e-9)
    whole = data["opti-g-dual-heltall"]
    assert_allclose(-whole["svar"].fun, 800)
    assert_allclose(whole["svar"].x, np.round(whole["svar"].x))
    assert f"{round(whole['x'])} {round(whole['y'])} 800" in plans
    relaxed = run(whole["source"].replace("integrality=[1, 1]", "integrality=[0, 0]"), "relaxation")
    assert_allclose([relaxed["x"], relaxed["y"], -relaxed["svar"].fun], [1.5, 1.5, 900])
    assert_allclose(-relaxed["svar"].ineqlin.marginals, [10, 10, 0], atol=1e-9)

    # Each debugging task must demonstrate the error before the repair.
    repairs = {
        "search": ("best = 0", "best = flyttet_skal(-1, -1)", "Minste verdi: 4.0"),
        "descent": ("hoyde(x, y) < tol", "gradientlengde < tol", "Stopper etter 10 steg"),
        "fit": ("[sum(t), 1]]", "[sum(t), len(t)]]", "a og b: 0.5 0.5\nKvadratsum: 1.5"),
        "models": ("sum(avvikene)", "sum(avvikene**2)", "Beste rate: 0.1\nKvadratsum: 0.54"),
        "constraints": ("vx, vy = 1, 1", "vx, vy = 1, -1",
                        "Punkt 0 2   Endringsrate -4\nPunkt 1 1   Endringsrate 0"),
        "linear": ("[[1, 20], [1, 12]]", "[[1, 1], [20, 12]]",
                   "Kasser med ølglass og champagneglass 45 75\nStørste inntekt i kr 2625"),
        "dual": ("lstsq(bruk,", "lstsq(bruk.T,",
                 "Pris per plass i kr 12.5\nPris per kg plast i kr 0.625\n"
                 "Tilbud for alle ressursene i kr 2625.0"),
    }
    assert sorted(label for label in data if label.startswith("debug-")) == \
        sorted("debug-opti-g-" + slug for slug in repairs)
    for slug, (mistake, repair, expected) in repairs.items():
        cell = data["debug-opti-g-" + slug]
        assert cell["source"].count(mistake) == 1, slug
        assert expected not in cell["printed"], slug
        assert expected in run(cell["source"].replace(mistake, repair), slug)["printed"], slug


def weekly_problems(data):
    """Check the worked examples and run the experiments students are asked to try."""
    def trial(label, edits):
        code = data[label]["source"]
        for before, after in edits.items():
            assert code.count(before) == 1, (label, before)
            code = code.replace(before, after)
        return run(code, label)

    assert_allclose(data["readings-g-avkjoling"]["u"][[0, 50, 100]],
                    [20, 20 + 40*np.exp(-np.pi**2/8), 20])
    for denominator in (64, 256):
        e = trial("readings-g-oppgave", {"np.pi**2/64": f"np.pi**2/{denominator}"})
        assert_allclose(e["u"][0], 60)
        # Both profiles fit the same initial data, only one solves the PDE.
        assert bool(np.isclose(e["b"], 0.25*(np.pi/8)**2)) == (denominator == 256)

    assert_allclose(data["rod-g-gitter"]["x"], np.arange(5))
    fine = trial("rod-g-gitter", {"antall_punkter = 5": "antall_punkter = 9"})
    assert_allclose(fine["x"], np.arange(9)/2)
    assert_allclose(data["grid-g-poisson"]["u"], [24, 26, 26])
    for n in (2, 4, 8, 16):
        e = trial("grid-g-oppgave", {"n = 2": f"n = {n}", "b[j] = 0": "b[j] = h**2*12*x**2"})
        x = np.arange(1, n)/n
        # For this quartic the discrete solution has a known error at every node.
        assert_allclose(e["u"] - (20+x-x**4), -x*(1-x)/n**2, atol=1e-12)

    chart = data["plate-g-kart"]
    for label, shape in [("plate-g-kilde", (3, 4)), ("plate-g-kart", (2, 2))]:
        image = data[label]["bilde"]
        assert image.origin == "upper" and image.get_clim() == (20, 80)
        assert image.get_array().shape == shape
    assert_allclose(chart["kart"], [[42.5, 42.5], [27.5, 27.5]])
    assert_allclose(chart["A"] @ chart["u"], chart["side"])
    fine = data["plate-g-finere"]
    assert_allclose(fine["platekart"](3), chart["kart"])
    k = np.arange(1, 200, 2)
    # Sine series for the plate with 80 °C on top, evaluated 1 cm from the left and top edges.
    series = 20 + 60*sum(4/(k*np.pi)*np.sin(k*np.pi/3)*np.sinh(2*k*np.pi/3)/np.sinh(k*np.pi))
    assert_allclose(fine["eksakt"], series, atol=5e-5)
    errors = [series - fine["platekart"](n)[n//3 - 1, n//3 - 1] for n in (3, 6, 12, 24)]
    assert_allclose(errors, [0.343, 0.116, 0.032, 0.008], atol=5e-4)
    assert fine["printed"].splitlines() == [
        "h = 1.0 cm: 42.5 °C. Feil: 0.343", "h = 0.5 cm: 42.727 °C. Feil: 0.116",
        "h = 0.25 cm: 42.811 °C. Feil: 0.032", "h = 0.125 cm: 42.835 °C. Feil: 0.008"]
    ratios = np.array(errors[:-1])/errors[1:]
    assert all(np.diff(ratios) > 0) and 3.9 < ratios[-1] < 4
    assert_allclose(data["plate-g-oppgave"]["u"], 20)
    assert sorted(data["plate-g-oppgave"]["naboer"][4]) == [1, 3, 5, 7]
    for i, q, centre in [(0, 30, 21.875), (1, 30, 23.75), (4, 30, 31.25), (1, 80, 30)]:
        e = trial("plate-g-oppgave", {"plass = 0": f"plass = {i}", "q = 30": f"q = {q}",
                                     "# Legg til bidraget fra varmeelementet her": "side[plass] += q*h**2"})
        assert_allclose(e["u"][4], centre)

    errors = []
    for n, m in [(8, 16), (16, 64), (32, 256)]:
        e = trial("rod-g-feil", {"n = 8": f"n = {n}", "m = 16": f"m = {m}"})
        assert e["r"] == 0.25
        assert_allclose(e["u"][[0, -1]], 20)
        errors.append(max(e["feil"]))
    assert_allclose(np.array(errors[:-1])/errors[1:], 4, rtol=0.01)
    # More time steps alone: Euler (too cold) no longer cancels the space error (too warm).
    centre = []
    for m in (16, 256, 4096):
        e = trial("rod-g-feil", {"m = 16": f"m = {m}"})
        centre.append(e["u"][4] - e["eksakt"][4])
        if m == 256:
            assert 1.7 < max(e["feil"])/errors[0] < 2
    assert centre[0] < 0 < centre[1] < centre[2] and round(centre[2], 2) == 0.17
    # Over one minute the rod from 4.1 approaches the straight line from 2.4 with q = 0.
    line = trial("rod-g-tabell", {"[1, 2]": "range(1, 61)"})
    assert_allclose(line["gammel"], [60, 50, 40, 30, 20], atol=0.01)
    for kappa in (0.1, 0.25, 0.4):
        for n, m in [(8, 32), (16, 128)]:
            e = trial("rod-g-oppgave", {"kappa = 0.10": f"kappa = {kappa}",
                                        "n = 8": f"n = {n}", "m = 32": f"m = {m}",
                                        "ny_rad[i] = u[i]": "ny_rad[i] = u[i] + r*(u[i-1]-2*u[i]+u[i+1])"})
            target = 20 + 40*np.exp(-kappa*8*(np.pi/4)**2)
            assert e["r"] <= 0.5 and (max(e["u"]) <= 32) == (target <= 32)
            assert_allclose(max(e["u"]), target, atol=0.3)

    exact = trial("flow-g-oppstroms", {"m = 24": "m = 12"})
    assert_allclose(exact["u"], exact["eksakt"])
    assert 0.30 < max(data["flow-g-oppstroms"]["u"]) < 0.32
    peaks = []
    for n, m in [(20, 24), (20, 12), (40, 48)]:
        e = trial("flow-g-oppgave", {
            "n = 20": f"n = {n}", "m = 24": f"m = {m}",
            "# Sett innløpsverdien og oppdater resten av punktene":
                "ny[-1] = 0\n    for i in range(n):\n        ny[i] = (1-nu)*u[i]+nu*u[i+1]"})
        peaks.append(max(e["verdier"]))
        if e["nu"] == 1:
            assert_allclose(e["verdier"], np.maximum(0, 1-abs(1.5*e["t"]-3)))
    assert 0 < peaks[0] < peaks[2] < 0.7 < peaks[1] == 1

    assert data["string-g-fart"]["N"] == 2
    standing = data["string-g-staaende"]
    assert standing["T"] == 10
    for line in standing["ax"].lines:
        assert_allclose(line.get_ydata()[[0, 100, 200]], 0, atol=1e-12)
    for speed in (0, 1):
        errors = []
        for n in (20, 40):
            e = trial("string-g-oppgave", {"n = 20": f"n = {n}", "w_midt = 0": f"w_midt = {speed}",
                                           "dt*w[i]": "dt*w[i] + nu**2*D/2",
                                           "2*u[i] - forrige[i]": "2*u[i] - forrige[i] + nu**2*D"})
            k = np.pi/10
            exact = 2*np.cos(k*e["tid"]) + speed*np.sin(k*e["tid"])/k
            assert e["nu"] == 0.5
            assert_allclose(e["midt"][round(5/e["dt"])], speed/k, atol=0.01)
            assert_allclose(e["u"][[0, -1]], 0)
            errors.append(max(abs(e["midt"]-exact)))
        assert errors[0] < 0.025 and errors[1] < 0.26*errors[0]


def pde(data):
    assert len(data) == 39
    weekly_problems(data)
    assert_allclose(data["rod-g-tabell"]["gammel"], data["rod-g-data"]["tabell"][2])
    # 1.3 evaluates the proposed formula, so changing the formula changes the residual.
    rest = data["rod-g-rest"]["source"]
    for before, after, residual in [("a = 2", "a = 2", 0), ("a = 2", "a = 3", 1),
                                    ("x**2 + a*t", "x**3 + a*t", -4)]:
        assert rest.count(before) == 1, before
        e = run(rest.replace(before, after), "rod-g-rest")
        assert_allclose(e["ut"] - e["kappa"]*e["uxx"], residual, atol=1e-3)
        assert f"høyre side: {float(residual)}\n" in e["printed"], after
    # 4.2: with both ends insulated no heat leaves the rod, so it settles above 20 degrees.
    film = data["rod-g-film"]["source"]
    assert film.count("    u = ny_rad\n") == 1
    ends = ("    ny_rad[10] = u[10] + 2*r*(u[9]-u[10])\n"
            "    ny_rad[0] = u[0] + 2*r*(u[1]-u[0])\n")
    insulated = np.array(run(film.replace("    u = ny_rad\n", ends + "    u = ny_rad\n"),
                             "insulated")["bilder"])
    assert_allclose(insulated.sum(axis=1) - insulated[:, [0, -1]].sum(axis=1)/2, 260)
    assert insulated[-1].min() > 25
    assert_allclose(data["rod-g-kontroll"]["anslag"], 12.125)
    # For x**3 at x = 1 the forward error is 3h + h**2 and the central error is h**2.
    h = np.array([1, 0.5, 0.25])
    rows = np.array(re.findall(r"[\d.]+", data["grid-g-orden"]["printed"]), float).reshape(3, 3)
    assert_allclose(rows, np.column_stack([h, 3*h + h**2, h**2]))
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
        "plate": ("[[4, 1], [-1, 4]]", "[[4, -1], [-1, 4]]", "44.0 41.0"),
        "rod": ("neste[i-1]", "u[i-1]", "[20, 35.0, 50.0, 35.0, 20]"),
        "flow": ("[0] + u[:-1]", "u[1:] + [0]", "Steg 3 [1, 0, 0, 0, 0]\nSteg 4 [0, 0, 0, 0, 0]"),
        "string": ("+ forrige[i]", "- forrige[i]", "Steg 4 [0, 0, -2, 0, 0]"),
    }
    for slug, (mistake, repair, expected) in repairs.items():
        cell = data["debug-g24-" + slug]
        assert cell["source"].count(mistake) == 1, slug
        assert expected not in cell["printed"], slug
        assert expected in run(cell["source"].replace(mistake, repair), slug)["printed"], slug
    # The suggested follow-up must also tell the mistake from the repair.
    for slug, before, after, expected in [
            ("grid", "x**2", "x**4", "1 14.0\n0.5 12.5\n0.25 12.125"),
            ("string", "[2, 3, 4]", "range(2, 9)", "Steg 8 [0, 0, 2, 0, 0]")]:
        mistake, repair, _ = repairs[slug]
        code = data["debug-g24-" + slug]["source"]
        assert code.count(before) == 1, slug
        code = code.replace(before, after)
        assert expected not in run(code, slug)["printed"], slug
        assert expected in run(code.replace(mistake, repair), slug)["printed"], slug


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--figures", action="store_true", help="Regenerate the optimisation reference plots")
    args = parser.parse_args()
    optimisation(examples("optimisation/g", args.figures))
    pde(examples("pde/g2024"))
    print("Checked 47 optimisation cells and 39 PDE cells, including three animations "
          "and 13 debugging tasks.")
