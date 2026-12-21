#### 1. Sprang i et signal

Fullfør `endring(a, b)`. Returner endringen i spenning fra a volt til b volt. Bytt ut `pass` med en linje som begynner med `return`.

```{.py-exercise}
#| label: laplace-step-voltage-change
#| caption: Sprang i et signal
#| task: Fullfør endring(a, b). Returner endringen i spenning fra a volt til b volt.
def endring(a, b):
    pass

## TESTS ##
check(endring(2, 3), 1, 'Tenk på fortegnet: øker eller synker spenningen fra a til b?')
check(endring(2, 1.5), -0.5, 'Spenningen kan falle med mindre enn én volt.')
check(endring(1.5, 2), 0.5)
check(endring(4, 4), 0)

## RIGHT ##
def endring(a, b):
    return b-a

## WRONG ##
def endring(a, b):
    return a-b
```
