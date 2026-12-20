#### 1. Temperaturfelt

Fullfør `temperatur(x)`. Returner starttemperaturen x meter fra venstre ende når den er 10 grader ved enden og stiger med 2 grader per meter. Bytt ut `pass` med en linje som begynner med `return`.

```{.py-exercise}
#| label: pde-field-linear-temperature
#| caption: Temperaturfelt
#| task: Fullfør temperatur(x). Returner starttemperaturen x meter fra venstre ende når den er 10 grader ved enden og stiger med 2 grader per meter.
def temperatur(x):
    pass

## TESTS ##
check(temperatur(2), 14, 'Hva er temperaturen i venstre ende, der x = 0?')
check(temperatur(5), 20)
check(temperatur(4), 18)

## RIGHT ##
def temperatur(x):
    return 10+2*x

## WRONG ##
def temperatur(x):
    return 2*x
```
