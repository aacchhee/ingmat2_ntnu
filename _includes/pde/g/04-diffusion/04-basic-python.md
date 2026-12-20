#### 1. Varmefordeling

Fullfør `midten(a, b)`. Returner gjennomsnittet av temperaturene a og b i endene. Bytt ut `pass` med en linje som begynner med `return`.

```{py-exercise}
#| label: pde-g-diffusion
#| caption: Varmefordeling
#| task: Fullfør midten(a, b). Returner gjennomsnittet av temperaturene a og b i endene.
#| show-test-hints: true
def midten(a, b):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - 2.5) < 1e-8)(midten(2, 3)), "Ved likevekt ligger temperaturen i midten mellom de to endetemperaturene."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (-3)) < 1e-8)(midten(-8, 2)), "Temperaturen i midten kan ligge under null."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - 3.0) < 1e-8)(midten(5, 1)), "Sjekk verdien av midten(5, 1)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - 4.0) < 1e-8)(midten(4, 4)), "Sjekk verdien av midten(4, 4)."

## RIGHT ##
def midten(a, b):
    return (a+b)/2

## WRONG ##
def midten(a, b):
    return a+b/2
```
