"""Check the geometry in the first two chapters directly from the lesson cells."""

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from chapters import common_examples

examples = {label: code for chapter in ("surfaces", "partials")
            for label, code in common_examples(chapter)}


def example(label):
    code = examples[label]
    env = {}
    try:
        exec(compile(code, label, "exec"), env)
        plt.gcf().canvas.draw()
        env["ax"] = plt.gca()
    finally:
        plt.close("all")
    return env


def check_maps():
    circles = example("felles-all-surfaces-circles")
    assert circles["ax"].get_aspect() == 1
    # Linear interpolation across a grid cell gives a squared-radius error of order h².
    h = circles["X"][0, 1] - circles["X"][0, 0]
    for level, paths in zip(circles["kurver"].levels, circles["kurver"].allsegs):
        points = np.concatenate(paths)
        np.testing.assert_allclose(np.sum(points**2, axis=1), level, atol=h**2)
        assert np.all(np.abs(points) < 2)  # No circle hits the window edge.

    contours = example("felles-all-surfaces-contours")
    np.testing.assert_allclose(contours["kurver"].levels, [-0.6, -0.3, 0, 0.3, 0.6, 0.9])
    np.testing.assert_allclose(np.diff(contours["kurver"].levels), 0.3)
    for paths in contours["kurver"].allsegs:
        assert any(np.ptp(path, axis=0).max() > 0 for path in paths if path.size)
    data = example("felles-all-surfaces-heatmap")
    z = contours["z"]
    j, i = np.unravel_index(z.argmax(), z.shape)
    np.testing.assert_allclose([data["X"][j, i], data["Y"][j, i]], [-0.22, 0], atol=0.02)
    np.testing.assert_allclose(z.max(), 1.05706, atol=0.001)
    np.testing.assert_allclose(data["ax"].collections[0].get_array().reshape(z.shape), z)
    for plot in (contours, data):
        ax = plot["ax"]
        assert ax.get_aspect() == 1
        np.testing.assert_allclose(ax.axis(), [-3, 3, -4, 4])


def check_directions():
    surface, section = example("felles-all-partials-surface"), example("felles-all-partials-section")
    x, y, z = surface["ax"].lines[0].get_data_3d()
    t = section["t"]
    np.testing.assert_allclose([x, y], [2 + t/np.sqrt(2), -1 - t/np.sqrt(2)])
    np.testing.assert_allclose(z, np.sin(x*y))
    np.testing.assert_allclose(section["z2"], z, atol=1e-14)
    assert 0 in t
    slope = np.gradient(z, t)[t == 0].item()
    np.testing.assert_allclose(section["stigningstall"], slope, atol=0.0002)
    tangent = section["ax"].lines[1].get_ydata()
    np.testing.assert_allclose(tangent, np.sin(-2) + section["stigningstall"]*t)

    field = example("felles-all-partials-gradient-field")
    arrows = field["piler"]
    assert arrows.angles == "xy" and field["ax"].get_aspect() == 1
    radius = np.hypot(arrows.X, arrows.Y)
    assert np.all(radius > 0)
    np.testing.assert_allclose(arrows.U, arrows.X/radius)
    np.testing.assert_allclose(arrows.V, arrows.Y/radius)
    np.testing.assert_allclose(arrows.get_array().ravel(), radius**-2)


if __name__ == "__main__":
    check_maps()
    check_directions()
    print("Contour, heatmap, tangent and gradient checks passed")
