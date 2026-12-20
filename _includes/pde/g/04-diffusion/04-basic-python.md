#### 1. Varmefordeling

Fullfør `midten(a, b)`. Returner gjennomsnittet av temperaturene a og b i endene. Bytt ut `pass` med en linje som begynner med `return`.

```{.py-exercise}
#| label: pde-diffusion-midpoint-temperature
#| caption: Varmefordeling
#| task: Fullfør midten(a, b). Returner gjennomsnittet av temperaturene a og b i endene.
def midten(a, b):
    pass

## TESTS ##
check(midten(2, 3), 2.5, 'Ved likevekt ligger temperaturen i midten mellom de to endetemperaturene.')
check(midten(-8, 2), -3, 'Temperaturen i midten kan ligge under null.')
check(midten(5, 1), 3.0)
check(midten(4, 4), 4.0)

## RIGHT ##
def midten(a, b):
    return (a+b)/2

## WRONG ##
def midten(a, b):
    return a+b/2
```
