#### 1. Sprang i et signal

Fullfør `endring(a, b)`. Returner endringen i spenning fra a volt til b volt. Bytt ut `pass` med en linje som begynner med `return`.

```{py-exercise}
#| label: laplace-at-step
#| caption: Sprang i et signal
#| task: Fullfør endring(a, b). Returner endringen i spenning fra a volt til b volt.
#| show-test-hints: true
def endring(a, b):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - 1) < 1e-8)(endring(2, 3)), "Tenk på fortegnet: øker eller synker spenningen fra a til b?"
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (-0.5)) < 1e-8)(endring(2, 1.5)), "Spenningen kan falle med mindre enn én volt."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (-4)) < 1e-8)(endring(5, 1)), "Sjekk verdien av endring(5, 1)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - 0) < 1e-8)(endring(4, 4)), "Sjekk verdien av endring(4, 4)."

## RIGHT ##
def endring(a, b):
    return b-a

## WRONG ##
def endring(a, b):
    return a-b
```
