#### 1. Kapasitet

Fullfør `ledig(n)`. Returner antall ledige plasser når n av 10 plasser er brukt. Bytt ut `pass` med en linje som begynner med `return`.

```{.py-exercise}
#| label: optimisation-capacity-free-places
#| caption: Kapasitet
#| task: Fullfør ledig(n). Returner antall ledige plasser når n av 10 plasser er brukt.
def ledig(n):
    pass

## TESTS ##
check(ledig(0), 10, 'En tom bil har alle plassene ledige.')
check(ledig(10), 0, 'Hvor mange plasser er ledige når bilen er full?')
check(ledig(2), 8)
check(ledig(5), 5)
check(ledig(4), 6)

## RIGHT ##
def ledig(n):
    return 10-n

## WRONG ##
def ledig(n):
    return n-10
```
