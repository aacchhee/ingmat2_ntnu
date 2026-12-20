#### 1. Fra tid til transform

Fullfør `transform(s)`. Returner verdien av 1/s for et positivt tall s. Bytt ut `pass` med en linje som begynner med `return`.

```{py-exercise}
#| label: laplace-at-transform
#| caption: Fra tid til transform
#| task: Fullfør transform(s). Returner verdien av 1/s for et positivt tall s.
#| show-test-hints: true
def transform(s):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - 0.5) < 1e-8)(transform(2)), "Signalet og vekten e^(-st) er begge positive. Hvilket fortegn må arealet da få?"
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - 0.2) < 1e-8)(transform(5)), "Sjekk verdien av transform(5)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - 0.25) < 1e-8)(transform(4)), "Sjekk verdien av transform(4)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (1/3)) < 1e-8)(transform(3)), "Bruk brøken uten å runde av."

## RIGHT ##
def transform(s):
    return 1/s

## WRONG ##
def transform(s):
    return -1/s
```
