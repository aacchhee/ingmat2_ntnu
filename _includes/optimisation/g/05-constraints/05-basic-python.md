I oppgave 1–3 skriver du selv det som skal stå i stedet for `pass`. Bruk `return` for å gi tilbake et tall. I oppgave 4 og 5 endrer du koden som står der. Hver oppgave kjøres for seg. I [oppgave 6](#debugging) skal du finne og rette en feil i et program.

#### 1. Et punkt på veien

`vei(x)` skal finne $y$-koordinaten til punktet på veien fra fane 5.1 når vi velger $x$. Veien følger linjen $x+y=2$, så kravet bestemmer $y$. Løs kravet for $y$, som i fane 5.1, og returner $y$. Når `x` er et tall, blir svaret et tall. For eksempel skal `vei(0.5)` gi 1,5. Når `x` er en NumPy-array med flere $x$-verdier, skal svaret bli en array med én $y$-verdi for hver $x$. Det skjer av seg selv når du returnerer en formel i `x`, uten `if` og løkker.

```{.py-exercise}
#| label: optimisation-constraints-road-point
#| caption: Et punkt på veien
#| task: "vei(x) skal finne $y$-koordinaten til punktet på veien fra fane 5.1 når vi velger $x$. Veien følger linjen $x+y=2$, så kravet bestemmer $y$. Løs kravet for $y$, som i fane 5.1, og returner $y$. Når x er et tall, blir svaret et tall. For eksempel skal vei(0.5) gi 1,5. Når x er en NumPy-array med flere $x$-verdier, skal svaret bli en array med én $y$-verdi for hver $x$. Det skjer av seg selv når du returnerer en formel i x, uten if og løkker."
def vei(x):
    # Returner y-verdien som gjør at x + y blir 2.
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (1.5)) < 1e-8)(vei(0.5)), "Punktet skal ligge på veien, så x + y skal bli 2. vei(0.5) skal gi 1,5."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (4)) < 1e-8)(vei(-2)), "Når x er negativ, blir y større enn 2. vei(-2) skal gi 4."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (-1)) < 1e-8)(vei(3)), "Til høyre for x = 2 ligger veien under x-aksen. vei(3) skal gi −1."
assert (lambda v: getattr(v, "shape", None) == (3,) and all(abs(a - b) < 1e-8 for a, b in zip(v, (2, 1, -1))))(vei(__import__("numpy").array([0, 1, 3]))), "Med x-verdiene 0, 1 og 3 i en NumPy-array skal du få en array med y-verdiene 2, 1 og −1."

## RIGHT ##
def vei(x):
    return 2 - x

## WRONG ##
def vei(x):
    return x - 2
```
#### 2. Søk langs veien

`veisok(a, b, n)` skal finne punktet på veien $x+y=2$ som ligger nærmest hytta i origo, med et gittersøk som i fane 1.3. Langs veien er $y=2-x$ bestemt av $x$, som i fane 5.1. Derfor trenger vi bare et gitter for $x$. Returner punktet som et par `(x, y)`. Lag `n` verdier av $x$ fra `a` til `b` med `np.linspace`, og regn ut $y=2-x$ for alle på én gang, som i oppgave 1. Regn så ut kvadratet av avstanden til hytta, $x^2+y^2$, for alle punktene. Finn plassen til den minste verdien med `np.argmin`, som i fane 1.2, og returner $x$ og $y$ på denne plassen. For eksempel gir `veisok(0, 2, 5)` $x$-verdiene 0; 0,5; 1; 1,5 og 2. Kvadratene av avstandene blir 4; 2,5; 2; 2,5 og 4, så svaret er $(1,1)$. Her er $a<b$, og $n$ er et helt tall minst 2.

```{.py-exercise}
#| label: optimisation-constraints-road-search
#| caption: Søk langs veien
#| task: "veisok(a, b, n) skal finne punktet på veien $x+y=2$ som ligger nærmest hytta i origo, med et gittersøk som i fane 1.3. Langs veien er $y=2-x$ bestemt av $x$, som i fane 5.1. Derfor trenger vi bare et gitter for $x$. Returner punktet som et par (x, y). Lag n verdier av $x$ fra a til b med np.linspace, og regn ut $y=2-x$ for alle på én gang, som i oppgave 1. Regn så ut kvadratet av avstanden til hytta, $x^2+y^2$, for alle punktene. Finn plassen til den minste verdien med np.argmin, som i fane 1.2, og returner $x$ og $y$ på denne plassen. For eksempel gir veisok(0, 2, 5) $x$-verdiene 0; 0,5; 1; 1,5 og 2. Kvadratene av avstandene blir 4; 2,5; 2; 2,5 og 4, så svaret er $(1,1)$. Her er $a<b$, og $n$ er et helt tall minst 2."
import numpy as np

def veisok(a, b, n):
    # Lag x-verdiene og de tilhørende y-verdiene på veien.
    # Regn ut kvadrert avstand til hytta for alle punktene.
    # Finn plassen til den minste avstanden og returner punktet der.
    pass

## TESTS ##
assert (lambda r: (isinstance(r, (tuple, list)) or getattr(r, "shape", None) == (2,)) and len(r) == 2 and all(isinstance(a, __import__("numbers").Real) and not isinstance(a, bool) and abs(a - b) < 1e-8 for a, b in zip(r, (1, 1))))(veisok(0, 2, 5)), "Med x = 0; 0,5; 1; 1,5; 2 ligger (1, 1) nærmest hytta, som i fane 5.1. Returner punktet som et par (x, y), ikke selve avstanden."
assert (lambda r: (isinstance(r, (tuple, list)) or getattr(r, "shape", None) == (2,)) and len(r) == 2 and all(isinstance(a, __import__("numbers").Real) and not isinstance(a, bool) and abs(a - b) < 1e-8 for a, b in zip(r, (2, 0))))(veisok(2, 4, 3)), "Hele gitteret ligger til høyre for x = 1, så det første punktet er nærmest. veisok(2, 4, 3) skal gi (2, 0)."
assert (lambda r: (isinstance(r, (tuple, list)) or getattr(r, "shape", None) == (2,)) and len(r) == 2 and all(isinstance(a, __import__("numbers").Real) and not isinstance(a, bool) and abs(a - b) < 1e-8 for a, b in zip(r, (1.2, 0.8))))(veisok(-0.6, 2.4, 6)), "veisok(-0.6, 2.4, 6) skal gi punktet med x = 1,2 og y = 0,8. Avstanden avhenger av både x og y."
assert (lambda r: (isinstance(r, (tuple, list)) or getattr(r, "shape", None) == (2,)) and len(r) == 2 and all(isinstance(a, __import__("numbers").Real) and not isinstance(a, bool) and abs(a - b) < 1e-8 for a, b in zip(r, (0.9, 1.1))))(veisok(0, 0.9, 4)), "Hele gitteret ligger til venstre for x = 1, så det siste punktet er nærmest. veisok(0, 0.9, 4) skal gi punktet med x = 0,9 og y = 1,1."

## RIGHT ##
import numpy as np

def veisok(a, b, n):
    x = np.linspace(a, b, n)
    y = 2 - x
    kvadrat = x**2 + y**2
    i = np.argmin(kvadrat)
    return x[i], y[i]

## WRONG ##
import numpy as np

def veisok(a, b, n):
    x = np.linspace(a, b, n)
    y = 2 - x
    kvadrat = x**2 + y**2
    return np.min(kvadrat)
```
#### 3. Lagranges betingelser på sirkelen

`lagrange_avvik(x, y, lam)` skal regne ut avvikene i Lagranges betingelser $\nabla f=\lambda\nabla g$ og $g=0$, slik programmet i fane 5.2 gjør for veien. Vi bruker sirkelproblemet fra fane 5.3, med $f(x,y)=(x-1)^2+(y-2)^2$ og $g(x,y)=x^2+y^2-1$. Gradientene er $\nabla f=(2(x-1),\,2(y-2))$ og $\nabla g=(2x,\,2y)$. Bruk dem slik de står her, uten å dele på 2. Returner en NumPy-array med tre tall: de to komponentene av $\nabla f-\lambda\nabla g$ og verdien av $g$. Her står `lam` for $\lambda$. I et kandidatpunkt er alle tre tallene null. Lag gradientene med `np.array`. Da kan du regne ut $\nabla f-\lambda\nabla g$ på én linje, som med vektorer. For eksempel skal `lagrange_avvik(0, 1, 0)` gi `[-2, -2, 0]`.

```{.py-exercise}
#| label: optimisation-constraints-lagrange-residuals
#| caption: Lagranges betingelser på sirkelen
#| task: "lagrange_avvik(x, y, lam) skal regne ut avvikene i Lagranges betingelser $\\nabla f=\\lambda\\nabla g$ og $g=0$, slik programmet i fane 5.2 gjør for veien. Vi bruker sirkelproblemet fra fane 5.3, med $f(x,y)=(x-1)^2+(y-2)^2$ og $g(x,y)=x^2+y^2-1$. Gradientene er $\\nabla f=(2(x-1),\\,2(y-2))$ og $\\nabla g=(2x,\\,2y)$. Bruk dem slik de står her, uten å dele på 2. Returner en NumPy-array med tre tall: de to komponentene av $\\nabla f-\\lambda\\nabla g$ og verdien av $g$. Her står lam for $\\lambda$. I et kandidatpunkt er alle tre tallene null. Lag gradientene med np.array. Da kan du regne ut $\\nabla f-\\lambda\\nabla g$ på én linje, som med vektorer. For eksempel skal lagrange_avvik(0, 1, 0) gi [-2, -2, 0]."
import numpy as np

def lagrange_avvik(x, y, lam):
    # Lag gradienten til f og gradienten til g som NumPy-arrays.
    # Regn ut gradienten til f minus lam ganger gradienten til g.
    # Returner de to komponentene og verdien av g i én array.
    pass

## TESTS ##
assert (lambda r: (isinstance(r, (tuple, list)) or getattr(r, "shape", None) == (3,)) and len(r) == 3 and all(isinstance(a, __import__("numbers").Real) and not isinstance(a, bool) and abs(a - b) < 1e-8 for a, b in zip(r, (-2, -2, 0))))(lagrange_avvik(0, 1, 0)), "Med lam = 0 er de to første tallene bare gradienten til f, og (0, 1) ligger på sirkelen. lagrange_avvik(0, 1, 0) skal gi [−2, −2, 0]."
assert all((lambda r: (isinstance(r, (tuple, list)) or getattr(r, "shape", None) == (3,)) and len(r) == 3 and all(isinstance(a, __import__("numbers").Real) and not isinstance(a, bool) and abs(a) < 1e-8 for a in r))(lagrange_avvik(x, y, lam)) for x, y, lam in [(5**-0.5, 2*5**-0.5, 1 - 5**0.5), (-5**-0.5, -2*5**-0.5, 1 + 5**0.5)]), "I de to kandidatene fra fane 5.3 skal alle tre tallene være null. I punktet (1, 2)/√5 er lam = 1 − √5. Har du riktig fortegn foran lam?"
assert (lambda r: (isinstance(r, (tuple, list)) or getattr(r, "shape", None) == (3,)) and len(r) == 3 and all(isinstance(a, __import__("numbers").Real) and not isinstance(a, bool) and abs(a - b) < 1e-8 for a, b in zip(r, (-2, -2, 3))))(lagrange_avvik(0, 2, 0.5)), "lagrange_avvik(0, 2, 0.5) skal gi [−2, −2, 3]. Gang lam med hele gradienten til g, (2x, 2y). Punktet ligger utenfor sirkelen, så g er ikke null her."
assert (lambda r: (isinstance(r, (tuple, list)) or getattr(r, "shape", None) == (3,)) and len(r) == 3 and all(isinstance(a, __import__("numbers").Real) and not isinstance(a, bool) and abs(a - b) < 1e-8 for a, b in zip(r, (6, 8, 12))))(lagrange_avvik(2, 3, -1)), "lagrange_avvik(2, 3, -1) skal gi [6, 8, 12]. Det siste tallet er g(2, 3) = 4 + 9 − 1."

## RIGHT ##
import numpy as np

def lagrange_avvik(x, y, lam):
    grad_f = np.array([2*(x-1), 2*(y-2)])
    grad_g = np.array([2*x, 2*y])
    rest = grad_f - lam*grad_g
    return np.array([rest[0], rest[1], x**2 + y**2 - 1])

## WRONG ##
import numpy as np

def lagrange_avvik(x, y, lam):
    grad_f = np.array([2*(x-1), 2*(y-2)])
    grad_g = np.array([2*x, 2*y])
    rest = grad_f + lam*grad_g
    return np.array([rest[0], rest[1], x**2 + y**2 - 1])
```
#### 4. Lagranges ligninger som et system

`naermest_vei(p, q, c)` skal finne punktet på veien $x+y=c$ som ligger nærmest en hytte i punktet $(p,q)$, med Lagranges metode fra fane 5.2. Returner punktet som et par `(x, y)`. Med $f(x,y)=(x-p)^2+(y-q)^2$ og $g(x,y)=x+y-c$ gir $\nabla f=\lambda\nabla g$ og $g=0$ tre ligninger: $2(x-p)=\lambda$, $2(y-q)=\lambda$ og $x+y=c$. Programmet skriver ligningene som en tabell `A` med én rad per ligning og høyresidene i listen `b`, som i fane 3.2. Hver rad har tallene foran $x$, $y$ og $\lambda$. Ligningene har en eksakt løsning, så `np.linalg.lstsq` finner den. Nå regner programmet som om hytta lå i origo. For eksempel gir `naermest_vei(1, 2, 2)` nå punktet $(1,1)$, men svaret skal være punktet med $x=0{,}5$ og $y=1{,}5$. Rett høyresidene i `b`. Gang først ut parentesene og flytt alle ledd uten $x$, $y$ og $\lambda$ over på høyre side.

```{.py-exercise}
#| label: optimisation-constraints-lagrange-system
#| caption: Lagranges ligninger som et system
#| task: "naermest_vei(p, q, c) skal finne punktet på veien $x+y=c$ som ligger nærmest en hytte i punktet $(p,q)$, med Lagranges metode fra fane 5.2. Returner punktet som et par (x, y). Med $f(x,y)=(x-p)^2+(y-q)^2$ og $g(x,y)=x+y-c$ gir $\\nabla f=\\lambda\\nabla g$ og $g=0$ tre ligninger: $2(x-p)=\\lambda$, $2(y-q)=\\lambda$ og $x+y=c$. Programmet skriver ligningene som en tabell A med én rad per ligning og høyresidene i listen b, som i fane 3.2. Hver rad har tallene foran $x$, $y$ og $\\lambda$. Ligningene har en eksakt løsning, så np.linalg.lstsq finner den. Nå regner programmet som om hytta lå i origo. For eksempel gir naermest_vei(1, 2, 2) nå punktet $(1,1)$, men svaret skal være punktet med $x=0{,}5$ og $y=1{,}5$. Rett høyresidene i b. Gang først ut parentesene og flytt alle ledd uten $x$, $y$ og $\\lambda$ over på høyre side."
import numpy as np

def naermest_vei(p, q, c):
    # Ukjente: x, y og lam. Én rad per ligning.
    A = [[2, 0, -1],
         [0, 2, -1],
         [1, 1, 0]]
    b = [0, 0, c]
    x, y, lam = np.linalg.lstsq(A, b, rcond=None)[0]
    return x, y

## TESTS ##
assert (lambda r: (isinstance(r, (tuple, list)) or getattr(r, "shape", None) == (2,)) and len(r) == 2 and all(isinstance(a, __import__("numbers").Real) and not isinstance(a, bool) and abs(a - b) < 1e-8 for a, b in zip(r, (0.5, 1.5))))(naermest_vei(1, 2, 2)), "Med hytta i (1, 2) og veien x + y = 2 skal du få punktet med x = 0,5 og y = 1,5. Hvor havner p og q når du ganger ut 2(x − p) og 2(y − q)?"
assert all((lambda r: (isinstance(r, (tuple, list)) or getattr(r, "shape", None) == (2,)) and len(r) == 2 and all(isinstance(a, __import__("numbers").Real) and not isinstance(a, bool) and abs(a - b) < 1e-8 for a, b in zip(r, svar)))(naermest_vei(p, q, c)) for p, q, c, svar in [(0, 0, 2, (1, 1)), (3, 3, 4, (2, 2))]), "Med hytta i origo skal du fortsatt få (1, 1), som i fane 5.2. naermest_vei(3, 3, 4) skal gi (2, 2)."
assert (lambda r: (isinstance(r, (tuple, list)) or getattr(r, "shape", None) == (2,)) and len(r) == 2 and all(isinstance(a, __import__("numbers").Real) and not isinstance(a, bool) and abs(a - b) < 1e-8 for a, b in zip(r, (2, 0))))(naermest_vei(2, 0, 2)), "Hytta i (2, 0) står på veien x + y = 2. Da er hytta selv det nærmeste punktet, så naermest_vei(2, 0, 2) skal gi (2, 0)."
assert (lambda r: (isinstance(r, (tuple, list)) or getattr(r, "shape", None) == (2,)) and len(r) == 2 and all(isinstance(a, __import__("numbers").Real) and not isinstance(a, bool) and abs(a - b) < 1e-8 for a, b in zip(r, (-1, 2))))(naermest_vei(0, 3, 1)), "naermest_vei(0, 3, 1) skal gi (−1, 2). Sjekk at høyresidene bruker både p, q og c."

## RIGHT ##
import numpy as np

def naermest_vei(p, q, c):
    A = [[2, 0, -1],
         [0, 2, -1],
         [1, 1, 0]]
    b = [2*p, 2*q, c]
    x, y, lam = np.linalg.lstsq(A, b, rcond=None)[0]
    return x, y

## WRONG ##
import numpy as np

def naermest_vei(p, q, c):
    A = [[2, 0, -1],
         [0, 2, -1],
         [1, 1, 0]]
    b = [p, q, c]
    x, y, lam = np.linalg.lstsq(A, b, rcond=None)[0]
    return x, y
```
#### 5. Aktive og brutte krav

`kravstatus(x, y)` skal fortelle hvordan punktet $(x,y)$ forholder seg til de tre kravene fra fane 5.4: $x\leq0$, $y\geq0$ og $x^2+y^2\leq1$. Programmet regner først ut **slakken** til hvert krav. Slakken er den siden av kravet som skal være størst, minus den siden som skal være minst. For de tre kravene blir den $-x$, $y$ og $1-x^2-y^2$. Slakken er positiv når kravet er oppfylt med margin, null når kravet er oppfylt med likhet, og negativ når kravet er brutt. Da kaller vi kravet **inaktivt**, **aktivt** eller **brutt**. Python regner med avrunding, og løseren i fane 5.4 bruker en toleranse. Derfor regner vi slakken `s` som null når `abs(s) < 1e-9`. Funksjonen skal returnere en liste med tre ord, `'aktiv'`, `'inaktiv'` eller `'brutt'`, ett for hvert krav i samme rekkefølge. Nå kaller programmet også brutte krav aktive. For eksempel gir `kravstatus(1, 0)` nå `['aktiv', 'aktiv', 'aktiv']`, men svaret skal være `['brutt', 'aktiv', 'aktiv']`. Rett `if`-setningene i løkken slik at programmet skiller mellom alle tre tilfellene. Bruk `if`, `elif` og `else`.

```{.py-exercise}
#| label: optimisation-constraints-active-or-broken
#| caption: Aktive og brutte krav
#| task: "kravstatus(x, y) skal fortelle hvordan punktet $(x,y)$ forholder seg til de tre kravene fra fane 5.4: $x\\leq0$, $y\\geq0$ og $x^2+y^2\\leq1$. Programmet regner først ut slakken til hvert krav. Slakken er den siden av kravet som skal være størst, minus den siden som skal være minst. For de tre kravene blir den $-x$, $y$ og $1-x^2-y^2$. Slakken er positiv når kravet er oppfylt med margin, null når kravet er oppfylt med likhet, og negativ når kravet er brutt. Da kaller vi kravet inaktivt, aktivt eller brutt. Python regner med avrunding, og løseren i fane 5.4 bruker en toleranse. Derfor regner vi slakken s som null når abs(s) < 1e-9. Funksjonen skal returnere en liste med tre ord, 'aktiv', 'inaktiv' eller 'brutt', ett for hvert krav i samme rekkefølge. Nå kaller programmet også brutte krav aktive. For eksempel gir kravstatus(1, 0) nå ['aktiv', 'aktiv', 'aktiv'], men svaret skal være ['brutt', 'aktiv', 'aktiv']. Rett if-setningene i løkken slik at programmet skiller mellom alle tre tilfellene. Bruk if, elif og else."
def kravstatus(x, y):
    # Slakken til kravene x <= 0, y >= 0 og x**2 + y**2 <= 1.
    slakk = [-x, y, 1 - x**2 - y**2]
    status = []
    for s in slakk:
        if s < 1e-9:
            status.append("aktiv")
        else:
            status.append("inaktiv")
    return status

## TESTS ##
assert (lambda r: isinstance(r, (list, tuple)) and list(r) == ["brutt", "aktiv", "aktiv"])(kravstatus(1, 0)), "Punktet (1, 0) har x > 0, så slakken −x er negativ og det første kravet er brutt. Negativ slakk betyr brutt, ikke aktiv."
assert all((lambda r: isinstance(r, (list, tuple)) and list(r) == svar)(kravstatus(x, y)) for x, y, svar in [(0, 1, ["aktiv", "inaktiv", "aktiv"]), (-0.5, 0.5, ["inaktiv", "inaktiv", "inaktiv"]), (-1, 0, ["inaktiv", "aktiv", "aktiv"]), (1e-12, 1, ["aktiv", "inaktiv", "aktiv"])]), "Punkter i området har bare aktive og inaktive krav. kravstatus(0, 1) skal gi ['aktiv', 'inaktiv', 'aktiv'], som i fane 5.4. Slakk med abs(s) < 1e-9 regnes som null."
assert all((lambda r: isinstance(r, (list, tuple)) and list(r) == svar)(kravstatus(x, y)) for x, y, svar in [(0, 2, ["aktiv", "inaktiv", "brutt"]), (-0.5, -0.5, ["inaktiv", "brutt", "inaktiv"])]), "Negativ slakk betyr at kravet er brutt. Punktet (0, 2) ligger utenfor sirkelen, så kravstatus(0, 2) skal gi ['aktiv', 'inaktiv', 'brutt']. Punktet (−0,5; −0,5) ligger under x-aksen, så kravstatus(-0.5, -0.5) skal gi ['inaktiv', 'brutt', 'inaktiv']."
assert (lambda r: isinstance(r, (list, tuple)) and list(r) == ["brutt", "inaktiv", "aktiv"])(kravstatus(0.6, 0.8)), "Punktet (0,6; 0,8) ligger på sirkelen, men Python får en slakk på omtrent −1e-16 der. Regn slakken som null når abs(s) < 1e-9. kravstatus(0.6, 0.8) skal gi ['brutt', 'inaktiv', 'aktiv']."
assert (lambda r: isinstance(r, (list, tuple)) and list(r) == ["brutt", "brutt", "aktiv"])(kravstatus(0.6, -0.8)), "Punktet (0,6; −0,8) ligger også på sirkelen, så slakken 1 − x² − y² regnes som null her. De to andre kravene er brutt. kravstatus(0.6, -0.8) skal gi ['brutt', 'brutt', 'aktiv']."

## RIGHT ##
def kravstatus(x, y):
    slakk = [-x, y, 1 - x**2 - y**2]
    status = []
    for s in slakk:
        if abs(s) < 1e-9:
            status.append("aktiv")
        elif s < 0:
            status.append("brutt")
        else:
            status.append("inaktiv")
    return status

## WRONG ##
def kravstatus(x, y):
    slakk = [-x, y, 1 - x**2 - y**2]
    status = []
    for s in slakk:
        if abs(s) < 1e-9:
            status.append("aktiv")
        elif s > 0:
            status.append("brutt")
        else:
            status.append("inaktiv")
    return status
```
### 6. Feilsøking – En vei uten nærmeste punkt {#debugging}

**Startkoden har én feil.** Bruk **Kjør** for å prøve programmet. Denne oppgaven gir ikke poeng.

Hytta ligger i origo og veien er $x+y=c$ med $c=2$, som i fane 5.1. Programmet går langs veien fra $(0,2)$ mot $(3,-1)$. I hvert punkt regner programmet ut hvor raskt kvadratet av avstanden til hytta endrer seg langs veien. Denne raten er skalarproduktet av gradienten $(2x,2y)^T$ og en tangentvektor $(v_x,v_y)^T$ til veien. Før det nærmeste punktet $(1,1)$ skal raten være negativ. I punktet skal den være null, og etterpå skal den være positiv. Programmet viser samme rate i alle punktene. Finn ut hvorfor, og rett programmet. Kjør også med $c=4$. Da skal raten være null i $(2,2)$.

```{.pyodide-python}
#| label: optimisation-constraints-debug
#| task: "Hytta ligger i origo og veien er $x+y=c$ med $c=2$, som i fane 5.1. Programmet går langs veien fra $(0,2)$ mot $(3,-1)$. I hvert punkt regner programmet ut hvor raskt kvadratet av avstanden til hytta endrer seg langs veien. Denne raten er skalarproduktet av gradienten $(2x,2y)^T$ og en tangentvektor $(v_x,v_y)^T$ til veien. Før det nærmeste punktet $(1,1)$ skal raten være negativ. I punktet skal den være null, og etterpå skal den være positiv. Programmet viser samme rate i alle punktene. Finn ut hvorfor, og rett programmet. Kjør også med $c=4$. Da skal raten være null i $(2,2)$. Hjelp studenten med å undersøke feilen uten å gi den rettede koden."
#| feedback-policy: basic-python
# Feilsøking. Startkoden har én feil.
c = 2
vx, vy = 1, 1
for x in [0, 1, 2, 3]:
    y = c - x
    fx, fy = 2*x, 2*y
    rate = fx*vx + fy*vy
    print("Punkt", x, y, "  Endringsrate", rate)
```
