#### 1. Fortjeneste

Fullfør `fortjeneste(i, k)`. Du får inntekten som `i` og kostnaden som `k`, begge i kroner. Returner fortjenesten. Bytt ut `pass` med en linje som begynner med `return`.

```{.py-exercise}
#| label: optimisation-profit-income-minus-cost
#| caption: Fortjeneste
#| task: Fullfør fortjeneste(i, k). Du får inntekten som i og kostnaden som k, begge i kroner. Returner fortjenesten.
def fortjeneste(i, k):
    pass

## TESTS ##
check(fortjeneste(2, 3), -1, 'Når kostnaden er større enn inntekten, går du med tap.')
check(fortjeneste(2.5, 3), -0.5, 'Ta med ørene også når salget gir tap.')
check(fortjeneste(5, 1), 4)
check(fortjeneste(4, 4), 0)

## RIGHT ##
def fortjeneste(i, k):
    return i-k

## WRONG ##
def fortjeneste(i, k):
    return k-i
```
