### Temperaturen i en plate

De fem første oppgavene er uavhengige av hverandre. Bruk `return` for å gi svaret tilbake. **Sjekk** tester svaret ditt med flere verdier. I [oppgave 6](#debugging) skal du finne og rette en feil i et program.

**Oppgave 1–3 · Fyll ut funksjonen**

Behold linjen som begynner med `def`. Bytt ut `pass` med din egen kode. Behold innrykket på fire mellomrom.

#### 1. Største stabile tidssteg

Før vi tar tidssteg med forlengs Euler, må vi vite hvor stort tidssteget kan være. Fullfør `dt_maks(dx, dy)` som returnerer det største tidssteget $\Delta t$ som oppfyller stabilitetsbetingelsen fra fane 8.2,

$$
\Delta t\left(\frac{1}{(\Delta x)^2}+\frac{1}{(\Delta y)^2}\right)\leq\frac12.
$$

Det største tidssteget får vi ved å dele $1/2$ på summen i parentesen:

$$
\Delta t_{\text{maks}}=\frac{1/2}{1/(\Delta x)^2+1/(\Delta y)^2}.
$$

Her er `dx` og `dy` romstegene $\Delta x$ og $\Delta y$, begge positive tall. Returner ett tall. For eksempel skal `dt_maks(0.5, 0.5)` gi $0{,}5/(4+4)=0{,}0625$. Med `dt_maks(1/21, 1/21)` får du grensen $1/1764$ fra fane 8.2.

```{.py-exercise}
#| label: pde-heat2d-max-time-step
#| caption: Største stabile tidssteg
#| task: "Før vi tar tidssteg med forlengs Euler, må vi vite hvor stort tidssteget kan være. Fullfør dt_maks(dx, dy) som returnerer det største tidssteget dt som oppfyller stabilitetsbetingelsen fra fane 8.2, dt*(1/dx^2 + 1/dy^2) <= 1/2. Det største tidssteget får vi ved å dele 1/2 på summen i parentesen: dt_maks = (1/2)/(1/dx^2 + 1/dy^2). Her er dx og dy romstegene, begge positive tall. Returner ett tall. For eksempel skal dt_maks(0.5, 0.5) gi 0,5/(4 + 4) = 0,0625. Med dt_maks(1/21, 1/21) får du grensen 1/1764 fra fane 8.2."
def dt_maks(dx, dy):
    # Regn ut summen i parentesen i betingelsen.
    # Returner 1/2 delt på denne summen.
    pass

## TESTS ##
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (0.0625)) < 1e-8)(dt_maks(0.5, 0.5)), "Del 1/2 på summen 1/dx**2 + 1/dy**2. `dt_maks(0.5, 0.5)` skal gi 0.5/(4 + 4) = 0.0625."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (1/1764)) < 1e-8)(dt_maks(1/21, 1/21)), "`dt_maks(1/21, 1/21)` skal gi grensen 1/1764 ≈ 0.000567 fra fane 8.2."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (0.025)) < 1e-8)(dt_maks(0.5, 0.25)), "Når dx og dy er ulike, teller begge retningene. `dt_maks(0.5, 0.25)` skal gi 0.5/(4 + 16) = 0.025."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (0.004)) < 1e-8)(dt_maks(0.1, 0.2)), "`dt_maks(0.1, 0.2)` skal gi 0.5/(100 + 25) = 0.004."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (0.4)) < 1e-8)(dt_maks(1, 2)), "`dt_maks(1, 2)` skal gi 0.5/(1 + 0.25) = 0.4."

## RIGHT ##
def dt_maks(dx, dy):
    summen = 1/dx**2 + 1/dy**2
    return 0.5/summen

## WRONG ##
def dt_maks(dx, dy):
    return 0.5*(dx**2 + dy**2)
```
#### 2. Temperaturen på rutenettet ved start

I fane 8.1 har platen starttemperaturen $u(x,y,0)=y$ inne i platen, mens kanten holder randverdiene: $\sin(\pi x)$ langs den øvre kanten $y=1$ og 0 langs de tre andre kantene. Fullfør `startgitter(m, n)` som lager en tabell med temperaturen i alle punktene på rutenettet ved start, kanten medregnet. Her er `m` og `n` antall indre punkter i $x$- og $y$-retning, begge hele tall, minst 1.

NumPy er importert som `np`. Lag `x = np.linspace(0, 1, m + 2)` og `y = np.linspace(0, 1, n + 2)` som i fane 8.1, og start med `U = np.zeros((m + 2, n + 2))`, slik `U_full` lages i fane 7.4. Som i fane 8.2 kommer $x$ først: `U[i, j]` er temperaturen i punktet `(x[i], y[j])`. Sett så

- `U[i, j] = y[j]` i alle de indre punktene, altså for `i` i `range(1, m + 1)` og `j` i `range(1, n + 1)`. Bruk to `for`-løkker inni hverandre.
- den siste kolonnen `U[:, -1]` lik $\sin(\pi x)$, altså `U[i, -1]` lik $\sin(\pi x_i)$ for alle `i`. Den siste kolonnen er den øvre kanten $y=1$. Bruk `np.sin` og `np.pi`.

De tre andre kantene er allerede 0, fordi `U` startet med nuller. Returner `U`, en NumPy-array med `m + 2` rader og `n + 2` kolonner. For eksempel skal `startgitter(1, 2)` gi `[[0, 0, 0, 0], [0, 1/3, 2/3, 1], [0, 0, 0, 0]]`. Den midterste raden er linjen $x=1/2$. Der er temperaturen $1/3$ og $2/3$ inne i platen og $\sin(\pi/2)=1$ på den øvre kanten. I tabellen ser du spranget fra fane 8.1: rett innenfor venstre kant er temperaturen $y$, men på selve kanten er den 0.

```{.py-exercise}
#| label: pde-heat2d-initial-grid
#| caption: Temperaturen på rutenettet ved start
#| task: "I fane 8.1 har platen starttemperaturen u(x,y,0) = y inne i platen, mens kanten holder randverdiene: sin(pi*x) langs den øvre kanten y = 1 og 0 langs de tre andre kantene. Fullfør startgitter(m, n) som lager en tabell med temperaturen i alle punktene på rutenettet ved start, kanten medregnet. Her er m og n antall indre punkter i x- og y-retning, begge hele tall, minst 1. NumPy er importert som np. Lag x = np.linspace(0, 1, m + 2) og y = np.linspace(0, 1, n + 2) som i fane 8.1, og start med U = np.zeros((m + 2, n + 2)), slik U_full lages i fane 7.4. Som i fane 8.2 kommer x først: U[i, j] er temperaturen i punktet (x[i], y[j]). Sett så U[i, j] = y[j] i alle de indre punktene, altså for i i range(1, m + 1) og j i range(1, n + 1). Bruk to for-løkker inni hverandre. Sett så den siste kolonnen U[:, -1] lik sin(pi*x), altså U[i, -1] lik sin(pi*x_i) for alle i. Den siste kolonnen er den øvre kanten y = 1. Bruk np.sin og np.pi. De tre andre kantene er allerede 0, fordi U startet med nuller. Returner U, en NumPy-array med m + 2 rader og n + 2 kolonner. For eksempel skal startgitter(1, 2) gi [[0, 0, 0, 0], [0, 1/3, 2/3, 1], [0, 0, 0, 0]]. Den midterste raden er linjen x = 1/2. Der er temperaturen 1/3 og 2/3 inne i platen og sin(pi/2) = 1 på den øvre kanten. I tabellen ser du spranget fra fane 8.1: rett innenfor venstre kant er temperaturen y, men på selve kanten er den 0."
import numpy as np

def startgitter(m, n):
    # Lag x, y og en tabell U med nuller.
    # Sett starttemperaturen y[j] i alle de indre punktene.
    # Sett sinuskurven i den øvre kanten, og returner U.
    pass

## TESTS ##
assert (lambda np=__import__("numpy"): (lambda resultat, fasit: np.shape(resultat) == np.shape(fasit) and np.allclose(np.asarray(resultat, dtype=float), fasit, rtol=0, atol=1e-8))(startgitter(1, 2), [[0, 0, 0, 0], [0, 1/3, 2/3, 1], [0, 0, 0, 0]]))(), "Inne i platen er U[i, j] = y[j], og den øvre kanten er siste kolonne med sin(πx). `startgitter(1, 2)` skal gi [[0, 0, 0, 0], [0, 1/3, 2/3, 1], [0, 0, 0, 0]]."
assert (lambda np=__import__("numpy"): np.shape(startgitter(3, 2)) == (5, 4))(), "Med x først skal tabellen ha m + 2 rader og n + 2 kolonner. `startgitter(3, 2)` skal ha 5 rader og 4 kolonner."
assert (lambda np=__import__("numpy"): (lambda resultat: np.shape(resultat) == (5, 4) and np.allclose(np.asarray(resultat, dtype=float)[1:-1, 1:-1], [[1/3, 2/3], [1/3, 2/3], [1/3, 2/3]], rtol=0, atol=1e-8))(startgitter(3, 2)))(), "I de indre punktene er U[i, j] = y[j]. I `startgitter(3, 2)` skal hver indre rad, U[i, 1:-1], være [1/3, 2/3]."
assert (lambda np=__import__("numpy"): (lambda resultat: np.shape(resultat) == (5, 4) and (lambda U: np.allclose(U[:, -1], np.sin(np.pi*np.linspace(0, 1, 5)), rtol=0, atol=1e-8) and np.allclose(U[:, 0], 0, rtol=0, atol=1e-8) and np.allclose(U[0, :], 0, rtol=0, atol=1e-8) and np.allclose(U[-1, :], 0, rtol=0, atol=1e-8))(np.asarray(resultat, dtype=float)))(startgitter(3, 2)))(), "Den øvre kanten er siste kolonne, U[:, -1] = sin(πx), og de tre andre kantene er 0. I `startgitter(3, 2)` skal siste kolonne være [0, 0.707, 1, 0.707, 0], og første kolonne, første rad og siste rad skal bare inneholde 0."
assert (lambda np=__import__("numpy"): (lambda resultat, fasit: np.shape(resultat) == np.shape(fasit) and np.allclose(np.asarray(resultat, dtype=float), fasit, rtol=0, atol=1e-8))(startgitter(2, 3), [[0, 0, 0, 0, 0], [0, 0.25, 0.5, 0.75, np.sin(np.pi/3)], [0, 0.25, 0.5, 0.75, np.sin(2*np.pi/3)], [0, 0, 0, 0, 0]]))(), "`startgitter(2, 3)` skal ha 4 rader og 5 kolonner, med [0.25, 0.5, 0.75] inne i hver indre rad og siste kolonne [0, 0.866, 0.866, 0]."

## RIGHT ##
import numpy as np

def startgitter(m, n):
    x = np.linspace(0, 1, m + 2)
    y = np.linspace(0, 1, n + 2)
    U = np.zeros((m + 2, n + 2))
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            U[i, j] = y[j]
    U[:, -1] = np.sin(np.pi * x)
    return U

## WRONG ##
import numpy as np

def startgitter(m, n):
    x = np.linspace(0, 1, m + 2)
    y = np.linspace(0, 1, n + 2)
    U = np.zeros((m + 2, n + 2))
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            U[i, j] = y[j]
    U[-1, :] = np.sin(np.pi * y)
    return U
```
#### 3. Når er platen i ro?

I fane 8.2 nærmer temperaturen seg en likevekt der den nesten ikke endrer seg lenger. Fullfør `rolig(u, tol)` som finner det første tidssteget der ingen av temperaturene endrer seg med `tol` eller mer. Her er `u` en NumPy-array med én rad for hvert tidspunkt, slik `u` fra `euler` i fane 8.2. Rad `k` er `u[k]` og inneholder temperaturene i alle de indre punktene etter `k` tidssteg. Rad 0 er starten. `tol` er et positivt tall.

NumPy er importert som `np`. Gå gjennom `k = 1, 2, 3, ...` til og med siste rad med en `for`-løkke over `range(1, len(u))`. For hver `k` finner du den største absolutte endringen fra rad `k - 1` til rad `k`. Bruk `np.abs` og `np.max` på forskjellen `u[k] - u[k - 1]`, slik vi fant den største feilen i fane 7.4. Returner `k` med en gang denne endringen er mindre enn `tol`. Svaret er et heltall. Du kan gå ut fra at en slik rad finnes.

For eksempel er `u = np.array([[1.0, 0.5], [0.6, 0.3], [0.52, 0.29], [0.5, 0.28]])`. Fra rad 0 til rad 1 endrer temperaturene seg med 0,4 og 0,2, så den største endringen er 0,4. Fra rad 1 til rad 2 er den største endringen 0,08, og fra rad 2 til rad 3 er den 0,02. Derfor skal `rolig(u, 0.05)` gi 3.

```{.py-exercise}
#| label: pde-heat2d-settling-time
#| caption: Når er platen i ro?
#| task: "I fane 8.2 nærmer temperaturen seg en likevekt der den nesten ikke endrer seg lenger. Fullfør rolig(u, tol) som finner det første tidssteget der ingen av temperaturene endrer seg med tol eller mer. Her er u en NumPy-array med én rad for hvert tidspunkt, slik u fra euler i fane 8.2. Rad k er u[k] og inneholder temperaturene i alle de indre punktene etter k tidssteg. Rad 0 er starten. tol er et positivt tall. NumPy er importert som np. Gå gjennom k = 1, 2, 3, ... til og med siste rad med en for-løkke over range(1, len(u)). For hver k finner du den største absolutte endringen fra rad k - 1 til rad k. Bruk np.abs og np.max på forskjellen u[k] - u[k - 1], slik vi fant den største feilen i fane 7.4. Returner k med en gang denne endringen er mindre enn tol. Svaret er et heltall. Du kan gå ut fra at en slik rad finnes. For eksempel er u = np.array([[1.0, 0.5], [0.6, 0.3], [0.52, 0.29], [0.5, 0.28]]). Fra rad 0 til rad 1 endrer temperaturene seg med 0,4 og 0,2, så den største endringen er 0,4. Fra rad 1 til rad 2 er den største endringen 0,08, og fra rad 2 til rad 3 er den 0,02. Derfor skal rolig(u, 0.05) gi 3."
import numpy as np

def rolig(u, tol):
    # Gå gjennom k = 1, 2, 3, ... til og med siste rad i u.
    # Finn den største absolutte endringen fra rad k - 1 til rad k.
    # Returner k første gang denne endringen er mindre enn tol.
    pass

## TESTS ##
assert (lambda np=__import__("numpy"): (lambda resultat, fasit: isinstance(resultat, __import__("numbers").Integral) and not isinstance(resultat, bool) and resultat == fasit)(rolig(np.array([[1.0, 0.5], [0.6, 0.3], [0.52, 0.29], [0.5, 0.28]]), 0.05), 3))(), "Sammenlign hver rad med raden rett før, og returner første k der den største absolutte endringen er mindre enn tol. `rolig(u, 0.05)` med u fra eksempelet skal gi 3."
assert (lambda np=__import__("numpy"): (lambda resultat, fasit: isinstance(resultat, __import__("numbers").Integral) and not isinstance(resultat, bool) and resultat == fasit)(rolig(np.array([[1.0, 0.0, 0.0], [1.0, 0.4, 0.0], [1.0, 0.65, 0.02], [1.0, 0.71, 0.08], [1.0, 0.72, 0.09]]), 0.1), 3) and (lambda resultat, fasit: isinstance(resultat, __import__("numbers").Integral) and not isinstance(resultat, bool) and resultat == fasit)(rolig(np.array([[1.0, 0.0, 0.0], [1.0, 0.4, 0.0], [1.0, 0.65, 0.02], [1.0, 0.71, 0.08], [1.0, 0.72, 0.09]]), 0.75), 1))(), "Sammenlign med raden rett før, ikke med starten, og stopp første gang den største endringen er liten nok. Med H = np.array([[1.0, 0.0, 0.0], [1.0, 0.4, 0.0], [1.0, 0.65, 0.02], [1.0, 0.71, 0.08], [1.0, 0.72, 0.09]]) skal `rolig(H, 0.1)` gi 3 og `rolig(H, 0.75)` gi 1."
assert (lambda np=__import__("numpy"): (lambda resultat, fasit: isinstance(resultat, __import__("numbers").Integral) and not isinstance(resultat, bool) and resultat == fasit)(rolig(np.array([[1.0, 1.0, 1.0, 1.0], [0.9, 1.0, 1.01, 1.0], [0.88, 1.02, 1.03, 0.98], [0.87, 1.03, 1.04, 0.97]]), 0.05), 2))(), "Alle punktene skal ha endret seg mindre enn tol, også de som blir kaldere. Bruk den største absolutte endringen, ikke summen eller gjennomsnittet. `rolig(np.array([[1.0, 1.0, 1.0, 1.0], [0.9, 1.0, 1.01, 1.0], [0.88, 1.02, 1.03, 0.98], [0.87, 1.03, 1.04, 0.97]]), 0.05)` skal gi 2."
assert (lambda np=__import__("numpy"): (lambda P: (lambda resultat, fasit: isinstance(resultat, __import__("numbers").Integral) and not isinstance(resultat, bool) and resultat == fasit)(rolig(P, 0.001), 23) and (lambda resultat, fasit: isinstance(resultat, __import__("numbers").Integral) and not isinstance(resultat, bool) and resultat == fasit)(rolig(P, 0.3), 1))(np.array([[0.25 + 0.25*0.84**k] for k in range(40)])))(), "En plate med ett indre punkt kjøles ned mot likevekten 0.25. Med P = np.array([[0.25 + 0.25*0.84**k] for k in range(40)]) skal `rolig(P, 0.001)` gi 23 og `rolig(P, 0.3)` gi 1."
assert (lambda np=__import__("numpy"): (lambda resultat, fasit: isinstance(resultat, __import__("numbers").Integral) and not isinstance(resultat, bool) and resultat == fasit)(rolig(np.array([[2.0, 3.0], [2.03, 2.97], [2.0, 3.0]]), 0.05), 1))(), "Svaret kan være k = 1, så løkken skal begynne på k = 1. `rolig(np.array([[2.0, 3.0], [2.03, 2.97], [2.0, 3.0]]), 0.05)` skal gi 1."

## RIGHT ##
import numpy as np

def rolig(u, tol):
    for k in range(1, len(u)):
        endring = np.max(np.abs(u[k] - u[k - 1]))
        if endring < tol:
            return k

## WRONG ##
import numpy as np

def rolig(u, tol):
    for k in range(1, len(u)):
        endring = np.max(u[k] - u[k - 1])
        if endring < tol:
            return k
```
**Oppgave 4–5 · Endre startkoden**

#### 4. Fra stav til plate

I fane 8.2 bidrar naboene i begge retninger når vi tar ett steg med forlengs Euler. Funksjonen `platesteg(U, dt, dx, dy)` skal ta ett slikt steg direkte på rutenettet og returnere en ny NumPy-array med temperaturene etter tidssteget `dt`. `U` er en NumPy-array med desimaltall der `U[i, j]` er temperaturen i punktet $(x_i, y_j)$, med $x$ først som i fane 8.2. Første og siste rad og første og siste kolonne er kanten. Der står temperaturen fast. `dx` og `dy` er romstegene $\Delta x$ og $\Delta y$.

Nå bruker koden bare naboene i $x$-retningen, slik vi gjorde for staven i kapittel 6. I platen er $u_t=u_{xx}+u_{yy}$. Legg til den andrederiverte i $y$-retningen inne i løkken,

$$
u_{yy}\approx\frac{U_{i,j-1}-2U_{i,j}+U_{i,j+1}}{(\Delta y)^2},
$$

og bruk $U_{i,j}+\Delta t\,(u_{xx}+u_{yy})$ som ny verdi. Naboene i $y$-retningen har samme `i` og en `j` som er én mindre eller én større.

For eksempel er `U = np.array([[0.0, 0.0, 0.0], [0.0, 1.0, 0.0], [0.0, 0.0, 0.0]])` en plate med ett indre punkt. Nå gir `platesteg(U, 0.1, 1, 1)` verdien 0,8 i midten. Det skal gi 0,6, fordi $1+0{,}1\cdot(-2-2)=0{,}6$. Kanten skal fortsatt være 0.

```{.py-exercise}
#| label: pde-heat2d-plate-step
#| caption: Fra stav til plate
#| task: "I fane 8.2 bidrar naboene i begge retninger når vi tar ett steg med forlengs Euler. Funksjonen platesteg(U, dt, dx, dy) skal ta ett slikt steg direkte på rutenettet og returnere en ny NumPy-array med temperaturene etter tidssteget dt. U er en NumPy-array med desimaltall der U[i, j] er temperaturen i punktet (x_i, y_j), med x først som i fane 8.2. Første og siste rad og første og siste kolonne er kanten. Der står temperaturen fast. dx og dy er romstegene. Nå bruker koden bare naboene i x-retningen, slik vi gjorde for staven i kapittel 6. I platen er u_t = u_xx + u_yy. Legg til den andrederiverte i y-retningen inne i løkken, uyy = (U[i, j-1] - 2*U[i, j] + U[i, j+1])/dy^2, og bruk U[i, j] + dt*(uxx + uyy) som ny verdi. Naboene i y-retningen har samme i og en j som er én mindre eller én større. For eksempel er U = np.array([[0.0, 0.0, 0.0], [0.0, 1.0, 0.0], [0.0, 0.0, 0.0]]) en plate med ett indre punkt. Nå gir platesteg(U, 0.1, 1, 1) verdien 0,8 i midten. Det skal gi 0,6, fordi 1 + 0,1*(-2 - 2) = 0,6. Kanten skal fortsatt være 0."
import numpy as np

def platesteg(U, dt, dx, dy):
    # En kopi av U. Kanten blir med uendret.
    ny = np.copy(U)
    for i in range(1, U.shape[0] - 1):
        for j in range(1, U.shape[1] - 1):
            # Andrederivert i x-retningen, som for staven
            uxx = (U[i - 1, j] - 2*U[i, j] + U[i + 1, j]) / dx**2
            ny[i, j] = U[i, j] + dt*uxx
    return ny

## TESTS ##
assert (lambda np=__import__("numpy"): (lambda resultat, fasit: np.shape(resultat) == np.shape(fasit) and np.allclose(np.asarray(resultat, dtype=float), fasit, rtol=0, atol=1e-8))(platesteg(np.array([[0.0, 0.0, 0.0], [0.0, 1.0, 0.0], [0.0, 0.0, 0.0]]), 0.1, 1, 1), [[0, 0, 0], [0, 0.6, 0], [0, 0, 0]]))(), "Platen har naboer i både x- og y-retningen. `platesteg(U, 0.1, 1, 1)` med U = [[0, 0, 0], [0, 1, 0], [0, 0, 0]] skal gi 0.6 i midten og 0 på kanten."
assert (lambda np=__import__("numpy"): (lambda resultat, fasit: np.shape(resultat) == np.shape(fasit) and np.allclose(np.asarray(resultat, dtype=float), fasit, rtol=0, atol=1e-8))(platesteg(np.array([[0.0, 1.0, 4.0, 9.0], [0.0, 1.0, 4.0, 9.0], [0.0, 1.0, 4.0, 9.0]]), 0.05, 1, 0.5), [[0, 1, 4, 9], [0, 1.4, 4.4, 9], [0, 1, 4, 9]]))(), "Naboene i y-retningen er U[i, j - 1] og U[i, j + 1], og summen deles på dy**2. Her varierer temperaturen bare i y-retningen: `platesteg(np.array([[0.0, 1.0, 4.0, 9.0], [0.0, 1.0, 4.0, 9.0], [0.0, 1.0, 4.0, 9.0]]), 0.05, 1, 0.5)` skal gi 1.4 og 4.4 i de indre punktene."
assert (lambda np=__import__("numpy"): (lambda resultat, fasit: np.shape(resultat) == np.shape(fasit) and np.allclose(np.asarray(resultat, dtype=float), fasit, rtol=0, atol=1e-8))(platesteg(np.array([[0.0, 0.0, 0.0], [3.0, 1.0, 0.0], [0.0, 0.0, 0.0]]), 0.05, 1, 0.5), [[0, 0, 0], [3, 1.1, 0], [0, 0, 0]]))(), "Den nedre kanten varmer opp midtpunktet gjennom naboen U[1, 0] i y-retningen. `platesteg(np.array([[0.0, 0.0, 0.0], [3.0, 1.0, 0.0], [0.0, 0.0, 0.0]]), 0.05, 1, 0.5)` skal gi 1.1 i midten."
assert (lambda np=__import__("numpy"): (lambda resultat, fasit: np.shape(resultat) == np.shape(fasit) and np.allclose(np.asarray(resultat, dtype=float), fasit, rtol=0, atol=1e-8))(platesteg(np.array([[0.0, 0.0, 0.0, 0.0, 0.0], [0.0, 1.0, 2.0, 1.0, 0.0], [0.0, 2.0, 4.0, 3.0, 1.0], [0.0, 0.0, 0.0, 0.0, 0.0]]), 0.01, 0.5, 0.25), [[0, 0, 0, 0, 0], [0, 1, 1.68, 1.04, 0], [0, 1.88, 3.28, 2.64, 1], [0, 0, 0, 0, 0]]))(), "`platesteg(U, 0.01, 0.5, 0.25)` med U = np.array([[0.0, 0.0, 0.0, 0.0, 0.0], [0.0, 1.0, 2.0, 1.0, 0.0], [0.0, 2.0, 4.0, 3.0, 1.0], [0.0, 0.0, 0.0, 0.0, 0.0]]) skal gi de indre radene [1, 1.68, 1.04] og [1.88, 3.28, 2.64]. Her får naboene i x-retningen vekten 0.04 og naboene i y-retningen vekten 0.16."
assert (lambda np=__import__("numpy"): (lambda U: (lambda resultat, fasit: np.shape(resultat) == np.shape(fasit) and np.allclose(np.asarray(resultat, dtype=float), fasit, rtol=0, atol=1e-8))(platesteg(U.copy(), 0.01, 1/3, 1/4), U))(np.add.outer(np.linspace(0, 1, 4), 2*np.linspace(0, 1, 5))))(), "Kanten skal stå fast, og arrayen skal ha samme form som U. En temperatur som varierer lineært, som U = x + 2y, har u_xx = u_yy = 0 og skal ikke endre seg."

## RIGHT ##
import numpy as np

def platesteg(U, dt, dx, dy):
    # En kopi av U. Kanten blir med uendret.
    ny = np.copy(U)
    for i in range(1, U.shape[0] - 1):
        for j in range(1, U.shape[1] - 1):
            # Andrederivert i x-retningen, som for staven
            uxx = (U[i - 1, j] - 2*U[i, j] + U[i + 1, j]) / dx**2
            # Andrederivert i y-retningen
            uyy = (U[i, j - 1] - 2*U[i, j] + U[i, j + 1]) / dy**2
            ny[i, j] = U[i, j] + dt*(uxx + uyy)
    return ny

## WRONG ##
import numpy as np

def platesteg(U, dt, dx, dy):
    # En kopi av U. Kanten blir med uendret.
    ny = np.copy(U)
    for i in range(1, U.shape[0] - 1):
        for j in range(1, U.shape[1] - 1):
            # Andrederivert i x-retningen, som for staven
            uxx = (U[i - 1, j] - 2*U[i, j] + U[i + 1, j]) / dx**2
            # Andrederivert i y-retningen
            uyy = (U[i - 1, j] - 2*U[i, j] + U[i + 1, j]) / dy**2
            ny[i, j] = U[i, j] + dt*(uxx + uyy)
    return ny
```
#### 5. Temperaturen i midten over tid

I fane 8.2 tar `euler` mange tidssteg etter hverandre, og temperaturen nærmer seg likevekten. Funksjonen `midttemperatur(U, dt, dx, dy, antall)` skal gjøre det samme direkte på rutenettet. Den skal ta `antall` steg med forlengs Euler og returnere en NumPy-array med temperaturen i midtpunktet ved hvert tidspunkt, med starten først. Svaret har altså `antall + 1` tall. `U` er en NumPy-array med desimaltall der `U[i, j]` er temperaturen i punktet $(x_i, y_j)$, kanten medregnet, som i oppgave 2. Kanten står fast. `dx` og `dy` er romstegene $\Delta x$ og $\Delta y$, `dt` er tidssteget $\Delta t$, og `antall` er et helt tall, minst 1. Midtpunktet er `U[i, j]` med `i = U.shape[0] // 2` og `j = U.shape[1] // 2`.

Ett steg bruker formelen fra oppgave 4 i alle de indre punktene på én gang. `U[1:-1, 1:-1]` er alle de indre punktene. `U[:-2, 1:-1]` og `U[2:, 1:-1]` er naboene i $x$-retningen, og `U[1:-1, :-2]` og `U[1:-1, 2:]` er naboene i $y$-retningen. Disse linjene trenger du ikke å endre.

Nå tar programmet bare ett steg og lagrer resultatet i `midt[1]`. Endre det slik at det tar `antall` steg i en `for`-løkke over `range(antall)`, altså `k = 0, 1, ..., antall - 1`. Hvert steg skal starte fra temperaturene etter steget før, slik `euler` i fane 8.2 regner ut `u[i + 1]` fra `u[i]`. Lagre temperaturen i midtpunktet etter steg nummer `k + 1` i `midt[k + 1]`.

For eksempel er `U = np.array([[0.0, 0.0, 0.0], [0.0, 0.5, 1.0], [0.0, 0.0, 0.0]])` starten for en plate med ett indre punkt, slik som `startgitter(1, 1)` i oppgave 2. Her er $\Delta x=\Delta y=0{,}5$, og tidssteget $0{,}05$ er mindre enn grensen $0{,}0625$ fra oppgave 1. Nå gir `midttemperatur(U, 0.05, 0.5, 0.5, 2)` verdiene `[0.5, 0.3, 0]`. Det skal gi `[0.5, 0.3, 0.26]`. Det andre steget starter fra 0,3. Der er $u_{xx}=(0-0{,}6+0)/0{,}25=-2{,}4$ og $u_{yy}=(0-0{,}6+1)/0{,}25=1{,}6$, så den nye verdien blir $0{,}3+0{,}05\cdot(-2{,}4+1{,}6)=0{,}26$.

```{.py-exercise}
#| label: pde-heat2d-centre-temperature
#| caption: Temperaturen i midten over tid
#| task: "I fane 8.2 tar euler mange tidssteg etter hverandre, og temperaturen nærmer seg likevekten. Funksjonen midttemperatur(U, dt, dx, dy, antall) skal gjøre det samme direkte på rutenettet. Den skal ta antall steg med forlengs Euler og returnere en NumPy-array med temperaturen i midtpunktet ved hvert tidspunkt, med starten først. Svaret har altså antall + 1 tall. U er en NumPy-array med desimaltall der U[i, j] er temperaturen i punktet (x_i, y_j), kanten medregnet, som i oppgave 2. Kanten står fast. dx og dy er romstegene, dt er tidssteget, og antall er et helt tall, minst 1. Midtpunktet er U[i, j] med i = U.shape[0] // 2 og j = U.shape[1] // 2. Ett steg bruker formelen fra oppgave 4 i alle de indre punktene på én gang. U[1:-1, 1:-1] er alle de indre punktene. U[:-2, 1:-1] og U[2:, 1:-1] er naboene i x-retningen, og U[1:-1, :-2] og U[1:-1, 2:] er naboene i y-retningen. Disse linjene trenger du ikke å endre. Nå tar programmet bare ett steg og lagrer resultatet i midt[1]. Endre det slik at det tar antall steg i en for-løkke over range(antall), altså k = 0, 1, ..., antall - 1. Hvert steg skal starte fra temperaturene etter steget før, slik euler i fane 8.2 regner ut u[i + 1] fra u[i]. Lagre temperaturen i midtpunktet etter steg nummer k + 1 i midt[k + 1]. For eksempel er U = np.array([[0.0, 0.0, 0.0], [0.0, 0.5, 1.0], [0.0, 0.0, 0.0]]) starten for en plate med ett indre punkt, slik som startgitter(1, 1) i oppgave 2. Her er dx = dy = 0,5, og tidssteget 0,05 er mindre enn grensen 0,0625 fra oppgave 1. Nå gir midttemperatur(U, 0.05, 0.5, 0.5, 2) verdiene [0.5, 0.3, 0]. Det skal gi [0.5, 0.3, 0.26]. Det andre steget starter fra 0,3. Der er u_xx = (0 - 0,6 + 0)/0,25 = -2,4 og u_yy = (0 - 0,6 + 1)/0,25 = 1,6, så den nye verdien blir 0,3 + 0,05*(-2,4 + 1,6) = 0,26."
import numpy as np

def midttemperatur(U, dt, dx, dy, antall):
    # Midtpunktet i rutenettet
    i = U.shape[0] // 2
    j = U.shape[1] // 2
    # Én verdi for hvert tidspunkt, med starten først
    midt = np.zeros(antall + 1)
    midt[0] = U[i, j]
    # Ett steg med forlengs Euler i alle de indre punktene
    ny = np.copy(U)
    uxx = (U[:-2, 1:-1] - 2*U[1:-1, 1:-1] + U[2:, 1:-1]) / dx**2
    uyy = (U[1:-1, :-2] - 2*U[1:-1, 1:-1] + U[1:-1, 2:]) / dy**2
    ny[1:-1, 1:-1] = U[1:-1, 1:-1] + dt*(uxx + uyy)
    midt[1] = ny[i, j]
    return midt

## TESTS ##
assert (lambda np=__import__("numpy"): (lambda resultat, fasit, tol: np.ndim(resultat) == 1 and len(resultat) == len(fasit) and np.allclose(np.asarray(resultat, dtype=float), fasit, rtol=0, atol=tol))(midttemperatur(np.array([[0.0, 0.0, 0.0], [0.0, 0.5, 1.0], [0.0, 0.0, 0.0]]), 0.05, 0.5, 0.5, 2), [0.5, 0.3, 0.26], 1e-8))(), "Ta antall steg i en for-løkke, og la hvert steg starte fra temperaturene etter steget før. `midttemperatur(U, 0.05, 0.5, 0.5, 2)` med U = [[0, 0, 0], [0, 0.5, 1], [0, 0, 0]] skal gi [0.5, 0.3, 0.26]."
assert (lambda np=__import__("numpy"): (lambda resultat, fasit, tol: np.ndim(resultat) == 1 and len(resultat) == len(fasit) and np.allclose(np.asarray(resultat, dtype=float), fasit, rtol=0, atol=tol))(midttemperatur(np.array([[0.0, 0.0, 0.0], [0.0, 0.5, 1.0], [0.0, 0.0, 0.0]]), 0.05, 0.5, 0.5, 1), [0.5, 0.3], 1e-8) and (lambda resultat: np.ndim(resultat) == 1 and len(resultat) == 4 and abs(resultat[0] - 0.5) < 1e-8)(midttemperatur(np.array([[0.0, 0.0, 0.0], [0.0, 0.5, 1.0], [0.0, 0.0, 0.0]]), 0.05, 0.5, 0.5, 3)))(), "Svaret skal ha antall + 1 tall, med starttemperaturen først. Med U fra eksempelet skal `midttemperatur(U, 0.05, 0.5, 0.5, 1)` gi [0.5, 0.3], og `midttemperatur(U, 0.05, 0.5, 0.5, 3)` skal ha 4 tall."
assert (lambda np=__import__("numpy"): (lambda resultat, fasit, tol: np.ndim(resultat) == 1 and len(resultat) == len(fasit) and np.allclose(np.asarray(resultat, dtype=float), fasit, rtol=0, atol=tol))(midttemperatur(np.array([[0.0, 0.0, 0.0], [0.0, 0.5, 1.0], [0.0, 0.0, 0.0]]), 0.05, 0.5, 0.5, 4), [0.5, 0.3, 0.26, 0.252, 0.2504], 1e-8))(), "Hvert steg starter fra temperaturene etter steget før. Med antall = 4 i eksempelet skal svaret bli [0.5, 0.3, 0.26, 0.252, 0.2504]. Verdiene nærmer seg likevekten 0.25."
assert (lambda np=__import__("numpy"): (lambda resultat, fasit, tol: np.ndim(resultat) == 1 and len(resultat) == len(fasit) and np.allclose(np.asarray(resultat, dtype=float), fasit, rtol=0, atol=tol))(midttemperatur(np.array([[0.0, 0.0, 0.0, 0.0, 0.0], [0.0, 0.25, 0.5, 0.75, np.sin(np.pi/4)], [0.0, 0.25, 0.5, 0.75, 1.0], [0.0, 0.25, 0.5, 0.75, np.sin(np.pi/4)], [0.0, 0.0, 0.0, 0.0, 0.0]]), 0.01, 0.25, 0.25, 3), [0.5, 0.5, 0.4744, 0.4348], 1e-4))(), "En plate med 3 × 3 indre punkter starter med u = y inne i platen og sin(πx) på den øvre kanten, som `startgitter(3, 3)` i oppgave 2. Med dt = 0.01 og dx = dy = 0.25 skal `midttemperatur(U, 0.01, 0.25, 0.25, 3)` gi omtrent [0.5, 0.5, 0.4744, 0.4348]. Midtpunktet merker de kalde sidekantene først i det andre steget."
assert (lambda np=__import__("numpy"): (lambda resultat, fasit, tol: np.ndim(resultat) == 1 and len(resultat) == len(fasit) and np.allclose(np.asarray(resultat, dtype=float), fasit, rtol=0, atol=tol))(midttemperatur(np.add.outer(np.linspace(0, 1, 5), 2*np.linspace(0, 1, 5)), 0.01, 0.25, 0.25, 3), [1.5, 1.5, 1.5, 1.5], 1e-8))(), "En temperatur som varierer lineært, som U = x + 2y, endrer seg ikke. På et rutenett med 5 × 5 punkter skal `midttemperatur(U, 0.01, 0.25, 0.25, 3)` gi [1.5, 1.5, 1.5, 1.5]."

## RIGHT ##
import numpy as np

def midttemperatur(U, dt, dx, dy, antall):
    # Midtpunktet i rutenettet
    i = U.shape[0] // 2
    j = U.shape[1] // 2
    # Én verdi for hvert tidspunkt, med starten først
    midt = np.zeros(antall + 1)
    midt[0] = U[i, j]
    for k in range(antall):
        # Ett steg med forlengs Euler i alle de indre punktene
        ny = np.copy(U)
        uxx = (U[:-2, 1:-1] - 2*U[1:-1, 1:-1] + U[2:, 1:-1]) / dx**2
        uyy = (U[1:-1, :-2] - 2*U[1:-1, 1:-1] + U[1:-1, 2:]) / dy**2
        ny[1:-1, 1:-1] = U[1:-1, 1:-1] + dt*(uxx + uyy)
        # Neste steg starter fra de nye temperaturene
        U = ny
        midt[k + 1] = U[i, j]
    return midt

## WRONG ##
import numpy as np

def midttemperatur(U, dt, dx, dy, antall):
    # Midtpunktet i rutenettet
    i = U.shape[0] // 2
    j = U.shape[1] // 2
    # Én verdi for hvert tidspunkt, med starten først
    midt = np.zeros(antall + 1)
    midt[0] = U[i, j]
    for k in range(antall):
        # Ett steg med forlengs Euler i alle de indre punktene
        ny = np.copy(U)
        uxx = (U[:-2, 1:-1] - 2*U[1:-1, 1:-1] + U[2:, 1:-1]) / dx**2
        uyy = (U[1:-1, :-2] - 2*U[1:-1, 1:-1] + U[1:-1, 2:]) / dy**2
        ny[1:-1, 1:-1] = U[1:-1, 1:-1] + dt*(uxx + uyy)
        midt[k + 1] = ny[i, j]
    return midt
```
### 6. Feilsøking – kanten som blir kald {#debugging}

**Startkoden inneholder én feil.** Bruk **Kjør** for å undersøke hva som skjer. Du kan endre og kjøre koden så mange ganger du vil.

En plate dekker enhetskvadratet. Temperaturen er $u(x,y,0)=xy$, og vi holder temperaturen fast langs hele kanten. Siden $u_{xx}+u_{yy}=0$, skal temperaturen ikke endre seg når vi løser $u_t=u_{xx}+u_{yy}$.

Som i [8.2](#temperature-map) kommer $x$ først i `u[i, j]`. Kolonnen med indeks 0 svarer til $y=0$ og den siste til $y=1$. Bruk $u=xy$ til å forutsi verdiene i `u[5, 5]` og `u[5, -1]` etter ett steg før du kjører koden.

Sammenlign tallene etter ett og etter 50 tidssteg. Hvor oppstår den første feilen? Rett koden slik at både temperaturen i midten og temperaturen midt på øvre kant holder seg på startverdiene. Største endring skal være under $10^{-10}$.

```{.pyodide-python}
#| label: pde-heat2d-debug
#| task: Undersøk om temperaturene på kanten og i midten holder seg konstante. Bruk oppgaveteksten og elevens nåværende kode. Gi et hint uten å skrive rettingen. Hvis feilen allerede er rettet, bekreft det og foreslå en kontroll.
#| feedback-policy: basic-python
# Feilsøking 8. Startkoden har én feil.
def plate_endring(steg):
    import numpy as np

    x = y = np.linspace(0, 1, 11)
    # Første indeks følger x, andre indeks følger y.
    X, Y = np.meshgrid(x, y, indexing="ij")
    u = X * Y
    dx = x[1] - x[0]
    dt = 0.2 * dx**2
    r = dt / dx**2
    for n in range(steg):
        ny = np.zeros_like(u)
        naboer = u[1:-1, :-2] + u[1:-1, 2:] + u[:-2, 1:-1] + u[2:, 1:-1]
        ny[1:-1, 1:-1] = u[1:-1, 1:-1] + r*(naboer - 4*u[1:-1, 1:-1])
        u = ny
    print("Midten og øvre kant:", u[5, 5], u[5, -1])
    return np.max(np.abs(u - X*Y))

print("Største endring:", plate_endring(1))
```
