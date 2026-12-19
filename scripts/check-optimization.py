"""Check the numerical examples in chapter 3 directly from the lesson sources."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import re

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from numpy.testing import assert_allclose


def check_plot(label, env):
    ax = plt.gca()
    assert ax.get_xlabel() and ax.get_ylabel(), label
    if label == "m3-3-1":
        x = env["kandidater"]
        assert_allclose(x, [-2, -1/3, 1, 2])
        assert_allclose(env["f"](x), [-9, 32/27, 0, 3])
        return

    assert ax.get_zlabel(), label
    x, y, z = env["x"], env["y"], env["z"]
    # Check each marker against a point of the actual surface grid.
    xp, yp, zp = ax.lines[-1].get_data_3d()
    for a, b, c in zip(xp, yp, zp):
        distance = np.hypot(x-a, y-b)
        pos = np.unravel_index(distance.argmin(), distance.shape)
        assert_allclose([distance[pos], z[pos]], [0, c], atol=1e-12, err_msg=label)

    if label == "m3-1-1":
        assert_allclose([np.cos(xp), np.sin(yp)], 0, atol=1e-12)
        assert_allclose(sorted(zp), [-2, 0, 2], atol=1e-12)
    elif label == "m3-2-2":
        assert_allclose(z.max(), 7)
    elif label == "m3-3-2":
        assert_allclose(z, (x-y)**2 + (y-1)**2, atol=1e-12)
        assert_allclose([z.min(), z.max()], [0, 10])
    elif label == "m3-3-3":
        radius = np.hypot(x, y)
        assert np.all(radius <= 2 + 1e-12), "The surface extends outside the disk"
        assert_allclose(radius[:, -1], 2)
        assert_allclose(z[:, -1], np.sqrt(x[:, -1]**2 + 4))
        assert_allclose([z.min(), z.max(), z[:, -1].min()], [0, np.sqrt(8), 2])


def run():
    lessons = Path(__file__).resolve().parents[1] / "_includes" / "module3"
    cells = re.compile(r"^```\{pyodide-python\}\n#\| label: (\S+)\n(.*?)^```", re.M | re.S)
    count = 0
    for path in sorted(lessons.glob("m3_*.md")):
        for label, code in cells.findall(path.read_text(encoding="utf8")):
            count += 1
            env = {}
            with redirect_stdout(StringIO()):
                exec(compile(code, label, "exec"), env)
            if label == "m3-1-snitt":
                assert env["f"](1, 0) == 1 and env["f"](0, 1) == -1
            elif label == "m3-2-1":
                assert_allclose(env["egenverdier"], [-3, -1])
            elif label == "m3-4-1":
                assert_allclose(env["egenverdier"], [-np.sqrt(2), 0, np.sqrt(2)], atol=1e-12)
                # Check a point away from the origin as students are invited to do.
                with redirect_stdout(StringIO()):
                    exec(code.replace("t = 0", "t = 2"), env)
                assert_allclose(env["egenverdier"], [-np.sqrt(18), 0, np.sqrt(18)], atol=1e-12)
            else:
                check_plot(label, env)
                plt.close("all")
    assert count == 13, count
    print(f"Checked {count} optimization examples")


if __name__ == "__main__":
    run()
