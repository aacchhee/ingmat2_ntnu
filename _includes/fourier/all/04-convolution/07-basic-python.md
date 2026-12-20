I oppgave 1–3 skriver du selv det som skal stå i stedet for `pass`. Bruk `return` for å gi tilbake et tall. I oppgave 4 og 5 endrer du koden som står der. Hver oppgave kjøres for seg. I [oppgave 6](#feilsoking) skal du finne og rette en feil i et program.

#### 1. Flytt en puls

Fullfør `midt(start, slutt)`. Du får tidspunktene da en puls starter og slutter. Returner tidspunktet midt mellom dem. Det er forsinkelsen i forhold til en puls med midten ved null.

```{py-exercise}
#| label: fourier-convolution-midt
#| caption: Flytt en puls
#| task: "Fullfør midt(start, slutt). Du får tidspunktene da en puls starter og slutter. Returner tidspunktet midt mellom dem. Det er forsinkelsen i forhold til en puls med midten ved null."
#| show-test-hints: true
def midt(start, slutt):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (3.0)) < 1e-8)(midt(2, 4)), "Hvor på tidsaksen ligger midten av intervallet fra 2 til 4?"
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.0)) < 1e-8)(midt(-1, 1)), "Sjekk verdien av midt(-1, 1)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (-1.5)) < 1e-8)(midt(-4, 1)), "Sjekk verdien av midt(-4, 1)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (1.5)) < 1e-8)(midt(0, 3)), "Sjekk verdien av midt(0, 3)."

## RIGHT ##
def midt(start, slutt):
    return (start+slutt)/2

## WRONG ##
def midt(start, slutt):
    return slutt-start
```

#### 2. Fasen ved en forsinkelse

Fullfør `fase(w, d)`. Et signal er forsinket `d` sekunder. Returner faseendringen i radianer ved vinkelfrekvensen `w` uten å fjerne hele omdreininger. Bruk andre skiftteorem.

```{py-exercise}
#| label: fourier-convolution-fase
#| caption: Fasen ved en forsinkelse
#| task: "Fullfør fase(w, d). Et signal er forsinket d sekunder. Returner faseendringen i radianer ved vinkelfrekvensen w uten å fjerne hele omdreininger. Bruk andre skiftteorem."
#| show-test-hints: true
def fase(w, d):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (-6)) < 1e-8)(fase(3, 2)), "Sjekk fortegnet foran vinkelfrekvensen i eksponenten."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (-0.5)) < 1e-8)(fase(0.5, 1)), "En fase kan også være en brøkdel av en radian."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (-8)) < 1e-8)(fase(4, 2)), "Behold hele faseendringen selv om den er større enn én omdreining i absoluttverdi."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0)) < 1e-8)(fase(0, 1)), "Sjekk verdien av fase(0, 1)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (3.0)) < 1e-8)(fase(-2, 1.5)), "Sjekk verdien av fase(-2, 1.5)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0)) < 1e-8)(fase(1, 0)), "Sjekk verdien av fase(1, 0)."

## RIGHT ##
def fase(w, d):
    return -w*d

## WRONG ##
def fase(w, d):
    return w*d
```

#### 3. Effekten av to derivasjoner

Fullfør `andre(w, F)`. Du får vinkelfrekvensen `w` og en reell transformverdi `F`. Returner transformverdien til den andrederiverte. Husk at den imaginære enheten i andre er $-1$.

```{py-exercise}
#| label: fourier-convolution-andre
#| caption: Effekten av to derivasjoner
#| task: "Fullfør andre(w, F). Du får vinkelfrekvensen w og en reell transformverdi F. Returner transformverdien til den andrederiverte. Husk at den imaginære enheten i andre er $-1$."
#| show-test-hints: true
def andre(w, F):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__('numbers').Number) and not isinstance(v, bool) and abs(v - (-12)) < 1e-8)(andre(2, 3)), "Hva blir fortegnet når du ganger med den imaginære enheten to ganger?"
assert (lambda v: isinstance(v, __import__('numbers').Number) and not isinstance(v, bool) and abs(v - (0)) < 1e-8)(andre(0, 8)), "Sjekk verdien av andre(0, 8)."
assert (lambda v: isinstance(v, __import__('numbers').Number) and not isinstance(v, bool) and abs(v - (4)) < 1e-8)(andre(-2, -1)), "Sjekk verdien av andre(-2, -1)."
assert (lambda v: isinstance(v, __import__('numbers').Number) and not isinstance(v, bool) and abs(v - (-0.5)) < 1e-8)(andre(0.5, 2)), "Sjekk verdien av andre(0.5, 2)."

## RIGHT ##
def andre(w, F):
    return -w**2*F

## WRONG ##
def andre(w, F):
    return w**2*F
```

#### 4. To kopier

Rett `modulering(venstre, hoyre)`. Ved modulasjon med cosinus får vi to forskjøvne kopier av spekteret. Du får de to reelle verdiene før vekting ved én frekvens. Rett koden slik at den tar med vekten til hver kopi.

```{py-exercise}
#| label: fourier-convolution-modulering
#| caption: To kopier
#| task: "Rett modulering(venstre, hoyre). Ved modulasjon med cosinus får vi to forskjøvne kopier av spekteret. Du får de to reelle verdiene før vekting ved én frekvens. Rett koden slik at den tar med vekten til hver kopi."
#| show-test-hints: true
def modulering(venstre, hoyre):
    return venstre+hoyre

## TESTS ##
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (2.0)) < 1e-8)(modulering(2, 2)), "Hvilken faktor står foran hver eksponentialfunksjon i cosinus?"
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (3.0)) < 1e-8)(modulering(0, 6)), "Sjekk verdien av modulering(0, 6)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (-0.25)) < 1e-8)(modulering(-1, 0.5)), "Sjekk verdien av modulering(-1, 0.5)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.0)) < 1e-8)(modulering(3, -3)), "Sjekk verdien av modulering(3, -3)."

## RIGHT ##
def modulering(venstre, hoyre):
    return (venstre+hoyre)/2

## WRONG ##
def modulering(venstre, hoyre):
    return venstre+hoyre
```

#### 5. Etter pulsen

Rett `hale(t)`. Måleren viser $1-e^{-2}$ når pulsen slutter ved $t=1$. Koden lar avlesningen bli stående der. Rett den så målingen avtar som i fane 4.4. Du får bare tider $t\ge1$. Bruk `math.exp`.

```{py-exercise}
#| label: fourier-convolution-hale
#| caption: Etter pulsen
#| task: "Rett hale(t). Måleren viser $1-e^{-2}$ når pulsen slutter ved $t=1$. Koden lar avlesningen bli stående der. Rett den så målingen avtar som i fane 4.4. Du får bare tider $t\\ge1$. Bruk math.exp."
#| show-test-hints: true
import math

def hale(t):
    return 1-math.exp(-2)

## TESTS ##
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.3180923728035784)) < 1e-8)(hale(2)), "Hvor lang tid har gått siden pulsen sluttet?"
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.8646647167633873)) < 1e-8)(hale(1)), "Sjekk verdien av hale(1)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.5244456610887346)) < 1e-8)(hale(1.5)), "Sjekk verdien av hale(1.5)."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.043049121368778476)) < 1e-8)(hale(4)), "Sjekk verdien av hale(4)."

## RIGHT ##
import math

def hale(t):
    return (1-math.exp(-2))*math.exp(-(t-1))

## WRONG ##
import math

def hale(t):
    return 1-math.exp(-2)
```

### 6. Feilsøking – En måler som reagerer for tidlig {#feilsoking}

**Startkoden har én feil.** Bruk **Kjør** for å prøve programmet. Denne oppgaven gir ikke poeng.

Programmet regner ut avlesningen til måleren i fane 4.4 når pulsen har høyde 1 fra tiden -1 til 1. Før pulsen starter, skal avlesningen være 0. Når pulsen slutter ved tiden 1, skal den være omtrent 0,865, og ved tiden 2 omtrent 0,318. Utskriften viser i stedet utslag før pulsen starter og 0 etter at den er over. Finn feilen og rett den. Kjør også med tiden 3 i listen. Da skal avlesningen være omtrent 0,117.

```{pyodide-python}
#| label: debug-fourier-convolution
#| task: "Programmet regner ut avlesningen til måleren i fane 4.4 når pulsen har høyde 1 fra tiden -1 til 1. Før pulsen starter, skal avlesningen være 0. Når pulsen slutter ved tiden 1, skal den være omtrent 0,865, og ved tiden 2 omtrent 0,318. Utskriften viser i stedet utslag før pulsen starter og 0 etter at den er over. Finn feilen og rett den. Kjør også med tiden 3 i listen. Da skal avlesningen være omtrent 0,117. Hjelp studenten med å undersøke feilen uten å gi den rettede koden."
#| feedback-policy: basic-python
# Feilsøking. Startkoden har én feil.
import numpy as np

def impulsrespons(t):
    return np.where(t >= 0, np.exp(-t), 0)

antall = 2000
delbredde = 2/antall
stottider = -1 + (np.arange(antall)+0.5)*delbredde
for lesetid in [-2, 0, 1, 2]:
    bidragene = impulsrespons(stottider - lesetid)
    print("Tid", lesetid, "  Avlesning", round(sum(bidragene)*delbredde, 3))
```
