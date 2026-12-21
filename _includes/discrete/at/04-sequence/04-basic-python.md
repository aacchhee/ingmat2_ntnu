#### 1. Tallfølger

Fullfør `neste(n)`. Returner tallet etter n i en følge som øker med 3 i hvert steg. Bytt ut `pass` med en linje som begynner med `return`.

```{.py-exercise}
#| label: discrete-sequence-next-term
#| caption: Tallfølger
#| task: Fullfør neste(n). Returner tallet etter n i en følge som øker med 3 i hvert steg.
def neste(n):
    pass

## TESTS ##
check(neste(2), 5, 'Følgen vokser med like mye i hvert steg, uansett hvor stort tallet er.')
check(neste(5), 8)
check(neste(4), 7)
check(neste(10), 13, 'Bruk samme økning som i følgen 1, 4, 7, 10.')

## RIGHT ##
def neste(n):
    return n+3

## WRONG ##
def neste(n):
    return n*3
```
