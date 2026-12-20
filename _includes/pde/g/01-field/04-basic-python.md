#### 1. Temperaturfelt

Fullfør `temperatur(x)`. Returner starttemperaturen x meter fra venstre ende når den er 10 grader ved enden og stiger med 2 grader per meter. Bytt ut `pass` med en linje som begynner med `return`.

```{py-exercise}
#| label: pde-g-field
#| caption: Temperaturfelt
#| task: Fullfør temperatur(x). Returner starttemperaturen x meter fra venstre ende når den er 10 grader ved enden og stiger med 2 grader per meter.
#| show-test-hints: true
def temperatur(x):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - 14) < 1e-8)(temperatur(2)), "Hva er temperaturen i venstre ende, der x = 0?"
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - 20) < 1e-8)(temperatur(5)), "Sjekk verdien av temperatur(5)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - 18) < 1e-8)(temperatur(4)), "Sjekk verdien av temperatur(4)."

## RIGHT ##
def temperatur(x):
    return 10+2*x

## WRONG ##
def temperatur(x):
    return 2*x
```
