#### 1. Valgmuligheter

Fullfør `valg(a, b)`. Returner antall kombinasjoner av én skjorte og én bukse med a skjorter og b bukser. Bytt ut `pass` med en linje som begynner med `return`.

```{py-exercise}
#| label: discrete-at-choices
#| caption: Valgmuligheter
#| task: Fullfør valg(a, b). Returner antall kombinasjoner av én skjorte og én bukse med a skjorter og b bukser.
#| show-test-hints: true
def valg(a, b):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - 6) < 1e-8)(valg(2, 3)), "Hver skjorte kan kombineres med hver av buksene."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - 5) < 1e-8)(valg(5, 1)), "Sjekk verdien av valg(5, 1)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - 16) < 1e-8)(valg(4, 4)), "Sjekk verdien av valg(4, 4)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - 0) < 1e-8)(valg(2, 0)), "Hvor mange antrekk kan du lage når du mangler bukser?"

## RIGHT ##
def valg(a, b):
    return a*b

## WRONG ##
def valg(a, b):
    return a+b
```
