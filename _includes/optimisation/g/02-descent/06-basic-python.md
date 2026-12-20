I oppgave 1–3 erstatter du `pass` med din egen kode. Bruk `return` for å gi svaret tilbake. I oppgave 4 og 5 endrer du startkoden. Hver oppgave kjøres for seg. I [oppgave 6](#feilsoking) skal du finne og rette en feil i et program.

#### 1. Ett steg i én variabel

Du står ved `x` og kjenner den deriverte `g`. Fullfør `steg(x, g, alfa)` slik at den returnerer den nye posisjonen etter ett steg med gradientmetoden og skrittfaktoren `alfa`.

```{py-exercise}
#| label: opti-g-descent-ett-steg
#| caption: Ett steg i én variabel
#| task: Fullfør steg(x, g, alfa). Den deriverte i x er g. Returner den nye posisjonen etter ett steg med gradientmetoden og skrittfaktoren alfa.
#| show-test-hints: true
def steg(x, g, alfa):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (4)) < 1e-8)(steg(5, 2, 0.5)), "En positiv derivert betyr at vi skal mot venstre."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (2.5)) < 1e-8)(steg(1, -6, 0.25)), "Når den deriverte er negativ, øker x."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (-3)) < 1e-8)(steg(-3, 0, 1)), "Uten helning beholder vi utgangspunktet."

## RIGHT ##
def steg(x, g, alfa):
    return x - alfa*g

## WRONG ##
def steg(x, g, alfa):
    return x + alfa*g
```

#### 2. Er gradienten liten?

Fullfør `stopp(gx, gy, tol)`. Returner `True` når lengden av gradienten er strengt mindre enn den positive toleransen, ellers `False`. Du kan bruke `tall**0.5` for å finne en kvadratrot.

```{py-exercise}
#| label: opti-g-descent-liten
#| caption: Er gradienten liten?
#| task: Fullfør stopp(gx, gy, tol). Returner True hvis lengden av gradienten er strengt mindre enn tol, ellers False. Bruk gjerne tall**0.5 for kvadratrot.
#| show-test-hints: true
def stopp(gx, gy, tol):
    pass

## TESTS ##
assert (lambda v: (isinstance(v, bool) or (getattr(v, "ndim", None) == 0 and getattr(v.dtype, "kind", None) == "b" and not hasattr(v, "__len__"))) and bool(v) is True)(stopp(3, 4, 6)), "Gradienten (3, 4) har lengde 5."
assert (lambda v: (isinstance(v, bool) or (getattr(v, "ndim", None) == 0 and getattr(v.dtype, "kind", None) == "b" and not hasattr(v, "__len__"))) and bool(v) is False)(stopp(3, 4, 5)), "Ved likhet har vi ennå ikke kommet under grensen."
assert (lambda v: (isinstance(v, bool) or (getattr(v, "ndim", None) == 0 and getattr(v.dtype, "kind", None) == "b" and not hasattr(v, "__len__"))) and bool(v) is False)(stopp(-4, -4, 5)), "To små komponenter kan til sammen gi en for stor lengde."
assert (lambda v: (isinstance(v, bool) or (getattr(v, "ndim", None) == 0 and getattr(v.dtype, "kind", None) == "b" and not hasattr(v, "__len__"))) and bool(v) is True)(stopp(0, 0, 0.01)), "Nullgradienten har lengde null."

## RIGHT ##
def stopp(gx, gy, tol):
    return (gx**2 + gy**2)**0.5 < tol

## WRONG ##
def stopp(gx, gy, tol):
    return gx < tol and gy < tol
```

#### 3. Hvilken skrittfaktor prøver vi nå?

Fullfør `lengde(alfa, gammel, ny)`. Behold skrittfaktoren `alfa` hvis den nye funksjonsverdien er lavere enn den gamle. Ellers skal du returnere halvparten av `alfa`.

```{py-exercise}
#| label: opti-g-descent-ny-lengde
#| caption: Hvilken skrittfaktor prøver vi nå?
#| task: Fullfør lengde(alfa, gammel, ny). Returner skrittfaktoren alfa hvis ny er mindre enn gammel. Ellers skal du returnere halve alfa.
#| show-test-hints: true
def lengde(alfa, gammel, ny):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (0.25)) < 1e-8)(lengde(0.5, 10, 12)), "Når verdien stiger, må neste forsøk være kortere."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (0.25)) < 1e-8)(lengde(0.25, 8, 7)), "Når verdien synker, kan vi bruke hele steget."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (0.5)) < 1e-8)(lengde(1, 4, 4)), "Uendret verdi teller ikke som nedgang."

## RIGHT ##
def lengde(alfa, gammel, ny):
    if ny < gammel:
        return alfa
    return alfa / 2

## WRONG ##
def lengde(alfa, gammel, ny):
    return alfa / 2
```

#### 4. Newton i én variabel

Startkoden tar et gradientsteg med skrittfaktor 1. Endre `newton(x, forste, andre)` til å ta ett Newton-steg. `forste` og `andre` er første- og andrederivert i `x`. Du kan anta at `andre` er ulik null.

```{py-exercise}
#| label: opti-g-descent-newton-steg
#| caption: Newton i én variabel
#| task: Endre newton(x, forste, andre) slik at den returnerer den nye posisjonen etter ett Newton-steg. forste og andre er første- og andrederivert i x. andre er ulik null.
#| show-test-hints: true
def newton(x, forste, andre):
    return x - forste

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (2)) < 1e-8)(newton(4, 6, 3)), "Krumningen bestemmer hvor stor flyttingen blir."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (-4)) < 1e-8)(newton(-2, -6, -3)), "Behold fortegnet også når den andrederiverte er negativ."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (2)) < 1e-8)(newton(-2, -8, 2)), "Trekk fra forholdet mellom de to deriverte."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (3)) < 1e-8)(newton(3, 0, 4)), "Når den førstederiverte er null, blir flyttingen null."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (4/7)) < 1e-8)(newton(1, 6, 14)), "Flyttingen kan være en brøkdel av en enhet."

## RIGHT ##
def newton(x, forste, andre):
    return x - forste / andre

## WRONG ##
def newton(x, forste, andre):
    return x - forste * andre
```

#### 5. En dal som er brattere langs den andre aksen

Startkoden gir gradienten til $(x-2)^2+(y+1)^2+5$. Endre `gradient(x, y)` slik at den returnerer gradienten til $(x-2)^2+3(y+1)^2+5$ som et par.

```{py-exercise}
#| label: opti-g-descent-gradient
#| caption: En dal som er brattere langs den andre aksen
#| task: Endre gradient(x, y) slik at den returnerer gradienten til (x-2)**2 + 3*(y+1)**2 + 5 som et par. Legg den deriverte med hensyn på x først.
#| show-test-hints: true
def gradient(x, y):
    return (2*(x-2), 2*(y+1))

## TESTS ##
assert (lambda p: (isinstance(p, (list, tuple)) or getattr(p, "ndim", None) == 1) and len(p) == 2 and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) for v in p) and tuple(p) == (0, 6))(gradient(2, 0)), "Husk faktoren 3 foran det andre kvadratet."
assert (lambda p: (isinstance(p, (list, tuple)) or getattr(p, "ndim", None) == 1) and len(p) == 2 and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) for v in p) and tuple(p) == (2, 0))(gradient(3, -1)), "Bare leddet med y har fått en ny vekt."
assert (lambda p: (isinstance(p, (list, tuple)) or getattr(p, "ndim", None) == 1) and len(p) == 2 and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) for v in p) and tuple(p) == (-6, -12))(gradient(-1, -3)), "Gang hele parentesen y + 1 med den nye faktoren."

## RIGHT ##
def gradient(x, y):
    return (2*(x-2), 6*(y+1))

## WRONG ##
def gradient(x, y):
    return (6*(x-2), 2*(y+1))
```

### 6. Feilsøking – Nede i dalen uten å stoppe {#feilsoking}

**Startkoden har én feil.** Bruk **Kjør** for å prøve programmet. Denne oppgaven gir ikke poeng.

Programmet bruker gradientmetoden på skålen $f(x,y)=(x-2)^2+(y+1)^2+5$. Start, skrittfaktor og toleranse er de samme som i fane 2.2. Programmet skal derfor stoppe etter 10 steg. Nå går det helt til grensen på 30 steg, selv om punktet kommer nær bunnen $(2,-1)$ lenge før. Finn ut hvorfor det ikke stopper tidligere, og rett feilen. Kjør også med `tol = 0.001`. Hvor mange steg venter du da?

```{pyodide-python}
#| label: debug-opti-g-descent
#| task: "Programmet bruker gradientmetoden på skålen $f(x,y)=(x-2)^2+(y+1)^2+5$. Start, skrittfaktor og toleranse er de samme som i fane 2.2. Programmet skal derfor stoppe etter 10 steg. Nå går det helt til grensen på 30 steg, selv om punktet kommer nær bunnen $(2,-1)$ lenge før. Finn ut hvorfor det ikke stopper tidligere, og rett feilen. Kjør også med `tol = 0.001`. Hvor mange steg venter du da? Hjelp studenten med å undersøke feilen uten å gi den rettede koden."
#| feedback-policy: basic-python
# Feilsøking. Startkoden har én feil.
from math import sqrt

def hoyde(x, y):
    return (x-2)**2 + (y+1)**2 + 5

x, y = 3, 2
alfa = 0.25
tol = 0.01
maks_steg = 30
for k in range(maks_steg + 1):
    gx, gy = 2*x - 4, 2*y + 2
    gradientlengde = sqrt(gx**2 + gy**2)
    if hoyde(x, y) < tol:
        print("Stopper etter", k, "steg")
        break
    if k == maks_steg:
        print("Nådde grensen på", maks_steg, "steg")
        break
    x = x - alfa*gx
    y = y - alfa*gy

print("Punkt", x, y, "  Høyde", hoyde(x, y))
print("Gradientlengde", gradientlengde)
```
