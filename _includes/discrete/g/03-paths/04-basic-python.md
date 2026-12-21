#### 1. Veier i en graf

Fullfør `lengde(a, b)`. Returner samlet lengde i km av to etapper på a og b km. Bytt ut `pass` med en linje som begynner med `return`.

```{.py-exercise}
#| label: discrete-paths-route-length
#| caption: Veier i en graf
#| task: Fullfør lengde(a, b). Returner samlet lengde i km av to etapper på a og b km.
def lengde(a, b):
    pass

## TESTS ##
check(lengde(2, 3), 5, 'Her skal du finne hvor lang ruten er, ikke hvor mange kombinasjoner det finnes.')
check(lengde(2, 1.5), 3.5, 'Husk desimalene også på den andre etappen.')
check(lengde(4, 4), 8)
check(lengde(1.5, 2), 3.5, 'Ta med den halve kilometeren i summen.')

## RIGHT ##
def lengde(a, b):
    return a+b

## WRONG ##
def lengde(a, b):
    return a*b
```
