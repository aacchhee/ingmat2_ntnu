"""Check both the deliberate mistake and its reference repair."""
import contextlib
import io
import math

import matplotlib.pyplot as plt

# Function, original text, repair, tolerance, (inputs, expected value) pairs.
CASES = {
    1: ("bolgetopp", "x - 2*t", "x + 2*t", 1e-10,
        [((0.5,), -1), ((0.25,), -0.5)]),
    2: ("sjekk_stigning", "1:-1]) / (2*dx)", "1:-1]) / (2*dy)", 1e-10,
        [((21, 41), 0), ((41, 21), 0), ((21, 21), 0)]),
    3: ("signal_midt", "ny[-1] = 0\n        ny[0] = n * dt", "ny[-1] = n * dt", 1e-10,
        [((60,), 0.1), ((85,), 0.35)]),
    4: ("sjokkposisjon", "return u**2", "return u**2 / 2", 0.020001,
        [((100,), 0.2), ((50,), 0.1)]),
    5: ("feil_kurve", "rhs[0] += a", "rhs[0] -= a", 1e-10,
        [((9,), 0), ((19,), 0)]),
    6: ("stav_midt", "r = dt / dx", "r = dt / dx**2", 0.002,
        [((n,), math.exp(-0.1 * math.pi**2)) for n in (20, 40)]),
    7: ("feil_rutenett", "vy = vx", "vy = 1 / (y[1] - y[0])**2", 1e-8,
        [((10, 5), 0), ((5, 10), 0), ((10, 10), 0)]),
    8: ("plate_endring", "ny = np.zeros_like(u)", "ny = u.copy()", 1e-10,
        [((1,), 0), ((50,), 0)]),
}

# A line that only the repaired program prints, and a tempting one-line edit
# that keeps the mistake but returns the expected values.
PRINTED = {
    # Signal prescribed at both ends: the outflow end must stay 0.
    3: ("Venstre og høyre ende: 0.0 0.6", ("ny[-1] = 0", "ny[-1] = n * dt")),
}


def check_printed_repair(label, code, mistake, repair, expected):
    """The starter code hides the expected printout and the one-line repair shows it."""
    assert code.count(mistake) == 1, label
    printed = []
    for source in (code, code.replace(mistake, repair)):
        with contextlib.redirect_stdout(io.StringIO()) as output:
            exec(compile(source, label, "exec"), {})
        plt.close("all")
        printed.append(output.getvalue())
    assert expected not in printed[0], label
    assert expected in printed[1], label


def check_debugging(number, code):
    name, mistake, repair, tolerance, cases = CASES[number]
    assert code.count(mistake) == 1, name
    if number in PRINTED:
        expected, (line, edit) = PRINTED[number]
        check_printed_repair(name, code, mistake, repair, expected)
        assert code.count(line) == 1, name
        with contextlib.redirect_stdout(io.StringIO()) as output:
            exec(code.replace(line, edit), {})
        assert expected not in output.getvalue(), name
    with contextlib.redirect_stdout(io.StringIO()):
        for fixed in (False, True):
            scope = {}
            exec(code.replace(mistake, repair) if fixed else code, scope)
            for args, expected in cases:
                value = scope[name](*args)
                # Equal spacing hides the error in tasks 2 and 7.
                should_pass = fixed or (number in (2, 7) and args[0] == args[1])
                assert math.isfinite(value), (name, args)
                assert (abs(value - expected) < tolerance) == should_pass, (name, fixed, args, value)
                plt.close("all")
