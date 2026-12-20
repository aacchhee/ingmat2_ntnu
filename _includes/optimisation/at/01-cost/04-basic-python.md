#### 1. Kostnad

Fullfør `kostnad(n)`. Returner kostnaden for n deler med 10 kroner i oppstart og 2 kroner per del. Bytt ut `pass` med en linje som begynner med `return`.

```{py-exercise}
#| label: optimisation-at-cost
#| caption: Kostnad
#| task: Fullfør kostnad(n). Returner kostnaden for n deler med 10 kroner i oppstart og 2 kroner per del.
#| show-test-hints: true
def kostnad(n):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - 14) < 1e-8)(kostnad(2)), "Skill mellom det du betaler én gang, og det du betaler for hver del."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - 20) < 1e-8)(kostnad(5)), "Sjekk verdien av kostnad(5)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - 18) < 1e-8)(kostnad(4)), "Sjekk verdien av kostnad(4)."

## RIGHT ##
def kostnad(n):
    return 10+2*n

## WRONG ##
def kostnad(n):
    return 10*n+2
```
