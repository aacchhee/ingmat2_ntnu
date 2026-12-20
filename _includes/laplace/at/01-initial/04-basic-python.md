#### 1. Startverdi

Fullfør `volum(v)`. Returner volumet etter ett minutt når tanken starter med v liter og får 2 liter til. Bytt ut `pass` med en linje som begynner med `return`.

```{.py-exercise}
#| label: laplace-initial-tank-volume
#| caption: Startverdi
#| task: Fullfør volum(v). Returner volumet etter ett minutt når tanken starter med v liter og får 2 liter til.
def volum(v):
    pass

## TESTS ##
check(volum(2), 4, 'Startverdien gjelder ved tid null. Hva har endret seg etter ett minutt?')
check(volum(5), 7)
check(volum(4), 6)
check(volum(0.5), 2.5, 'Hvor mye har du etter ett minutt hvis du starter med en halv liter?')

## RIGHT ##
def volum(v):
    return v+2

## WRONG ##
def volum(v):
    return v
```
