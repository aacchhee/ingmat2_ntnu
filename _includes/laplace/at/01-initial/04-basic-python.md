#### 1. Startverdi

Fullfør `volum(v)`. Returner volumet etter ett minutt når tanken starter med v liter og får 2 liter til. Bytt ut `pass` med en linje som begynner med `return`.

```{py-exercise}
#| label: laplace-at-initial
#| caption: Startverdi
#| task: Fullfør volum(v). Returner volumet etter ett minutt når tanken starter med v liter og får 2 liter til.
#| show-test-hints: true
def volum(v):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - 4) < 1e-8)(volum(2)), "Startverdien gjelder ved tid null. Hva har endret seg etter ett minutt?"
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - 7) < 1e-8)(volum(5)), "Sjekk verdien av volum(5)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - 6) < 1e-8)(volum(4)), "Sjekk verdien av volum(4)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (2.5)) < 1e-8)(volum(0.5)), "Hvor mye har du etter ett minutt hvis du starter med en halv liter?"

## RIGHT ##
def volum(v):
    return v+2

## WRONG ##
def volum(v):
    return v
```
