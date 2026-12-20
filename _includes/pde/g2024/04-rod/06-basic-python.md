I oppgave 1–3 skriver du selv det som skal stå i stedet for `pass`. Bruk `return` for å gi tilbake et tall. I oppgave 4 og 5 endrer du koden som står der. I oppgave 6 avgjør du for seks valg av $\kappa$, $h$ og $\Delta t$ om tidssteget er trygt, ved å dra hvert valg til riktig kolonne. Hver oppgave kjøres for seg.

#### 1. Vekten til en nabo

Nabovekten $r$ fra fane 4.1 sier hvor mye hver nabo påvirker et punkt i ett tidssteg med Euler. Fullfør `vekt(kappa, dt, h)` slik at den returnerer $r$ som et tall.

Regelen er $r=\kappa\,\Delta t/h^2$, altså `kappa` ganger `dt` delt på `h` i andre potens. Her er `kappa` temperaturledningstallet $\kappa$ i cm²/s, `dt` tidssteget $\Delta t$ i sekunder og `h` avstanden mellom punktene i cm, med $h>0$. Bruk `**` for potens. For eksempel skal `vekt(1, 1, 2)` gi 0,25, fordi $1\cdot 1/2^2=0{,}25$.

```{.py-exercise}
#| label: pde-rod-neighbour-weight
#| caption: Vekten til en nabo
#| task: "Nabovekten r fra fane 4.1 sier hvor mye hver nabo påvirker et punkt i ett tidssteg med Euler. Fullfør vekt(kappa, dt, h) slik at den returnerer r som et tall. Regelen er r = κΔt/h², altså kappa ganger dt delt på h i andre potens. Her er kappa temperaturledningstallet κ i cm²/s, dt tidssteget Δt i sekunder og h avstanden mellom punktene i cm, med h > 0. Bruk ** for potens. For eksempel skal vekt(1, 1, 2) gi 0,25, fordi 1·1/2² = 0,25."
def vekt(kappa, dt, h):
    # Regn ut nabovekten r og returner den.
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (0.25)) < 1e-8)(vekt(1, 1, 2)), "vekt(1, 1, 2) skal gi 1*1/2**2 = 0.25. Står h i andre potens i nevneren? Returnerer funksjonen tallet med return?"
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (0.5)) < 1e-8)(vekt(0.25, 2, 1)), "vekt(0.25, 2, 1) skal gi 0.25*2/1**2 = 0.5. Det er tidssteget på 2 sekunder i fane 4.3."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (0.8)) < 1e-8)(vekt(2, 0.1, 0.5)), "vekt(2, 0.1, 0.5) skal gi 2*0.1/0.5**2 = 0.8."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (0.00625)) < 1e-8)(vekt(0.5, 0.2, 4)), "vekt(0.5, 0.2, 4) skal gi 0.5*0.2/4**2 = 0.00625."

## RIGHT ##
def vekt(kappa, dt, h):
    return kappa*dt/h**2

## WRONG ##
def vekt(kappa, dt, h):
    return kappa*dt/h
```
#### 2. Midtvekten for flere tidssteg

I fane 4.3 skriver vi Euler-steget som $M_{\text{ny}}=r(V+H)+(1-2r)M$. Midtvekten $1-2r$ må ikke bli negativ, for da kan staven bli kaldere enn begge endene. Fullfør `midtvekter(kappa, h, tider)` slik at den lager en tabell over midtvekten for mange tidssteg på en gang.

Her er `kappa` temperaturledningstallet i cm²/s, `h` avstanden mellom punktene i cm og `tider` en liste eller en NumPy-array med tidssteg i sekunder. For hvert tidssteg `dt` i `tider` er $r$ lik `kappa` ganger `dt` delt på `h` i andre potens, som i oppgave 1, og midtvekten er $1-2r$. Gjør `tider` om til en NumPy-array med `np.array`. Da kan du regne ut alle midtvektene med ett uttrykk, uten løkke. Returner en NumPy-array med like mange tall som i `tider`.

For eksempel skal `midtvekter(0.25, 1, [1, 2, 3])` gi `[0.5, 0, -0.5]`, som når du prøver `dt` lik 1, 2 og 3 i fane 4.3. Med 3 sekunder blir midtvekten negativ.

```{.py-exercise}
#| label: pde-rod-centre-weights
#| caption: Midtvekten for flere tidssteg
#| task: "I fane 4.3 skriver vi Euler-steget som M_ny = r(V + H) + (1 - 2r)M. Midtvekten 1 - 2r må ikke bli negativ, for da kan staven bli kaldere enn begge endene. Fullfør midtvekter(kappa, h, tider) slik at den lager en tabell over midtvekten for mange tidssteg på en gang. Her er kappa temperaturledningstallet i cm²/s, h avstanden mellom punktene i cm og tider en liste eller en NumPy-array med tidssteg i sekunder. For hvert tidssteg dt i tider er r lik kappa ganger dt delt på h i andre potens, som i oppgave 1, og midtvekten er 1 - 2r. Gjør tider om til en NumPy-array med np.array. Da kan du regne ut alle midtvektene med ett uttrykk, uten løkke. Returner en NumPy-array med like mange tall som i tider. For eksempel skal midtvekter(0.25, 1, [1, 2, 3]) gi [0.5, 0, -0.5], som når du prøver dt lik 1, 2 og 3 i fane 4.3. Med 3 sekunder blir midtvekten negativ."
import numpy as np

def midtvekter(kappa, h, tider):
    # Gjør tider om til en NumPy-array.
    # Regn ut r og midtvekten for alle tidsstegene på en gang.
    # Returner midtvektene.
    pass

## TESTS ##
assert (lambda v, f: hasattr(v, "__len__") and len(v) == len(f) and all(isinstance(a, __import__("numbers").Real) and not isinstance(a, bool) and abs(a - b) < 1e-8 for a, b in zip(v, f)))(midtvekter(0.25, 1, [1, 2, 3]), [0.5, 0, -0.5]), "midtvekter(0.25, 1, [1, 2, 3]) skal gi [0.5, 0, -0.5], som i fane 4.3. Begge naboene har vekt r, så midtvekten er 1 - 2r."
assert (lambda v, f: hasattr(v, "__len__") and len(v) == len(f) and all(isinstance(a, __import__("numbers").Real) and not isinstance(a, bool) and abs(a - b) < 1e-8 for a, b in zip(v, f)))(midtvekter(1, 2, [0.5, 1, 2, 4]), [0.75, 0.5, 0, -1]), "midtvekter(1, 2, [0.5, 1, 2, 4]) skal gi fire tall, [0.75, 0.5, 0, -1]. Her er h = 2, så h**2 = 4."
assert (lambda v, f: hasattr(v, "__len__") and len(v) == len(f) and all(isinstance(a, __import__("numbers").Real) and not isinstance(a, bool) and abs(a - b) < 1e-8 for a, b in zip(v, f)))(midtvekter(0.1, 0.25, [0.125]), [0.6]), "midtvekter(0.1, 0.25, [0.125]) skal gi en array med ett tall, [0.6]. Returner en array med én midtvekt for hvert tidssteg, ikke bare ett tall."
assert (lambda v, f: hasattr(v, "__len__") and len(v) == len(f) and all(isinstance(a, __import__("numbers").Real) and not isinstance(a, bool) and abs(a - b) < 1e-8 for a, b in zip(v, f)))(midtvekter(0.4, 2, __import__("numpy").array([2.5, 5.0, 8.0, 10.0, 12.5])), [0.5, 0, -0.6, -1, -1.5]), "midtvekter(0.4, 2, np.array([2.5, 5.0, 8.0, 10.0, 12.5])) skal gi fem tall, [0.5, 0, -0.6, -1, -1.5]. Funksjonen skal også virke når tider allerede er en NumPy-array."

## RIGHT ##
import numpy as np

def midtvekter(kappa, h, tider):
    dt = np.array(tider)
    r = kappa*dt/h**2
    return 1 - 2*r

## WRONG ##
import numpy as np

def midtvekter(kappa, h, tider):
    dt = np.array(tider)
    r = kappa*dt/h**2
    return 1 - r
```
#### 3. Ett tidssteg for hele staven

I fane 4.1 lager vi en ny rad med temperaturer ett tidssteg senere. Fullfør `euler_steg(u, r)` slik at den gjør ett slikt steg for hele staven. Her er `u` en liste eller en NumPy-array med temperaturene nå (minst tre tall), og `r` er nabovekten. Returner en ny liste eller array med like mange tall:

- Endene holdes fast. Den nye raden har samme første og siste verdi som `u`.
- På hver indre plass `i` er den nye verdien $M+r(V-2M+H)$, der $V$ er `u[i-1]`, $M$ er `u[i]` og $H$ er `u[i+1]`.

Lag først en kopi med `u.copy()`. Gå så gjennom de indre plassene 1, 2, …, `len(u)-2` med en `for`-løkke, og skriv de nye verdiene inn i kopien. I fane 4.1 ga `range(1, 4)` plassene 1, 2 og 3 for en liste med fem tall. Sluttverdien 4 er ikke med. Her skal løkken virke for alle lengder av `u`, så sluttverdien må regnes ut fra `len(u)`. Ta $V$, $M$ og $H$ fra `u`, ikke fra kopien, slik at alle verdiene på høyre side er fra samme tid. Selve `u` skal ikke endres.

For eksempel skal `euler_steg([60, 20, 20, 20, 20], 0.25)` gi `[60, 30, 20, 20, 20]`. Det er raden etter 1 sekund i tabellen i fane 4.1.

```{.py-exercise}
#| label: pde-rod-euler-step
#| caption: Ett tidssteg for hele staven
#| task: "I fane 4.1 lager vi en ny rad med temperaturer ett tidssteg senere. Fullfør euler_steg(u, r) slik at den gjør ett slikt steg for hele staven. Her er u en liste eller en NumPy-array med temperaturene nå (minst tre tall), og r er nabovekten. Returner en ny liste eller array med like mange tall. Endene holdes fast. Den nye raden har samme første og siste verdi som u. På hver indre plass i er den nye verdien M + r(V - 2M + H), der V er u[i-1], M er u[i] og H er u[i+1]. Lag først en kopi med u.copy(). Gå så gjennom de indre plassene 1, 2, …, len(u)-2 med en for-løkke, og skriv de nye verdiene inn i kopien. I fane 4.1 ga range(1, 4) plassene 1, 2 og 3 for en liste med fem tall. Sluttverdien 4 er ikke med. Her skal løkken virke for alle lengder av u, så sluttverdien må regnes ut fra len(u). Ta V, M og H fra u, ikke fra kopien, slik at alle verdiene på høyre side er fra samme tid. Selve u skal ikke endres. For eksempel skal euler_steg([60, 20, 20, 20, 20], 0.25) gi [60, 30, 20, 20, 20]. Det er raden etter 1 sekund i tabellen i fane 4.1."
def euler_steg(u, r):
    # Lag en kopi av u til den nye raden.
    # Gå gjennom de indre plassene og regn ut ny verdi fra de gamle verdiene i u.
    # Returner den nye raden.
    pass

## TESTS ##
assert (lambda v, f: hasattr(v, "__len__") and len(v) == len(f) and all(isinstance(a, __import__("numbers").Real) and not isinstance(a, bool) and abs(a - b) < 1e-8 for a, b in zip(v, f)))(euler_steg([60, 20, 20, 20, 20], 0.25), [60, 30, 20, 20, 20]), "euler_steg([60, 20, 20, 20, 20], 0.25) skal gi [60, 30, 20, 20, 20], som etter 1 sekund i fane 4.1. Får du 22.5 på plass 2, har du brukt den nye verdien 30 i stedet for den gamle verdien 20 fra u."
assert (lambda v, f: hasattr(v, "__len__") and len(v) == len(f) and all(isinstance(a, __import__("numbers").Real) and not isinstance(a, bool) and abs(a - b) < 1e-8 for a, b in zip(v, f)))(euler_steg([20, 20, 20, 20, 20, 80, 20, 20, 20, 20, 20], 0.25), [20, 20, 20, 20, 35, 50, 35, 20, 20, 20, 20]), "euler_steg([20, 20, 20, 20, 20, 80, 20, 20, 20, 20, 20], 0.25) skal gi [20, 20, 20, 20, 35, 50, 35, 20, 20, 20, 20], som etter første steg i fane 4.2. Går løkken gjennom alle de indre plassene, fra 1 til len(u)-2?"
assert (lambda v, f: hasattr(v, "__len__") and len(v) == len(f) and all(isinstance(a, __import__("numbers").Real) and not isinstance(a, bool) and abs(a - b) < 1e-8 for a, b in zip(v, f)))(euler_steg([10.0, 30.0, 20.0, 50.0, 40.0], 0.1), [10, 27, 24, 46, 40]), "euler_steg([10.0, 30.0, 20.0, 50.0, 40.0], 0.1) skal gi [10, 27, 24, 46, 40]. Også plass 3, rett ved høyre ende, skal få en ny verdi."
assert (lambda v, f: hasattr(v, "__len__") and len(v) == len(f) and all(isinstance(a, __import__("numbers").Real) and not isinstance(a, bool) and abs(a - b) < 1e-8 for a, b in zip(v, f)))(euler_steg(__import__("numpy").array([0.0, 10.0, 40.0]), 0.1), [0, 12, 40]), "euler_steg skal også virke for en NumPy-array med bare ett indre punkt: euler_steg(np.array([0.0, 10.0, 40.0]), 0.1) skal gi [0, 12, 40]."
assert (lambda u: (lambda v: hasattr(v, "__len__") and len(v) == 6 and all(isinstance(a, __import__("numbers").Real) and not isinstance(a, bool) and abs(a - b) < 1e-8 for a, b in zip(v, [20, 20, 20, 20, 30, 60])) and u == [20, 20, 20, 20, 20, 60])(euler_steg(u, 0.25)))([20, 20, 20, 20, 20, 60]), "euler_steg([20, 20, 20, 20, 20, 60], 0.25) skal gi [20, 20, 20, 20, 30, 60], og listen u skal være uendret etter kallet. Lag en kopi med u.copy() og endre bare kopien."

## RIGHT ##
def euler_steg(u, r):
    ny = u.copy()
    for i in range(1, len(u)-1):
        ny[i] = u[i] + r*(u[i-1] - 2*u[i] + u[i+1])
    return ny

## WRONG ##
def euler_steg(u, r):
    ny = u
    for i in range(1, len(u)-1):
        ny[i] = u[i] + r*(u[i-1] - 2*u[i] + u[i+1])
    return ny
```
#### 4. Mange tidssteg med en varm flekk

I fane 4.2 følger vi en varm flekk på en stav med 11 punkter. Endene holdes på 20 °C, og midten (plass 5) starter på 80 °C. Funksjonen `varm_flekk(r, m)` skal ta `m` tidssteg med Euler og returnere en NumPy-array med de 11 temperaturene etter det siste steget. Her er `r` nabovekten og `m` et helt tall, $m\geq 1$.

Nå gir koden samme svar som etter ett steg, uansett hvor stor `m` er. For eksempel gir `varm_flekk(0.25, 2)` nå 50 grader i midten, akkurat som etter ett steg. Riktig svar er 42,5 grader i midten, fordi det andre steget skal starte fra temperaturene etter det første steget.

Rett løkken over tidsstegene slik at hvert nytt steg bygger på resultatet fra steget før, som i fane 4.2. Skriv gjerne `print(varm_flekk(0.25, 2))` under funksjonen for å sjekke.

```{.py-exercise}
#| label: pde-rod-hot-spot-steps
#| caption: Mange tidssteg med en varm flekk
#| task: "I fane 4.2 følger vi en varm flekk på en stav med 11 punkter. Endene holdes på 20 °C, og midten (plass 5) starter på 80 °C. Funksjonen varm_flekk(r, m) skal ta m tidssteg med Euler og returnere en NumPy-array med de 11 temperaturene etter det siste steget. Her er r nabovekten og m et helt tall, m ≥ 1. Nå gir koden samme svar som etter ett steg, uansett hvor stor m er. For eksempel gir varm_flekk(0.25, 2) nå 50 grader i midten, akkurat som etter ett steg. Riktig svar er 42,5 grader i midten, fordi det andre steget skal starte fra temperaturene etter det første steget. Rett løkken over tidsstegene slik at hvert nytt steg bygger på resultatet fra steget før, som i fane 4.2. Skriv gjerne print(varm_flekk(0.25, 2)) under funksjonen for å sjekke."
import numpy as np

def varm_flekk(r, m):
    u = np.zeros(11) + 20
    u[5] = 80
    for steg in range(m):
        ny_rad = u.copy()
        for i in range(1, 10):
            ny_rad[i] = u[i] + r*(u[i-1] - 2*u[i] + u[i+1])
    return ny_rad

## TESTS ##
assert (lambda v, f: hasattr(v, "__len__") and len(v) == len(f) and all(isinstance(a, __import__("numbers").Real) and not isinstance(a, bool) and abs(a - b) < 1e-8 for a, b in zip(v, f)))(varm_flekk(0.25, 2), [20, 20, 20, 23.75, 35, 42.5, 35, 23.75, 20, 20, 20]), "varm_flekk(0.25, 2) skal gi [20, 20, 20, 23.75, 35, 42.5, 35, 23.75, 20, 20, 20]. Det andre steget skal starte fra temperaturene etter det første steget, ikke fra startverdiene."
assert all((lambda v, f: hasattr(v, "__len__") and len(v) == len(f) and all(isinstance(a, __import__("numbers").Real) and not isinstance(a, bool) and abs(a - b) < 1e-8 for a, b in zip(v, f)))(varm_flekk(r, 1), f) for r, f in ((0.25, [20, 20, 20, 20, 35, 50, 35, 20, 20, 20, 20]), (0.1, [20, 20, 20, 20, 26, 68, 26, 20, 20, 20, 20]))), "Etter ett steg skal varm_flekk(0.25, 1) gi 50 i midten og 35 på hver side, som i fane 4.2. varm_flekk(0.1, 1) skal gi 68 i midten og 26 på hver side."
assert (lambda v, f: hasattr(v, "__len__") and len(v) == len(f) and all(isinstance(a, __import__("numbers").Real) and not isinstance(a, bool) and abs(a - b) < 1e-8 for a, b in zip(v, f)))(varm_flekk(0.1, 4), [20, 20.006, 20.192, 22.328, 32.864, 49.22, 32.864, 22.328, 20.192, 20.006, 20]), "varm_flekk(0.1, 4) skal gi [20, 20.006, 20.192, 22.328, 32.864, 49.22, 32.864, 22.328, 20.192, 20.006, 20]. Etter fire steg har varmen nådd plass 1 og plass 9, rett ved endene."
assert (lambda v, f: hasattr(v, "__len__") and len(v) == len(f) and all(isinstance(a, __import__("numbers").Real) and not isinstance(a, bool) and abs(a - b) < 1e-5 for a, b in zip(v, f)))(varm_flekk(0.25, 40), [20, 21.375492, 22.617031, 23.603208, 24.236942, 24.455432, 24.236942, 23.603208, 22.617031, 21.375492, 20]), "varm_flekk(0.25, 40) skal gi omtrent 24.4554 grader i midten. Det er den siste kurven i filmen i fane 4.2."
assert (lambda v: hasattr(v, "__len__") and len(v) == 11 and all(abs(a - 20) < 0.01 for a in v))(varm_flekk(0.25, 400)), "Etter 400 steg skal varm_flekk(0.25, 400) gi nesten 20 grader overalt, med avvik under 0.01. Varmen forsvinner ut gjennom endene (fane 4.2)."

## RIGHT ##
import numpy as np

def varm_flekk(r, m):
    u = np.zeros(11) + 20
    u[5] = 80
    for steg in range(m):
        ny_rad = u.copy()
        for i in range(1, 10):
            ny_rad[i] = u[i] + r*(u[i-1] - 2*u[i] + u[i+1])
        u = ny_rad
    return u

## WRONG ##
import numpy as np

def varm_flekk(r, m):
    u = np.zeros(11) + 20
    u[5] = 80
    for steg in range(m):
        ny_rad = u.copy()
        for i in range(1, 10):
            ny_rad[i] = u[i] + r*(u[i-1] - 2*u[i] + u[i+1])
    u = ny_rad
    return u
```
#### 5. Den største feilen ved T = 4 s

I fane 4.4 måler vi feilen i Euler-beregningen for staven fra uke 1. Staven er 4 cm lang, begge endene holdes på 20 °C og $\kappa=0{,}25$ cm²/s. Den nøyaktige løsningen er $u(x,t)=20+40e^{-bt}\sin(kx)$ med $k=\pi/4$ og $b=\kappa k^2$. Funksjonen `storste_feil(n, m)` bruker `n` intervaller langs staven og `m` tidssteg fram til $T=4$ s. Den skal returnere den største absolutte feilen i gitterpunktene ved $T=4$ s, som et tall i grader. Her er `n` og `m` hele tall, med $n\geq 2$.

Nå gir `storste_feil(8, 16)` omtrent 7,05 grader, og feilen blir bare halvert når du bytter til `(16, 64)`. Riktig program gir omtrent 0,086 grader for `(8, 16)` og 0,021 grader for `(16, 64)`, altså omtrent en firedel, som i fane 4.4.

Legg inn `print(u)` og `print(eksakt)` rett før `return`, og skriv `storste_feil(8, 16)` under funksjonen. Startprofilen er symmetrisk om midten av staven, men `u` på slutten er det ikke. Én av de indre verdiene endrer seg aldri. Rett programmet slik at alle de indre punktene får en ny verdi i hvert tidssteg.

```{.py-exercise}
#| label: pde-rod-largest-error
#| caption: Den største feilen ved T = 4 s
#| task: "I fane 4.4 måler vi feilen i Euler-beregningen for staven fra uke 1. Staven er 4 cm lang, begge endene holdes på 20 °C og κ = 0,25 cm²/s. Den nøyaktige løsningen er u(x,t) = 20 + 40e^(-bt) sin(kx) med k = π/4 og b = κk². Funksjonen storste_feil(n, m) bruker n intervaller langs staven og m tidssteg fram til T = 4 s. Den skal returnere den største absolutte feilen i gitterpunktene ved T = 4 s, som et tall i grader. Her er n og m hele tall, med n ≥ 2. Nå gir storste_feil(8, 16) omtrent 7,05 grader, og feilen blir bare halvert når du bytter til (16, 64). Riktig program gir omtrent 0,086 grader for (8, 16) og 0,021 grader for (16, 64), altså omtrent en firedel, som i fane 4.4. Legg inn print(u) og print(eksakt) rett før return, og skriv storste_feil(8, 16) under funksjonen. Startprofilen er symmetrisk om midten av staven, men u på slutten er det ikke. Én av de indre verdiene endrer seg aldri. Rett programmet slik at alle de indre punktene får en ny verdi i hvert tidssteg."
import numpy as np

def storste_feil(n, m):
    T = 4
    kappa = 0.25
    h = 4/n
    dt = T/m
    r = kappa*dt/h**2
    k = np.pi/4
    x = np.linspace(0, 4, n+1)
    u = 20 + 40*np.sin(k*x)
    u[0] = u[-1] = 20
    for steg in range(m):
        ny_rad = u.copy()
        for i in range(1, n-1):
            ny_rad[i] = u[i] + r*(u[i-1] - 2*u[i] + u[i+1])
        u = ny_rad
    eksakt = 20 + 40*np.exp(-kappa*k**2*T)*np.sin(k*x)
    return max(abs(u - eksakt))

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (0.086273766701666)) < 1e-6)(storste_feil(8, 16)), "storste_feil(8, 16) skal gi omtrent 0.0863 grader. Får du omtrent 7.05, får ett av de indre punktene aldri en ny verdi. Med n = 8 er de indre punktene plass 1 til 7."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (0.021433642276655)) < 1e-6)(storste_feil(16, 64)), "storste_feil(16, 64) skal gi omtrent 0.0214 grader, omtrent en firedel av feilen for (8, 16), som i fane 4.4."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (0.354057714853674)) < 1e-6)(storste_feil(4, 4)), "storste_feil(4, 4) skal gi omtrent 0.354 grader. Da er h = 1 cm og dt = 1 s, og de indre punktene er plass 1, 2 og 3."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (0.155131725351808)) < 1e-6)(storste_feil(8, 256)), "storste_feil(8, 256) skal gi omtrent 0.155 grader. Flere tidssteg alene fjerner ikke feilen fra differansen i rom (fane 4.4)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (0.005350063982519)) < 1e-6)(storste_feil(32, 256)), "storste_feil(32, 256) skal gi omtrent 0.00535 grader, igjen omtrent en firedel av feilen for (16, 64)."

## RIGHT ##
import numpy as np

def storste_feil(n, m):
    T = 4
    kappa = 0.25
    h = 4/n
    dt = T/m
    r = kappa*dt/h**2
    k = np.pi/4
    x = np.linspace(0, 4, n+1)
    u = 20 + 40*np.sin(k*x)
    u[0] = u[-1] = 20
    for steg in range(m):
        ny_rad = u.copy()
        for i in range(1, n):
            ny_rad[i] = u[i] + r*(u[i-1] - 2*u[i] + u[i+1])
        u = ny_rad
    eksakt = 20 + 40*np.exp(-kappa*k**2*T)*np.sin(k*x)
    return max(abs(u - eksakt))

## WRONG ##
import numpy as np

def storste_feil(n, m):
    T = 4
    kappa = 0.25
    h = 4/n
    dt = T/m
    r = kappa*dt/h**2
    k = np.pi/4
    x = np.linspace(0, 4, n+1)
    u = 20 + 40*np.sin(k*x)
    u[0] = u[-1] = 20
    for steg in range(m):
        ny_rad = u.copy()
        for i in range(2, n):
            ny_rad[i] = u[i] + r*(u[i-1] - 2*u[i] + u[i+1])
        u = ny_rad
    eksakt = 20 + 40*np.exp(-kappa*k**2*T)*np.sin(k*x)
    return max(abs(u - eksakt))
```
#### 6. Trygt eller for stort tidssteg

Vi bruker eksplisitt Euler for varmeligningen. Bruk stabilitetsregelen fra fane 4.3, og avgjør for hvert valg av $\kappa$, $h$ og $\Delta t$ om tidssteget er trygt.

```{.math-exercise}
#| label: pde-rod-safe-steps
#| partial-credit: true
#| tests: |
#|   - name: every choice in the right column
#|     answers: {steg: {"Trygt tidssteg": [a, c, f], "For stort tidssteg": [b, d, e]}}
#|     expect: correct
#|   - name: the same columns in another order inside
#|     answers: {steg: {"Trygt tidssteg": [f, a, c], "For stort tidssteg": [e, b, d]}}
#|     expect: correct
#|   - name: the finer grid with the same step taken as safe
#|     answers: {steg: {"Trygt tidssteg": [a, b, c, f], "For stort tidssteg": [d, e]}}
#|     expect: partial
#|   - name: the limit r = 1/2 taken as too large
#|     answers: {steg: {"Trygt tidssteg": [c, f], "For stort tidssteg": [a, b, d, e]}}
#|     expect: partial
#|   - name: h not squared in r
#|     answers: {steg: {"Trygt tidssteg": [a, b, c, e], "For stort tidssteg": [d, f]}}
#|     expect: wrong
#|   - name: r up to 1 taken as safe
#|     answers: {steg: {"Trygt tidssteg": [a, b, c, d, e, f], "For stort tidssteg": []}}
#|     expect: wrong
Dra hvert valg til riktig kolonne.

::: {.parsons #steg columns="Trygt tidssteg|For stort tidssteg"}
- a: $\kappa=0{,}25$ cm²/s, $h=1$ cm, $\Delta t=2$ s
- b: $\kappa=0{,}25$ cm²/s, $h=0{,}5$ cm, $\Delta t=1$ s
- c: $\kappa=0{,}10$ cm²/s, $h=0{,}5$ cm, $\Delta t=1$ s
- d: $\kappa=0{,}25$ cm²/s, $h=1$ cm, $\Delta t=3$ s
- e: $\kappa=0{,}40$ cm²/s, $h=0{,}5$ cm, $\Delta t=0{,}5$ s
- f: $\kappa=0{,}40$ cm²/s, $h=2$ cm, $\Delta t=4$ s
:::
#| answer: {"Trygt tidssteg": [a, c, f], "For stort tidssteg": [b, d, e]}
```

### 7. Feilsøking – En skjev temperaturprofil {#debugging}

**Startkoden har én feil.** Bruk **Kjør** for å prøve programmet. Denne oppgaven gir ikke poeng.

Vi starter med en symmetrisk varm flekk. Begge ender holdes ved 20 grader og nabovekten er 0,25. Etter ett steg skal begge naboene til midten ha samme temperatur. Finn ut hvorfor den ene blir varmere, og rett programmet. Kjør også med 60 grader i midten.

```{.pyodide-python}
#| label: pde-rod-debug
#| task: "Vi starter med en symmetrisk varm flekk. Begge ender holdes ved 20 grader og nabovekten er 0,25. Etter ett steg skal begge naboene til midten ha samme temperatur. Finn ut hvorfor den ene blir varmere, og rett programmet. Kjør også med 60 grader i midten. Hjelp studenten med å undersøke feilen uten å gi den rettede koden."
#| feedback-policy: basic-python
# Feilsøking. Startkoden har én feil.
u = [20, 20, 80, 20, 20]
neste = u.copy()
for i in range(1, 4):
    neste[i] = u[i] + 0.25*(neste[i-1]-2*u[i]+u[i+1])
print(neste)
```
