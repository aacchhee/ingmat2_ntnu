I oppgave 1–3 skriver du selv det som skal stå i stedet for `pass`. Bruk `return` for å gi tilbake et tall. I oppgave 4 og 5 endrer du koden som står der. Hver oppgave kjøres for seg. I [oppgave 6](#feilsoking) skal du finne og rette en feil i et program.

#### 1. Lengden av en pil

Fullfør `lengde(a, b)`. Pilen går fra origo til punktet $(a,b)$. Returner lengden. Bruk `math.sqrt`.

```{py-exercise}
#| label: fourier-spectrum-lengde
#| caption: Lengden av en pil
#| task: "Fullfør lengde(a, b). Pilen går fra origo til punktet $(a,b)$. Returner lengden. Bruk math.sqrt."
#| show-test-hints: true
import math

def lengde(a, b):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (5.0)) < 1e-8)(lengde(3, -4)), "Bruk Pytagoras på de to koordinatene."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (3.0)) < 1e-8)(lengde(0, -3)), "Sjekk verdien av lengde(0, -3)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.0)) < 1e-8)(lengde(0, 0)), "Sjekk verdien av lengde(0, 0)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (2.23606797749979)) < 1e-8)(lengde(-2, 1)), "Sjekk verdien av lengde(-2, 1)."

## RIGHT ##
import math

def lengde(a, b):
    return math.sqrt(a**2+b**2)

## WRONG ##
import math

def lengde(a, b):
    return abs(a)+abs(b)
```

#### 2. Den virkelige delen

Fullfør `realdel(r, v)`. Et komplekst tall har lengde `r` og vinkel `v` i radianer. Returner realdelen. Bruk `math.cos`.

```{py-exercise}
#| label: fourier-spectrum-realdel
#| caption: Den virkelige delen
#| task: "Fullfør realdel(r, v). Et komplekst tall har lengde r og vinkel v i radianer. Returner realdelen. Bruk math.cos."
#| show-test-hints: true
import math

def realdel(r, v):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (3.0)) < 1e-8)(realdel(3, 0)), "Hvilken akse peker pilen langs ved vinkel null?"
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (6.123233995736766e-17)) < 1e-8)(realdel(1, 1.5707963267948966)), "Sjekk verdien av realdel(1, 1.5707963267948966)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (-2.0)) < 1e-8)(realdel(2, 3.141592653589793)), "Sjekk verdien av realdel(2, 3.141592653589793)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (1.3934134186943308)) < 1e-8)(realdel(2, 0.8)), "Sjekk verdien av realdel(2, 0.8)."

## RIGHT ##
import math

def realdel(r, v):
    return r*math.cos(v)

## WRONG ##
import math

def realdel(r, v):
    return r*math.sin(v)
```

#### 3. Avstand i frekvens

Fullfør `avstand(L)`. En puls gjentas med periode `L` sekunder, der `L` er positiv. Returner avstanden i radianer per sekund mellom to nabofrekvenser. Bruk `math.pi`.

```{py-exercise}
#| label: fourier-spectrum-avstand
#| caption: Avstand i frekvens
#| task: "Fullfør avstand(L). En puls gjentas med periode L sekunder, der L er positiv. Returner avstanden i radianer per sekund mellom to nabofrekvenser. Bruk math.pi."
#| show-test-hints: true
import math

def avstand(L):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (6.283185307179586)) < 1e-8)(avstand(1)), "Du får spørsmål om vinkelfrekvens, målt i radianer per sekund."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (3.141592653589793)) < 1e-8)(avstand(2)), "Sjekk verdien av avstand(2)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (1.5707963267948966)) < 1e-8)(avstand(4)), "Sjekk verdien av avstand(4)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (12.566370614359172)) < 1e-8)(avstand(0.5)), "Sjekk verdien av avstand(0.5)."

## RIGHT ##
import math

def avstand(L):
    return 2*math.pi/L

## WRONG ##
import math

def avstand(L):
    return 1/L
```

#### 4. Et fortegn i koeffisienten

Rett `imaginaer(b)`. For `n` større enn null får du sinuskoeffisienten $b_n$ i et reelt signal. Koden gir imaginærdelen til $c_{-n}$. Rett den slik at den gir imaginærdelen til $c_n$. Returner et reelt tall.

```{py-exercise}
#| label: fourier-spectrum-imaginaer
#| caption: Et fortegn i koeffisienten
#| task: "Rett imaginaer(b). For n større enn null får du sinuskoeffisienten $b_n$ i et reelt signal. Koden gir imaginærdelen til $c_{-n}$. Rett den slik at den gir imaginærdelen til $c_n$. Returner et reelt tall."
#| show-test-hints: true
def imaginaer(b):
    return b/2

## TESTS ##
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (-1.0)) < 1e-8)(imaginaer(2)), "Hvilken vei peker den imaginære delen ved positiv b?"
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (1.5)) < 1e-8)(imaginaer(-3)), "Sjekk verdien av imaginaer(-3)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.0)) < 1e-8)(imaginaer(0)), "Sjekk verdien av imaginaer(0)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (-0.25)) < 1e-8)(imaginaer(0.5)), "Sjekk verdien av imaginaer(0.5)."

## RIGHT ##
def imaginaer(b):
    return -b/2

## WRONG ##
def imaginaer(b):
    return b/2
```

#### 5. Midten av pulsspekteret

Rett `puls(w)`. Koden bruker feil verdi ved null. Pulsen har høyde 1 fra $-1$ til 1. Returner transformverdien for alle reelle vinkelfrekvenser `w`.

```{py-exercise}
#| label: fourier-spectrum-puls
#| caption: Midten av pulsspekteret
#| task: "Rett puls(w). Koden bruker feil verdi ved null. Pulsen har høyde 1 fra $-1$ til 1. Returner transformverdien for alle reelle vinkelfrekvenser w."
#| show-test-hints: true
import math

def puls(w):
    return 0 if w == 0 else 2*math.sin(w)/w

## TESTS ##
assert (lambda v: isinstance(v, __import__('numbers').Number) and not isinstance(v, bool) and abs(v - (2)) < 1e-8)(puls(0)), "Hva er arealet under hele pulsen?"
assert (lambda v: isinstance(v, __import__('numbers').Number) and not isinstance(v, bool) and abs(v - (1.682941969615793)) < 1e-8)(puls(1)), "Sjekk verdien av puls(1)."
assert (lambda v: isinstance(v, __import__('numbers').Number) and not isinstance(v, bool) and abs(v - (1.682941969615793)) < 1e-8)(puls(-1)), "Sjekk verdien av puls(-1)."
assert (lambda v: isinstance(v, __import__('numbers').Number) and not isinstance(v, bool) and abs(v - (0.9092974268256817)) < 1e-8)(puls(2)), "Hvordan endrer nevneren seg når vinkelfrekvensen dobles?"
assert (lambda v: isinstance(v, __import__('numbers').Number) and not isinstance(v, bool) and abs(v - (-0.3784012476539641)) < 1e-8)(puls(4)), "Se på fortegnet til sinus mellom π og 2π. Vi vil ha selve transformverdien."
assert (lambda v: isinstance(v, __import__('numbers').Number) and not isinstance(v, bool) and abs(v - (7.796343665038751e-17)) < 1e-8)(puls(3.141592653589793)), "Sjekk verdien av puls(3.141592653589793)."

## RIGHT ##
import math

def puls(w):
    return 2 if w == 0 else 2*math.sin(w)/w

## WRONG ##
import math

def puls(w):
    return 0 if w == 0 else 2*math.sin(w)/w
```

### 6. Feilsøking – En puls som blir for høy {#feilsoking}

**Startkoden har én feil.** Bruk **Kjør** for å prøve programmet. Denne oppgaven gir ikke poeng.

Programmet skal finne igjen pulsen fra fane 3.3 med den inverse transformen av $2\sin(\omega)/\omega$. Pulsen har høyde 1 for $|t|<1$ og 0 for $|t|>1$. I kanten $t=1$ skal vi få middelverdien 0,5. Utskriften har riktig form, men feil høyde. Finn ut hvorfor, og rett programmet. Kjør også med transformen $2/(1+\omega^2)$ fra fane 3.5. Da skal du få $e^{-|t|}$, som er 1 ved $t=0$ og omtrent 0,37 ved $t=1$.

```{pyodide-python}
#| label: debug-fourier-spectrum
#| task: "Programmet skal finne igjen pulsen fra fane 3.3 med den inverse transformen av 2sin(ω)/ω. Pulsen har høyde 1 for |t| < 1 og 0 for |t| > 1. I kanten t = 1 skal vi få middelverdien 0,5. Utskriften har riktig form, men feil høyde. Finn ut hvorfor, og rett programmet. Kjør også med transformen 2/(1+ω²) fra fane 3.5. Da skal du få e^(-|t|), som er 1 ved t = 0 og omtrent 0,37 ved t = 1. Hjelp studenten med å undersøke feilen uten å gi den rettede koden."
#| feedback-policy: basic-python
# Feilsøking. Startkoden har én feil.
import numpy as np

grense = 2500
omega = np.linspace(-grense, grense, 500001)
spekter = 2*np.sinc(omega/np.pi)
for tidspunkt in [0, 0.5, 1, 2]:
    # Integralet er bredden ganger gjennomsnittet.
    hoyde = 2*grense*np.mean(spekter*np.exp(1j*omega*tidspunkt))
    print("Tid", tidspunkt, "  Verdi", round(hoyde.real, 2))
```
