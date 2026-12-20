#### 1. Endring langs en stav

Fullfør `stigning(a, b)`. Returner gjennomsnittlig temperaturendring per meter fra a til b grader over 2 meter. Bytt ut `pass` med en linje som begynner med `return`.

```{.py-exercise}
#| label: pde-slope-temperature-gradient
#| caption: Endring langs en stav
#| task: Fullfør stigning(a, b). Returner gjennomsnittlig temperaturendring per meter fra a til b grader over 2 meter.
def stigning(a, b):
    pass

## TESTS ##
check(stigning(2, 3), 0.5, 'Stigningen er endring per meter. Hvor langt er det mellom målepunktene?')
check(stigning(5, 1), -2.0)
check(stigning(4, 4), 0.0)

## RIGHT ##
def stigning(a, b):
    return (b-a)/2

## WRONG ##
def stigning(a, b):
    return b-a
```
