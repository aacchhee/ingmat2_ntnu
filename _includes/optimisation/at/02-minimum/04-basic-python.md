#### 1. Minste verdi

Fullfør `billigst(a, b)`. Returner den laveste av prisene a og b. Du kan bruke min. Bytt ut `pass` med en linje som begynner med `return`.

```{py-exercise}
#| label: optimisation-at-minimum
#| caption: Minste verdi
#| task: Fullfør billigst(a, b). Returner den laveste av prisene a og b. Du kan bruke min.
#| show-test-hints: true
def billigst(a, b):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - 2) < 1e-8)(billigst(2, 3)), "Skill mellom den laveste prisen og valget som gir den."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (1.5)) < 1e-8)(billigst(1.5, 2)), "Ta med ørene når du returnerer prisen."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - 1) < 1e-8)(billigst(5, 1)), "Sjekk verdien av billigst(5, 1)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - 4) < 1e-8)(billigst(4, 4)), "Sjekk verdien av billigst(4, 4)."

## RIGHT ##
def billigst(a, b):
    return min(a,b)

## WRONG ##
def billigst(a, b):
    return "a" if a <= b else "b"
```
