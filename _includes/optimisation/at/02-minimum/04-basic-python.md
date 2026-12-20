#### 1. Minste verdi

Fullfør `billigst(a, b)`. Returner den laveste av prisene a og b. Du kan bruke min. Bytt ut `pass` med en linje som begynner med `return`.

```{.py-exercise}
#| label: optimisation-minimum-lower-price
#| caption: Minste verdi
#| task: Fullfør billigst(a, b). Returner den laveste av prisene a og b. Du kan bruke min.
def billigst(a, b):
    pass

## TESTS ##
check(billigst(2, 3), 2, 'Skill mellom den laveste prisen og valget som gir den.')
check(billigst(1.5, 2), 1.5, 'Ta med ørene når du returnerer prisen.')
check(billigst(5, 1), 1)
check(billigst(4, 4), 4)

## RIGHT ##
def billigst(a, b):
    return min(a,b)

## WRONG ##
def billigst(a, b):
    return "a" if a <= b else "b"
```
