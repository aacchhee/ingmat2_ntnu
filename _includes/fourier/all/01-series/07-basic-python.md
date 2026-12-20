I oppgave 1–3 skriver du selv det som skal stå i stedet for `pass`. Bruk `return` for å gi tilbake et tall. I oppgave 4 og 5 endrer du koden som står der. Hver oppgave kjøres for seg. I [oppgave 6](#feilsoking) skal du finne og rette en feil i et program.

#### 1. Fra tid til frekvens

Fullfør `hertz(T)`. Én svingning varer `T` sekunder. Returner antall svingninger per sekund. Tiden er positiv.

```{py-exercise}
#| label: fourier-series-hertz
#| caption: Fra tid til frekvens
#| task: "Fullfør hertz(T). Én svingning varer T sekunder. Returner antall svingninger per sekund. Tiden er positiv."
#| show-test-hints: true
def hertz(T):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (5.0)) < 1e-8)(hertz(0.2)), "Hvor mange perioder på 0,2 s får du plass til i ett sekund?"
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (1.0)) < 1e-8)(hertz(1)), "Sjekk verdien av hertz(1)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.5)) < 1e-8)(hertz(2)), "Sjekk verdien av hertz(2)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (200.0)) < 1e-8)(hertz(0.005)), "Sjekk verdien av hertz(0.005)."

## RIGHT ##
def hertz(T):
    return 1/T

## WRONG ##
def hertz(T):
    return T
```

#### 2. Vinkelfrekvens

Fullfør `vinkel(hz)`. Returner vinkelfrekvensen i radianer per sekund når frekvensen er `hz` hertz. Bruk `math.pi`.

```{py-exercise}
#| label: fourier-series-vinkel
#| caption: Vinkelfrekvens
#| task: "Fullfør vinkel(hz). Returner vinkelfrekvensen i radianer per sekund når frekvensen er hz hertz. Bruk math.pi."
#| show-test-hints: true
import math

def vinkel(hz):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (6.283185307179586)) < 1e-8)(vinkel(1)), "Hvor mange radianer er én hel runde?"
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (12.566370614359172)) < 1e-8)(vinkel(2)), "Sjekk verdien av vinkel(2)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.0)) < 1e-8)(vinkel(0)), "Sjekk verdien av vinkel(0)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (15.707963267948966)) < 1e-8)(vinkel(2.5)), "Sjekk verdien av vinkel(2.5)."

## RIGHT ##
import math

def vinkel(hz):
    return 2*math.pi*hz

## WRONG ##
import math

def vinkel(hz):
    return math.pi*hz
```

#### 3. Ved et sprang

Fullfør `sprang(venstre, hoyre)`. Du får verdiene som kurven nærmer seg fra hver side av et sprang. Returner verdien som fourierrekken konvergerer til.

```{py-exercise}
#| label: fourier-series-sprang
#| caption: Ved et sprang
#| task: "Fullfør sprang(venstre, hoyre). Du får verdiene som kurven nærmer seg fra hver side av et sprang. Returner verdien som fourierrekken konvergerer til."
#| show-test-hints: true
def sprang(venstre, hoyre):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (1.0)) < 1e-8)(sprang(2, 0)), "Hvor ligger midten mellom 2 og 0?"
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.0)) < 1e-8)(sprang(-1, 1)), "Sjekk verdien av sprang(-1, 1)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (-2.5)) < 1e-8)(sprang(-3, -2)), "Sjekk verdien av sprang(-3, -2)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (3.5)) < 1e-8)(sprang(2, 5)), "Sjekk verdien av sprang(2, 5)."

## RIGHT ##
def sprang(venstre, hoyre):
    return (venstre+hoyre)/2

## WRONG ##
def sprang(venstre, hoyre):
    return venstre+hoyre
```

#### 4. En ny tann

Rett `sagtann(n)`. Koden gir samme tall for alle ledd. Bruk sagtannen $f(x)=x$ på $[0,2)$ fra fane 1.4 og returner sinuskoeffisienten $b_n$ for heltall $n\ge1$.

```{py-exercise}
#| label: fourier-series-sagtann
#| caption: En ny tann
#| task: "Rett sagtann(n). Koden gir samme tall for alle ledd. Bruk sagtannen $f(x)=x$ på $[0,2)$ fra fane 1.4 og returner sinuskoeffisienten $b_n$ for heltall $n\\ge1$."
#| show-test-hints: true
import math

def sagtann(n):
    return -2/math.pi

## TESTS ##
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (-0.3183098861837907)) < 1e-8)(sagtann(2)), "Sammenlign første og andre koeffisient."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (-0.6366197723675814)) < 1e-8)(sagtann(1)), "Sjekk verdien av sagtann(1)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (-0.2122065907891938)) < 1e-8)(sagtann(3)), "Sjekk verdien av sagtann(3)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (-0.1061032953945969)) < 1e-8)(sagtann(6)), "Sjekk verdien av sagtann(6)."

## RIGHT ##
import math

def sagtann(n):
    return -2/(math.pi*n)

## WRONG ##
import math

def sagtann(n):
    return -2/math.pi
```

#### 5. Effekt fra én frekvens

Rett `effekt(a, b)`. Spenningen er $a\cos(t)+b\sin(t)$ volt. Koden tar bare med cosinus. Returner gjennomsnittseffekten i watt i en motstand på 1 ohm.

```{py-exercise}
#| label: fourier-series-effekt
#| caption: Effekt fra én frekvens
#| task: "Rett effekt(a, b). Spenningen er $a\\cos(t)+b\\sin(t)$ volt. Koden tar bare med cosinus. Returner gjennomsnittseffekten i watt i en motstand på 1 ohm."
#| show-test-hints: true
def effekt(a, b):
    return a**2/2

## TESTS ##
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (2.0)) < 1e-8)(effekt(0, 2)), "Prøv først en ren sinustone."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.5)) < 1e-8)(effekt(1, 0)), "Sjekk verdien av effekt(1, 0)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (6.5)) < 1e-8)(effekt(-2, 3)), "Sjekk verdien av effekt(-2, 3)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.625)) < 1e-8)(effekt(0.5, -1)), "Sjekk verdien av effekt(0.5, -1)."

## RIGHT ##
def effekt(a, b):
    return (a**2+b**2)/2

## WRONG ##
def effekt(a, b):
    return a**2/2
```

### 6. Feilsøking – For lite effekt fra bølgene {#feilsoking}

**Startkoden har én feil.** Bruk **Kjør** for å prøve programmet. Denne oppgaven gir ikke poeng.

Vi bruker spenningen $v(t)=\cos t-\tfrac13\sin(2t)+\tfrac12\cos(3t)$ volt fra fane 1.6. Motstanden er 1 ohm. Programmet skal finne fourierkoeffisientene $a_1$, $b_2$ og $a_3$ fra 1000 målinger med metoden i fane 1.3. De skal bli $a_1=1$, $b_2=-1/3$ og $a_3=1/2$. Da blir effekten fra bølgene den samme som fra målingene, $49/72\approx0{,}681$ W. Programmet gir for lite effekt fra bølgene. Sammenlign utskriften med disse tallene, og finn feilen. Kjør også med 100 målinger.

```{pyodide-python}
#| label: debug-fourier-series
#| task: "Vi bruker spenningen v(t) = cos t - sin(2t)/3 + cos(3t)/2 volt fra fane 1.6. Motstanden er 1 ohm. Programmet skal finne fourierkoeffisientene a1, b2 og a3 fra 1000 målinger med metoden i fane 1.3. De skal bli a1 = 1, b2 = -1/3 og a3 = 1/2. Da blir effekten fra bølgene den samme som fra målingene, 49/72 ≈ 0,681 W. Programmet gir for lite effekt fra bølgene. Sammenlign utskriften med disse tallene, og finn feilen. Kjør også med 100 målinger. Hjelp studenten med å undersøke feilen uten å gi den rettede koden."
#| feedback-policy: basic-python
# Feilsøking. Startkoden har én feil.
import numpy as np

tid = np.linspace(0, 2*np.pi, 1000, endpoint=False)
spenning = np.cos(tid) - np.sin(2*tid)/3 + np.cos(3*tid)/2

def koeff_fra_maaling(bolge):
    return np.mean(spenning*bolge)

a1 = koeff_fra_maaling(np.cos(tid))
b2 = koeff_fra_maaling(np.sin(2*tid))
a3 = koeff_fra_maaling(np.cos(3*tid))
print("a1, b2, a3:", a1, b2, a3)
print("Fra målingene:", np.mean(spenning**2), "W")
print("Fra bølgene:", (a1**2 + b2**2 + a3**2)/2, "W")
```
