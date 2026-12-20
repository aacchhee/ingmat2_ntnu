I oppgave 1–3 erstatter du `pass` med egen kode. Bruk `return` for å gi tilbake svaret. I oppgave 4 og 5 endrer du startkoden. Hver oppgave kjøres for seg. I [oppgave 6](#debugging) skal du finne og rette en feil i et program.

#### 1. Inntekt fra glass

Inntekten er målfunksjonen i modellen fra fane 6.1. Fullfør `inntekt(x, y)` så den returnerer inntekten i kroner for en plan med $x$ kasser ølglass og $y$ kasser champagneglass. En kasse ølglass gir 25 kr og en kasse champagneglass 20 kr, så inntekten er $25x+20y$. Deler av en kasse er tillatt. Når `x` og `y` er tall, skal du returnere et tall. Funksjonen skal også virke når `x` og `y` er NumPy-arrayer med én verdi for hver plan. Da gir det samme regneuttrykket en NumPy-array med én inntekt per plan, slik koden i fane 6.2 regner ut grensene for alle $x$ på en gang. Du trenger ingen løkke. For eksempel skal `inntekt(45, 75)` gi 2625.

```{.py-exercise}
#| label: optimisation-linear-glass-revenue
#| caption: Inntekt fra glass
#| task: "Inntekten er målfunksjonen i modellen fra fane 6.1. Fullfør inntekt(x, y) så den returnerer inntekten i kroner for en plan med x kasser ølglass og y kasser champagneglass. En kasse ølglass gir 25 kr og en kasse champagneglass 20 kr, så inntekten er 25x + 20y. Deler av en kasse er tillatt. Når x og y er tall, skal du returnere et tall. Funksjonen skal også virke når x og y er NumPy-arrayer med én verdi for hver plan. Da gir det samme regneuttrykket en NumPy-array med én inntekt per plan, slik koden i fane 6.2 regner ut grensene for alle x på en gang. Du trenger ingen løkke. For eksempel skal inntekt(45, 75) gi 2625."
def inntekt(x, y):
    # Regn ut inntekten i kroner og returner den.
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (2625)) < 1e-8)(inntekt(45, 75)), "Inntekten er 25 kr per kasse ølglass pluss 20 kr per kasse champagneglass. `inntekt(45, 75)` skal gi 25·45 + 20·75 = 2625."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (40)) < 1e-8)(inntekt(0, 2)), "`inntekt(0, 2)` skal gi 40. To kasser champagneglass gir 2·20 kr."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (32.5)) < 1e-8)(inntekt(0.5, 1)), "`inntekt(0.5, 1)` skal gi 32.5. En halv kasse gir halv inntekt, så ikke rund av."
assert (lambda v: (isinstance(v, (list, tuple)) or getattr(v, "ndim", None) == 1) and len(v) == 4 and all(isinstance(t, __import__("numbers").Real) and not isinstance(t, bool) and abs(t - s) < 1e-8 for t, s in zip(v, (0, 2250, 2625, 2400))))(inntekt(__import__("numpy").array([0, 90, 45, 0]), __import__("numpy").array([0, 0, 75, 120]))), "Med arrayene x = [0, 90, 45, 0] og y = [0, 0, 75, 120] for hjørnene i fane 6.2 skal du få en array med fire inntekter: [0, 2250, 2625, 2400]."

## RIGHT ##
def inntekt(x, y):
    return 25*x + 20*y

## WRONG ##
def inntekt(x, y):
    return 20*x + 25*y
```
#### 2. Slakk for hvert krav

Slakken viser hvor mye som er igjen av en ressurs, som i fane 6.1. I fane 6.3 skriver vi kravene som lister: hver rad i `A` gir venstresiden i én ulikhet, og `b` gir grensene i samme rekkefølge. Raden `[20, 12]` med grensen 1800 betyr $20x+12y\le 1800$. Fullfør `slakker(A, b, x, y)` så den returnerer en liste med én slakk per rad. For rad nummer `i` er slakken `b[i] - (A[i][0]*x + A[i][1]*y)`, altså grensen minus det planen $(x, y)$ bruker. En negativ slakk betyr at planen bryter kravet. Lag en tom liste, gå gjennom radnumrene med `for i in range(len(b)):` og legg til hver slakk med `append`. For eksempel skal `slakker([[1, 1], [20, 12]], [120, 1800], 60, 60)` gi `[0, -120]`. Planen bruker alle de 120 plassene, og det mangler 120 kg plast.

```{.py-exercise}
#| label: optimisation-linear-slack-list
#| caption: Slakk for hvert krav
#| task: "Slakken viser hvor mye som er igjen av en ressurs, som i fane 6.1. I fane 6.3 skriver vi kravene som lister: hver rad i A gir venstresiden i én ulikhet, og b gir grensene i samme rekkefølge. Raden [20, 12] med grensen 1800 betyr 20x + 12y ≤ 1800. Fullfør slakker(A, b, x, y) så den returnerer en liste med én slakk per rad. For rad nummer i er slakken b[i] - (A[i][0]*x + A[i][1]*y), altså grensen minus det planen (x, y) bruker. En negativ slakk betyr at planen bryter kravet. Lag en tom liste, gå gjennom radnumrene med for i in range(len(b)): og legg til hver slakk med append. For eksempel skal slakker([[1, 1], [20, 12]], [120, 1800], 60, 60) gi [0, -120]. Planen bruker alle de 120 plassene, og det mangler 120 kg plast."
def slakker(A, b, x, y):
    # Lag en tom liste.
    # Gå gjennom radene og legg til slakken for hver rad.
    # Returner listen.
    pass

## TESTS ##
assert (lambda p: (isinstance(p, (list, tuple)) or getattr(p, "ndim", None) == 1) and len(p) == 2 and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - s) < 1e-8 for v, s in zip(p, (0, -120))))(slakker([[1, 1], [20, 12]], [120, 1800], 60, 60)), "Slakken er grensen minus det planen bruker. `slakker([[1, 1], [20, 12]], [120, 1800], 60, 60)` skal gi [0, -120]."
assert (lambda p: (isinstance(p, (list, tuple)) or getattr(p, "ndim", None) == 1) and len(p) == 3 and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - s) < 1e-8 for v, s in zip(p, (50, 720, 20))))(slakker([[1, 1], [20, 12], [1, 0]], [120, 1800, 50], 30, 40)), "Med tre rader skal listen ha tre slakker. `slakker([[1, 1], [20, 12], [1, 0]], [120, 1800, 50], 30, 40)` skal gi [50, 720, 20]."
assert (lambda p: (isinstance(p, (list, tuple)) or getattr(p, "ndim", None) == 1) and len(p) == 1 and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - s) < 1e-8 for v, s in zip(p, (3,))))(slakker([[2, 3]], [12], 1.5, 2)), "Med én rad skal listen ha én slakk. `slakker([[2, 3]], [12], 1.5, 2)` skal gi [3.0]."
assert (lambda p: (isinstance(p, (list, tuple)) or getattr(p, "ndim", None) == 1) and len(p) == 4 and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - s) < 1e-8 for v, s in zip(p, (0, -4, 54.5, -4.5))))(slakker([[1, 1], [20, 12], [1, 0], [0, 1]], [120, 1800, 100, 70], 45.5, 74.5)), "Gå gjennom alle radene før du returnerer listen. `slakker([[1, 1], [20, 12], [1, 0], [0, 1]], [120, 1800, 100, 70], 45.5, 74.5)` skal gi [0, -4, 54.5, -4.5]."

## RIGHT ##
def slakker(A, b, x, y):
    liste = []
    for i in range(len(b)):
        liste.append(b[i] - (A[i][0]*x + A[i][1]*y))
    return liste

## WRONG ##
def slakker(A, b, x, y):
    liste = []
    for i in range(len(b)):
        liste.append(A[i][0]*x + A[i][1]*y - b[i])
    return liste
```
#### 3. Den beste tillatte planen

I fane 6.1 og 6.2 sammenligner vi planer for glassfabrikken. Fullfør `beste_plan(planer)` så den returnerer den tillatte planen med høyest inntekt $25x+20y$, som et par `(x, y)`. Her er `planer` en liste med par, og minst én av planene er tillatt. En plan er tillatt når $x\ge 0$, $y\ge 0$, $x+y\le 120$ og $20x+12y\le 1800$. Grensen på 120 plasser gjelder summen av begge typene. Gå gjennom planene med `for x, y in planer:`. Sjekk om planen er tillatt, og ta vare på den beste tillatte planen så langt, slik løkken i fane 4.3 tar vare på den beste raten. Start med en beste inntekt på $-1$, som er lavere enn alle tillatte inntekter. For eksempel skal `beste_plan([(60, 60), (45, 75), (0, 120)])` gi `(45, 75)`. Planen $(60, 60)$ gir mest inntekt, men bruker 1920 kg plast.

```{.py-exercise}
#| label: optimisation-linear-best-plan
#| caption: Den beste tillatte planen
#| task: "I fane 6.1 og 6.2 sammenligner vi planer for glassfabrikken. Fullfør beste_plan(planer) så den returnerer den tillatte planen med høyest inntekt 25x + 20y, som et par (x, y). Her er planer en liste med par, og minst én av planene er tillatt. En plan er tillatt når x ≥ 0, y ≥ 0, x + y ≤ 120 og 20x + 12y ≤ 1800. Grensen på 120 plasser gjelder summen av begge typene. Gå gjennom planene med for x, y in planer:. Sjekk om planen er tillatt, og ta vare på den beste tillatte planen så langt, slik løkken i fane 4.3 tar vare på den beste raten. Start med en beste inntekt på -1, som er lavere enn alle tillatte inntekter. For eksempel skal beste_plan([(60, 60), (45, 75), (0, 120)]) gi (45, 75). Planen (60, 60) gir mest inntekt, men bruker 1920 kg plast."
def beste_plan(planer):
    # Gå gjennom planene én om gangen.
    # Sjekk om planen oppfyller alle fire kravene.
    # Ta vare på den beste tillatte planen, og returner den til slutt.
    pass

## TESTS ##
assert (lambda p: (isinstance(p, (list, tuple)) or getattr(p, "ndim", None) == 1) and len(p) == 2 and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - s) < 1e-8 for v, s in zip(p, (45, 75))))(beste_plan([(60, 60), (45, 75), (0, 120)])), "Sjekk alle fire kravene før du sammenligner inntektene. `beste_plan([(60, 60), (45, 75), (0, 120)])` skal gi `(45, 75)`, fordi `(60, 60)` bruker 1920 kg plast."
assert (lambda p: (isinstance(p, (list, tuple)) or getattr(p, "ndim", None) == 1) and len(p) == 2 and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - s) < 1e-8 for v, s in zip(p, (45, 75))))(beste_plan([(0, 0), (90, 0), (45, 75), (0, 120)])), "Sammenlign alle de tillatte planene, ikke bare den første eller den siste. `beste_plan([(0, 0), (90, 0), (45, 75), (0, 120)])` skal gi `(45, 75)`, som i tabellen over hjørnene i fane 6.2."
assert (lambda p: (isinstance(p, (list, tuple)) or getattr(p, "ndim", None) == 1) and len(p) == 2 and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - s) < 1e-8 for v, s in zip(p, (0, 120))))(beste_plan([(10, 115), (0, 120), (30, 100)])), "Grensen på 120 plasser gjelder summen x + y. `beste_plan([(10, 115), (0, 120), (30, 100)])` skal gi `(0, 120)`, fordi de to andre planene bruker 125 og 130 plasser."
assert (lambda p: (isinstance(p, (list, tuple)) or getattr(p, "ndim", None) == 1) and len(p) == 2 and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - s) < 1e-8 for v, s in zip(p, (30, 60))))(beste_plan([(60, 60), (30, 20), (-10, 130), (30, 60), (10, 115), (92, -5), (20, 40)])), "`beste_plan([(60, 60), (30, 20), (-10, 130), (30, 60), (10, 115), (92, -5), (20, 40)])` skal gi `(30, 60)`. Planene som gir mer inntekt, bryter hver sitt krav: plast, x ≥ 0, plass eller y ≥ 0."
assert (lambda p: (isinstance(p, (list, tuple)) or getattr(p, "ndim", None) == 1) and len(p) == 2 and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - s) < 1e-8 for v, s in zip(p, (80, 0))))(beste_plan([(30, 100), (10, 30), (95, -10), (80, 0), (-5, 120), (80, 20), (50, 30)])), "Kravet er y ≥ 0, så y = 0 er tillatt. `beste_plan([(30, 100), (10, 30), (95, -10), (80, 0), (-5, 120), (80, 20), (50, 30)])` skal gi `(80, 0)`. Planene som gir mer inntekt, bryter hver sitt krav: plass, y ≥ 0, x ≥ 0 eller plast."
assert (lambda p: (isinstance(p, (list, tuple)) or getattr(p, "ndim", None) == 1) and len(p) == 2 and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - s) < 1e-8 for v, s in zip(p, (0, 0))))(beste_plan([(45.5, 74.5), (0, 0), (5, 118), (-20, 140), (91, -2)])), "Også en plan med inntekt 0 kan være den beste tillatte. `beste_plan([(45.5, 74.5), (0, 0), (5, 118), (-20, 140), (91, -2)])` skal gi `(0, 0)`. Planen `(45.5, 74.5)` bruker 1804 kg plast."

## RIGHT ##
def beste_plan(planer):
    beste = None
    beste_verdi = -1
    for x, y in planer:
        if x >= 0 and y >= 0 and x + y <= 120 and 20*x + 12*y <= 1800:
            verdi = 25*x + 20*y
            if verdi > beste_verdi:
                beste_verdi = verdi
                beste = (x, y)
    return beste

## WRONG ##
def beste_plan(planer):
    beste = None
    beste_verdi = -1
    for x, y in planer:
        if x >= 0 and y >= 0 and x <= 120 and y <= 120 and 20*x + 12*y <= 1800:
            verdi = 25*x + 20*y
            if verdi > beste_verdi:
                beste_verdi = verdi
                beste = (x, y)
    return beste
```
#### 4. Beste plan på et gitter

Figuren i fane 6.2 viser den høyeste tillatte verdien av $y$ for hver $x$. Programmet `beste_paa_gitter(n)` bruker dette til å lete etter den beste planen på et gitter, og returnerer planen som et par `(x, y)`. Her er `n` et heltall, minst 2. Programmet lager `n` verdier av $x$ fra 0 til 90 med `np.linspace`, velger størst mulig $y$ for hver $x$ og regner ut inntekten $25x+20y$ for alle planene på en gang. Så finner det plassen til den største inntekten med `np.argmax`. Den virker som `np.argmin` i fane 1.2, men gir plassen til den største verdien. Nå bruker programmet bare plassgrensen $120-x$. Derfor gir `beste_paa_gitter(91)` planen `(90, 30)`, som bruker 2160 kg plast. Endre linjen som lager `y`, så `y` blir den laveste av de to grensene $120-x$ og $(1800-20x)/12$ for hver $x$. Bruk `np.minimum`, som i fane 6.2. Deler av en kasse er tillatt, så ikke rund av. Da skal `beste_paa_gitter(91)` gi `(45, 75)`.

```{.py-exercise}
#| label: optimisation-linear-grid-plan
#| caption: Beste plan på et gitter
#| task: "Figuren i fane 6.2 viser den høyeste tillatte verdien av y for hver x. Programmet beste_paa_gitter(n) bruker dette til å lete etter den beste planen på et gitter, og returnerer planen som et par (x, y). Her er n et heltall, minst 2. Programmet lager n verdier av x fra 0 til 90 med np.linspace, velger størst mulig y for hver x og regner ut inntekten 25x + 20y for alle planene på en gang. Så finner det plassen til den største inntekten med np.argmax. Den virker som np.argmin i fane 1.2, men gir plassen til den største verdien. Nå bruker programmet bare plassgrensen 120 - x. Derfor gir beste_paa_gitter(91) planen (90, 30), som bruker 2160 kg plast. Endre linjen som lager y, så y blir den laveste av de to grensene 120 - x og (1800 - 20x)/12 for hver x. Bruk np.minimum, som i fane 6.2. Deler av en kasse er tillatt, så ikke rund av. Da skal beste_paa_gitter(91) gi (45, 75)."
import numpy as np

def beste_paa_gitter(n):
    # n verdier av x fra 0 til 90
    x = np.linspace(0, 90, n)
    # Størst mulig y for hver x
    y = 120 - x
    # Inntekten for hver plan og plassen til den største
    inntekter = 25*x + 20*y
    i = np.argmax(inntekter)
    return x[i], y[i]

## TESTS ##
assert (lambda p: (isinstance(p, (list, tuple)) or getattr(p, "ndim", None) == 1) and len(p) == 2 and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - s) < 1e-8 for v, s in zip(p, (45, 75))))(beste_paa_gitter(91)), "For hver x må y være den laveste av plassgrensen 120 − x og plastgrensen (1800 − 20x)/12, som i fane 6.2. `beste_paa_gitter(91)` skal gi `(45, 75)`."
assert (lambda p: (isinstance(p, (list, tuple)) or getattr(p, "ndim", None) == 1) and len(p) == 2 and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - s) < 1e-8 for v, s in zip(p, (30, 90))))(beste_paa_gitter(4)), "Gitteret er x = 0, 30, 60, 90. `beste_paa_gitter(4)` skal gi `(30, 90)`. Ved x = 30 er plassgrensen 90 lavere enn plastgrensen 100."
assert (lambda p: (isinstance(p, (list, tuple)) or getattr(p, "ndim", None) == 1) and len(p) == 2 and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - s) < 1e-8 for v, s in zip(p, (40, 80))))(beste_paa_gitter(10)), "Gitteret er x = 0, 10, ..., 90, så x = 45 er ikke med. `beste_paa_gitter(10)` skal gi `(40, 80)`."
assert (lambda p: (isinstance(p, (list, tuple)) or getattr(p, "ndim", None) == 1) and len(p) == 2 and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - s) < 1e-8 for v, s in zip(p, (0, 120))))(beste_paa_gitter(2)), "Gitteret er bare x = 0 og x = 90. `beste_paa_gitter(2)` skal gi `(0, 120)`. Ved x = 90 er all plasten brukt opp, så da blir y = 0."
assert all((lambda p: (isinstance(p, (list, tuple)) or getattr(p, "ndim", None) == 1) and len(p) == 2 and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - s) < 1e-8 for v, s in zip(p, fasit)))(beste_paa_gitter(n)) for n, fasit in ((101, (45, 75)), (40, (570/13, 990/13)))), "Ikke rund av grensene, for deler av en kasse er tillatt. `beste_paa_gitter(101)` skal gi `(45, 75)`, og `beste_paa_gitter(40)` skal gi omtrent `(43.85, 76.15)`."

## RIGHT ##
import numpy as np

def beste_paa_gitter(n):
    x = np.linspace(0, 90, n)
    y = np.minimum(120 - x, (1800 - 20*x)/12)
    inntekter = 25*x + 20*y
    i = np.argmax(inntekter)
    return x[i], y[i]

## WRONG ##
import numpy as np

def beste_paa_gitter(n):
    x = np.linspace(0, 90, n)
    y = np.maximum(120 - x, (1800 - 20*x)/12)
    inntekter = 25*x + 20*y
    i = np.argmax(inntekter)
    return x[i], y[i]
```
#### 5. Størst inntekt med linprog

Programmet skal løse modellen fra fane 6.1 med `linprog`, som i fane 6.3. En kasse ølglass gir `a` kr og en kasse champagneglass `b` kr. Fabrikken har 120 plasser og `plast` kg plast. Tallene `a`, `b` og `plast` er positive. `planlegg(a, b, plast)` skal returnere tre tall `(x, y, inntekt)`: planen som gir størst inntekt $ax+by$, og denne inntekten i kr. Nå gir `planlegg(25, 20, 1800)` svaret `(0, 0, 0)`. Grunnen er at `linprog` alltid minimerer, så programmet finner planen med minst inntekt. For å få størst mulig $ax+by$ ber vi om minst mulig $-ax-by$, som i fane 6.3. Endre programmet så det gjør dette. Sørg også for at inntekten som returneres, er positiv. Da skal `planlegg(25, 20, 1800)` gi `(45, 75, 2625)`.

```{.py-exercise}
#| label: optimisation-linear-linprog-plan
#| caption: Størst inntekt med linprog
#| task: "Programmet skal løse modellen fra fane 6.1 med linprog, som i fane 6.3. En kasse ølglass gir a kr og en kasse champagneglass b kr. Fabrikken har 120 plasser og plast kg plast. Tallene a, b og plast er positive. planlegg(a, b, plast) skal returnere tre tall (x, y, inntekt): planen som gir størst inntekt ax + by, og denne inntekten i kr. Nå gir planlegg(25, 20, 1800) svaret (0, 0, 0). Grunnen er at linprog alltid minimerer, så programmet finner planen med minst inntekt. For å få størst mulig ax + by ber vi om minst mulig -ax - by, som i fane 6.3. Endre programmet så det gjør dette. Sørg også for at inntekten som returneres, er positiv. Da skal planlegg(25, 20, 1800) gi (45, 75, 2625)."
from scipy.optimize import linprog

def planlegg(a, b, plast):
    svar = linprog([a, b],
                   A_ub=[[1, 1], [20, 12]],
                   b_ub=[120, plast],
                   bounds=(0, None), method="highs-ipm")
    x, y = svar.x
    return x, y, svar.fun

## TESTS ##
assert (lambda p: (isinstance(p, (list, tuple)) or getattr(p, "ndim", None) == 1) and len(p) == 3 and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - s) < 1e-6 for v, s in zip(p, (45, 75, 2625))))(planlegg(25, 20, 1800)), "linprog minimerer. Be om minst mulig −ax − by, og husk at svar.fun da blir minus inntekten. `planlegg(25, 20, 1800)` skal gi `(45, 75, 2625)`."
assert all((lambda p: (isinstance(p, (list, tuple)) or getattr(p, "ndim", None) == 1) and len(p) == 3 and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - s) < 1e-6 for v, s in zip(p, fasit)))(planlegg(25, 20, plast)) for plast, fasit in ((1808, (46, 74, 2630)), (2500, (120, 0, 3000)))), "Med mer plast endrer planen seg, som i fane 6.3. `planlegg(25, 20, 1808)` skal gi `(46, 74, 2630)`, og `planlegg(25, 20, 2500)` skal gi `(120, 0, 3000)`."
assert (lambda p: (isinstance(p, (list, tuple)) or getattr(p, "ndim", None) == 1) and len(p) == 3 and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - s) < 1e-6 for v, s in zip(p, (90, 0, 2700))))(planlegg(30, 10, 1800)), "Bruk prisene a og b, ikke 25 og 20. `planlegg(30, 10, 1800)` skal gi `(90, 0, 2700)`."
assert (lambda p: (isinstance(p, (list, tuple)) or getattr(p, "ndim", None) == 1) and len(p) == 3 and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - s) < 1e-6 for v, s in zip(p, (70, 50, 2960))))(planlegg(28, 20, 2000)), "Både prisene og plastmengden kan endres. `planlegg(28, 20, 2000)` skal gi `(70, 50, 2960)`."

## RIGHT ##
from scipy.optimize import linprog

def planlegg(a, b, plast):
    svar = linprog([-a, -b],
                   A_ub=[[1, 1], [20, 12]],
                   b_ub=[120, plast],
                   bounds=(0, None), method="highs-ipm")
    x, y = svar.x
    return x, y, -svar.fun

## WRONG ##
from scipy.optimize import linprog

def planlegg(a, b, plast):
    svar = linprog([-a, -b],
                   A_ub=[[1, 1], [20, 12]],
                   b_ub=[120, plast],
                   bounds=(0, None), method="highs-ipm")
    x, y = svar.x
    return x, y, svar.fun
```
### 6. Feilsøking – En plan som bruker for mye plast {#debugging}

**Startkoden har én feil.** Bruk **Kjør** for å prøve programmet. Denne oppgaven gir ikke poeng.

Programmet skal løse modellen for glassfabrikken fra fane 6.1 med `linprog`. Den beste planen er 45 kasser ølglass og 75 kasser champagneglass. Den gir 2625 kr og bruker opp både plassene og plasten. Programmet foreslår en plan med høyere inntekt, men den siste linjen i utskriften viser at det mangler plast. Finn ut hvorfor løseren godtar denne planen. Kjør også med 1808 kg plast. Da skal inntekten øke med 5 kr.

```{.pyodide-python}
#| label: optimisation-linear-debug
#| task: "Programmet skal løse modellen for glassfabrikken fra fane 6.1 med linprog. Den beste planen er 45 kasser ølglass og 75 kasser champagneglass. Den gir 2625 kr og bruker opp både plassene og plasten. Programmet foreslår en plan med høyere inntekt, men den siste linjen i utskriften viser at det mangler plast. Finn ut hvorfor løseren godtar denne planen. Kjør også med 1808 kg plast. Da skal inntekten øke med 5 kr. Hjelp studenten med å undersøke feilen uten å gi den rettede koden."
#| feedback-policy: basic-python
# Feilsøking. Startkoden har én feil.
from scipy.optimize import linprog

plast_kg = 1800
losning = linprog([-25, -20],
                  A_ub=[[1, 20], [1, 12]],
                  b_ub=[120, plast_kg],
                  bounds=(0, None), method="highs-ipm")

if losning.success:
    x, y = losning.x
    print("Kasser med ølglass og champagneglass", round(x), round(y))
    print("Største inntekt i kr", round(-losning.fun))
    print("Ledige plasser", round(120 - (x + y)))
    print("Plast igjen i kg", round(plast_kg - (20*x + 12*y)))
else:
    print(losning.message)
```
