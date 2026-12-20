#### 1. Avstand mellom målepunkter

Fullfør `steg(l)`. Returner lengden av hvert intervall når l meter deles i 4 like intervaller. Bytt ut `pass` med en linje som begynner med `return`.

```{py-exercise}
#| label: pde-g-mesh
#| caption: Avstand mellom målepunkter
#| task: Fullfør steg(l). Returner lengden av hvert intervall når l meter deles i 4 like intervaller.
#| show-test-hints: true
def steg(l):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - 0.5) < 1e-8)(steg(2)), "Steget er avstanden mellom to nabopunkter. Hvor mange slike avstander er det?"
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - 1.25) < 1e-8)(steg(5)), "Sjekk verdien av steg(5)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - 1.0) < 1e-8)(steg(4)), "Sjekk verdien av steg(4)."

## RIGHT ##
def steg(l):
    return l/4

## WRONG ##
def steg(l):
    return l/5
```
