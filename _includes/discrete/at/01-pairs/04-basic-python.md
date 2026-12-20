#### 1. Par og oddetall

Fullfør `til_overs(n)`. Returner resten når n deles på 2. Bruk operatoren `%`. Bytt ut `pass` med en linje som begynner med `return`.

```{py-exercise}
#| label: discrete-at-pairs
#| caption: Par og oddetall
#| task: Fullfør til_overs(n). Returner resten når n deles på 2. Bruk operatoren %.
#| show-test-hints: true
def til_overs(n):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - 0) < 1e-8)(til_overs(2)), "Finn hvor mange som blir til overs, ikke hvor mange par du kan lage."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - 1) < 1e-8)(til_overs(5)), "Sjekk verdien av til_overs(5)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - 0) < 1e-8)(til_overs(4)), "Sjekk verdien av til_overs(4)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - 1) < 1e-8)(til_overs(9)), "Lag par av de ni målepunktene. Hvor mange mangler en partner?"

## RIGHT ##
def til_overs(n):
    return n%2

## WRONG ##
def til_overs(n):
    return n//2
```
