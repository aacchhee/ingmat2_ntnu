### Deriverte og gradient

Vi går fra stigning langs én akse til stigning i mange retninger. Finn først uttrykket du trenger på papir. Skriv så beregningen i Python **uten SymPy**. Hver oppgave er uavhengig av de andre. **Sjekk** tester svaret ditt med flere verdier. Bruk `return` for å gi svaret tilbake.

**Oppgave 1–3 · Fyll ut funksjonen**

Behold linjen som begynner med `def`. Bytt ut `pass` med din egen kode. Behold innrykket på fire mellomrom.

#### 1. Den partiellderiverte med hensyn på x

La $f(x,y)=x^2+3xy$. Hvor bratt er flaten i positiv $x$-retning i et vilkårlig punkt $(x,y)$?

Finn [den partiellderiverte](#constant-factor) $f_x$ for hånd. Hold $y$ fast når du deriverer. Fullfør `fx(x, y)` slik at funksjonen returnerer verdien av $f_x(x,y)$ som ett tall. Prøv for eksempel `fx(3, 2)`.

```{.py-exercise}
#| label: felles-partials-partial-in-x
#| caption: Den partiellderiverte med hensyn på x
#| task: Bruk vanlig Python uten SymPy. La f(x,y)=x^2+3xy. Finn den partiellderiverte med hensyn på x for hånd. Hold y fast. Fullfør fx(x, y) slik at den returnerer verdien av den partiellderiverte i punktet (x,y) som ett tall.
def fx(x, y):
    # Finn ∂f/∂x for hånd. Behandle y som en konstant.
    # Returner verdien av ∂f/∂x i punktet (x, y).
    pass

## TESTS ##
check(fx(3, 2), 12, 'Behandle y som en konstant. Leddet 3xy er da en konstant ganger x.')
check(fx(0, -1), -3, 'Leddet 3xy gir et bidrag også når x = 0.')
check(fx(-1, -2), -8)
check(fx(0.5, 0.25), 1.75)
all((check(fx(x, 0), 2 * x, 'På x-aksen er y = 0. Der skal `fx(-2, 0)` gi -4 og `fx(0.25, 0)` gi 0.5.') for x in (-2, 0.25)))

## RIGHT ##
def fx(x, y):
    return 2*x + 3*y

## WRONG ##
def fx(x, y):
    return 2*x
```

#### 2. Gradienten i et punkt

For å undersøke flere retninger trenger vi begge de partiellderiverte. La nå $f(x,y)=x^2+2y^2$. Finn [gradienten](#gradient-at-point) $\nabla f=(f_x,f_y)$ for hånd.

Fullfør `gradient(x, y)` slik at funksjonen returnerer de to verdiene i punktet $(x,y)$ som et par `(a, b)`. La `a` være $f_x(x,y)$ og `b` være $f_y(x,y)$. Prøv for eksempel `gradient(1, 2)`.

```{.py-exercise}
#| label: felles-partials-point-gradient
#| caption: Gradienten i et punkt
#| task: Bruk vanlig Python uten SymPy. La f(x,y)=x^2+2y^2. Finn gradienten for hånd. Fullfør gradient(x, y) slik at den returnerer et par (a, b) med verdien av den partiellderiverte med hensyn på x først og den med hensyn på y sist, begge i punktet (x,y).
def gradient(x, y):
    # Regn ut ∂f/∂x og ∂f/∂y i punktet (x, y).
    # Returner de to tallene som et par, med ∂f/∂x først.
    pass

## TESTS ##
check(gradient(1, 2), (2, 8), 'Det første tallet er ∂f/∂x og det andre er ∂f/∂y. Husk faktoren 2 foran y² når du deriverer med hensyn på y.')
check(gradient(3, 1), (6, 4), 'Sjekk at ∂f/∂x kommer først.')
check(gradient(0, -1), (0, -4), 'På y-aksen er ∂f/∂x lik null.')
check(gradient(-2, 0), (-4, 0), 'På x-aksen er ∂f/∂y lik null.')
check(gradient(0.25, 0.125), (0.5, 0.5))

## RIGHT ##
def gradient(x, y):
    return (2*x, 4*y)

## WRONG ##
def gradient(x, y):
    return (2*x, 2*y)
```

#### 3. Stigningen i mange retninger

Nå får du oppgitt gradienten $(g_x,g_y)$ i ett punkt. Vi vil finne [stigningen](#directional-derivative) i mange retninger fra dette punktet. En vinkel $v$ målt mot klokka fra positiv $x$-akse gir enhetsvektoren $(\cos v,\sin v)$. Finn stigningen ved å ta skalarproduktet av gradienten og enhetsvektoren.

Fullfør `stigninger(gx, gy, v)`. Her er `gx` og `gy` tall, og `v` er en endimensjonal NumPy-array med vinkler i radianer. Returner en NumPy-array med én stigning per vinkel i samme rekkefølge. Bruk `np.cos` og `np.sin`. De virker på hele arrayen på én gang.

Prøv `stigninger(3, 4, np.linspace(0, np.pi/2, 2))`. Hvordan kan du kontrollere svaret ved å se på retningene langs aksene?

```{.py-exercise}
#| label: felles-partials-directional-slopes
#| caption: Stigningen i mange retninger
#| task: Bruk NumPy uten SymPy. Gradienten i et punkt er (gx, gy). Hver vinkel v i radianer måles mot klokka fra positiv x-akse og gir enhetsvektoren (cos v, sin v). Fullfør stigninger(gx, gy, v). Bruk np.cos, np.sin og skalarproduktet av gradienten og enhetsvektoren. Argumentene gx og gy er tall. Argumentet v er en endimensjonal NumPy-array. Returner en NumPy-array med én stigning per vinkel i samme rekkefølge.
import numpy as np

def stigninger(gx, gy, v):
    # Regn ut cos v og sin v for alle vinklene i v.
    # Ta skalarproduktet med gradienten (gx, gy).
    # Returner arrayen med stigninger.
    pass

## TESTS ##
all(check(np.asarray(stigninger(3, 4, np.linspace(0, np.pi / 2, 2)), dtype=float), [3, 4], 'Vinkelen 0 er x-retningen og vinkelen π/2 er y-retningen. Der er stigningen gx og gy. `stigninger(3, 4, np.linspace(0, np.pi/2, 2))` skal gi en array med 3 og 4.') for np in [__import__('numpy')])
all(check(isinstance(a, np.ndarray) and a.shape == (5,), True, 'Returner en endimensjonal NumPy-array med én stigning for hver av de fem vinklene.') for np in [__import__('numpy')] for a in [stigninger(1, -2, np.linspace(0, 2 * np.pi, 5))])
all(check(np.asarray(stigninger(1, -2, np.linspace(0, 2 * np.pi, 5)), dtype=float), [1, -2, -1, 2, 1], 'Med gradienten (1, -2) og vinklene 0, π/2, π, 3π/2 og 2π skal du få 1, -2, -1, 2 og 1. Når du snur deg 180°, skifter stigningen fortegn.') for np in [__import__('numpy')])
all(check(np.asarray(stigninger(-np.cos(2), 2 * np.cos(2), np.linspace(-np.pi / 4, 3 * np.pi / 4, 2)), dtype=float), [0.88278, -0.88278], 'I fane 2.2 deriverte vi sin(xy). I punktet (2, -1) er gradienten (-cos 2, 2 cos 2). Med vinklene -π/4 og 3π/4 skal svaret være omtrent `[0.8828, -0.8828]`.', tol=1e-05) for np in [__import__('numpy')])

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

Hvordan endrer stigningen seg i $x$-retningen? La $f(x,y)=x^3+xy$. Da er $f_x(x,y)=3x^2+y$. Vi vil anslå [den andrederiverte](#changing-slope) $f_{xx}$ ved å måle hvordan $f_x$ endrer seg.

Startkoden anslår $f_x$ fra [to verdier av $f$](#slope-measurements). Den holder $y$ fast og bruker et steg $h=0{,}001$. For å anslå $f_{xx}$ kan vi bruke samme metode på $f_x$,

$$
f_{xx}(x,y)\approx \frac{f_x(x+h,y)-f_x(x-h,y)}{2h}.
$$

Endre `hoyre` og `venstre` i `derivert(x, y)` slik at funksjonen returnerer dette anslaget som ett tall. Behold begge argumentene. Kontroller svaret for `derivert(3, 1)` ved å derivere for hånd.

```{.py-exercise}
#| label: felles-partials-second-derivative
#| caption: Deriver én gang til
#| task: Bruk vanlig Python uten SymPy. La f(x,y)=x^3+xy, slik at f_x(x,y)=3x^2+y. Startkoden anslår f_x fra to verdier av f. Endre hoyre og venstre i derivert(x, y) slik at den anslår f_xx fra to verdier av f_x med steget h=0,001. Hold y fast og returner differansen delt på 2h som ett tall. Behold begge argumentene. Kontroller resultatet for (3,1) for hånd.
def derivert(x, y):
    h = 0.001
    # f(x, y) = x**3 + x*y i x + h og i x - h
    hoyre = (x + h)**3 + (x + h)*y
    venstre = (x - h)**3 + (x - h)*y
    # Differansen delt på 2h gir omtrent ∂f/∂x, som i fane 2.2
    return (hoyre - venstre)/(2*h)

## TESTS ##
check(derivert(3, 1), 18, 'Sett inn ∂f/∂x = 3x² + y i stedet for f i linjene hoyre og venstre.', tol=1e-06 / 18)
check(derivert(-1, 3), -6, tol=1e-06 / 6)
check(derivert(0, 5), 0, 'Leddet y i ∂f/∂x er en konstant når y holdes fast, så det blir borte når du deriverer med hensyn på x.', tol=1e-06)
all((check(derivert(1, y), 6, 'Her avhenger ∂²f/∂x² ikke av y. `derivert(1, -7)`, `derivert(1, 0)` og `derivert(1, 7)` skal alle gi 6.', tol=1e-06 / 6) for y in (-7, 0, 7)))
check(derivert(0.5, -2), 3, tol=1e-06 / 3)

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

Kan vi bruke to målinger per retning til å finne den største stigningen? På flaten $f(x,y)=x^2y$ prøver vi vinkler fra $0$ til $2\pi$ med én grad mellom hver. I hver retning anslår vi stigningen fra to høyder. Til slutt velger `.max()` det største anslaget.

For vinkelen $v$ er retningen $(\cos v,\sin v)$, lagret som `nx` og `ny` i koden. Et steg $h$ fram og et steg $h$ tilbake fra $(x,y)$ gir punktene

$$
(x+h\cos v,\ y+h\sin v),\qquad (x-h\cos v,\ y-h\sin v).
$$

Startkoden flytter bare $x$. Endre `foran` og `bak` i `bratteste(x, y)` slik at begge koordinatene flyttes. Sammenlign `bratteste(2, 1)` med [lengden av gradienten](#gradient-field) i $(2,1)$. Hvorfor kan anslaget bli litt for lite i punkter der den bratteste retningen ligger mellom to av vinklene?

```{.py-exercise}
#| label: felles-partials-steepest-slope
#| caption: Stigningen i den bratteste retningen
#| task: Bruk NumPy uten SymPy. Finn den største stigningen på flaten f(x,y)=x^2*y i punktet (x,y). Startkoden prøver vinkler fra 0 til 2pi med én grad mellom hver og bruker høydene et lite steg foran og bak punktet. Retningen (cos v, sin v) er lagret i nx og ny. Startkoden flytter bare x. Endre foran og bak i bratteste(x, y) slik at begge koordinatene flyttes. Returner det største anslaget og sammenlign bratteste(2, 1) med lengden av gradienten i (2,1).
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
    # Anslå stigningen i hver retning og finn det største anslaget
    stigning = (foran - bak)/(2*h)
    return stigning.max()

## TESTS ##
check(bratteste(2, 1), 32 ** 0.5, 'Når du går i retningen (cos v, sin v), skal både x og y flyttes. `bratteste(2, 1)` skal gi ett tall, omtrent 5.657, som er lengden av gradienten (4, 4).', tol=0.001 / 32 ** 0.5)
check(bratteste(1, 0), 1, 'Her er gradienten (0, 1), så det er brattest i y-retningen.', tol=0.001)
check(bratteste(-1, 2), 17 ** 0.5, '`bratteste(-1, 2)` skal gi omtrent 4.123, som er lengden av gradienten (-4, 1).', tol=0.001 / 17 ** 0.5)
check(bratteste(2, -0.5), 20 ** 0.5, '`bratteste(2, -0.5)` skal gi omtrent 4.472, som er lengden av gradienten (-2, 4).', tol=0.001 / 20 ** 0.5)
check(bratteste(-3, 1), 117 ** 0.5, '`bratteste(-3, 1)` gir omtrent 10,8165 med én grad mellom vinklene. Den nøyaktige største stigningen er lengden av gradienten (−6, 9), omtrent 10,8167.', tol=0.001 / 117 ** 0.5)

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

### Feilsøking uten poeng

Når vi sammenligner retninger, må stigningen gjelde samme avstand på kartet. I et punkt er gradienten $(3,4)$. En landmåler tegner først pilen $(3,4)$ og deretter pilen $(6,8)$. Begge peker samme vei. Når vi ber om stigningen per meter, skal programmet derfor gi samme svar begge ganger. Nå får vi `1.0` og `0.5`. Finn feilen, rett den og sjekk svaret mot lengden av gradienten.

```{.pyodide-python}
#| label: felles-partials-debug
#| task: "I et punkt er gradienten (3,4). Programmet skal regne ut stigningen per meter. Pilene (3,4) og (6,8) peker samme vei, men vi får 1.0 og 0.5. Finn feilen, rett den og sjekk svaret mot lengden av gradienten. Hjelp studenten med å undersøke feilen uten å gi den rettede koden."
#| feedback-policy: python-debugging
# Feilsøking. Programmet gir ulik stigning for to piler i samme retning.
def stigning_per_meter(vx, vy):
    lengde = vx**2 + vy**2
    nx, ny = vx/lengde, vy/lengde
    return 3*nx + 4*ny

print(stigning_per_meter(3, 4))
print(stigning_per_meter(6, 8))
```
