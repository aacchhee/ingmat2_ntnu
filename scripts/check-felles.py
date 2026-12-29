"""Check course selection and the numerical links between IMAG2024's measurement examples."""
import contextlib
import io

import matplotlib
import numpy as np

from build_courses import COURSES, plan
from chapters import ROOT, windows

matplotlib.use("Agg")
import matplotlib.pyplot as plt


def run_examples(tab):
    """Run the student windows in order and keep their values for comparison."""
    path = ROOT / "_includes/felles/g2024" / tab
    scope = {}
    for block in windows(path.read_text(encoding="utf-8"), path):
        with contextlib.redirect_stdout(io.StringIO()):
            exec(compile(block.body, str(path), "exec"), scope)
        plt.close("all")
    return scope


def check_courses():
    for course in COURSES.glob("*.yml"):
        code = course.stem
        modules, _ = plan(code)
        (foundation,) = (m for m in modules if m["key"] == "felles")
        variant = "g" if code.startswith("imag") else "at"
        if code == "imag2024":
            variant = "g2024"
        expected = ROOT / "modules/felles" / variant
        assert len(foundation["paths"]) == 4 and all(
            path.parent == expected for path in foundation["paths"].values()
        ), f"{code}: forventet fire kapitler fra {expected}"


def check_measurements():
    grid = run_examples("01-surfaces/03b-measured-surface.md")
    slopes = run_examples("02-partials/03b-measured-gradient.md")
    taylor = run_examples("04-taylor/03b-prediction-errors.md")
    z = grid["z"]
    assert z.shape == (len(grid["y"]), len(grid["x"])) == (4, 5)
    np.testing.assert_allclose(z, slopes["z"])
    np.testing.assert_allclose([z[1, 2], z[2, 1], z[grid["i"], grid["j"]]], [10.46, 10.04, 10.72])
    np.testing.assert_allclose([slopes["gx"], slopes["gy"], slopes["lokal"], slopes["snitt"]],
                               [0.06, -0.02, 0.02, 0.008])

    # Both paths use the same columns. Only the rows of the two turns differ.
    for route, rows in [("A", [1, 2, 2, 2]), ("B", [1, 1, 1, 2])]:
        profile = slopes["profil_" + route]
        distance = slopes["avstand_" + route]
        np.testing.assert_allclose(profile, z[rows, [1, 2, 3, 4]])
        lengths = np.hypot(np.diff(grid["x"][1:]), np.diff(grid["y"][rows]))
        np.testing.assert_allclose(np.diff(distance), lengths)
        np.testing.assert_allclose(slopes["bakker"](distance, profile), 100*np.diff(profile)/lengths)

    for factor in (1, 5):
        h, k = 0.3*factor, 0.4*factor
        expected = z[1, 1] + slopes["gx"]*h + slopes["gy"]*k
        np.testing.assert_allclose(taylor["planhoyde"](h, k), expected)


if __name__ == "__main__":
    check_courses()
    check_measurements()
    print("Emnevalg, måletabell, stier og høydeanslag stemmer.")
