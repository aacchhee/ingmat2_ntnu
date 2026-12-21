#### 1. Valgmuligheter

Fullfør `valg(a, b)`. Returner antall kombinasjoner av én skjorte og én bukse med a skjorter og b bukser. Bytt ut `pass` med en linje som begynner med `return`.

```{.py-exercise}
#| label: discrete-choices-outfit-combinations
#| caption: Valgmuligheter
#| task: Fullfør valg(a, b). Returner antall kombinasjoner av én skjorte og én bukse med a skjorter og b bukser.
def valg(a, b):
    pass

## TESTS ##
check(valg(2, 3), 6, 'Hver skjorte kan kombineres med hver av buksene.')
check(valg(5, 1), 5)
check(valg(4, 4), 16)
check(valg(2, 0), 0, 'Hvor mange antrekk kan du lage når du mangler bukser?')

## RIGHT ##
def valg(a, b):
    return a*b

## WRONG ##
def valg(a, b):
    return a+b
```
