"""Check example answers and common alternative submissions against the lesson tests."""
from pathlib import Path
import re

import numpy as np


ROOT = Path(__file__).resolve().parents[1]

# Alternatives students can reach by following the worked examples.
CORRECT = {
    "fourier-convolution-andre": "(1j*w)**2 * F",
    "fourier-spectrum-puls": "2 if w == 0 else (np.exp(1j*w) - np.exp(-1j*w))/(1j*w)",
    "fourier-fft-forste": "complex(sum(prover))",
    "fourier-fft-plass": "np.int64((n - m) % N)",
    "opti-g-linear-maal": "[-a, -b]",
    "opti-g-descent-liten": "np.sqrt(gx**2 + gy**2) < tol",
    "pde-7-indeks": "np.int64(i*n + j)",
    "pde-8-rammer": "list(np.arange(0, n, hopp))",
}

INCORRECT = {
    "felles-1-nivaa": ["np.array([x*x + y*y])", "np.array(x*x + y*y)"],
    "fourier-spectrum-puls": ["2 if w == 0 else abs(2*np.sin(w)/w)", "2*np.sin(w) if w else 2"],
    "fourier-convolution-fase": ["(-w*d) % (2*np.pi)"],
    "fourier-fft-forste": ["abs(sum(prover))", "int(sum(prover))"],
    "fourier-fft-plass": ["float((n-m) % N)", "n-m if n >= m else N-1"],
    "fourier-fft-lavpass": ["0 if abs(hz) > 1000 else verdi"],
    "opti-g-search-skal": ["4 + (x-1+y-2)**2"],
    "opti-g-models-fall": ["abs(start-slutt)"],
    "opti-g-descent-liten": ["int(np.hypot(gx, gy) < tol)"],
    "pde-g24-string-forste": ["(V+H)//2"],
    "pde-4-steg": ["(v+h)/2 - r*(int(h)**2 - int(v)**2)/4"],
    "pde-5-avstand": ["round(1/(m+1), 2)"],
    "pde-8-temperatur": ["np.array([u[steg][p]])"],
    "laplace-g-rules-maaling": ["t if t < 4 else 0", "t if 1 <= t <= 2 else 0"],
}


def passes(answer, tests):
    # Like the browser, give each submission its own namespace.
    scope = {"np": np}
    exec(answer, scope)
    try:
        exec(tests, scope)
    except AssertionError:
        return False
    return True


def check():
    paths = [*(ROOT / "_includes/skills").glob("*.md"), *(ROOT / "modules").rglob("*.qmd")]
    checked = set()
    count = 0
    for path in sorted(paths):
        for block in re.findall(r"^```\{py-exercise\}\n(.*?)^```", path.read_text(), re.M | re.S):
            label = re.search(r"^#\| label: (\S+)", block, re.M)[1]
            starter, tests, model, wrong = re.split(r"^## (?:TESTS|RIGHT|WRONG) ##\n", block, flags=re.M)
            assert passes(model, tests), (path, label, "model")
            assert not passes(wrong, tests), (path, label, "wrong answer")
            assert not passes(starter, tests), (path, label, "starter")
            signature = re.search(r"^def .+?:", starter, re.M)[0]
            if label in CORRECT:
                assert passes(f"{signature}\n    return {CORRECT[label]}", tests), label
            for expression in INCORRECT.get(label, []):
                assert not passes(f"{signature}\n    return {expression}", tests), (label, expression)
            checked.add(label)
            count += 1
    missing = (CORRECT.keys() | INCORRECT.keys()) - checked
    assert not missing, missing
    print(f"Checked {count} exercises, their starter code, model answers and alternative submissions.")


if __name__ == "__main__":
    check()
