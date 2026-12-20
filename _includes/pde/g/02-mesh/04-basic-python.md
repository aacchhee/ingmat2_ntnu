#### 1. Avstand mellom målepunkter

Fullfør `steg(l)`. Returner lengden av hvert intervall når l meter deles i 4 like intervaller. Bytt ut `pass` med en linje som begynner med `return`.

```{.py-exercise}
#| label: pde-mesh-step-length
#| caption: Avstand mellom målepunkter
#| task: Fullfør steg(l). Returner lengden av hvert intervall når l meter deles i 4 like intervaller.
def steg(l):
    pass

## TESTS ##
check(steg(2), 0.5, 'Steget er avstanden mellom to nabopunkter. Hvor mange slike avstander er det?')
check(steg(5), 1.25)
check(steg(4), 1.0)

## RIGHT ##
def steg(l):
    return l/4

## WRONG ##
def steg(l):
    return l/5
```
