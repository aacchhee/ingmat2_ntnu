#### 1. Kapasitet

Fullfør `ledig(n)`. Returner antall ledige plasser når n av 10 plasser er brukt. Bytt ut `pass` med en linje som begynner med `return`.

```{py-exercise}
#| label: optimisation-at-capacity
#| caption: Kapasitet
#| task: Fullfør ledig(n). Returner antall ledige plasser når n av 10 plasser er brukt.
#| show-test-hints: true
def ledig(n):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (10)) < 1e-8)(ledig(0)), "En tom bil har alle plassene ledige."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (0)) < 1e-8)(ledig(10)), "Hvor mange plasser er ledige når bilen er full?"
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - 8) < 1e-8)(ledig(2)), "Sjekk verdien av ledig(2)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - 5) < 1e-8)(ledig(5)), "Sjekk verdien av ledig(5)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - 6) < 1e-8)(ledig(4)), "Sjekk verdien av ledig(4)."

## RIGHT ##
def ledig(n):
    return 10-n

## WRONG ##
def ledig(n):
    return n-10
```
