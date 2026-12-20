#### 1. Tallfølger

Fullfør `neste(n)`. Returner tallet etter n i en følge som øker med 3 i hvert steg. Bytt ut `pass` med en linje som begynner med `return`.

```{py-exercise}
#| label: discrete-at-sequence
#| caption: Tallfølger
#| task: Fullfør neste(n). Returner tallet etter n i en følge som øker med 3 i hvert steg.
#| show-test-hints: true
def neste(n):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - 5) < 1e-8)(neste(2)), "Følgen vokser med like mye i hvert steg, uansett hvor stort tallet er."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - 8) < 1e-8)(neste(5)), "Sjekk verdien av neste(5)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - 7) < 1e-8)(neste(4)), "Sjekk verdien av neste(4)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - 13) < 1e-8)(neste(10)), "Bruk samme økning som i følgen 1, 4, 7, 10."

## RIGHT ##
def neste(n):
    return n+3

## WRONG ##
def neste(n):
    return n*3
```
