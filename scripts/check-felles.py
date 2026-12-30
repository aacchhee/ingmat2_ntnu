"""Check course selection and the numerical links between IMAG2024's measurement examples."""
import contextlib
import io

import matplotlib
import numpy as np

from build_courses import COURSES, plan
from chapters import ROOT, windows

matplotlib.use("Agg")
import matplotlib.pyplot as plt


def run_examples(tab, start, edits=None):
    """Run the experiment from its anchor without relying on earlier windows in the tab."""
    path = ROOT / "_includes/felles/g2024" / tab
    scope = {}
    text = path.read_text(encoding="utf-8")
    experiment = text[text.index("{#" + start + "}"):]
    output = io.StringIO()
    for block in windows(experiment, path):
        code = block.body
        for old, new in (edits or {}).items():
            code = code.replace(old, new)
        with contextlib.redirect_stdout(output):
            exec(compile(code, str(path), "exec"), scope)
        plt.close("all")
    return scope, output.getvalue()


def check_courses():
    for course in COURSES.glob("*.yml"):
        code = course.stem
        modules, _ = plan(code)
        if code == "imag2024":
            assert [m["name"] for m in modules] == ["felles/g2024", "pde/g2024", "discrete/g2024"]
            for m, size in zip(modules, (4, 6, 5)):
                assert len(m["paths"]) == size
                for path in m["paths"].values():
                    assert path.parent == ROOT / "modules" / m["name"], path
                    assert f"/_includes/{m['name']}/" in path.read_text(encoding="utf-8"), path
        (foundation,) = (m for m in modules if m["key"] == "felles")
        variant = "g" if code.startswith("imag") else "at"
        if code == "imag2024":
            variant = "g2024"
        expected = ROOT / "modules/felles" / variant
        assert len(foundation["paths"]) == 4 and all(
            path.parent == expected for path in foundation["paths"].values()
        ), f"{code}: forventet fire kapitler fra {expected}"


def check_measurements():
    grid, _ = run_examples("01-surfaces/03-applications.md", "measured-surface")
    # Leave the exploratory index at column 2. The prediction and both routes still start at P.
    slopes, _ = run_examples("02-partials/03-gradient.md", "measured-gradient", {
        "i, j = 1, 1": "i, j = 1, 2",
        "def nord(i, j):\n    pass": "def nord(i, j):\n    return (z[i+1, j] - z[i-1, j]) / (2*dy)",
        "    pass": "    return start + gx*h + gy*k",
    })
    taylor, results = run_examples("04-taylor/03-several-variables.md", "prediction-errors", {
        "    pass": "    return per_watt*watt + per_fart*fart",
    })
    belt, _ = run_examples("02-partials/02-partials.md", "different-units")
    np.testing.assert_allclose([belt["per_poeng"]*5, belt["per_sekund"]*belt["ekstra_tid"]], [6, 3])
    np.testing.assert_allclose(slopes["bidrag_sving"] + slopes["bidrag_vipp"], 1.8)
    z = grid["z"]
    assert z.shape == (len(grid["y"]), len(grid["x"])) == (4, 5)
    np.testing.assert_allclose(z, slopes["z"])
    np.testing.assert_allclose([z[1, 2], z[2, 1], z[grid["i"], grid["j"]]], [10.46, 10.04, 10.72])
    np.testing.assert_allclose([slopes["gx"], slopes["gy"], slopes["lokal"], slopes["snitt"]],
                               [0.06, -0.02, 0.02, 0.008])

    assert slopes["j"] == 2
    np.testing.assert_allclose([slopes["ost"](1, 2), slopes["nord"](1, 2)], [1/60, -0.00625])
    np.testing.assert_allclose(slopes["ny_hoyde"](z[1, 1], slopes["gx"], slopes["gy"], 0.3, 0.4), 10.27)
    np.testing.assert_allclose(taylor["temperaturendring"](5, 0.2), 0.4)
    np.testing.assert_allclose(100*(grid["andre"] - z[1]), [1, -2, 0, 1, -1], atol=1e-10)

    # Both paths use the same columns. Only the rows of the two turns differ.
    for route, rows in [("A", [1, 2, 2, 2]), ("B", [1, 1, 1, 2])]:
        profile = slopes["profil_" + route]
        distance = slopes["avstand_" + route]
        np.testing.assert_allclose(profile, z[rows, [1, 2, 3, 4]])
        lengths = np.hypot(np.diff(grid["x"][1:]), np.diff(grid["y"][rows]))
        np.testing.assert_allclose(np.diff(distance), lengths)
        np.testing.assert_allclose(slopes["bakker"](distance, profile), 100*np.diff(profile)/lengths)

    # The gentler route depends on whether we compare segments or estimates at their starts.
    np.testing.assert_allclose(slopes["A"], [0.02, 1/15, 0.05])
    np.testing.assert_allclose(slopes["B"], [0.06, 1/60, 0.023])
    np.testing.assert_allclose([max(slopes["bakker"](slopes["avstand_" + r], slopes["profil_" + r]))
                                for r in ("A", "B")], [16/3, 20/3])

    # The sign matters. The absolute value of the mean and the mean absolute error differ.
    assert "Gjennomsnittsavvik (mm) -3.3" in results
    assert "Absoluttverdi av snittet (mm) 3.3" in results
    assert "Snitt av absoluttavvik (mm) 10.0" in results
    assert "Gjennomsnittsavvik (mm) -40.0" in results
    for factor in (1, 5):
        h, k = 0.3*factor, 0.4*factor
        expected = z[1, 1] + slopes["gx"]*h + slopes["gy"]*k
        np.testing.assert_allclose(taylor["planhoyde"](h, k), expected)


def check_curvature():
    tab = "03-extrema/01-second-derivatives.md"
    for centre, expected in [(0, -2), (-2, 2)]:
        plate, _ = run_examples(tab, "three-heights", {"-1, 0, -1": f"-1, {centre}, -1"})
        np.testing.assert_allclose([plate["hxx"], plate["hyy"]], [expected, expected])

    for b, values in [(1, [-3, -1]), (2, [-4, 0]), (3, [-5, 1])]:
        model, output = run_examples("03-extrema/03-hessian.md", "plate-diagonal", {
            "b = 1": f"b = {b}",
        })
        assert f"Nordøst (mm) {b - 2}" in output
        height = model["platehoyde"]
        t = model["t"]
        np.testing.assert_allclose(height(t, t, b), (b - 2)*t**2, atol=1e-12)
        np.testing.assert_allclose(height(t, -t, b), (-b - 2)*t**2, atol=1e-12)
        if b == 3:
            estimates = height(0.5, 0.5, b), height(0.5, -0.5, b)
            errors = np.array([0.20, -0.95]) - estimates
            np.testing.assert_allclose(errors, [-0.05, 0.30])
            np.testing.assert_array_equal(abs(errors) <= 0.10, [True, False])

        np.testing.assert_allclose(model["egenverdier"], values, atol=1e-12)
        np.testing.assert_allclose(model["H"] @ model["egenvektorer"], model["egenvektorer"] * values, atol=1e-12)

    _, original = run_examples(tab, "row-curvature")
    _, changed = run_examples(tab, "row-curvature", {"10.26": "10.27"})
    assert original.splitlines()[:2] == ["1 Første (m/m) 0.06", "1 Andre (1/m) 0.0044"]
    assert changed.splitlines()[:2] == ["1 Første (m/m) 0.06", "1 Andre (1/m) 0.0022"]


if __name__ == "__main__":
    check_courses()
    check_measurements()
    check_curvature()
    print("Emnevalg, måletabell, stier og høydeanslag stemmer.")
