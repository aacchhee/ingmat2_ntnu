I oppgave 1–3 skriver du selv det som skal stå i stedet for `pass`. Bruk `return` for å gi tilbake et tall. I oppgave 4 og 5 endrer du koden som står der. I oppgave 6 sorterer du sju kombinasjoner av hastighet, avstand og tidssteg ved å dra dem på plass. Hver oppgave kjøres for seg.

#### 1. Tid til måleren

Hvor lang tid bruker toppen av fargeflekken fra fane 5.1 på å nå en måler lenger nede i røret? Fullfør `tid(start, sted, c)` slik at den returnerer svaret i sekunder, som et tall. Toppen starter ved `start` meter, og måleren står ved `sted` meter, til høyre for toppen. Vannet strømmer mot høyre med hastigheten $c>0$ m/s. Toppen må flytte seg $\text{sted}-\text{start}$ meter, og den flytter seg $c$ meter hvert sekund. Tiden er derfor

$$
\frac{\text{sted}-\text{start}}{c}.
$$

For eksempel flytter toppen i fane 5.1 seg fra 2 m til 8 m med 2 m/s. Da skal `tid(2, 8, 2)` gi $6/2=3$.

```{.py-exercise}
#| label: pde-flow-arrival-time
#| caption: Tid til måleren
#| task: "Hvor lang tid bruker toppen av fargeflekken fra fane 5.1 på å nå en måler lenger nede i røret? Fullfør tid(start, sted, c) slik at den returnerer svaret i sekunder, som et tall. Toppen starter ved start meter, og måleren står ved sted meter, til høyre for toppen. Vannet strømmer mot høyre med hastigheten c > 0 m/s. Toppen må flytte seg sted − start meter, og den flytter seg c meter hvert sekund. Tiden er derfor (sted − start)/c. For eksempel flytter toppen i fane 5.1 seg fra 2 m til 8 m med 2 m/s. Da skal tid(2, 8, 2) gi 6/2 = 3."
def tid(start, sted, c):
    # Finn hvor mange meter toppen må flytte seg.
    # Del på hastigheten og returner svaret.
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (3)) < 1e-8)(tid(2, 8, 2)), "Toppen må flytte seg sted − start meter, og den flytter seg c meter hvert sekund. `tid(2, 8, 2)` skal gi 3, som i fane 5.1."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (1.5)) < 1e-8)(tid(1, 7, 4)), "`tid(1, 7, 4)` skal gi 1,5, fordi toppen flytter seg 6 m med 4 m/s."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (1.5)) < 1e-8)(tid(0, 3, 2)), "Vann fra innløpet ved 0 m bruker 1,5 s på 3 m med 2 m/s, som i fane 5.2. `tid(0, 3, 2)` skal gi 1,5."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (1.25)) < 1e-8)(tid(2.5, 5, 2)), "Ikke rund av svaret. `tid(2.5, 5, 2)` skal gi 1,25."

## RIGHT ##
def tid(start, sted, c):
    avstand = sted - start
    return avstand/c

## WRONG ##
def tid(start, sted, c):
    return sted/c
```
#### 2. Fargen langs hele røret

I fane 5.1 finner vi fargestyrken langs hele røret ved å spore vannet bakover til stedet det var ved start: $u(x,t)=f(x-ct)$. Startprofilen er trekanten

$$
f(z)=\max(0,\ 1-|z-2|),
$$

med toppen 1 ved 2 m. Fullfør `profil(x, c, t)` slik at den returnerer fargestyrken $f(x-ct)$ i alle posisjonene i `x`, som en NumPy-array med like mange tall som `x`. Her er `x` en NumPy-array med posisjoner i meter, for eksempel fra `np.linspace`. Hastigheten `c` er i m/s og kan være negativ, og `t` er tiden i sekunder. Regn ut $x-ct$ for hele arrayen på én gang. Bruk så `np.maximum` og `abs` som i fane 5.1. Vanlig `max` virker ikke på en hel array. For eksempel har toppen flyttet seg fra 2 m til 8 m etter 3 s med $c=2$ m/s. Da skal `profil(np.array([7.5, 8, 8.5]), 2, 3)` gi `[0.5, 1, 0.5]`.

```{.py-exercise}
#| label: pde-flow-traced-profile
#| caption: Fargen langs hele røret
#| task: "I fane 5.1 finner vi fargestyrken langs hele røret ved å spore vannet bakover til stedet det var ved start: u(x,t) = f(x − ct). Startprofilen er trekanten f(z) = max(0, 1 − |z − 2|), med toppen 1 ved 2 m. Fullfør profil(x, c, t) slik at den returnerer fargestyrken f(x − ct) i alle posisjonene i x, som en NumPy-array med like mange tall som x. Her er x en NumPy-array med posisjoner i meter, for eksempel fra np.linspace. Hastigheten c er i m/s og kan være negativ, og t er tiden i sekunder. Regn ut x − ct for hele arrayen på én gang. Bruk så np.maximum og abs som i fane 5.1. Vanlig max virker ikke på en hel array. For eksempel har toppen flyttet seg fra 2 m til 8 m etter 3 s med c = 2 m/s. Da skal profil(np.array([7.5, 8, 8.5]), 2, 3) gi [0.5, 1, 0.5]."
import numpy as np

def profil(x, c, t):
    # Spor alle posisjonene i x bakover til start.
    # Regn ut trekanten f i disse stedene og returner arrayen.
    pass

## TESTS ##
assert (lambda r, y: hasattr(r, "__len__") and len(r) == len(y) and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in zip(r, y)))(profil(__import__("numpy").array([7.5, 8, 8.5]), 2, 3), [0.5, 1, 0.5]), "Spor vannet bakover: bruk x − ct, ikke x + ct. Svaret skal ha like mange tall som x. `profil(np.array([7.5, 8, 8.5]), 2, 3)` skal gi [0.5, 1, 0.5]."
assert (lambda r, y: hasattr(r, "__len__") and len(r) == len(y) and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in zip(r, y)))(profil(__import__("numpy").linspace(0, 4, 9), -1, 1), [0, 0.5, 1, 0.5, 0, 0, 0, 0, 0]), "Med negativ c flytter flekken seg mot venstre, og fargestyrken er aldri negativ. `profil(np.linspace(0, 4, 9), -1, 1)` skal gi [0, 0.5, 1, 0.5, 0, 0, 0, 0, 0]."
assert (lambda r, y: hasattr(r, "__len__") and len(r) == len(y) and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in zip(r, y)))(profil(__import__("numpy").linspace(0, 10, 21), 2, 1.2), [0]*7 + [0.1, 0.6, 0.9, 0.4] + [0]*10), "Etter 1,2 s med c = 2 m/s er toppen ved 4,4 m, mellom to punkter. `profil(np.linspace(0, 10, 21), 2, 1.2)` skal gi 0 overalt unntatt i de fire punktene fra 3,5 m til 5 m, der svaret er `[0.1, 0.6, 0.9, 0.4]`."
assert (lambda r, y: hasattr(r, "__len__") and len(r) == len(y) and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in zip(r, y)))(profil(__import__("numpy").linspace(0, 10, 21), -1.5, 0.4), [0, 0.1, 0.6, 0.9, 0.4] + [0]*16), "Med c = −1,5 m/s er toppen ved 1,4 m etter 0,4 s, mellom to punkter. `profil(np.linspace(0, 10, 21), -1.5, 0.4)` skal gi 0 overalt unntatt i de fire punktene fra 0,5 m til 2 m, der svaret er `[0.1, 0.6, 0.9, 0.4]`."

## RIGHT ##
import numpy as np

def profil(x, c, t):
    z = x - c*t
    return np.maximum(0, 1-abs(z-2))

## WRONG ##
import numpy as np

def profil(x, c, t):
    z = x + c*t
    return np.maximum(0, 1-abs(z-2))
```
#### 3. Ett steg med kopiering

I fane 5.3 er $c\Delta t=h$, så vannet flytter seg nøyaktig ett punkt mot høyre i hvert tidssteg. Da finner vi neste rad ved å kopiere fra naboen til venstre. Fullfør `kopier_steg(u, inn)` slik at den tar ett slikt steg og returnerer en ny NumPy-array med like mange tall som `u`. Her er `u` en NumPy-array med fargestyrken i hvert punkt, fra venstre mot høyre, og `inn` er fargestyrken i vannet som kommer inn. Regelen er at plass 0 får verdien `inn`, og at plass `i` får den gamle verdien `u[i-1]` for `i` = 1, 2, …, `len(u)-1`. Den siste gamle verdien renner ut av røret. Lag en kopi med `u.copy()`, og fyll den med en `for`-løkke over `range(1, len(u))`, som i fane 5.4. Ikke endre `u`. I fane 5.3 er `u` en vanlig liste, og der virker `[inn] + u[:-1]`. For en NumPy-array betyr `+` at tallene legges sammen ett og ett, så det gir feil svar her. For eksempel skal `kopier_steg(np.array([0, 1, 0.5, 0]), 0.3)` gi `[0.3, 0, 1, 0.5]`.

```{.py-exercise}
#| label: pde-flow-copy-step
#| caption: Ett steg med kopiering
#| task: "I fane 5.3 er c·Δt = h, så vannet flytter seg nøyaktig ett punkt mot høyre i hvert tidssteg. Da finner vi neste rad ved å kopiere fra naboen til venstre. Fullfør kopier_steg(u, inn) slik at den tar ett slikt steg og returnerer en ny NumPy-array med like mange tall som u. Her er u en NumPy-array med fargestyrken i hvert punkt, fra venstre mot høyre, og inn er fargestyrken i vannet som kommer inn. Regelen er at plass 0 får verdien inn, og at plass i får den gamle verdien u[i-1] for i = 1, 2, ..., len(u)-1. Den siste gamle verdien renner ut av røret. Lag en kopi med u.copy(), og fyll den med en for-løkke over range(1, len(u)), som i fane 5.4. Ikke endre u. I fane 5.3 er u en vanlig liste, og der virker [inn] + u[:-1]. For en NumPy-array betyr + at tallene legges sammen ett og ett, så det gir feil svar her. For eksempel skal kopier_steg(np.array([0, 1, 0.5, 0]), 0.3) gi [0.3, 0, 1, 0.5]."
import numpy as np

def kopier_steg(u, inn):
    # Lag en kopi av u til de nye verdiene.
    # Sett plass 0 lik inn, og hent de andre verdiene fra naboen til venstre.
    # Returner kopien.
    pass

## TESTS ##
assert (lambda r, y: hasattr(r, "__len__") and len(r) == len(y) and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in zip(r, y)))(kopier_steg(__import__("numpy").array([0, 1, 0.5, 0]), 0.3), [0.3, 0, 1, 0.5]), "Plass 0 skal få inn, og plass i skal få den gamle verdien på plass i − 1. Svaret skal ha like mange tall som u. `kopier_steg(np.array([0, 1, 0.5, 0]), 0.3)` skal gi [0.3, 0, 1, 0.5]."
assert (lambda r, y: hasattr(r, "__len__") and len(r) == len(y) and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in zip(r, y)))(kopier_steg(__import__("numpy").array([0.2, 0.4, 0.6, 0.8, 1.0]), 0), [0, 0.2, 0.4, 0.6, 0.8]), "Alle verdiene flytter seg én plass mot høyre, og den siste gamle verdien renner ut. `kopier_steg(np.array([0.2, 0.4, 0.6, 0.8, 1.0]), 0)` skal gi [0, 0.2, 0.4, 0.6, 0.8]."
assert (lambda r, y: hasattr(r, "__len__") and len(r) == len(y) and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in zip(r, y)))(kopier_steg(kopier_steg(kopier_steg(__import__("numpy").array([0, 1.0, 0, 0, 0]), 0.3), 0.3), 0.3), [0.3, 0.3, 0.3, 0, 1]), "Med `inn = 0.3` kommer farget vann inn bak flekken, som i fane 5.3. Tre steg fra [0, 1, 0, 0, 0] skal gi [0.3, 0.3, 0.3, 0, 1], og da har toppen nådd utløpet."
assert (lambda u: (lambda r: hasattr(r, "__len__") and len(r) == 3 and list(u) == [0, 1, 0])(kopier_steg(u, 0.5)))(__import__("numpy").array([0, 1.0, 0])), "Funksjonen skal ikke endre u. I fane 5.3 lagrer vi hver rad i bilder, og da må den gamle raden være uendret. Lag en kopi med u.copy() før du endrer noe."

## RIGHT ##
import numpy as np

def kopier_steg(u, inn):
    ny = u.copy()
    ny[0] = inn
    for i in range(1, len(u)):
        ny[i] = u[i-1]
    return ny

## WRONG ##
import numpy as np

def kopier_steg(u, inn):
    ny = u
    ny[0] = inn
    for i in range(1, len(u)):
        ny[i] = u[i-1]
    return ny
```
#### 4. Vannet skal renne ut

Funksjonen `oppstrom(u, nu, m)` skal ta `m` tidssteg med oppstrømsmetoden fra fane 5.4 og returnere fargestyrken etter siste steg som en NumPy-array. Her er `u` en NumPy-array med fargestyrken ved start, `nu` er couranttallet $\nu$ med $0<\nu\le 1$, og `m` er antall steg, et helt tall. Vannet strømmer mot høyre, og rent vann kommer inn på plass 0. Alle de andre punktene skal få ny verdi med formelen

$$
u_i^{j+1}=(1-\nu)u_i^j+\nu u_{i-1}^j.
$$

Løkken over `i` er kopiert fra varmeligningen i uke 4. Der har begge endene fast temperatur. Nå endres derfor aldri verdien i det siste punktet. Farge som kommer til utløpet, blir borte, og fargen som lå der ved start, blir liggende. I et rør skal vannet strømme fritt ut, slik fane 5.1 og 5.3 viser. Bare innløpet har fast verdi. Se på hvilke plasser løkken over `i` går gjennom, og rett koden. For eksempel skal `oppstrom(np.array([0, 0, 1, 0.0]), 0.5, 1)` gi `[0, 0, 0.5, 0.5]`, fordi det siste punktet skal få $(1-0{,}5)\cdot 0+0{,}5\cdot 1=0{,}5$. Nå gir koden `[0, 0, 0.5, 0]`. Når du prøver funksjonen selv, må minst ett av tallene i arrayen skrives med punktum, som `0.0`. Ellers kan arrayen bare lagre hele tall.

```{.py-exercise}
#| label: pde-flow-upwind-outlet
#| caption: Vannet skal renne ut
#| task: "Funksjonen oppstrom(u, nu, m) skal ta m tidssteg med oppstrømsmetoden fra fane 5.4 og returnere fargestyrken etter siste steg som en NumPy-array. Her er u en NumPy-array med fargestyrken ved start, nu er couranttallet ν med 0 < ν ≤ 1, og m er antall steg, et helt tall. Vannet strømmer mot høyre, og rent vann kommer inn på plass 0. Alle de andre punktene skal få ny verdi med formelen u_i^(j+1) = (1 − ν)·u_i^j + ν·u_(i−1)^j. Løkken over i er kopiert fra varmeligningen i uke 4. Der har begge endene fast temperatur. Nå endres derfor aldri verdien i det siste punktet. Farge som kommer til utløpet, blir borte, og fargen som lå der ved start, blir liggende. I et rør skal vannet strømme fritt ut, slik fane 5.1 og 5.3 viser. Bare innløpet har fast verdi. Se på hvilke plasser løkken over i går gjennom, og rett koden. For eksempel skal oppstrom(np.array([0, 0, 1, 0.0]), 0.5, 1) gi [0, 0, 0.5, 0.5], fordi det siste punktet skal få (1 − 0,5)·0 + 0,5·1 = 0,5. Nå gir koden [0, 0, 0.5, 0]. Når du prøver funksjonen selv, må minst ett av tallene i arrayen skrives med punktum, som 0.0. Ellers kan arrayen bare lagre hele tall."
import numpy as np

def oppstrom(u, nu, m):
    for steg in range(m):
        ny = u.copy()
        ny[0] = 0
        for i in range(1, len(u)-1):
            ny[i] = (1-nu)*u[i] + nu*u[i-1]
        u = ny
    return u

## TESTS ##
assert (lambda r, y: hasattr(r, "__len__") and len(r) == len(y) and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in zip(r, y)))(oppstrom(__import__("numpy").array([0, 0, 1, 0.0]), 0.5, 1), [0, 0, 0.5, 0.5]), "Vannet skal renne fritt ut, så også det siste punktet skal få ny verdi med formelen. Bare plass 0 er fast. `oppstrom(np.array([0, 0, 1, 0.0]), 0.5, 1)` skal gi [0, 0, 0.5, 0.5]."
assert (lambda r, y: hasattr(r, "__len__") and len(r) == len(y) and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in zip(r, y)))(oppstrom(__import__("numpy").array([0, 0.5, 0.5, 1.0]), 0.5, 2), [0, 0.125, 0.375, 0.625]), "Alle punktene fra plass 1 til og med det siste skal få ny verdi med formelen. Da renner også fargen ved utløpet ut. `oppstrom(np.array([0, 0.5, 0.5, 1.0]), 0.5, 2)` skal gi [0, 0.125, 0.375, 0.625]."
assert (lambda r, y: hasattr(r, "__len__") and len(r) == len(y) and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in zip(r, y)))(oppstrom(__import__("numpy").maximum(0, 1-abs(__import__("numpy").linspace(0, 10, 21)-2)), 1, 16), [0]*19 + [0.5, 1]), "Start med trekanten fra fane 5.4 på 21 punkter, med h = 0,5 m. Med ν = 1 og c = 2 m/s er Δt = 0,25 s, så 16 steg tar oss til 4 s. Da skal toppen 1 være ved utløpet, som i fane 5.1. Svaret skal slutte med `0.5, 1` og være 0 ellers."
assert (lambda r, y: hasattr(r, "__len__") and len(r) == len(y) and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in zip(r, y)))(oppstrom(__import__("numpy").array([0, 0.5, 1, 0.5, 0]), 0.8, 3), [0, 0.004, 0.056, 0.292, 0.688]), "`oppstrom(np.array([0, 0.5, 1, 0.5, 0]), 0.8, 3)` skal gi [0, 0.004, 0.056, 0.292, 0.688]."
assert (lambda r, y: hasattr(r, "__len__") and len(r) == len(y) and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in zip(r, y)))(oppstrom(__import__("numpy").array([0, 1.0, 0, 0, 0]), 1, 2), [0, 0, 0, 1, 0]) and (lambda r, y: hasattr(r, "__len__") and len(r) == len(y) and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in zip(r, y)))(oppstrom(__import__("numpy").array([0, 1.0, 0, 0, 0, 0]), 0.5, 2), [0, 0.25, 0.5, 0.25, 0, 0]) and (lambda r, y: hasattr(r, "__len__") and len(r) == len(y) and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in zip(r, y)))(oppstrom(__import__("numpy").array([0, 1.0, 0, 0, 0]), 0.5, 0), [0, 1, 0, 0, 0]), "Innløpet og formelen skal virke som før. `oppstrom(np.array([0, 1.0, 0, 0, 0]), 1, 2)` skal gi [0, 0, 0, 1, 0], `oppstrom(np.array([0, 1.0, 0, 0, 0, 0]), 0.5, 2)` skal gi [0, 0.25, 0.5, 0.25, 0, 0], og med m = 0 skal du få tilbake u."

## RIGHT ##
import numpy as np

def oppstrom(u, nu, m):
    for steg in range(m):
        ny = u.copy()
        ny[0] = 0
        for i in range(1, len(u)):
            ny[i] = (1-nu)*u[i] + nu*u[i-1]
        u = ny
    return u

## WRONG ##
import numpy as np

def oppstrom(u, nu, m):
    for steg in range(m):
        ny = u.copy()
        ny[0] = 0
        for i in range(1, len(u)-1):
            ny[i] = (1-nu)*u[i] + nu*u[i-1]
        ny[-1] = u[-2]
        u = ny
    return u
```
#### 5. Måleren ved 8 m

Programmet følger fargeflekken fra fane 5.1 med oppstrømsmetoden fra fane 5.4. Røret er 10 m langt og er delt i `n` intervaller med lengde $h=10/n$. Hastigheten er $c=2$ m/s, og rent vann kommer inn. Programmet tar `m` tidssteg på til sammen 5 s. En fast måler står ved $x=8$ m, som i fane 5.2. Funksjonen `maalinger(n, m)` skal returnere en liste med de $m+1$ verdiene måleren registrerer ved tidene $0, \Delta t, 2\Delta t, \dots, 5$ s, der $\Delta t=5/m$. Toppen må flytte seg 6 m med 2 m/s, så den skal nå måleren etter 3 s. Med `n = 20` og `m = 20` er $\Delta t=0{,}25$ s og $\nu=1$. Da skal `maalinger(20, 20)[12]` være 1, fordi måling nummer 12 er ved 3 s. Nå er det `maalinger(20, 20)[4]` som er 1, ved 1 s. Feilen er at koden leser av feil punkt. I arrayene `x` og `u` ligger plass nummer `i` ved $x=ih$ meter, ikke ved $i$ meter. Rett koden slik at den virker for alle `n` som er delelige med 5, for eksempel 10, 20 og 40. En plass i en array må være et helt tall, så bruk `round`.

```{.py-exercise}
#| label: pde-flow-sensor-readings
#| caption: Måleren ved 8 m
#| task: "Programmet følger fargeflekken fra fane 5.1 med oppstrømsmetoden fra fane 5.4. Røret er 10 m langt og er delt i n intervaller med lengde h = 10/n. Hastigheten er c = 2 m/s, og rent vann kommer inn. Programmet tar m tidssteg på til sammen 5 s. En fast måler står ved x = 8 m, som i fane 5.2. Funksjonen maalinger(n, m) skal returnere en liste med de m + 1 verdiene måleren registrerer ved tidene 0, Δt, 2Δt, ..., 5 s, der Δt = 5/m. Toppen må flytte seg 6 m med 2 m/s, så den skal nå måleren etter 3 s. Med n = 20 og m = 20 er Δt = 0,25 s og ν = 1. Da skal maalinger(20, 20)[12] være 1, fordi måling nummer 12 er ved 3 s. Nå er det maalinger(20, 20)[4] som er 1, ved 1 s. Feilen er at koden leser av feil punkt. I arrayene x og u ligger plass nummer i ved x = i·h meter, ikke ved i meter. Rett koden slik at den virker for alle n som er delelige med 5, for eksempel 10, 20 og 40. En plass i en array må være et helt tall, så bruk round."
import numpy as np

def maalinger(n, m):
    c = 2
    h = 10/n
    dt = 5/m
    nu = c*dt/h
    x = np.linspace(0, 10, n+1)
    u = np.maximum(0, 1-abs(x-2))
    maaler = 8
    verdier = [u[maaler]]
    for steg in range(m):
        ny = u.copy()
        ny[0] = 0
        for i in range(1, n+1):
            ny[i] = (1-nu)*u[i] + nu*u[i-1]
        u = ny
        verdier.append(u[maaler])
    return verdier

## TESTS ##
assert (lambda r, y: hasattr(r, "__len__") and len(r) == len(y) and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in zip(r, y)))(maalinger(20, 20), [0]*11 + [0.5, 1, 0.5] + [0]*7), "Måleren står ved 8 m, og plass nummer i ligger ved x = i·h. Med n = 20 er h = 0,5 m. `maalinger(20, 20)` skal gi 21 tall, og toppen 1 skal komme i måling nummer 12, ved 3 s."
assert (lambda r, y: hasattr(r, "__len__") and len(r) == len(y) and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in zip(r, y)))(maalinger(40, 40), [0]*21 + [0.25, 0.5, 0.75, 1, 0.75, 0.5, 0.25] + [0]*13), "Koden skal virke for alle n. Med n = 40 er h = 0,25 m. `maalinger(40, 40)` skal gi 41 tall, og toppen 1 skal komme i måling nummer 24, ved 3 s."
assert (lambda v: hasattr(v, "__len__") and len(v) == 41 and abs(v[20] - 0.237188339) < 1e-6 and abs(v[24] - 0.309962034) < 1e-6 and abs(v[32] - 0.108031528) < 1e-6)(maalinger(20, 40)), "Med n = 20 og m = 40 er ν = 0,5. Da blir toppen ved måleren lavere og bredere (numerisk diffusjon, fane 5.4). `maalinger(20, 40)` skal gi 41 tall, og målingen ved 3 s (nummer 24) skal være omtrent 0,310."
assert (lambda v: hasattr(v, "__len__") and len(v) == 81 and abs(v[40] - 0.239827294) < 1e-6 and abs(v[48] - 0.416473717) < 1e-6 and abs(v[64] - 0.066372580) < 1e-6)(maalinger(40, 80)), "Med n = 40 og m = 80 er også ν = 0,5, men h er bare 0,25 m. `maalinger(40, 80)` skal gi 81 tall, og målingen ved 3 s (nummer 48) skal være omtrent 0,416."
assert (lambda r, y: hasattr(r, "__len__") and len(r) == len(y) and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in zip(r, y)))(maalinger(10, 10), [0]*6 + [1] + [0]*4), "Med n = 10 er h = 1 m, og da ligger plass nummer 8 ved 8 m. `maalinger(10, 10)` skal gi 11 tall med toppen 1 i måling nummer 6, ved 3 s."

## RIGHT ##
import numpy as np

def maalinger(n, m):
    c = 2
    h = 10/n
    dt = 5/m
    nu = c*dt/h
    x = np.linspace(0, 10, n+1)
    u = np.maximum(0, 1-abs(x-2))
    maaler = round(8/h)
    verdier = [u[maaler]]
    for steg in range(m):
        ny = u.copy()
        ny[0] = 0
        for i in range(1, n+1):
            ny[i] = (1-nu)*u[i] + nu*u[i-1]
        u = ny
        verdier.append(u[maaler])
    return verdier

## WRONG ##
import numpy as np

def maalinger(n, m):
    c = 2
    h = 10/n
    dt = 5/m
    nu = c*dt/h
    x = np.linspace(0, 10, n+1)
    u = np.maximum(0, 1-abs(x-2))
    maaler = 16
    verdier = [u[maaler]]
    for steg in range(m):
        ny = u.copy()
        ny[0] = 0
        for i in range(1, n+1):
            ny[i] = (1-nu)*u[i] + nu*u[i-1]
        u = ny
        verdier.append(u[maaler])
    return verdier
```
#### 6. Tidssteget og flekkens form

Hver linje gir hastighet $c$, avstand $h$ mellom punktene og tidssteg $\Delta t$. Avgjør hva oppstrømsmetoden gjør med en fargeflekk for hver linje.

```{.math-exercise}
#| label: pde-flow-courant-regimes
#| partial-credit: true
#| tests: |
#|   - name: alle sju i riktig kolonne
#|     answers: {courant: {"Nøyaktig i gitterpunktene": [v3, v5, v7], "Numerisk diffusjon": [v1, v4], Ustabil: [v2, v6]}}
#|     expect: correct
#|   - name: en annen rekkefølge inne i kolonnene
#|     answers: {courant: {"Nøyaktig i gitterpunktene": [v7, v3, v5], "Numerisk diffusjon": [v4, v1], Ustabil: [v6, v2]}}
#|     expect: correct
#|   - name: fortegnet til c er tatt med i couranttallet
#|     answers: {courant: {"Nøyaktig i gitterpunktene": [v3, v5], "Numerisk diffusjon": [v1, v2, v4, v7], Ustabil: [v6]}}
#|     expect: partial
#|   - name: et mindre tidssteg antas å være mer nøyaktig
#|     answers: {courant: {"Nøyaktig i gitterpunktene": [v1, v3, v5, v7], "Numerisk diffusjon": [v4], Ustabil: [v2, v6]}}
#|     expect: partial
#|   - name: et langt tidssteg antas å være ustabilt
#|     answers: {courant: {"Nøyaktig i gitterpunktene": [v3, v7], "Numerisk diffusjon": [v1, v4], Ustabil: [v2, v5, v6]}}
#|     expect: partial
#|   - name: alle linjer i feil kolonne
#|     answers: {courant: {"Nøyaktig i gitterpunktene": [v2, v6], "Numerisk diffusjon": [v3, v5, v7], Ustabil: [v1, v4]}}
#|     expect: wrong
Hver linje gir $c$, $h$ og $\Delta t$ for oppstrømsmetoden, der naboen hentes fra siden vannet kommer fra. Dra hver linje til kolonnen som beskriver den beregnede fargeflekken.

::: {.parsons #courant columns="Nøyaktig i gitterpunktene|Numerisk diffusjon|Ustabil"}
- v1: $c=2$ m/s, $h=0{,}5$ m og $\Delta t=0{,}125$ s
- v2: $c=-3$ m/s, $h=0{,}5$ m og $\Delta t=0{,}25$ s
- v3: $c=2$ m/s, $h=0{,}5$ m og $\Delta t=0{,}25$ s
- v4: $c=-1{,}5$ m/s, $h=0{,}5$ m og $\Delta t=0{,}2$ s
- v5: $c=0{,}5$ m/s, $h=0{,}5$ m og $\Delta t=1$ s
- v6: $c=2$ m/s, $h=0{,}25$ m og $\Delta t=0{,}25$ s
- v7: $c=-4$ m/s, $h=0{,}5$ m og $\Delta t=0{,}125$ s
:::
#| answer: {"Nøyaktig i gitterpunktene": [v3, v5, v7], "Numerisk diffusjon": [v1, v4], Ustabil: [v2, v6]}
```

### 7. Feilsøking – Fargen går mot strømmen {#debugging}

**Startkoden har én feil.** Bruk **Kjør** for å prøve programmet. Denne oppgaven gir ikke poeng.

Vannet beveger seg fra høyre mot venstre med én plass per steg. Det kommer klart vann inn fra høyre. Fargen starter på plass 3, når plass 0 etter tre steg og skal være ute etter fire. Finn feilen ved å følge utskriften steg for steg. Python teller plassene fra null.

```{.pyodide-python}
#| label: pde-flow-debug
#| task: "Vannet beveger seg fra høyre mot venstre med én plass per steg. Det kommer klart vann inn fra høyre. Fargen starter på plass 3, når plass 0 etter tre steg og skal være ute etter fire. Finn feilen ved å følge utskriften steg for steg. Python teller plassene fra null. Hjelp studenten med å undersøke feilen uten å gi den rettede koden."
#| feedback-policy: basic-python
# Feilsøking. Startkoden har én feil.
u = [0, 0, 0, 1, 0]
print("Start:", u)
for j in range(4):
    u = [0] + u[:-1]
    print("Steg", j+1, u)
```
