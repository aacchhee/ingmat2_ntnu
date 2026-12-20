#### 1. Endring langs en stav

Fullfør `stigning(a, b)`. Returner gjennomsnittlig temperaturendring per meter fra a til b grader over 2 meter. Bytt ut `pass` med en linje som begynner med `return`.

```{py-exercise}
#| label: pde-g-slope
#| caption: Endring langs en stav
#| task: Fullfør stigning(a, b). Returner gjennomsnittlig temperaturendring per meter fra a til b grader over 2 meter.
#| show-test-hints: true
def stigning(a, b):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - 0.5) < 1e-8)(stigning(2, 3)), "Stigningen er endring per meter. Hvor langt er det mellom målepunktene?"
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - -2.0) < 1e-8)(stigning(5, 1)), "Sjekk verdien av stigning(5, 1)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - 0.0) < 1e-8)(stigning(4, 4)), "Sjekk verdien av stigning(4, 4)."

## RIGHT ##
def stigning(a, b):
    return (b-a)/2

## WRONG ##
def stigning(a, b):
    return b-a
```
