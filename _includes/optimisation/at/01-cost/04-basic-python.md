#### 1. Kostnad

Fullfør `kostnad(n)`. Returner kostnaden for n deler med 10 kroner i oppstart og 2 kroner per del. Bytt ut `pass` med en linje som begynner med `return`.

```{.py-exercise}
#| label: optimisation-cost-startup-fee
#| caption: Kostnad
#| task: Fullfør kostnad(n). Returner kostnaden for n deler med 10 kroner i oppstart og 2 kroner per del.
def kostnad(n):
    pass

## TESTS ##
check(kostnad(2), 14, 'Skill mellom det du betaler én gang, og det du betaler for hver del.')
check(kostnad(5), 20)
check(kostnad(4), 18)

## RIGHT ##
def kostnad(n):
    return 10+2*n

## WRONG ##
def kostnad(n):
    return 10*n+2
```
