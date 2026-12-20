### Deriverte og gradient

**Bruk vanlig Python uten SymPy.** Finn først uttrykket du trenger. Skriv så beregningen i Python. Hver oppgave er uavhengig av de andre. **Sjekk** tester svaret ditt med flere verdier. Bruk `return` for å gi svaret tilbake.

**Oppgave 1–3 · Fyll ut funksjonen**

Behold linjen som begynner med `def`. Bytt ut `pass` med din egen kode. Behold innrykket på fire mellomrom.

#### 1. Den partiellderiverte med hensyn på x

Den partiellderiverte $\frac{\partial f}{\partial x}$ er stigningen til flaten i $x$-retningen (fane 2.2). La $f(x,y)=x^2+3xy$. Finn $\frac{\partial f}{\partial x}$ for hånd. Deriver hvert ledd med hensyn på $x$ og behandle $y$ som en konstant, slik som i eksempel 1 og 2 i fane 2.2. Fullfør så `fx(x, y)` slik at den returnerer verdien av $\frac{\partial f}{\partial x}$ i punktet $(x,y)$ som et tall. For eksempel skal `fx(3, 2)` gi 12.

```{.py-exercise}
#| label: felles-partials-partial-in-x
#| caption: Den partiellderiverte med hensyn på x
#| task: Bruk vanlig Python uten SymPy. Den partiellderiverte ∂f/∂x er stigningen til flaten i x-retningen (fane 2.2). La f(x,y)=x^2+3xy. Finn ∂f/∂x for hånd. Deriver hvert ledd med hensyn på x og behandle y som en konstant, slik som i eksempel 1 og 2 i fane 2.2. Fullfør så fx(x, y) slik at den returnerer verdien av ∂f/∂x i punktet (x,y) som et tall. For eksempel skal fx(3, 2) gi 12.
def fx(x, y):
    # Finn ∂f/∂x for hånd. Behandle y som en konstant.
    # Returner verdien av ∂f/∂x i punktet (x, y).
    pass

## TESTS ##
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (12)) < 1e-8)(fx(3, 2)), "Behandle y som en konstant. Leddet 3xy er da en konstant ganger x. `fx(3, 2)` skal gi 12."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (-3)) < 1e-8)(fx(0, -1)), "`fx(0, -1)` skal gi -3. Leddet 3xy gir et bidrag også når x = 0."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (-8)) < 1e-8)(fx(-1, -2)), "`fx(-1, -2)` skal gi -8."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (4)) < 1e-8)(fx(0.5, 1)), "`fx(0.5, 1)` skal gi 4."
assert all((lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - 2*x) < 1e-8)(fx(x, 0)) for x in (-2, 0.25)), "På x-aksen er y = 0. Der skal `fx(-2, 0)` gi -4 og `fx(0.25, 0)` gi 0.5."

## RIGHT ##
def fx(x, y):
    return 2*x + 3*y

## WRONG ##
def fx(x, y):
    return 2*x
```
#### 2. Gradienten i et punkt

Gradienten samler de to partiellderiverte i en vektor, $\nabla f=\left(\frac{\partial f}{\partial x},\frac{\partial f}{\partial y}\right)$ (fane 2.3). La $f(x,y)=x^2+2y^2$. Finn de to partiellderiverte for hånd, på samme måte som i oppgave 1. Fullfør så `gradient(x, y)` slik at den returnerer gradienten i punktet $(x,y)$ som et par `(a, b)`. Her er `a` verdien av $\frac{\partial f}{\partial x}$ og `b` verdien av $\frac{\partial f}{\partial y}$. For eksempel skal `gradient(1, 2)` gi `(2, 8)`.

```{.py-exercise}
#| label: felles-partials-point-gradient
#| caption: Gradienten i et punkt
#| task: Bruk vanlig Python uten SymPy. Gradienten samler de to partiellderiverte i en vektor, ∇f=(∂f/∂x, ∂f/∂y) (fane 2.3). La f(x,y)=x^2+2y^2. Finn de to partiellderiverte for hånd, på samme måte som i oppgave 1. Fullfør så gradient(x, y) slik at den returnerer gradienten i punktet (x,y) som et par (a, b). Her er a verdien av ∂f/∂x og b verdien av ∂f/∂y. For eksempel skal gradient(1, 2) gi (2, 8).
def gradient(x, y):
    # Regn ut ∂f/∂x og ∂f/∂y i punktet (x, y).
    # Returner de to tallene som et par, med ∂f/∂x først.
    pass

## TESTS ##
assert (lambda resultat: (isinstance(resultat, (tuple, list)) or getattr(resultat, "shape", None) == (2,)) and len(resultat) == 2 and all(isinstance(x, __import__("numbers").Real) and not isinstance(x, bool) and abs(x-y) < 1e-8 for x, y in zip(resultat, (2, 8))))(gradient(1, 2)), "Det første tallet er ∂f/∂x og det andre er ∂f/∂y. Husk faktoren 2 foran y² når du deriverer med hensyn på y. `gradient(1, 2)` skal gi (2, 8)."
assert (lambda resultat: (isinstance(resultat, (tuple, list)) or getattr(resultat, "shape", None) == (2,)) and len(resultat) == 2 and all(isinstance(x, __import__("numbers").Real) and not isinstance(x, bool) and abs(x-y) < 1e-8 for x, y in zip(resultat, (6, 4))))(gradient(3, 1)), "`gradient(3, 1)` skal gi (6, 4). Sjekk at ∂f/∂x kommer først."
assert (lambda resultat: (isinstance(resultat, (tuple, list)) or getattr(resultat, "shape", None) == (2,)) and len(resultat) == 2 and all(isinstance(x, __import__("numbers").Real) and not isinstance(x, bool) and abs(x-y) < 1e-8 for x, y in zip(resultat, (0, -4))))(gradient(0, -1)), "`gradient(0, -1)` skal gi (0, -4). På y-aksen er ∂f/∂x lik null."
assert (lambda resultat: (isinstance(resultat, (tuple, list)) or getattr(resultat, "shape", None) == (2,)) and len(resultat) == 2 and all(isinstance(x, __import__("numbers").Real) and not isinstance(x, bool) and abs(x-y) < 1e-8 for x, y in zip(resultat, (-4, 0))))(gradient(-2, 0)), "`gradient(-2, 0)` skal gi (-4, 0). På x-aksen er ∂f/∂y lik null."
assert (lambda resultat: (isinstance(resultat, (tuple, list)) or getattr(resultat, "shape", None) == (2,)) and len(resultat) == 2 and all(isinstance(x, __import__("numbers").Real) and not isinstance(x, bool) and abs(x-y) < 1e-8 for x, y in zip(resultat, (0.5, 0.5))))(gradient(0.25, 0.125)), "`gradient(0.25, 0.125)` skal gi (0.5, 0.5)."

## RIGHT ##
def gradient(x, y):
    return (2*x, 4*y)

## WRONG ##
def gradient(x, y):
    return (2*x, 2*y)
```
#### 3. Stigningen i mange retninger

Vi vil regne ut stigningen i mange retninger fra samme punkt på én gang. I fane 2.1 så vi at stigningen avhenger av hvilken vei vi går. Retningen med vinkel $v$ fra positiv $x$-akse, mot klokka, er enhetsvektoren $(\cos v,\sin v)$. Hvis gradienten i punktet er `(gx, gy)`, er stigningen i denne retningen skalarproduktet $gx\cdot\cos v+gy\cdot\sin v$ (fane 2.3).

Fullfør `stigninger(gx, gy, v)`. Her er `gx` og `gy` tall, og `v` er en NumPy-array med vinkler i radianer. Returner en NumPy-array med én stigning for hver vinkel i `v`. Bruk `np.cos` og `np.sin`. De virker på hele arrayen på én gang, som i kodevinduene i fane 2.1. For eksempel skal `stigninger(3, 4, np.linspace(0, np.pi/2, 2))` gi en array med tallene 3 og 4. Vinkelen 0 er $x$-retningen og vinkelen $\pi/2$ er $y$-retningen, så der får du de to partiellderiverte.

```{.py-exercise}
#| label: felles-partials-directional-slopes
#| caption: Stigningen i mange retninger
#| task: Bruk Python og NumPy uten SymPy. Vi vil regne ut stigningen i mange retninger fra samme punkt på én gang. I fane 2.1 så vi at stigningen avhenger av hvilken vei vi går. Retningen med vinkel v fra positiv x-akse, mot klokka, er enhetsvektoren (cos v, sin v). Hvis gradienten i punktet er (gx, gy), er stigningen i denne retningen skalarproduktet gx*cos(v) + gy*sin(v) (fane 2.3). Fullfør stigninger(gx, gy, v). Her er gx og gy tall, og v er en NumPy-array med vinkler i radianer. Returner en NumPy-array med én stigning for hver vinkel i v. Bruk np.cos og np.sin. De virker på hele arrayen på én gang, som i kodevinduene i fane 2.1. For eksempel skal stigninger(3, 4, np.linspace(0, np.pi/2, 2)) gi en array med tallene 3 og 4. Vinkelen 0 er x-retningen og vinkelen pi/2 er y-retningen, så der får du de to partiellderiverte.
import numpy as np

def stigninger(gx, gy, v):
    # Regn ut cos v og sin v for alle vinklene i v.
    # Ta skalarproduktet med gradienten (gx, gy).
    # Returner arrayen med stigninger.
    pass

## TESTS ##
assert (lambda np: (lambda resultat: np.ndim(resultat) == 1 and len(resultat) == 2 and np.allclose(np.asarray(resultat, dtype=float), [3, 4], rtol=0, atol=1e-8))(stigninger(3, 4, np.linspace(0, np.pi/2, 2))))(__import__("numpy")), "Vinkelen 0 er x-retningen og vinkelen π/2 er y-retningen. Der er stigningen gx og gy. `stigninger(3, 4, np.linspace(0, np.pi/2, 2))` skal gi en array med 3 og 4."
assert (lambda np: (lambda resultat: np.ndim(resultat) == 1 and len(resultat) == 5)(stigninger(1, -2, np.linspace(0, 2*np.pi, 5))))(__import__("numpy")), "Returner én stigning for hver vinkel i v. Med fem vinkler skal svaret være en array med fem tall."
assert (lambda np: (lambda resultat: np.ndim(resultat) == 1 and len(resultat) == 5 and np.allclose(np.asarray(resultat, dtype=float), [1, -2, -1, 2, 1], rtol=0, atol=1e-8))(stigninger(1, -2, np.linspace(0, 2*np.pi, 5))))(__import__("numpy")), "Med gradienten (1, -2) og vinklene 0, π/2, π, 3π/2 og 2π skal du få 1, -2, -1, 2 og 1. Når du snur deg 180°, skifter stigningen fortegn."
assert (lambda np: (lambda resultat: np.ndim(resultat) == 1 and len(resultat) == 2 and np.allclose(np.asarray(resultat, dtype=float), [0.88278, -0.88278], rtol=0, atol=1e-5))(stigninger(-np.cos(2), 2*np.cos(2), np.linspace(-np.pi/4, 3*np.pi/4, 2))))(__import__("numpy")), "I fane 2.1 fant vi stigningen 0,8828 for sin(xy) i punktet (2, -1) i retningen -45°. Der er gradienten (-cos 2, 2 cos 2). Med vinklene -π/4 og 3π/4 skal svaret være omtrent `[0.8828, -0.8828]`."

## RIGHT ##
import numpy as np

def stigninger(gx, gy, v):
    nx = np.cos(v)
    ny = np.sin(v)
    return gx*nx + gy*ny

## WRONG ##
import numpy as np

def stigninger(gx, gy, v):
    return gx*np.sin(v) + gy*np.cos(v)
```
**Oppgave 4–5 · Endre startkoden**

#### 4. Deriver én gang til

I fane 2.5 finner vi den andrederiverte $\frac{\partial^2 f}{\partial x^2}$ ved å derivere $\frac{\partial f}{\partial x}$ én gang til med hensyn på $x$. Her er $f(x,y)=x^3+xy$. Da er $\frac{\partial f}{\partial x}=3x^2+y$.

Startkoden finner en tilnærmet verdi for $\frac{\partial f}{\partial x}$ med samme metode som kodevinduet i fane 2.1. Den regner ut $f$ i $x+h$ (`hoyre`) og i $x-h$ (`venstre`), der $h=0{,}001$ er et lite steg. Så regner den ut `hoyre - venstre` og deler på $2h$. Verdien av $y$ holdes fast. Nå gir `derivert(3, 1)` omtrent 28, som er $3\cdot 3^2+1$.

Endre `derivert(x, y)` slik at den returnerer $\frac{\partial^2 f}{\partial x^2}$ i punktet $(x,y)$ som et tall. Bytt ut uttrykket for $f$ med uttrykket for $\frac{\partial f}{\partial x}$ i linjene `hoyre` og `venstre`. Da deriverer programmet $\frac{\partial f}{\partial x}$ én gang til. Etter endringen skal `derivert(3, 1)` gi 18. Behold `y` som argument, selv om svaret ikke avhenger av $y$.

```{.py-exercise}
#| label: felles-partials-second-derivative
#| caption: Deriver én gang til
#| task: Bruk vanlig Python uten SymPy. I fane 2.5 finner vi den andrederiverte ∂²f/∂x² ved å derivere ∂f/∂x én gang til med hensyn på x. Her er f(x,y)=x^3+xy. Da er ∂f/∂x=3x^2+y. Startkoden finner en tilnærmet verdi for ∂f/∂x med samme metode som kodevinduet i fane 2.1. Den regner ut f i x+h (hoyre) og i x-h (venstre), der h=0,001 er et lite steg. Så regner den ut hoyre - venstre og deler på 2h. Verdien av y holdes fast. Nå gir derivert(3, 1) omtrent 28, som er 3*3^2+1. Endre derivert(x, y) slik at den returnerer ∂²f/∂x² i punktet (x,y) som et tall. Bytt ut uttrykket for f med uttrykket for ∂f/∂x i linjene hoyre og venstre. Da deriverer programmet ∂f/∂x én gang til. Etter endringen skal derivert(3, 1) gi 18. Behold y som argument, selv om svaret ikke avhenger av y.
def derivert(x, y):
    h = 0.001
    # f(x, y) = x**3 + x*y i x + h og i x - h
    hoyre = (x + h)**3 + (x + h)*y
    venstre = (x - h)**3 + (x - h)*y
    # Differansen delt på 2h gir omtrent ∂f/∂x, som i fane 2.1
    return (hoyre - venstre)/(2*h)

## TESTS ##
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (18)) < 1e-6)(derivert(3, 1)), "Sett inn ∂f/∂x = 3x² + y i stedet for f i linjene hoyre og venstre. `derivert(3, 1)` skal gi 18, men startkoden gir omtrent 28."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (-6)) < 1e-6)(derivert(-1, 3)), "`derivert(-1, 3)` skal gi -6."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (0)) < 1e-6)(derivert(0, 5)), "`derivert(0, 5)` skal gi 0. Leddet y i ∂f/∂x er en konstant når y holdes fast, så det blir borte når du deriverer med hensyn på x."
assert all((lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - 6) < 1e-6)(derivert(1, y)) for y in (-7, 0, 7)), "Her avhenger ∂²f/∂x² ikke av y. `derivert(1, -7)`, `derivert(1, 0)` og `derivert(1, 7)` skal alle gi 6."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (3)) < 1e-6)(derivert(0.5, -2)), "`derivert(0.5, -2)` skal gi 3."

## RIGHT ##
def derivert(x, y):
    h = 0.001
    # ∂f/∂x = 3x^2 + y i x + h og i x - h
    hoyre = 3*(x + h)**2 + y
    venstre = 3*(x - h)**2 + y
    # Differansen delt på 2h gir omtrent ∂²f/∂x²
    return (hoyre - venstre)/(2*h)

## WRONG ##
def derivert(x, y):
    h = 0.001
    hoyre = 3*(x + h)**2 + (x + h)*y
    venstre = 3*(x - h)**2 + (x - h)*y
    return (hoyre - venstre)/(2*h)
```
#### 5. Stigningen i den bratteste retningen

Hvor bratt er det i den retningen der terrenget stiger mest? Vi står i punktet $(x,y)$ på flaten $f(x,y)=x^2y$ fra eksempel 1 i fane 2.3. Startkoden prøver retningene $(\cos v,\sin v)$ for 361 vinkler $v$ fra $0$ til $2\pi$, med én grad mellom hver. I hver retning regner den ut høyden et lite steg $h$ foran punktet (`foran`) og et lite steg $h$ bak punktet (`bak`). Stigningen er (`foran` − `bak`) delt på $2h$, som i fane 2.1. Til slutt returnerer den den største stigningen med `.max()`.

Feilen er at startkoden bare flytter $x$. Når vi går et steg $h$ i retningen $(\cos v,\sin v)$, kommer vi til punktet $(x+h\cos v,\ y+h\sin v)$. Et steg bakover går til punktet $(x-h\cos v,\ y-h\sin v)$. I koden er $\cos v$ og $\sin v$ lagret i arrayene `nx` og `ny`. Endre linjene `foran` og `bak` slik at begge koordinatene flyttes.

Nå gir `bratteste(2, 1)` omtrent 4. Det er bare stigningen i $x$-retningen. Etter rettingen skal `bratteste(2, 1)` gi et tall som er omtrent 5,657. Det er lengden av gradienten $(4,4)$. I fane 2.3 ser du hvorfor den største stigningen er lengden av gradienten.

```{.py-exercise}
#| label: felles-partials-steepest-slope
#| caption: Stigningen i den bratteste retningen
#| task: Bruk Python og NumPy uten SymPy. Hvor bratt er det i den retningen der terrenget stiger mest? Vi står i punktet (x,y) på flaten f(x,y)=x^2*y fra eksempel 1 i fane 2.3. Startkoden prøver retningene (cos v, sin v) for 361 vinkler v fra 0 til 2pi, med én grad mellom hver. I hver retning regner den ut høyden et lite steg h foran punktet (foran) og et lite steg h bak punktet (bak). Stigningen er (foran - bak) delt på 2h, som i fane 2.1. Til slutt returnerer den den største stigningen med .max(). Feilen er at startkoden bare flytter x. Når vi går et steg h i retningen (cos v, sin v), kommer vi til punktet (x + h*cos v, y + h*sin v). Et steg bakover går til punktet (x - h*cos v, y - h*sin v). I koden er cos v og sin v lagret i arrayene nx og ny. Endre linjene foran og bak slik at begge koordinatene flyttes. Nå gir bratteste(2, 1) omtrent 4. Det er bare stigningen i x-retningen. Etter rettingen skal bratteste(2, 1) gi et tall som er omtrent 5,657. Det er lengden av gradienten (4,4). I fane 2.3 ser du hvorfor den største stigningen er lengden av gradienten.
import numpy as np

def bratteste(x, y):
    h = 0.001
    # 361 vinkler fra 0 til 2*pi, én grad mellom hver
    v = np.linspace(0, 2*np.pi, 361)
    nx = np.cos(v)
    ny = np.sin(v)
    # Høyden f(x, y) = x**2*y litt foran og litt bak punktet i hver retning
    foran = (x + h*nx)**2*y
    bak = (x - h*nx)**2*y
    # Stigningen i hver retning og den største av dem
    stigning = (foran - bak)/(2*h)
    return stigning.max()

## TESTS ##
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - 32**0.5) < 1e-3)(bratteste(2, 1)), "Når du går i retningen (cos v, sin v), skal både x og y flyttes. `bratteste(2, 1)` skal gi ett tall, omtrent 5.657, som er lengden av gradienten (4, 4)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - 1) < 1e-3)(bratteste(1, 0)), "`bratteste(1, 0)` skal gi omtrent 1. Her er gradienten (0, 1), så det er brattest i y-retningen."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - 17**0.5) < 1e-3)(bratteste(-1, 2)), "`bratteste(-1, 2)` skal gi omtrent 4.123, som er lengden av gradienten (-4, 1)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - 20**0.5) < 1e-3)(bratteste(2, -0.5)), "`bratteste(2, -0.5)` skal gi omtrent 4.472, som er lengden av gradienten (-2, 4)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - 117**0.5) < 1e-3)(bratteste(-3, 1)), "`bratteste(-3, 1)` skal gi omtrent 10.817, som er lengden av gradienten (-6, 9)."

## RIGHT ##
import numpy as np

def bratteste(x, y):
    h = 0.001
    v = np.linspace(0, 2*np.pi, 361)
    nx = np.cos(v)
    ny = np.sin(v)
    foran = (x + h*nx)**2*(y + h*ny)
    bak = (x - h*nx)**2*(y - h*ny)
    stigning = (foran - bak)/(2*h)
    return stigning.max()

## WRONG ##
import numpy as np

def bratteste(x, y):
    h = 0.001
    v = np.linspace(0, 2*np.pi, 361)
    nx = np.cos(v)
    ny = np.sin(v)
    foran = (x + h*nx)**2*(y + h*ny)
    bak = (x - h*nx)**2*(y + h*ny)
    stigning = (foran - bak)/(2*h)
    return stigning.max()
```