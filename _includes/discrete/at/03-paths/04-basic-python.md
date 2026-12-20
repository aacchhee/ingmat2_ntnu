#### 1. Veier i en graf

Fullfør `lengde(a, b)`. Returner samlet lengde i km av to etapper på a og b km. Bytt ut `pass` med en linje som begynner med `return`.

```{py-exercise}
#| label: discrete-at-paths
#| caption: Veier i en graf
#| task: Fullfør lengde(a, b). Returner samlet lengde i km av to etapper på a og b km.
#| show-test-hints: true
def lengde(a, b):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - 5) < 1e-8)(lengde(2, 3)), "Her skal du finne hvor lang ruten er, ikke hvor mange kombinasjoner det finnes."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - 6) < 1e-8)(lengde(5, 1)), "Sjekk verdien av lengde(5, 1)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - 8) < 1e-8)(lengde(4, 4)), "Sjekk verdien av lengde(4, 4)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - 3.5) < 1e-8)(lengde(1.5, 2)), "Ta med den halve kilometeren i summen."

## RIGHT ##
def lengde(a, b):
    return a+b

## WRONG ##
def lengde(a, b):
    return a*b
```
