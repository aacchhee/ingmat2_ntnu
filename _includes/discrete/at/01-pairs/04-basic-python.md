#### 1. Par og oddetall

Fullfør `til_overs(n)`. Returner resten når n deles på 2. Bruk operatoren `%`. Bytt ut `pass` med en linje som begynner med `return`.

```{.py-exercise}
#| label: discrete-pairs-odd-one-out
#| caption: Par og oddetall
#| task: Fullfør til_overs(n). Returner resten når n deles på 2. Bruk operatoren %.
def til_overs(n):
    pass

## TESTS ##
check(til_overs(2), 0, 'Finn hvor mange som blir til overs, ikke hvor mange par du kan lage.')
check(til_overs(5), 1)
check(til_overs(12), 0, 'Også tolv punkter kan deles i par uten at noen blir til overs.')
check(til_overs(9), 1, 'Lag par av de ni målepunktene. Hvor mange mangler en partner?')

## RIGHT ##
def til_overs(n):
    return n%2

## WRONG ##
def til_overs(n):
    return n//2
```
