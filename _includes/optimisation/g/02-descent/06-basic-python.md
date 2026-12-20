I oppgave 1–3 erstatter du `pass` med din egen kode. Bruk `return` for å gi svaret tilbake. I oppgave 4 og 5 endrer du startkoden. Hver oppgave kjøres for seg. I [oppgave 6](#feilsoking) skal du finne og rette en feil i et program.

#### 1. Er gradienten liten?

Funksjonen `stopp(gx, gy, tol)` skal avgjøre om vi kan stoppe gradientmetoden, slik vi gjør i [fane 2.2](#opti-g-descent-stopp). Her er `gx` og `gy` de to komponentene av gradienten, og `tol` er en positiv toleranse. Lengden av gradienten er $\sqrt{g_x^2+g_y^2}$. Returner `True` hvis lengden er strengt mindre enn `tol`, ellers `False`. Bruk `sqrt` fra `math` til kvadratroten, som i fane 2.2. For eksempel har gradienten $(3,4)$ lengden $\sqrt{9+16}=5$. Derfor skal `stopp(3, 4, 6)` gi `True`, mens `stopp(3, 4, 5)` skal gi `False`.

```{py-exercise}
#| label: opti-g-descent-liten
#| caption: Er gradienten liten?
#| task: "Funksjonen stopp(gx, gy, tol) skal avgjøre om vi kan stoppe gradientmetoden, slik vi gjør i fane 2.2. Her er gx og gy de to komponentene av gradienten, og tol er en positiv toleranse. Lengden av gradienten er $\\sqrt{g_x^2+g_y^2}$. Returner True hvis lengden er strengt mindre enn tol, ellers False. Bruk sqrt fra math til kvadratroten, som i fane 2.2. For eksempel har gradienten $(3,4)$ lengden $\\sqrt{9+16}=5$. Derfor skal stopp(3, 4, 6) gi True, mens stopp(3, 4, 5) skal gi False."
from math import sqrt

def stopp(gx, gy, tol):
    # Regn ut lengden av gradienten med Pytagoras.
    # Sammenlign lengden med tol, og returner svaret.
    pass

## TESTS ##
assert (lambda v: (isinstance(v, bool) or (getattr(v, "ndim", None) == 0 and getattr(v.dtype, "kind", None) == "b" and not hasattr(v, "__len__"))) and bool(v) is True)(stopp(3, 4, 6)), "Lengden av gradienten er kvadratroten av gx² + gy², som hos Pytagoras. Gradienten (3, 4) har lengde 5, så `stopp(3, 4, 6)` skal gi True."
assert (lambda v: (isinstance(v, bool) or (getattr(v, "ndim", None) == 0 and getattr(v.dtype, "kind", None) == "b" and not hasattr(v, "__len__"))) and bool(v) is False)(stopp(3, 4, 5)), "`stopp(3, 4, 5)` skal gi False. Lengden 5 er ikke strengt mindre enn 5."
assert (lambda v: (isinstance(v, bool) or (getattr(v, "ndim", None) == 0 and getattr(v.dtype, "kind", None) == "b" and not hasattr(v, "__len__"))) and bool(v) is False)(stopp(0.3, 0.4, 0.45)), "`stopp(0.3, 0.4, 0.45)` skal gi False. Gradienten har lengde 0,5, selv om hver komponent er mindre enn 0,45. Husk kvadratroten."
assert (lambda v: (isinstance(v, bool) or (getattr(v, "ndim", None) == 0 and getattr(v.dtype, "kind", None) == "b" and not hasattr(v, "__len__"))) and bool(v) is False)(stopp(-4, -4, 5)), "`stopp(-4, -4, 5)` skal gi False. Lengden er kvadratroten av 16 + 16, omtrent 5,66, selv om begge komponentene er negative."
assert (lambda v: (isinstance(v, bool) or (getattr(v, "ndim", None) == 0 and getattr(v.dtype, "kind", None) == "b" and not hasattr(v, "__len__"))) and bool(v) is False)(stopp(4, 0, 3)), "`stopp(4, 0, 3)` skal gi False. Gradienten (4, 0) har lengde 4. Bruk begge komponentene."
assert all((lambda v: (isinstance(v, bool) or (getattr(v, "ndim", None) == 0 and getattr(v.dtype, "kind", None) == "b" and not hasattr(v, "__len__"))) and bool(v) is True)(stopp(*a)) for a in [(0, -2, 3), (0, 0, 0.01), (-0.006, 0.008, 0.012)]), "Korte gradienter skal gi True. `stopp(0, -2, 3)` skal gi True fordi lengden er 2, og `stopp(0, 0, 0.01)` skal gi True."

## RIGHT ##
from math import sqrt

def stopp(gx, gy, tol):
    lengde = sqrt(gx**2 + gy**2)
    return lengde < tol

## WRONG ##
from math import sqrt

def stopp(gx, gy, tol):
    return gx < tol and gy < tol
```
#### 2. Flere steg mot bunnen

Funksjonen `etter_n_steg(punkt, alfa, n)` skal ta `n` steg med gradientmetoden på skålen $f(x,y)=(x-2)^2+(y+1)^2+5$, slik løkken i [fane 2.1](#opti-g-descent-steg) gjør. Her er `punkt` en NumPy-array med koordinatene $x$ og $y$, `alfa` er en positiv skrittfaktor, og `n` er et helt tall med $n\ge 1$. Returner punktet etter det siste steget som en NumPy-array med to tall.

Bruk en `for`-løkke med `range(n)`. I hvert steg henter du koordinatene med `x, y = punkt`. Lag så gradienten $\nabla f=(2x-4,\,2y+2)$ som en NumPy-array `g` med `np.array`. Det nye punktet er `punkt - alfa*g`. Da regner NumPy ut begge koordinatene på én gang. For eksempel skal `etter_n_steg(np.array([3.0, 2.0]), 0.25, 2)` gi `[2.25, -0.25]`. Det første steget går til $(2{,}5;\,0{,}5)$, som i fane 2.1.

```{py-exercise}
#| label: opti-g-descent-flere-steg
#| caption: Flere steg mot bunnen
#| task: "Funksjonen etter_n_steg(punkt, alfa, n) skal ta n steg med gradientmetoden på skålen $f(x,y)=(x-2)^2+(y+1)^2+5$, slik løkken i fane 2.1 gjør. Her er punkt en NumPy-array med koordinatene $x$ og $y$, alfa er en positiv skrittfaktor, og n er et helt tall med $n\\ge 1$. Returner punktet etter det siste steget som en NumPy-array med to tall. Bruk en for-løkke med range(n). I hvert steg henter du koordinatene med x, y = punkt. Lag så gradienten $\\nabla f=(2x-4,\\,2y+2)$ som en NumPy-array g med np.array. Det nye punktet er punkt - alfa*g. Da regner NumPy ut begge koordinatene på én gang. For eksempel skal etter_n_steg(np.array([3.0, 2.0]), 0.25, 2) gi [2.25, -0.25]. Det første steget går til $(2{,}5;\\,0{,}5)$, som i fane 2.1."
import numpy as np

def etter_n_steg(punkt, alfa, n):
    # Gå gjennom n steg med en for-løkke.
    # I hvert steg: lag gradienten i punktet der du står, og flytt punktet.
    # Returner punktet etter det siste steget.
    pass

## TESTS ##
assert (lambda p: (isinstance(p, (list, tuple)) or getattr(p, "ndim", None) == 1) and len(p) == 2 and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) for v in p) and abs(p[0] - (2.25)) < 1e-8 and abs(p[1] - (-0.25)) < 1e-8)(etter_n_steg(__import__("numpy").array([3.0, 2.0]), 0.25, 2)), "Ta n steg, og regn ut gradienten på nytt i punktet der du står før hvert steg. Returner det siste punktet som en NumPy-array med to tall. `etter_n_steg(np.array([3.0, 2.0]), 0.25, 2)` skal gi `[2.25, -0.25]`."
assert (lambda p: (isinstance(p, (list, tuple)) or getattr(p, "ndim", None) == 1) and len(p) == 2 and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) for v in p) and abs(p[0] - (1)) < 1e-8 and abs(p[1] - (-4)) < 1e-8)(etter_n_steg(__import__("numpy").array([3.0, 2.0]), 1, 3)), "Med alfa = 1 hopper punktet mellom (3, 2) og (1, −4), som i fane 2.1. `etter_n_steg(np.array([3.0, 2.0]), 1, 3)` skal gi `[1, -4]`. Sjekk at løkken tar nøyaktig n steg."
assert (lambda p: (isinstance(p, (list, tuple)) or getattr(p, "ndim", None) == 1) and len(p) == 2 and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) for v in p) and abs(p[0] - (2.0625)) < 1e-8 and abs(p[1] - (-0.8125)) < 1e-8)(etter_n_steg(__import__("numpy").array([3.0, 2.0]), 0.25, 4)), "`etter_n_steg(np.array([3.0, 2.0]), 0.25, 4)` skal gi `[2.0625, -0.8125]`. Med alfa = 0,25 halveres avstanden til bunnen (2, −1) i hvert steg."
assert (lambda p: (isinstance(p, (list, tuple)) or getattr(p, "ndim", None) == 1) and len(p) == 2 and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) for v in p) and abs(p[0] - (0.976)) < 1e-8 and abs(p[1] - (-0.488)) < 1e-8)(etter_n_steg(__import__("numpy").array([0.0, 0.0]), 0.1, 3)), "`etter_n_steg(np.array([0.0, 0.0]), 0.1, 3)` skal gi `[0.976, -0.488]`. Gradienten i (0, 0) er (−4, 2), så det første steget går til (0,4; −0,2)."

## RIGHT ##
import numpy as np

def etter_n_steg(punkt, alfa, n):
    for k in range(n):
        x, y = punkt
        g = np.array([2*x - 4, 2*y + 2])
        punkt = punkt - alfa*g
    return punkt

## WRONG ##
import numpy as np

def etter_n_steg(punkt, alfa, n):
    x, y = punkt
    g = np.array([2*x - 4, 2*y + 2])
    for k in range(n):
        punkt = punkt - alfa*g
    return punkt
```
#### 3. Beste skrittfaktor på et gitter

Funksjonen `beste_alfa(x, y, n)` skal finne skrittfaktoren som gir lavest høyde etter ett steg i den smale dalen $f(x,y)=(x-2)^2+4(y+1)^2+5$ fra [fane 2.3](#opti-g-descent-halvering). Der godtar halveringen den første skrittfaktoren som gir nedgang, men et kortere steg kan gi enda lavere høyde. Nå prøver vi `n` skrittfaktorer på én gang. Returner den beste skrittfaktoren som et tall. Her er `n` et helt tall med $n\ge 2$.

Gradienten i punktet $(x,y)$ har komponentene $g_x=2x-4$ og $g_y=8(y+1)$. Kall dem `gx` og `gy`. Lag skrittfaktorene med `alfaer = np.linspace(0, 0.5, n)`. Da er `x - alfaer*gx` en NumPy-array med de nye $x$-verdiene for alle skrittfaktorene. Gjør det samme for $y$. Regn så ut høyden $f$ i alle prøvepunktene på én gang, slik vi regnet ut høyden på hele gitteret i [fane 1.3](optimisation-01-search.qmd#opti-g-search-gitter). Med `np.argmin` finner du plassen til den laveste høyden, som i [fane 1.2](optimisation-01-search.qmd#opti-g-search-min). Returner skrittfaktoren på den plassen. For eksempel skal `beste_alfa(3, 2, 5)` gi 0,125. Gradienten i $(3,2)$ er $(2,24)$. Skrittfaktorene er da 0; 0,125; 0,25; 0,375 og 0,5. Av dem gir 0,125 lavest høyde, nemlig 5,5625.

```{py-exercise}
#| label: opti-g-descent-beste-alfa
#| caption: Beste skrittfaktor på et gitter
#| task: "Funksjonen beste_alfa(x, y, n) skal finne skrittfaktoren som gir lavest høyde etter ett steg i den smale dalen $f(x,y)=(x-2)^2+4(y+1)^2+5$ fra fane 2.3. Der godtar halveringen den første skrittfaktoren som gir nedgang, men et kortere steg kan gi enda lavere høyde. Nå prøver vi n skrittfaktorer på én gang. Returner den beste skrittfaktoren som et tall. Her er n et helt tall med $n\\ge 2$. Gradienten i punktet $(x,y)$ har komponentene $g_x=2x-4$ og $g_y=8(y+1)$. Kall dem gx og gy. Lag skrittfaktorene med alfaer = np.linspace(0, 0.5, n). Da er x - alfaer*gx en NumPy-array med de nye $x$-verdiene for alle skrittfaktorene. Gjør det samme for $y$. Regn så ut høyden $f$ i alle prøvepunktene på én gang, slik vi regnet ut høyden på hele gitteret i fane 1.3. Med np.argmin finner du plassen til den laveste høyden, som i fane 1.2. Returner skrittfaktoren på den plassen. For eksempel skal beste_alfa(3, 2, 5) gi 0,125. Gradienten i $(3,2)$ er $(2,24)$. Skrittfaktorene er da 0; 0,125; 0,25; 0,375 og 0,5. Av dem gir 0,125 lavest høyde, nemlig 5,5625."
import numpy as np

def beste_alfa(x, y, n):
    # Lag gradienten og en array med n skrittfaktorer fra null til en halv.
    # Regn ut høyden i alle prøvepunktene på én gang.
    # Finn plassen til den laveste høyden, og returner skrittfaktoren der.
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (0.125)) < 1e-8)(beste_alfa(3, 2, 5)), "Finn plassen med np.argmin, men returner skrittfaktoren på den plassen, ikke selve plassen eller høyden. `beste_alfa(3, 2, 5)` skal gi 0,125."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (0.25)) < 1e-8)(beste_alfa(3, 2, 3)), "`beste_alfa(3, 2, 3)` skal gi 0,25. Med n = 3 prøver vi bare 0; 0,25 og 0,5, og 0,25 er den samme skrittfaktoren som halveringen i fane 2.3 godtar."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (0.175)) < 1e-8)(beste_alfa(5, 0, 41)), "`beste_alfa(5, 0, 41)` skal gi 0,175. Gradienten i (5, 0) er (6, 8). Husk faktoren 4 foran (y + 1)² i høyden."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (0.15)) < 1e-8)(beste_alfa(0, 0, 21)), "`beste_alfa(0, 0, 21)` skal gi 0,15. Gradienten i (0, 0) er (−4, 8), og prøvepunktene ligger i retningen minus gradienten."

## RIGHT ##
import numpy as np

def beste_alfa(x, y, n):
    gx = 2*x - 4
    gy = 8*(y + 1)
    alfaer = np.linspace(0, 0.5, n)
    nye_x = x - alfaer*gx
    nye_y = y - alfaer*gy
    hoyder = (nye_x - 2)**2 + 4*(nye_y + 1)**2 + 5
    i = np.argmin(hoyder)
    return alfaer[i]

## WRONG ##
import numpy as np

def beste_alfa(x, y, n):
    gx = 2*x - 4
    gy = 8*(y + 1)
    alfaer = np.linspace(0, 0.5, n)
    nye_x = x - alfaer*gx
    nye_y = y - alfaer*gy
    hoyder = (nye_x - 2)**2 + 4*(nye_y + 1)**2 + 5
    return np.argmin(hoyder)
```
#### 4. Newtons metode i flere steg

Funksjonen `newton_iterasjon(x, n)` skal bruke Newtons metode fra [fane 2.4](#opti-g-descent-newton) for å finne bunnen av $f(x)=x^4+x^2-6x$. Her er $f'(x)=4x^3+2x-6$ og $f''(x)=12x^2+2$. Bunnen ligger i $x=1$, der $f'(1)=0$. Ett Newton-steg er $x_{\text{ny}}=x-f'(x)/f''(x)$. Funksjonen starter i tallet `x`, tar `n` Newton-steg og skal returnere den nye posisjonen som et tall. Her er `n` et helt tall med $n\ge 0$.

Startkoden regner ut `forste` og `andre` bare én gang, i startpunktet. Derfor tar den like lange steg hele tiden. I fane 2.4 regner vi ut helningen og krumningen på nytt etter hvert steg. Endre programmet slik at `forste` og `andre` blir regnet ut i punktet der vi står, før hvert steg. For eksempel gir ett steg fra $x=2$ posisjonen $2-30/50=1{,}4$, og det gjør startkoden også. Men `newton_iterasjon(2, 2)` skal gi omtrent 1,0953, fordi det andre steget starter i $1{,}4$. Startkoden gir 0,8.

```{py-exercise}
#| label: opti-g-descent-newton-iterasjon
#| caption: Newtons metode i flere steg
#| task: "Funksjonen newton_iterasjon(x, n) skal bruke Newtons metode fra fane 2.4 for å finne bunnen av $f(x)=x^4+x^2-6x$. Her er $f'(x)=4x^3+2x-6$ og $f''(x)=12x^2+2$. Bunnen ligger i $x=1$, der $f'(1)=0$. Ett Newton-steg er $x_{\\text{ny}}=x-f'(x)/f''(x)$. Funksjonen starter i tallet x, tar n Newton-steg og skal returnere den nye posisjonen som et tall. Her er n et helt tall med $n\\ge 0$. Startkoden regner ut forste og andre bare én gang, i startpunktet. Derfor tar den like lange steg hele tiden. I fane 2.4 regner vi ut helningen og krumningen på nytt etter hvert steg. Endre programmet slik at forste og andre blir regnet ut i punktet der vi står, før hvert steg. For eksempel gir ett steg fra $x=2$ posisjonen $2-30/50=1{,}4$, og det gjør startkoden også. Men newton_iterasjon(2, 2) skal gi omtrent 1,0953, fordi det andre steget starter i $1{,}4$. Startkoden gir 0,8."
def newton_iterasjon(x, n):
    # Helning og krumning i startpunktet
    forste = 4*x**3 + 2*x - 6
    andre = 12*x**2 + 2
    for k in range(n):
        x = x - forste/andre
    return x

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (1.0952978056426332)) < 1e-6)(newton_iterasjon(2, 2)), "Regn ut den førstederiverte og den andrederiverte på nytt i hvert nytt punkt. `newton_iterasjon(2, 2)` skal gi omtrent 1,0953."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (1)) < 1e-8)(newton_iterasjon(2, 6)), "Etter seks steg fra x = 2 skal vi være i bunnen x = 1 med mange desimaler. `newton_iterasjon(2, 6)` skal gi 1."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (1.8030369035797604)) < 1e-6)(newton_iterasjon(-1, 3)), "`newton_iterasjon(-1, 3)` skal gi omtrent 1,8030. Fra x = −1 går det første steget til omtrent −0,1429, og det andre går forbi bunnen til omtrent 2,6623."
assert all((lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - s) < 1e-8)(newton_iterasjon(x, n)) for x, n, s in [(2, 1, 1.4), (1, 3, 1), (0.5, 0, 0.5)]), "Ett steg fra x = 2 skal gi 1,4, og i bunnen x = 1 er f'(1) = 0, så der blir vi stående. `newton_iterasjon(2, 1)` skal gi 1,4, og `newton_iterasjon(1, 3)` skal gi 1."

## RIGHT ##
def newton_iterasjon(x, n):
    for k in range(n):
        # Helning og krumning i punktet der vi står
        forste = 4*x**3 + 2*x - 6
        andre = 12*x**2 + 2
        x = x - forste/andre
    return x

## WRONG ##
def newton_iterasjon(x, n):
    # Krumning i startpunktet
    andre = 12*x**2 + 2
    for k in range(n):
        forste = 4*x**3 + 2*x - 6
        x = x - forste/andre
    return x
```
#### 5. Gradientmetoden med halvering

Funksjonen `gradientmetoden(x, y, b, tol)` skal kjøre hele gradientmetoden, med stopptesten fra [fane 2.2](#opti-g-descent-stopp) og halveringen fra [fane 2.3](#opti-g-descent-halvering) i samme løkke. Den bruker skålen $f(x,y)=(x-2)^2+b(y+1)^2+5$ fra [fane 2.5](#opti-g-skaal), der $b$ er et positivt tall. Gradienten er $(2(x-2),\,2b(y+1))$. Funksjonen starter i $(x,y)$ og skal returnere antall steg før lengden av gradienten blir mindre enn den positive toleransen `tol`. Hvis vi når grensen på 100 steg, returnerer den 100. I programmet er punktet `punkt` og gradienten `g` NumPy-arrayer, og `gammel` er høyden i punktet der vi står.

Startkoden bruker alltid skrittfaktoren 0,5. For $b=1$ treffer vi da bunnen på ett steg. For $b=2$ hopper $y$ fram og tilbake, og startkoden når grensen. Bytt ut linjen `punkt = punkt - alfa*g` med halveringen fra fane 2.3. Prøv punktet `punkt - alfa*g`. Høyden der regner du ut med samme formel som `gammel`. Hvis den er strengt lavere enn `gammel`, flytter vi dit. Ellers halverer vi `alfa` og prøver på nytt fra det samme punktet. Bruk en `for`-løkke med 30 forsøk og `break`. Behold linjen `alfa = 0.5` der den står, foran den nye løkken. Da starter hvert nytt steg med 0,5.

For eksempel skal `gradientmetoden(3, 2, 2, 0.01)` gi 2. I det første steget går vi fra $(3,2)$ til $(2,-4)$, og høyden synker fra 24 til 23. I det andre steget gir $\alpha=0{,}5$ punktet $(2,2)$, som også har høyde 23. Da halverer vi, og $\alpha=0{,}25$ gir bunnen $(2,-1)$. Startkoden hopper i stedet mellom $(2,-4)$ og $(2,2)$ og gir 100.

```{py-exercise}
#| label: opti-g-descent-gradientmetoden
#| caption: Gradientmetoden med halvering
#| task: "Funksjonen gradientmetoden(x, y, b, tol) skal kjøre hele gradientmetoden, med stopptesten fra fane 2.2 og halveringen fra fane 2.3 i samme løkke. Den bruker skålen $f(x,y)=(x-2)^2+b(y+1)^2+5$ fra fane 2.5, der $b$ er et positivt tall. Gradienten er $(2(x-2),\\,2b(y+1))$. Funksjonen starter i $(x,y)$ og skal returnere antall steg før lengden av gradienten blir mindre enn den positive toleransen tol. Hvis vi når grensen på 100 steg, returnerer den 100. I programmet er punktet punkt og gradienten g NumPy-arrayer, og gammel er høyden i punktet der vi står. Startkoden bruker alltid skrittfaktoren 0,5. For $b=1$ treffer vi da bunnen på ett steg. For $b=2$ hopper $y$ fram og tilbake, og startkoden når grensen. Bytt ut linjen punkt = punkt - alfa*g med halveringen fra fane 2.3. Prøv punktet punkt - alfa*g. Høyden der regner du ut med samme formel som gammel. Hvis den er strengt lavere enn gammel, flytter vi dit. Ellers halverer vi alfa og prøver på nytt fra det samme punktet. Bruk en for-løkke med 30 forsøk og break. Behold linjen alfa = 0.5 der den står, foran den nye løkken. Da starter hvert nytt steg med 0,5. For eksempel skal gradientmetoden(3, 2, 2, 0.01) gi 2. I det første steget går vi fra $(3,2)$ til $(2,-4)$, og høyden synker fra 24 til 23. I det andre steget gir $\\alpha=0{,}5$ punktet $(2,2)$, som også har høyde 23. Da halverer vi, og $\\alpha=0{,}25$ gir bunnen $(2,-1)$. Startkoden hopper i stedet mellom $(2,-4)$ og $(2,2)$ og gir 100."
import numpy as np

def gradientmetoden(x, y, b, tol):
    punkt = np.array([x, y])
    maks_steg = 100
    for k in range(maks_steg):
        x, y = punkt
        g = np.array([2*(x-2), 2*b*(y+1)])
        if np.sqrt(g[0]**2 + g[1]**2) < tol:
            return k
        gammel = (x-2)**2 + b*(y+1)**2 + 5
        alfa = 0.5
        punkt = punkt - alfa*g
    return maks_steg

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and v == 2)(gradientmetoden(3, 2, 2, 0.01)), "Halver alfa til høyden i prøvepunktet blir strengt lavere, og start hvert forsøk fra det samme punktet. `gradientmetoden(3, 2, 2, 0.01)` skal gi 2."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and v == 10)(gradientmetoden(5, 0, 3, 0.01)), "`gradientmetoden(5, 0, 3, 0.01)` skal gi 10. Fra (5, 0) gir alfa = 0,5 punktet (2, −3), som har samme høyde 17 som startpunktet. Samme høyde er ikke nedgang."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and v == 17)(gradientmetoden(5, 0, 9, 0.01)), "`gradientmetoden(5, 0, 9, 0.01)` skal gi 17. Hvert nytt steg skal prøve `alfa = 0.5` først, også etter at alfa er halvert i forrige steg."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and v == 14)(gradientmetoden(5, 0, 3, 0.001)), "`gradientmetoden(5, 0, 3, 0.001)` skal gi 14. Med den strengere toleransen trenger vi fire steg mer enn med `tol = 0.01`."
assert all((lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and v == s)(gradientmetoden(*a)) for a, s in [((3, 2, 1, 0.01), 1), ((5, 0, 0.5, 0.01), 7), ((2, -1, 3, 0.01), 0)]), "Når b = 1, treffer alfa = 0,5 bunnen på ett steg, og fra bunnen (2, −1) skal svaret være 0. `gradientmetoden(3, 2, 1, 0.01)` skal gi 1, og `gradientmetoden(5, 0, 0.5, 0.01)` skal gi 7."

## RIGHT ##
import numpy as np

def gradientmetoden(x, y, b, tol):
    punkt = np.array([x, y])
    maks_steg = 100
    for k in range(maks_steg):
        x, y = punkt
        g = np.array([2*(x-2), 2*b*(y+1)])
        if np.sqrt(g[0]**2 + g[1]**2) < tol:
            return k
        gammel = (x-2)**2 + b*(y+1)**2 + 5
        alfa = 0.5
        for forsok in range(30):
            prove = punkt - alfa*g
            ny_x, ny_y = prove
            if (ny_x-2)**2 + b*(ny_y+1)**2 + 5 < gammel:
                break
            alfa = alfa/2
        punkt = prove
    return maks_steg

## WRONG ##
import numpy as np

def gradientmetoden(x, y, b, tol):
    punkt = np.array([x, y])
    maks_steg = 100
    for k in range(maks_steg):
        x, y = punkt
        g = np.array([2*(x-2), 2*b*(y+1)])
        if np.sqrt(g[0]**2 + g[1]**2) < tol:
            return k
        gammel = (x-2)**2 + b*(y+1)**2 + 5
        alfa = 0.5
        for forsok in range(30):
            prove = punkt - alfa*g
            ny_x, ny_y = prove
            if (ny_x-2)**2 + b*(ny_y+1)**2 + 5 <= gammel:
                break
            alfa = alfa/2
        punkt = prove
    return maks_steg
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
