I oppgave 1–3 skriver du selv det som skal stå i stedet for `pass`. Bruk `return` for å gi tilbake et tall. I oppgave 4 og 5 endrer du koden som står der. Hver oppgave kjøres for seg. I [oppgave 6](#feilsoking) skal du finne og rette en feil i et program.

#### 1. Vekten til en impuls

Fullfør `vekt(forverdi, etterverdi)`. Et signal hopper mellom de to verdiene i funksjonskallet. Returner vekten til impulsen i den deriverte.

```{py-exercise}
#| label: laplace-g-impulse-vekt
#| caption: Vekten til en impuls
#| task: "Fullfør vekt(forverdi, etterverdi). Et signal hopper mellom de to verdiene i funksjonskallet. Returner vekten til impulsen i den deriverte."
#| show-test-hints: true
def vekt(forverdi, etterverdi):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (-8)) < 1e-8)(vekt(8, 0)), "Et hopp nedover har negativ vekt."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (-0.5)) < 1e-8)(vekt(2, 1.5)), "Behold både fortegn og desimaler i spranget."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (3)) < 1e-8)(vekt(1, 4)), "Sjekk verdien av vekt(1, 4)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0)) < 1e-8)(vekt(0, 0)), "Sjekk verdien av vekt(0, 0)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (3)) < 1e-8)(vekt(-2, 1)), "Sjekk verdien av vekt(-2, 1)."

## RIGHT ##
def vekt(forverdi, etterverdi):
    return etterverdi-forverdi

## WRONG ##
def vekt(forverdi, etterverdi):
    return abs(etterverdi-forverdi)
```

#### 2. En forsinket impuls

Fullfør `impuls(d, s)`. Returner transformen av en enhetsimpuls ved tiden $d\geq 0$ for $s>0$. Bruk `math.exp`.

```{py-exercise}
#| label: laplace-g-impulse-impuls
#| caption: En forsinket impuls
#| task: "Fullfør impuls(d, s). Returner transformen av en enhetsimpuls ved tiden $d\\geq 0$ for $s>0$. Bruk math.exp."
#| show-test-hints: true
import math

def impuls(d, s):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (1.0)) < 1e-8)(impuls(0, 2)), "Sammenlign impuls og sprang når forsinkelsen er null."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.6065306597126334)) < 1e-8)(impuls(1, 0.5)), "Sjekk verdien av impuls(1, 0.5)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.0024787521766663585)) < 1e-8)(impuls(2, 3)), "Sjekk verdien av impuls(2, 3)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.6065306597126334)) < 1e-8)(impuls(0.5, 1)), "Sjekk verdien av impuls(0.5, 1)."

## RIGHT ##
import math

def impuls(d, s):
    return math.exp(-s*d)

## WRONG ##
import math

def impuls(d, s):
    return math.exp(-s*d)/s
```

#### 3. Parallellkobling

Fullfør `parallell(R, C, s)`. En motstand og en kondensator står i parallell. Returner impedansen $Z_p$ når $1/Z_p=1/R+sC$. Alle tre argumentene er positive.

```{py-exercise}
#| label: laplace-g-impulse-parallell
#| caption: Parallellkobling
#| task: "Fullfør parallell(R, C, s). En motstand og en kondensator står i parallell. Returner impedansen $Z_p$ når $1/Z_p=1/R+sC$. Alle tre argumentene er positive."
#| show-test-hints: true
def parallell(R, C, s):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.5)) < 1e-8)(parallell(1, 1, 1)), "Du har fått den omvendte impedansen. Hvilken størrelse skal returneres?"
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.8)) < 1e-8)(parallell(4, 0.5, 2)), "Sjekk verdien av parallell(4, 0.5, 2)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.4)) < 1e-8)(parallell(2, 2, 1)), "Sjekk verdien av parallell(2, 2, 1)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.125)) < 1e-8)(parallell(0.5, 3, 2)), "Sjekk verdien av parallell(0.5, 3, 2)."

## RIGHT ##
def parallell(R, C, s):
    return 1 / (1/R+s*C)

## WRONG ##
def parallell(R, C, s):
    return 1/R+s*C
```

#### 4. En forsinket rampe

Rett `sen(t, d)`. Koden slår på en måling ved $d$. Endre den til en rampe som starter på null ved $d$, stiger med én per sekund og er null før start.

```{py-exercise}
#| label: laplace-g-impulse-sen
#| caption: En forsinket rampe
#| task: "Rett sen(t, d). Koden slår på en måling ved $d$. Endre den til en rampe som starter på null ved $d$, stiger med én per sekund og er null før start."
#| show-test-hints: true
def sen(t, d):
    return t if t >= d else 0

## TESTS ##
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0)) < 1e-8)(sen(2, 2)), "Hvor lenge har rampen vært i gang ved start?"
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.5)) < 1e-8)(sen(1.5, 1)), "Hvor lenge har rampen steget når t er 1,5 og d er 1?"
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0)) < 1e-8)(sen(1, 2)), "Sjekk verdien av sen(1, 2)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (1)) < 1e-8)(sen(3, 2)), "Sjekk verdien av sen(3, 2)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (4)) < 1e-8)(sen(4, 0)), "Sjekk verdien av sen(4, 0)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (2.0)) < 1e-8)(sen(2.5, 0.5)), "Sjekk verdien av sen(2.5, 0.5)."

## RIGHT ##
def sen(t, d):
    return t-d if t >= d else 0

## WRONG ##
def sen(t, d):
    return t if t >= d else 0
```

#### 5. Strøm i kondensatoren

Rett `kondensator(t)`. Koden mangler dempingen. Rett den slik at den gir strømmen i ampere i kretsen i fane 4.4, $i_C(t)=10e^{-t}\sin t$ for $t\geq 0$.

```{py-exercise}
#| label: laplace-g-impulse-kondensator
#| caption: Strøm i kondensatoren
#| task: "Rett kondensator(t). Koden mangler dempingen. Rett den slik at den gir strømmen i ampere i kretsen i fane 4.4, $i_C(t)=10e^{-t}\\sin t$ for $t\\geq 0$."
#| show-test-hints: true
import math

def kondensator(t):
    return 10*math.sin(t)

## TESTS ##
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (3.095598756531122)) < 1e-8)(kondensator(1)), "Hvilken faktor gjør utslagene mindre etter hvert?"
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.0)) < 1e-8)(kondensator(0)), "Sjekk verdien av kondensator(0)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (1.9267839720238842)) < 1e-8)(kondensator(0.25)), "Sjekk verdien av kondensator(0.25)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (-0.13861321214152955)) < 1e-8)(kondensator(4)), "Sjekk verdien av kondensator(4)."

## RIGHT ##
import math

def kondensator(t):
    return 10*math.exp(-t)*math.sin(t)

## WRONG ##
import math

def kondensator(t):
    return 10*math.sin(t)
```

### 6. Feilsøking – Den deriverte på to måter {#feilsoking}

**Startkoden har én feil.** Bruk **Kjør** for å prøve programmet. Denne oppgaven gir ikke poeng.

Signalet i fane 4.3 hopper fra 0 til 1 ved $t=0$. Programmet finner transformen av den deriverte $f'$ på to måter. Den første bruker regelen for derivasjon med $F(s)$ fra fane 4.3. Den andre leser av den skrå delen og impulsene 1, 3 og $-8$ i figuren der. De to tallene skal være like for hver $s$. For store $s$ teller nesten bare det som skjer ved $t=0$, så begge skal nærme seg 1. Startkoden gir i stedet en forskjell på nøyaktig 1. Hvilket signal har transform 1? Kjør også med $s=0{,}5$.

```{pyodide-python}
#| label: debug-laplace-g-impulse
#| task: "Signalet i fane 4.3 hopper fra 0 til 1 ved t = 0. Programmet finner transformen av den deriverte f' på to måter. Den første bruker regelen for derivasjon med F(s) fra fane 4.3. Den andre leser av den skrå delen og impulsene 1, 3 og -8 i figuren der. De to tallene skal være like for hver s. For store s teller nesten bare det som skjer ved t = 0, så begge skal nærme seg 1. Startkoden gir i stedet en forskjell på nøyaktig 1. Hvilket signal har transform 1? Kjør også med s = 0,5. Hjelp studenten med å undersøke feilen uten å gi den rettede koden."
#| feedback-policy: basic-python
# Feilsøking. Startkoden har én feil.
import numpy as np

def fra_formel(s):
    # F(s) for signalet i fane 4.3
    return 1/s + (3/s + 2/s**2)*np.exp(-2*s) - (8/s + 2/s**2)*np.exp(-4*s)

def fra_hopp(s):
    # Den skrå delen av f' og impulsene 1, 3 og -8 ved t = 0, 2 og 4
    skraa = 2*(np.exp(-2*s) - np.exp(-4*s))/s
    return skraa + 1 + 3*np.exp(-2*s) - 8*np.exp(-4*s)

startverdi = 1
for s in (1, 2, 4):
    regel = s*fra_formel(s) - startverdi
    print(f"s = {s}: fra regelen {regel:.3f}, fra hoppene {fra_hopp(s):.3f}")
```
