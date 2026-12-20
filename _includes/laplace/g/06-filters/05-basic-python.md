I oppgave 1–3 skriver du selv det som skal stå i stedet for `pass`. Bruk `return` for å gi tilbake et tall. I oppgave 4 og 5 endrer du koden som står der. Hver oppgave kjøres for seg. I [oppgave 6](#feilsoking) skal du finne og rette en feil i et program.

#### 1. Til desibel

Fullfør `desibel(K)`. Returner forsterkningen i desibel for et positivt amplitudeforhold $K$. Bruk `math.log10`.

```{py-exercise}
#| label: laplace-g-filters-desibel
#| caption: Til desibel
#| task: "Fullfør desibel(K). Returner forsterkningen i desibel for et positivt amplitudeforhold $K$. Bruk math.log10."
#| show-test-hints: true
import math

def desibel(K):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (20.0)) < 1e-8)(desibel(10)), "Bruk regelen for et forhold mellom amplituder."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.0)) < 1e-8)(desibel(1)), "Sjekk verdien av desibel(1)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (-20.0)) < 1e-8)(desibel(0.1)), "Sjekk verdien av desibel(0.1)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (-6.020599913279624)) < 1e-8)(desibel(0.5)), "Sjekk verdien av desibel(0.5)."

## RIGHT ##
import math

def desibel(K):
    return 20*math.log10(K)

## WRONG ##
import math

def desibel(K):
    return 10*math.log10(K)
```

#### 2. Fra desibel

Fullfør `forhold(db)`. Returner amplitudeforholdet som svarer til `db` desibel. Bruk `**` for potens.

```{py-exercise}
#| label: laplace-g-filters-forhold
#| caption: Fra desibel
#| task: "Fullfør forhold(db). Returner amplitudeforholdet som svarer til db desibel. Bruk ** for potens."
#| show-test-hints: true
def forhold(db):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (1.0)) < 1e-8)(forhold(0)), "Hva betyr null desibel for de to amplitudene?"
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (10.0)) < 1e-8)(forhold(20)), "Sjekk verdien av forhold(20)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.1)) < 1e-8)(forhold(-20)), "Sjekk verdien av forhold(-20)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (1.9952623149688795)) < 1e-8)(forhold(6)), "Sjekk verdien av forhold(6)."

## RIGHT ##
def forhold(db):
    return 10**(db/20)

## WRONG ##
def forhold(db):
    return 10**db / 20
```

#### 3. Egenvinkelfrekvens

Fullfør `egen(L, C)`. Du får induktans i henry og kapasitans i farad, begge positive. Returner egenvinkelfrekvensen i rad/s. Bruk `math.sqrt`.

```{py-exercise}
#| label: laplace-g-filters-egen
#| caption: Egenvinkelfrekvens
#| task: "Fullfør egen(L, C). Du får induktans i henry og kapasitans i farad, begge positive. Returner egenvinkelfrekvensen i rad/s. Bruk math.sqrt."
#| show-test-hints: true
import math

def egen(L, C):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (1000.0)) < 1e-8)(egen(0.008, 0.000125)), "Sjekk om kvadratroten skal være i teller eller nevner."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (1.0)) < 1e-8)(egen(1, 1)), "Sjekk verdien av egen(1, 1)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.5)) < 1e-8)(egen(4, 1)), "Sjekk verdien av egen(4, 1)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (1.414213562373095)) < 1e-8)(egen(2, 0.25)), "Sjekk verdien av egen(2, 0.25)."

## RIGHT ##
import math

def egen(L, C):
    return 1 / math.sqrt(L*C)

## WRONG ##
import math

def egen(L, C):
    return math.sqrt(L*C)
```

#### 4. Den virkelige knekken

Rett `filterverdi(w, w0)`. Koden er en grov skisse. Endre den slik at den gir det faktiske amplitudeforholdet for $H(s)=s^2/(s+\omega_0)^2$. Her er `w` vinkelfrekvensen og `w0` den positive knekkfrekvensen.

```{py-exercise}
#| label: laplace-g-filters-filterverdi
#| caption: Den virkelige knekken
#| task: "Rett filterverdi(w, w0). Koden er en grov skisse. Endre den slik at den gir det faktiske amplitudeforholdet for $H(s)=s^2/(s+\\omega_0)^2$. Her er w vinkelfrekvensen og w0 den positive knekkfrekvensen."
#| show-test-hints: true
def filterverdi(w, w0):
    return min((w/w0)**2, 1)

## TESTS ##
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.5)) < 1e-8)(filterverdi(1000, 1000)), "Sammenlign skissen og den virkelige kurven akkurat i knekken."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.0)) < 1e-8)(filterverdi(0, 5)), "Sjekk verdien av filterverdi(0, 5)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.2)) < 1e-8)(filterverdi(2, 4)), "Sjekk verdien av filterverdi(2, 4)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.8)) < 1e-8)(filterverdi(4, 2)), "Sjekk verdien av filterverdi(4, 2)."

## RIGHT ##
def filterverdi(w, w0):
    return w**2 / (w0**2+w**2)

## WRONG ##
def filterverdi(w, w0):
    return min((w/w0)**2, 1)
```

#### 5. Etter hele perioder

Rett `resonans(A, n)`. Koden tar bare med én periode. Endre den til å returnere utslaget etter $n$ hele perioder i det udempede resonanseksempelet med inngangsamplitude $A$. Bruk `math.pi`.

```{py-exercise}
#| label: laplace-g-filters-resonans
#| caption: Etter hele perioder
#| task: "Rett resonans(A, n). Koden tar bare med én periode. Endre den til å returnere utslaget etter $n$ hele perioder i det udempede resonanseksempelet med inngangsamplitude $A$. Bruk math.pi."
#| show-test-hints: true
import math

def resonans(A, n):
    return A*math.pi

## TESTS ##
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (6.283185307179586)) < 1e-8)(resonans(1, 2)), "Hvordan endrer utslaget seg fra én til to hele perioder?"
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.0)) < 1e-8)(resonans(1, 0)), "Hvor mange perioder har gått ved start?"
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (18.84955592153876)) < 1e-8)(resonans(2, 3)), "Sjekk verdien av resonans(2, 3)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (1.5707963267948966)) < 1e-8)(resonans(0.5, 1)), "Sjekk verdien av resonans(0.5, 1)."

## RIGHT ##
import math

def resonans(A, n):
    return A*math.pi*n

## WRONG ##
import math

def resonans(A, n):
    return A*math.pi
```

### 6. Feilsøking – Et filter som forsterker {#feilsoking}

**Startkoden har én feil.** Bruk **Kjør** for å prøve programmet. Denne oppgaven gir ikke poeng.

Vi bygger høypassfilteret fra fane 6.3 med en motstand på 4 Ω og begge knekkene ved 1000 rad/s. Programmet velger kondensator og spole og regner ut forsterkningen i desibel. Filteret skal være kritisk dempet. Da holder forsterkningen seg under 0 dB, med omtrent −6,02 dB i knekken og −3,01 dB ved 1554 rad/s. Utskriften viser i stedet 0 dB i knekken og mer enn 0 dB ved 1554 rad/s. Finn feilen. Kjør også med 10 Ω. Da endres komponentene, men forsterkningen skal bli den samme.

```{pyodide-python}
#| label: debug-laplace-g-filters
#| task: "Vi bygger høypassfilteret fra fane 6.3 med en motstand på 4 Ω og begge knekkene ved 1000 rad/s. Programmet velger kondensator og spole og regner ut forsterkningen i desibel. Filteret skal være kritisk dempet. Da holder forsterkningen seg under 0 dB, med omtrent −6,02 dB i knekken og −3,01 dB ved 1554 rad/s. Utskriften viser i stedet 0 dB i knekken og mer enn 0 dB ved 1554 rad/s. Finn feilen. Kjør også med 10 Ω. Da endres komponentene, men forsterkningen skal bli den samme. Hjelp studenten med å undersøke feilen uten å gi den rettede koden."
#| feedback-policy: basic-python
# Feilsøking. Startkoden har én feil.
import numpy as np

R = 4         # motstand i ohm
knekk = 1000  # begge knekkene i rad/s
C = 1/(knekk*R)
L = 1/(knekk**2*C)
print(f"C = {1e6*C:.1f} µF og L = {1e3*L:.1f} mH")
for omega in [100, 1000, 1554]:
    s = 1j*omega
    H = s**2 / (s**2 + s/(R*C) + 1/(L*C))
    print(f"{omega} rad/s: {20*np.log10(np.abs(H)):.2f} dB")
```
