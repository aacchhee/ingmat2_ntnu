I oppgave 1–3 skriver du selv det som skal stå i stedet for `pass`. Bruk `return` for å gi tilbake et tall. I oppgave 4 og 5 endrer du koden som står der. Hver oppgave kjøres for seg. I [oppgave 6](#feilsoking) skal du finne og rette en feil i et program.

#### 1. Fall i temperatur

Fullfør `fall(start, slutt)`. Returner temperaturen ved starten av en periode minus temperaturen ved slutten. Et negativt fall betyr at kaffen ble varmere.

```{py-exercise}
#| label: opti-g-models-fall
#| caption: Fall i temperatur
#| task: "Fullfør fall(start, slutt). Returner temperaturen ved starten av en periode minus temperaturen ved slutten. Et negativt fall betyr at kaffen ble varmere."
#| show-test-hints: true
def fall(start, slutt):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (23)) < 1e-8)(fall(80, 57)), "Når temperaturen synker, skal du få et positivt tall."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (5)) < 1e-8)(fall(33, 28)), "Sjekk verdien av fall(33, 28)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (0)) < 1e-8)(fall(20, 20)), "Sjekk verdien av fall(20, 20)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (1.5)) < 1e-8)(fall(16.5, 15)), "Sjekk verdien av fall(16.5, 15)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (-3)) < 1e-8)(fall(20, 23)), "Når temperaturen stiger, er fallet negativt."

## RIGHT ##
def fall(start, slutt):
    return start-slutt

## WRONG ##
def fall(start, slutt):
    return slutt-start
```

#### 2. En parabel

Fullfør `parabel(a, b, c, t)`. Returner temperaturen fra modellen $at^2+bt+c$ ved tiden $t$. Bruk `**` for potens.

```{py-exercise}
#| label: opti-g-models-parabel-oppgave
#| caption: En parabel
#| task: "Fullfør parabel(a, b, c, t). Returner temperaturen fra modellen $at^2+bt+c$ ved tiden $t$. Bruk ** for potens."
#| show-test-hints: true
def parabel(a, b, c, t):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (13)) < 1e-8)(parabel(2, 1, 3, 2)), "Hvilket ledd inneholder tiden i andre potens?"
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (3)) < 1e-8)(parabel(1, 2, 3, 0)), "Sjekk verdien av parabel(1, 2, 3, 0)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (-13)) < 1e-8)(parabel(-1, 0, 3, 4)), "Sjekk verdien av parabel(-1, 0, 3, 4)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (2.0)) < 1e-8)(parabel(0, 2, 1, 0.5)), "Sjekk verdien av parabel(0, 2, 1, 0.5)."

## RIGHT ##
def parabel(a, b, c, t):
    return a*t**2+b*t+c

## WRONG ##
def parabel(a, b, c, t):
    return a*t+b*t+c
```

#### 3. Over romtemperaturen

Fullfør `forskjell(t, k)`. Returner antall grader kaffen er varmere enn rommet, altså $60e^{-kt}$. Tiden $t$ er i minutter. Bruk `math.exp`.

```{py-exercise}
#| label: opti-g-models-forskjell
#| caption: Over romtemperaturen
#| task: "Fullfør forskjell(t, k). Returner antall grader kaffen er varmere enn rommet, altså $60e^{-kt}$. Tiden $t$ er i minutter. Bruk math.exp."
#| show-test-hints: true
import math

def forskjell(t, k):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (60.0)) < 1e-8)(forskjell(0, 0.1)), "Hvor mange grader over romtemperaturen er kaffen ved start?"
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (22.07276647028654)) < 1e-8)(forskjell(10, 0.1)), "Sjekk verdien av forskjell(10, 0.1)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (22.07276647028654)) < 1e-8)(forskjell(5, 0.2)), "Sjekk verdien av forskjell(5, 0.2)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (28.34199316446088)) < 1e-8)(forskjell(15, 0.05)), "Sjekk verdien av forskjell(15, 0.05)."

## RIGHT ##
import math

def forskjell(t, k):
    return 60*math.exp(-k*t)

## WRONG ##
import math

def forskjell(t, k):
    return 20+60*math.exp(-k*t)
```

#### 4. Ny starttemperatur

Rett `kaffe(t, k)`. Koden gjelder en kopp som starter på 80 grader. Endre modellen slik at kaffen starter på 90 grader og nærmer seg 20 grader. Returner temperaturen ved tiden $t$ med samme positive avkjølingsrate $k$.

```{py-exercise}
#| label: opti-g-models-kaffe
#| caption: Ny starttemperatur
#| task: "Rett kaffe(t, k). Koden gjelder en kopp som starter på 80 grader. Endre modellen slik at kaffen starter på 90 grader og nærmer seg 20 grader. Returner temperaturen ved tiden $t$ med samme positive avkjølingsrate $k$."
#| show-test-hints: true
import math

def kaffe(t, k):
    return 20+60*math.exp(-k*t)

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (90.0)) < 1e-8)(kaffe(0, 0.1)), "Hva er forskjellen mellom ny starttemperatur og romtemperaturen?"
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (45.75156088200096)) < 1e-8)(kaffe(10, 0.1)), "Sjekk verdien av kaffe(10, 0.1)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (20.0)) < 1e-8)(kaffe(100, 1)), "Sjekk verdien av kaffe(100, 1)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (66.92240322249475)) < 1e-8)(kaffe(2, 0.2)), "Sjekk verdien av kaffe(2, 0.2)."

## RIGHT ##
import math

def kaffe(t, k):
    return 20+70*math.exp(-k*t)

## WRONG ##
import math

def kaffe(t, k):
    return 20+60*math.exp(-k*t)
```

#### 5. Bidrag fra én måling

Rett `bidrag(t, k, maalt)`. Koden gir avviket for koppen som starter på 80 grader. Returner i stedet bidraget fra denne målingen til summen av kvadrerte avvik.

```{py-exercise}
#| label: opti-g-models-bidrag
#| caption: Bidrag fra én måling
#| task: "Rett bidrag(t, k, maalt). Koden gir avviket for koppen som starter på 80 grader. Returner i stedet bidraget fra denne målingen til summen av kvadrerte avvik."
#| show-test-hints: true
import math

def bidrag(t, k, maalt):
    return 20+60*math.exp(-k*t)-maalt

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (4.0)) < 1e-8)(bidrag(0, 0.1, 82)), "Også et negativt avvik skal gi et positivt bidrag."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (0.0)) < 1e-8)(bidrag(0, 0.1, 80)), "Sjekk verdien av bidrag(0, 0.1, 80)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (0.3698590930999601)) < 1e-8)(bidrag(5, 0.1, 57)), "Sjekk verdien av bidrag(5, 0.1, 57)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (119.43644359569774)) < 1e-8)(bidrag(3, 0.2, 42)), "Sjekk verdien av bidrag(3, 0.2, 42)."

## RIGHT ##
import math

def bidrag(t, k, maalt):
    return (20+60*math.exp(-k*t)-maalt)**2

## WRONG ##
import math

def bidrag(t, k, maalt):
    return 20+60*math.exp(-k*t)-maalt
```

### 6. Feilsøking – En kopp som kjøles for fort {#feilsoking}

**Startkoden har én feil.** Bruk **Kjør** for å prøve programmet. Denne oppgaven gir ikke poeng.

Programmet prøver 20 avkjølingsrater fra 0,01 til 0,20 for kaffen i fane 4.2. Det skal beholde raten med minst kvadratsum. Som i fane 4.3 skal svaret bli 0,10 per minutt, med kvadratsum omtrent 0,54. Programmet velger i stedet den raskeste avkjølingen på gitteret. Finn ut hvorfor, og rett programmet. Kjør også med 30 rater fra 0,01 til 0,30. Svaret skal fortsatt bli 0,10.

```{pyodide-python}
#| label: debug-opti-g-models
#| task: "Programmet prøver 20 avkjølingsrater fra 0,01 til 0,20 for kaffen i fane 4.2. Det skal beholde raten med minst kvadratsum. Som i fane 4.3 skal svaret bli 0,10 per minutt, med kvadratsum omtrent 0,54. Programmet velger i stedet den raskeste avkjølingen på gitteret. Finn ut hvorfor, og rett programmet. Kjør også med 30 rater fra 0,01 til 0,30. Svaret skal fortsatt bli 0,10. Hjelp studenten med å undersøke feilen uten å gi den rettede koden."
#| feedback-policy: basic-python
# Feilsøking. Startkoden har én feil.
import numpy as np

t = np.array([0, 5, 10, 15, 20])
maalt = np.array([80, 57, 42, 33, 28])

def kvadratsum(k):
    avvikene = 20 + 60*np.exp(-k*t) - maalt
    return sum(avvikene)

beste_rate = 0.01
for rate in np.linspace(0.01, 0.20, 20):
    if kvadratsum(rate) < kvadratsum(beste_rate):
        beste_rate = rate
print("Beste rate:", round(beste_rate, 2))
print("Kvadratsum:", round(kvadratsum(beste_rate), 2))
```
