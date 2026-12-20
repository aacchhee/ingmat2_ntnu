I oppgave 1–3 skriver du selv det som skal stå i stedet for `pass`. Bruk `return` for å gi tilbake et tall. I oppgave 4 og 5 endrer du koden som står der. Hver oppgave kjøres for seg. I [oppgave 6](#feilsoking) skal du finne og rette en feil i et program.

#### 1. Temperatur ved tiden t

Fullfør `linje(a, b, t)`. Returner temperaturen ved tiden $t$ når stigningstallet er $a$ og starttemperaturen er $b$.

```{py-exercise}
#| label: opti-g-fit-linje-oppgave
#| caption: Temperatur ved tiden t
#| task: "Fullfør linje(a, b, t). Returner temperaturen ved tiden $t$ når stigningstallet er $a$ og starttemperaturen er $b$."
#| show-test-hints: true
def linje(a, b, t):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (7)) < 1e-8)(linje(2, 1, 3)), "Hvilket tall er det som skal ganges med tiden?"
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (3)) < 1e-8)(linje(0, 3, 2)), "Sjekk verdien av linje(0, 3, 2)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (-1)) < 1e-8)(linje(-1, 2, 3)), "Sjekk verdien av linje(-1, 2, 3)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (3.5)) < 1e-8)(linje(0.5, 0.5, 6)), "Sjekk verdien av linje(0.5, 0.5, 6)."

## RIGHT ##
def linje(a, b, t):
    return a*t+b

## WRONG ##
def linje(a, b, t):
    return a+b*t
```

#### 2. Ett avvik

Fullfør `avvik(modell, maalt)`. Returner modellverdien minus den målte verdien. Behold fortegnet.

```{py-exercise}
#| label: opti-g-fit-avvik-oppgave
#| caption: Ett avvik
#| task: "Fullfør avvik(modell, maalt). Returner modellverdien minus den målte verdien. Behold fortegnet."
#| show-test-hints: true
def avvik(modell, maalt):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (-2)) < 1e-8)(avvik(1, 3)), "Avviket skal være negativt når modellen ligger for lavt."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (0)) < 1e-8)(avvik(2, 2)), "Sjekk verdien av avvik(2, 2)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (3)) < 1e-8)(avvik(4, 1)), "Sjekk verdien av avvik(4, 1)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (-0.5)) < 1e-8)(avvik(1.5, 2)), "Sjekk verdien av avvik(1.5, 2)."

## RIGHT ##
def avvik(modell, maalt):
    return modell-maalt

## WRONG ##
def avvik(modell, maalt):
    return abs(modell-maalt)
```

#### 3. Kvadratsum

Fullfør `kvadratsum(u, v)`. Du har to avvik $u$ og $v$. Returner summen av kvadratene deres.

```{py-exercise}
#| label: opti-g-fit-kvadratsum
#| caption: Kvadratsum
#| task: "Fullfør kvadratsum(u, v). Du har to avvik $u$ og $v$. Returner summen av kvadratene deres."
#| show-test-hints: true
def kvadratsum(u, v):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (8)) < 1e-8)(kvadratsum(2, -2)), "Sjekk hva som skjer med to like store avvik med motsatt fortegn."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (9)) < 1e-8)(kvadratsum(0, 3)), "Sjekk verdien av kvadratsum(0, 3)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (5)) < 1e-8)(kvadratsum(1, 2)), "Sjekk verdien av kvadratsum(1, 2)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (1.25)) < 1e-8)(kvadratsum(-1, 0.5)), "Sjekk verdien av kvadratsum(-1, 0.5)."

## RIGHT ##
def kvadratsum(u, v):
    return u**2+v**2

## WRONG ##
def kvadratsum(u, v):
    return (u+v)**2
```

#### 4. Første ligning

Rett `feil(x, y)`. Koden beregner avviket i ligningen $x+2y=2$. Endre den til å returnere venstre side minus høyre side i $x+y=1$.

```{py-exercise}
#| label: opti-g-fit-feil
#| caption: Første ligning
#| task: "Rett feil(x, y). Koden beregner avviket i ligningen $x+2y=2$. Endre den til å returnere venstre side minus høyre side i $x+y=1$."
#| show-test-hints: true
def feil(x, y):
    return x+2*y-2

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (0)) < 1e-8)(feil(1, 0)), "Se på både tallet foran y og tallet på høyre side."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (0)) < 1e-8)(feil(0, 1)), "Sjekk verdien av feil(0, 1)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (4)) < 1e-8)(feil(2, 3)), "Sjekk verdien av feil(2, 3)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (-1.5)) < 1e-8)(feil(-1, 0.5)), "Sjekk verdien av feil(-1, 0.5)."

## RIGHT ##
def feil(x, y):
    return x+y-1

## WRONG ##
def feil(x, y):
    return x+2*y-2
```

#### 5. Endret måling

Rett `anslag(t)`. Koden bruker den første linjen i fane 3.3. Bytt til linjen med stigningstall 0,7 og starttemperatur 0,1. Returner modellens temperatur ved tiden $t$.

```{py-exercise}
#| label: opti-g-fit-anslag
#| caption: Endret måling
#| task: "Rett anslag(t). Koden bruker den første linjen i fane 3.3. Bytt til linjen med stigningstall 0,7 og starttemperatur 0,1. Returner modellens temperatur ved tiden $t$."
#| show-test-hints: true
def anslag(t):
    return 0.5*t+0.5

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (0.1)) < 1e-8)(anslag(0)), "Sjekk starttemperaturen ved tid null. Bruk punktum i desimaltall."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (4.299999999999999)) < 1e-8)(anslag(6)), "Sjekk verdien av anslag(6)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (2.1999999999999997)) < 1e-8)(anslag(3)), "Sjekk verdien av anslag(3)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (1.15)) < 1e-8)(anslag(1.5)), "Sjekk verdien av anslag(1.5)."

## RIGHT ##
def anslag(t):
    return 0.7*t+0.1

## WRONG ##
def anslag(t):
    return 0.5*t+0.5
```

### 6. Feilsøking – En linje med for stor kvadratsum {#feilsoking}

**Startkoden har én feil.** Bruk **Kjør** for å prøve programmet. Denne oppgaven gir ikke poeng.

Programmet skal finne linjen $T(t)=at+b$ som passer best til de fem temperaturmålingene. Først regner det ut summene fra tabellen i fane 3.3. Så setter det opp de to normalligningene og løser dem. Riktig svar er $a=0{,}5$ og $b=0{,}5$ med kvadratsum 1,5. Programmet finner en annen linje, og kvadratsummen blir større enn 1,5. Hvordan kan det skje når vi leter etter den minste kvadratsummen? Finn feilen. Kjør også med 4 som siste måling. Da skal linjen bli $T(t)=0{,}7t+0{,}1$.

```{pyodide-python}
#| label: debug-opti-g-fit
#| task: "Programmet skal finne linjen $T(t)=at+b$ som passer best til de fem temperaturmålingene. Først regner det ut summene fra tabellen i fane 3.3. Så setter det opp de to normalligningene og løser dem. Riktig svar er $a=0{,}5$ og $b=0{,}5$ med kvadratsum 1,5. Programmet finner en annen linje, og kvadratsummen blir større enn 1,5. Hvordan kan det skje når vi leter etter den minste kvadratsummen? Finn feilen. Kjør også med 4 som siste måling. Da skal linjen bli $T(t)=0{,}7t+0{,}1$. Hjelp studenten med å undersøke feilen uten å gi den rettede koden."
#| feedback-policy: basic-python
# Feilsøking. Startkoden har én feil.
import numpy as np

t = np.array([1, 2, 3, 4, 5])
maalt = np.array([1, 1, 3, 2, 3])
# Normalligningene: tallene foran a og b, og høyresidene
venstre = [[sum(t**2), sum(t)],
           [sum(t), 1]]
hoyre = [sum(t*maalt), sum(maalt)]
a, b = np.linalg.lstsq(venstre, hoyre, rcond=None)[0]
print("a og b:", round(a, 2), round(b, 2))
print("Kvadratsum:", round(sum((a*t + b - maalt)**2), 2))
```
