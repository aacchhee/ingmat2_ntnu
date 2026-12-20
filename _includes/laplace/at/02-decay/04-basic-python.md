#### 1. Eksponentiell nedgang

Fullfør `rest(m)`. Returner massen som er igjen av m gram etter én halveringstid. Bytt ut `pass` med en linje som begynner med `return`.

```{py-exercise}
#| label: laplace-at-decay
#| caption: Eksponentiell nedgang
#| task: Fullfør rest(m). Returner massen som er igjen av m gram etter én halveringstid.
#| show-test-hints: true
def rest(m):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - 1.0) < 1e-8)(rest(2)), "Ved eksponentiell nedgang forsvinner en fast andel av massen, ikke et fast antall gram."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - 2.5) < 1e-8)(rest(5)), "Sjekk verdien av rest(5)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - 2.0) < 1e-8)(rest(4)), "Sjekk verdien av rest(4)."

## RIGHT ##
def rest(m):
    return m/2

## WRONG ##
def rest(m):
    return m-5
```
