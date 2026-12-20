#### 1. Fortjeneste

Fullfør `fortjeneste(i, k)`. Du får inntekten som `i` og kostnaden som `k`, begge i kroner. Returner fortjenesten. Bytt ut `pass` med en linje som begynner med `return`.

```{py-exercise}
#| label: optimisation-at-profit
#| caption: Fortjeneste
#| task: Fullfør fortjeneste(i, k). Du får inntekten som i og kostnaden som k, begge i kroner. Returner fortjenesten.
#| show-test-hints: true
def fortjeneste(i, k):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - -1) < 1e-8)(fortjeneste(2, 3)), "Når kostnaden er større enn inntekten, går du med tap."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (-0.5)) < 1e-8)(fortjeneste(2.5, 3)), "Ta med ørene også når salget gir tap."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - 4) < 1e-8)(fortjeneste(5, 1)), "Sjekk verdien av fortjeneste(5, 1)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - 0) < 1e-8)(fortjeneste(4, 4)), "Sjekk verdien av fortjeneste(4, 4)."

## RIGHT ##
def fortjeneste(i, k):
    return i-k

## WRONG ##
def fortjeneste(i, k):
    return k-i
```
