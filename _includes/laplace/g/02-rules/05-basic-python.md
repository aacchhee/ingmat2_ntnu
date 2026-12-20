I oppgave 1–3 skriver du selv det som skal stå i stedet for `pass`. Bruk `return` for å gi tilbake et tall. I oppgave 4 og 5 endrer du koden som står der. Hver oppgave kjøres for seg. I [oppgave 6](#feilsoking) skal du finne og rette en feil i et program.

#### 1. Måling i et tidsvindu

Fullfør `maaling(t)`. Returner målingen $t$ når $1\leq t<4$ og null ellers. Du kan bruke `if`.

```{py-exercise}
#| label: laplace-g-rules-maaling
#| caption: Måling i et tidsvindu
#| task: "Fullfør maaling(t). Returner målingen $t$ når $1\\leq t<4$ og null ellers. Du kan bruke if."
#| show-test-hints: true
def maaling(t):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0)) < 1e-8)(maaling(4)), "Skal målingen akkurat ved tid 4 tas med?"
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (3.5)) < 1e-8)(maaling(3.5)), "Ta med målingene helt fram til, men ikke med, t = 4."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0)) < 1e-8)(maaling(0.5)), "Er målingen startet etter et halvt sekund?"
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (1)) < 1e-8)(maaling(1)), "Sjekk verdien av maaling(1)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0)) < 1e-8)(maaling(0)), "Sjekk verdien av maaling(0)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (1.5)) < 1e-8)(maaling(1.5)), "Sjekk verdien av maaling(1.5)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0)) < 1e-8)(maaling(5)), "Sjekk verdien av maaling(5)."

## RIGHT ##
def maaling(t):
    return t if 1 <= t < 4 else 0

## WRONG ##
def maaling(t):
    return t if 1 <= t <= 4 else 0
```

#### 2. Derivasjon i tid

Fullfør `derivert(s, F, start)`. Du får $s$, verdien $F(s)$ og startverdien $f(0)$. Returner transformen av den deriverte ved samme $s$.

```{py-exercise}
#| label: laplace-g-rules-derivert
#| caption: Derivasjon i tid
#| task: "Fullfør derivert(s, F, start). Du får $s$, verdien $F(s)$ og startverdien $f(0)$. Returner transformen av den deriverte ved samme $s$."
#| show-test-hints: true
def derivert(s, F, start):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (7)) < 1e-8)(derivert(2, 4, 1)), "Kontroller fortegnet til startverdien."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (3)) < 1e-8)(derivert(1, 3, 0)), "Sjekk verdien av derivert(1, 3, 0)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (2)) < 1e-8)(derivert(3, 0, -2)), "Sjekk verdien av derivert(3, 0, -2)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (-3.5)) < 1e-8)(derivert(0.5, 1, 4)), "Sjekk verdien av derivert(0.5, 1, 4)."

## RIGHT ##
def derivert(s, F, start):
    return s*F - start

## WRONG ##
def derivert(s, F, start):
    return s*F + start
```

#### 3. Startstrøm

Fullfør `strom(kilde, start, R)`. Kilden og kondensatoren har spenningene `kilde` og `start` i volt. Finn strømmen i ampere fra kilden gjennom motstanden $R>0$ i ohm ved innkobling.

```{py-exercise}
#| label: laplace-g-rules-strom
#| caption: Startstrøm
#| task: "Fullfør strom(kilde, start, R). Kilden og kondensatoren har spenningene kilde og start i volt. Finn strømmen i ampere fra kilden gjennom motstanden $R>0$ i ohm ved innkobling."
#| show-test-hints: true
def strom(kilde, start, R):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (1.0)) < 1e-8)(strom(5, 3, 2)), "Finn først spenningen over motstanden."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (-3.0)) < 1e-8)(strom(2, 5, 1)), "Sjekk verdien av strom(2, 5, 1)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (2.5)) < 1e-8)(strom(10, 0, 4)), "Sjekk verdien av strom(10, 0, 4)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.0)) < 1e-8)(strom(5, 5, 2)), "Sjekk verdien av strom(5, 5, 2)."

## RIGHT ##
def strom(kilde, start, R):
    return (kilde-start) / R

## WRONG ##
def strom(kilde, start, R):
    return kilde / R
```

#### 4. Oppsamlet mengde

Rett `samlet(s, F, q0)`. Koden tar bare med det som samles opp etter start. Rett transformen av mengden når startmengden er `q0`, $F$ er transformverdien til tilførselen og $s>0$.

```{py-exercise}
#| label: laplace-g-rules-samlet
#| caption: Oppsamlet mengde
#| task: "Rett samlet(s, F, q0). Koden tar bare med det som samles opp etter start. Rett transformen av mengden når startmengden er q0, $F$ er transformverdien til tilførselen og $s>0$."
#| show-test-hints: true
def samlet(s, F, q0):
    return F / s

## TESTS ##
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (3.5)) < 1e-8)(samlet(2, 3, 4)), "Hva er transformen av den konstante startmengden?"
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (4.0)) < 1e-8)(samlet(0.5, 2, 0)), "Sjekk verdien av samlet(0.5, 2, 0)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.3333333333333333)) < 1e-8)(samlet(3, 0, 1)), "Sjekk verdien av samlet(3, 0, 1)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.75)) < 1e-8)(samlet(4, 2, 1)), "Sjekk verdien av samlet(4, 2, 1)."

## RIGHT ##
def samlet(s, F, q0):
    return (F+q0) / s

## WRONG ##
def samlet(s, F, q0):
    return F / s
```

#### 5. Raskere svingning

Rett `sinus(a, s)`. Koden gir transformen av sinus med vinkelfrekvens 1. Endre den til transformen av $\sin(at)$ for vilkårlige positive $a$ og $s$.

```{py-exercise}
#| label: laplace-g-rules-sinus
#| caption: Raskere svingning
#| task: "Rett sinus(a, s). Koden gir transformen av sinus med vinkelfrekvens 1. Endre den til transformen av $\\sin(at)$ for vilkårlige positive $a$ og $s$."
#| show-test-hints: true
def sinus(a, s):
    return 1 / (s**2+1)

## TESTS ##
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.4)) < 1e-8)(sinus(2, 1)), "Kontroller både teller og nevner i tabellen."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.1)) < 1e-8)(sinus(1, 3)), "Sjekk verdien av sinus(1, 3)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.11764705882352941)) < 1e-8)(sinus(0.5, 2)), "Sjekk verdien av sinus(0.5, 2)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.12)) < 1e-8)(sinus(3, 4)), "Sjekk verdien av sinus(3, 4)."

## RIGHT ##
def sinus(a, s):
    return a / (s**2+a**2)

## WRONG ##
def sinus(a, s):
    return 1 / (s**2+1)
```

### 6. Feilsøking – Et tidsvindu med for stor transform {#feilsoking}

**Startkoden har én feil.** Bruk **Kjør** for å prøve programmet. Denne oppgaven gir ikke poeng.

Programmet skal finne transformen $F(s)$ av målingen i fane 2.1. Målingen er $t$ fra og med tiden 1 til rett før 4. Funksjonen `kant` skal gi transformen av $t\,u(t-d)$. For positive $s$ er vekten $e^{-st}$ aldri større enn 1. Den går mot 1 når $s$ går mot null. Derfor kan $F(s)$ ikke bli større enn arealet 7,5 under målingen, men skal nærme seg det for små $s$. Startkoden gir tall som vokser uten grense. Finn ut hvilket signal koden egentlig transformerer. Kjør også med vinduet fra 2 til 5. Da er arealet 10,5.

```{pyodide-python}
#| label: debug-laplace-g-rules
#| task: "Programmet skal finne transformen F(s) av målingen i fane 2.1. Målingen er t fra og med tiden 1 til rett før 4. Funksjonen kant skal gi transformen av t·u(t-d). For positive s er vekten e^(-st) aldri større enn 1. Den går mot 1 når s går mot null. Derfor kan F(s) ikke bli større enn arealet 7,5 under målingen, men skal nærme seg det for små s. Startkoden gir tall som vokser uten grense. Finn ut hvilket signal koden egentlig transformerer. Kjør også med vinduet fra 2 til 5. Da er arealet 10,5. Hjelp studenten med å undersøke feilen uten å gi den rettede koden."
#| feedback-policy: basic-python
# Feilsøking. Startkoden har én feil.
import numpy as np

fra, til = 1, 4

def kant(s, d):
    # Transformen av t*u(t-d), altså målingen t fra og med tiden d.
    return np.exp(-d*s) / s**2

def vindu_transform(s):
    return kant(s, fra) - kant(s, til)

print("Areal under målingen:", (til**2 - fra**2)/2)
for s in (1, 0.1, 0.01, 0.001):
    print(f"s = {s}: F(s) = {vindu_transform(s):.3f}")
```
