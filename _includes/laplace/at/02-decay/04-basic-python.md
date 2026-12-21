#### 1. Eksponentiell nedgang

Fullfør `rest(m)`. Returner massen som er igjen av m gram etter én halveringstid. Bytt ut `pass` med en linje som begynner med `return`.

```{.py-exercise}
#| label: laplace-decay-half-life
#| caption: Eksponentiell nedgang
#| task: Fullfør rest(m). Returner massen som er igjen av m gram etter én halveringstid.
def rest(m):
    pass

## TESTS ##
check(rest(2), 1.0, 'Ved eksponentiell nedgang forsvinner en fast andel av massen, ikke et fast antall gram.')
check(rest(3.5), 1.75)
check(rest(4), 2.0)

## RIGHT ##
def rest(m):
    return m/2

## WRONG ##
def rest(m):
    return m-5
```
