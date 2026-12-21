#### 1. Fra tid til transform

Fullfør `transform(s)`. Returner verdien av 1/s for et positivt tall s. Bytt ut `pass` med en linje som begynner med `return`.

```{.py-exercise}
#| label: laplace-transform-constant-signal
#| caption: Fra tid til transform
#| task: Fullfør transform(s). Returner verdien av 1/s for et positivt tall s.
def transform(s):
    pass

## TESTS ##
check(transform(2), 0.5, 'Signalet og vekten e^(-st) er begge positive. Hvilket fortegn må arealet da få?')
check(transform(1.5), 2 / 3)
check(transform(4), 0.25)
check(transform(3), 1 / 3, 'Bruk brøken uten å runde av.')

## RIGHT ##
def transform(s):
    return 1/s

## WRONG ##
def transform(s):
    return -1/s
```
