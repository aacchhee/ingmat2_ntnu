I oppgave 1–3 skriver du selv det som skal stå i stedet for `pass`. Bruk `return` for å gi tilbake et tall. I oppgave 4 og 5 endrer du koden som står der. Hver oppgave kjøres for seg.

#### 1. Et konstant signal

Fullfør `konstant(k, s)`. For $f(t)=k$ skal funksjonen returnere $F(s)$ for $s>0$. Bruk tabellen over transformpar.

```{py-exercise}
#| label: laplace-g-transform-konstant
#| caption: Et konstant signal
#| task: "Fullfør konstant(k, s). For $f(t)=k$ skal funksjonen returnere $F(s)$ for $s>0$. Bruk tabellen over transformpar."
#| show-test-hints: true
def konstant(k, s):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (1.5)) < 1e-8)(konstant(3, 2)), "Prøv først en konstant med verdi 1."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.0)) < 1e-8)(konstant(0, 3)), "Sjekk verdien av konstant(0, 3)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (-4.0)) < 1e-8)(konstant(-2, 0.5)), "Sjekk verdien av konstant(-2, 0.5)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.25)) < 1e-8)(konstant(1, 4)), "Sjekk verdien av konstant(1, 4)."

## RIGHT ##
def konstant(k, s):
    return k / s

## WRONG ##
def konstant(k, s):
    return k * s
```

#### 2. En avtakende spenning

Fullfør `dempet(a, s)`. Returner transformen av $e^{-at}$ ved $s$. Både $a$ og $s$ er positive.

```{py-exercise}
#| label: laplace-g-transform-dempet
#| caption: En avtakende spenning
#| task: "Fullfør dempet(a, s). Returner transformen av $e^{-at}$ ved $s$. Både $a$ og $s$ er positive."
#| show-test-hints: true
def dempet(a, s):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.3333333333333333)) < 1e-8)(dempet(1, 2)), "Hvilke to tall skal stå sammen i nevneren?"
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.2)) < 1e-8)(dempet(3, 2)), "Sjekk verdien av dempet(3, 2)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.5)) < 1e-8)(dempet(0.5, 1.5)), "Sjekk verdien av dempet(0.5, 1.5)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.2)) < 1e-8)(dempet(4, 1)), "Sjekk verdien av dempet(4, 1)."

## RIGHT ##
def dempet(a, s):
    return 1 / (s+a)

## WRONG ##
def dempet(a, s):
    return 1 / s + a
```

#### 3. En rampe

Fullfør `rampe(t)`. Returner verdien av $r(t)=t u(t)$. Før start er verdien null. Ved og etter start er verdien $t$. Du kan bruke `max`.

```{py-exercise}
#| label: laplace-g-transform-rampe
#| caption: En rampe
#| task: "Fullfør rampe(t). Returner verdien av $r(t)=t u(t)$. Før start er verdien null. Ved og etter start er verdien $t$. Du kan bruke max."
#| show-test-hints: true
def rampe(t):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0)) < 1e-8)(rampe(-2)), "Undersøk hva funksjonen gir før start."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0)) < 1e-8)(rampe(0)), "Sjekk verdien av rampe(0)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (1)) < 1e-8)(rampe(1)), "Sjekk verdien av rampe(1)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (2.3)) < 1e-8)(rampe(2.3)), "Sjekk verdien av rampe(2.3)."

## RIGHT ##
def rampe(t):
    return max(0, t)

## WRONG ##
def rampe(t):
    return abs(t)
```

#### 4. Forsinket sprang

Rett `sprang(t, d)`. Koden slår på signalet for sent. Returner 1 fra og med $t=d$, og 0 tidligere.

```{py-exercise}
#| label: laplace-g-transform-sprang
#| caption: Forsinket sprang
#| task: "Rett sprang(t, d). Koden slår på signalet for sent. Returner 1 fra og med $t=d$, og 0 tidligere."
#| show-test-hints: true
def sprang(t, d):
    return 1 if t > d else 0

## TESTS ##
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (1)) < 1e-8)(sprang(2, 2)), "Undersøk tegnet i sammenligningen når tidene er like."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0)) < 1e-8)(sprang(1, 2)), "Sjekk verdien av sprang(1, 2)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (1)) < 1e-8)(sprang(3, 2)), "Sjekk verdien av sprang(3, 2)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (1)) < 1e-8)(sprang(0, 0)), "Sjekk verdien av sprang(0, 0)."

## RIGHT ##
def sprang(t, d):
    return 1 if t >= d else 0

## WRONG ##
def sprang(t, d):
    return 1 if t > d else 0
```

#### 5. En hel trekant

Rett `puls(t)`. Koden mangler den siste rampen. Rett den slik at pulsen går gjennom $(0,0)$, $(1,3)$ og $(4,0)$ og er null utenfor intervallet.

```{py-exercise}
#| label: laplace-g-transform-puls
#| caption: En hel trekant
#| task: "Rett puls(t). Koden mangler den siste rampen. Rett den slik at pulsen går gjennom $(0,0)$, $(1,3)$ og $(4,0)$ og er null utenfor intervallet."
#| show-test-hints: true
def puls(t):
    return 3*max(t, 0) - 4*max(t-1, 0)

## TESTS ##
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0)) < 1e-8)(puls(5)), "Hvilken endring i stigningstallet trenger du ved tid 4?"
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0)) < 1e-8)(puls(-1)), "Sjekk verdien av puls(-1)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (3)) < 1e-8)(puls(1)), "Sjekk verdien av puls(1)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (1.5)) < 1e-8)(puls(2.5)), "Sjekk verdien av puls(2.5)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0)) < 1e-8)(puls(4)), "Sjekk verdien av puls(4)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (1.5)) < 1e-8)(puls(0.5)), "Sjekk verdien av puls(0.5)."

## RIGHT ##
def puls(t):
    return 3*max(t, 0) - 4*max(t-1, 0) + max(t-4, 0)

## WRONG ##
def puls(t):
    return 3*max(t, 0) - 4*max(t-1, 0)
```
