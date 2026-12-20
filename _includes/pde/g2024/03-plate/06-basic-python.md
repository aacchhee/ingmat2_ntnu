I oppgave 1–3 skriver du selv det som skal stå i stedet for `pass`. Bruk `return` for å gi tilbake et tall. I oppgave 4 og 5 endrer du koden som står der. I oppgave 6 sorterer du endringer etter hva de gjør med ligningssystemet ved å dra dem på plass. Hver oppgave kjøres for seg.

#### 1. Likevekt

Med denne funksjonen regner du ut temperaturen i et indre punkt av platen fra de fire naboene, som i fane 3.1. Når platen er i likevekt og det ikke er noen varmekilde, er midtverdien gjennomsnittet av de fire naboene:

$$
M=\frac{V+H+O+U}{4}.
$$

Fullfør `likevekt(V, H, O, U)` slik at den returnerer $M$ som et tall. Her er `V`, `H`, `O` og `U` temperaturene til venstre, til høyre, over og under punktet, i °C. For eksempel skal `likevekt(20, 20, 80, 20)` gi 35, som i eksemplet i fane 3.1.

```{.py-exercise}
#| label: pde-plate-equilibrium-average
#| caption: Likevekt
#| task: "Med denne funksjonen regner du ut temperaturen i et indre punkt av platen fra de fire naboene, som i fane 3.1. Når platen er i likevekt og det ikke er noen varmekilde, er midtverdien gjennomsnittet av de fire naboene: M = (V+H+O+U)/4. Fullfør likevekt(V, H, O, U) slik at den returnerer M som et tall. Her er V, H, O og U temperaturene til venstre, til høyre, over og under punktet, i °C. For eksempel skal likevekt(20, 20, 80, 20) gi 35, som i eksemplet i fane 3.1."
def likevekt(V, H, O, U):
    # Legg sammen de fire temperaturene.
    # Del summen på 4 og returner svaret.
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (35)) < 1e-8)(likevekt(20, 20, 80, 20)), "Hele summen av de fire naboene skal deles på 4. Sett parentes rundt summen. `likevekt(20, 20, 80, 20)` skal gi 35, som i fane 3.1."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (4)) < 1e-8)(likevekt(4, 4, 4, 4)), "Når alle fire naboene har samme temperatur, skal midten få den samme temperaturen. `likevekt(4, 4, 4, 4)` skal gi 4."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (1.5)) < 1e-8)(likevekt(1, 3, 0, 2)), "`likevekt(1, 3, 0, 2)` skal gi 1,5. Bruk vanlig divisjon slik at desimalene blir med."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (0.75)) < 1e-8)(likevekt(-2, 1, 3, 1)), "`likevekt(-2, 1, 3, 1)` skal gi 0,75."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (-0.75)) < 1e-8)(likevekt(-2, -1, -1, 1)), "`likevekt(-2, -1, -1, 1)` skal gi −0,75. Temperaturer under 0 °C skal også være med i summen."

## RIGHT ##
def likevekt(V, H, O, U):
    return (V + H + O + U)/4

## WRONG ##
def likevekt(V, H, O, U):
    return V + H + O + U/4
```
#### 2. Én rad i matrisen

I fane 3.4 og 3.5 får matrisen `A` én rad for hvert indre punkt. Med denne funksjonen lager du raden for ett punkt. Punktene har numrene 0, 1, ..., `n - 1`, der `n` er antall ukjente. Fullfør `matriserad(i, ukjente, n)` slik at den returnerer raden for punkt nummer `i` som en NumPy-array med `n` tall. Listen `ukjente` inneholder numrene til de naboene som også er ukjente.

Regelen fra fane 3.4 er: Skriv 4 på punktets egen plass `i`, −1 på plassen til hver ukjent nabo og 0 ellers. Det står alltid 4 på plass `i`, fordi punktet har fire naboer. Naboer på kanten har kjent temperatur og hører til høyre side, ikke til matrisen.

Lag en array med nuller med `np.zeros(n)`. Sett inn 4 på plass `i`, og bruk en `for`-løkke over listen `ukjente` for å sette inn −1. For eksempel skal `matriserad(0, [1, 2], 4)` gi `[4, -1, -1, 0]`. Det er første rad i matrisen i fane 3.4.

```{.py-exercise}
#| label: pde-plate-matrix-row
#| caption: Én rad i matrisen
#| task: "I fane 3.4 og 3.5 får matrisen A én rad for hvert indre punkt. Med denne funksjonen lager du raden for ett punkt. Punktene har numrene 0, 1, ..., n - 1, der n er antall ukjente. Fullfør matriserad(i, ukjente, n) slik at den returnerer raden for punkt nummer i som en NumPy-array med n tall. Listen ukjente inneholder numrene til de naboene som også er ukjente. Regelen fra fane 3.4 er: Skriv 4 på punktets egen plass i, −1 på plassen til hver ukjent nabo og 0 ellers. Det står alltid 4 på plass i, fordi punktet har fire naboer. Naboer på kanten har kjent temperatur og hører til høyre side, ikke til matrisen. Lag en array med nuller med np.zeros(n). Sett inn 4 på plass i, og bruk en for-løkke over listen ukjente for å sette inn −1. For eksempel skal matriserad(0, [1, 2], 4) gi [4, -1, -1, 0]. Det er første rad i matrisen i fane 3.4."
import numpy as np

def matriserad(i, ukjente, n):
    # Lag en array med n nuller.
    # Sett inn 4 på plass i og -1 på plassen til hver ukjent nabo.
    # Returner arrayen.
    pass

## TESTS ##
assert (lambda np: (lambda r: np.shape(r) == (4,) and np.allclose(r, [4, -1, -1, 0]))(matriserad(0, [1, 2], 4)))(__import__("numpy")), "Punkt 0 i fane 3.4 har de ukjente naboene 1 og 2. Derfor skal `matriserad(0, [1, 2], 4)` gi `[4, -1, -1, 0]`: 4 på plass 0, −1 på plass 1 og 2 og 0 ellers."
assert (lambda np: np.shape(matriserad(1, [0, 2, 4], 9)) == (9,))(__import__("numpy")), "`matriserad(1, [0, 2, 4], 9)` skal ha 9 tall, ett for hver ukjent. Lag arrayen med `np.zeros(n)`."
assert (lambda np: all((lambda r: np.shape(r) == (4,) and np.allclose(r, svar))(matriserad(i, ukjente, 4)) for i, ukjente, svar in ((3, [1, 2], [0, -1, -1, 4]), (1, [0, 3], [-1, 4, 0, -1]))))(__import__("numpy")), "Tallet 4 skal stå på plass i, og −1 på plassene som står i listen ukjente. `matriserad(3, [1, 2], 4)` skal gi `[0, -1, -1, 4]`, og `matriserad(1, [0, 3], 4)` skal gi `[-1, 4, 0, -1]`."
assert (lambda np: (lambda r: np.shape(r) == (9,) and np.allclose(r, [0, -1, 0, -1, 4, -1, 0, -1, 0]))(matriserad(4, [1, 3, 5, 7], 9)))(__import__("numpy")), "`matriserad(4, [1, 3, 5, 7], 9)` er raden for midtpunktet i fane 3.5 og skal gi `[0, -1, 0, -1, 4, -1, 0, -1, 0]`."
assert (lambda np: all((lambda r: np.shape(r) == (n,) and np.allclose(r, svar))(matriserad(i, ukjente, n)) for i, ukjente, n, svar in ((1, [0], 2, [-1, 4]), (2, [], 3, [0, 0, 4]))))(__import__("numpy")), "Det står alltid 4 på plass i, også når punktet har færre enn fire ukjente naboer. `matriserad(1, [0], 2)` skal gi `[-1, 4]`, og `matriserad(2, [], 3)` skal gi `[0, 0, 4]`."

## RIGHT ##
import numpy as np

def matriserad(i, ukjente, n):
    rad = np.zeros(n)
    rad[i] = 4
    for j in ukjente:
        rad[j] = -1
    return rad

## WRONG ##
import numpy as np

def matriserad(i, ukjente, n):
    rad = np.zeros(n)
    rad[i] = len(ukjente)
    for j in ukjente:
        rad[j] = -1
    return rad
```
#### 3. Høyresiden med varmekilde

Høyresiden `b` i fane 3.4 og 3.5 har ett tall for hvert indre punkt. Med denne funksjonen lager du hele `b` for en plate der hele kanten holder samme temperatur. Fullfør `hoyreside_vektor(naboer, kant, q, h)` slik at den returnerer `b` som en NumPy-array med ett tall for hvert indre punkt.

Listen `naboer` har én liste for hvert indre punkt, som i fane 3.5. Listen `naboer[i]` inneholder numrene til de ukjente naboene til punkt `i`. Resten av de fire naboene ligger på kanten og holder temperaturen `kant` i °C. Listen `q` gir varmetilførselen $q_i$ i hvert indre punkt i °C/cm², og `h` er avstanden mellom punktene i cm. Som i fane 3.3 og 3.4 er

$$
b_i=(4-n_i)\cdot\mathrm{kant}+q_i h^2,
$$

der $n_i$ er antall ukjente naboer, altså `len(naboer[i])`. Lag en array med nuller med `np.zeros(len(naboer))`. Fyll den med en `for`-løkke over alle punktene. For eksempel skal `hoyreside_vektor([[1], [0]], 20, [15, 0], 1)` gi `[75, 60]`. Her har hvert av de to punktene én ukjent nabo og tre naboer på kanten. Punkt 0 gir $3\cdot 20+15\cdot 1^2=75$, og punkt 1 gir $3\cdot 20=60$.

```{.py-exercise}
#| label: pde-plate-right-hand-side
#| caption: Høyresiden med varmekilde
#| task: "Høyresiden b i fane 3.4 og 3.5 har ett tall for hvert indre punkt. Med denne funksjonen lager du hele b for en plate der hele kanten holder samme temperatur. Fullfør hoyreside_vektor(naboer, kant, q, h) slik at den returnerer b som en NumPy-array med ett tall for hvert indre punkt. Listen naboer har én liste for hvert indre punkt, som i fane 3.5. Listen naboer[i] inneholder numrene til de ukjente naboene til punkt i. Resten av de fire naboene ligger på kanten og holder temperaturen kant i °C. Listen q gir varmetilførselen q_i i hvert indre punkt i °C/cm², og h er avstanden mellom punktene i cm. Som i fane 3.3 og 3.4 er b_i = (4 − n_i)·kant + q_i·h², der n_i er antall ukjente naboer, altså len(naboer[i]). Lag en array med nuller med np.zeros(len(naboer)). Fyll den med en for-løkke over alle punktene. For eksempel skal hoyreside_vektor([[1], [0]], 20, [15, 0], 1) gi [75, 60]. Her har hvert av de to punktene én ukjent nabo og tre naboer på kanten. Punkt 0 gir 3·20 + 15·1² = 75, og punkt 1 gir 3·20 = 60."
import numpy as np

def hoyreside_vektor(naboer, kant, q, h):
    # Lag en array med nuller, ett tall for hvert indre punkt.
    # Gå gjennom punktene og regn ut b_i med formelen.
    # Returner arrayen.
    pass

## TESTS ##
assert (lambda np: (lambda r: np.shape(r) == (2,) and np.allclose(r, [75, 60]))(hoyreside_vektor([[1], [0]], 20, [15, 0], 1)))(__import__("numpy")), "Hvert punkt har én ukjent nabo og derfor tre naboer på kanten. `hoyreside_vektor([[1], [0]], 20, [15, 0], 1)` skal gi `[75, 60]`, fordi 3·20 + 15·1² = 75 og 3·20 = 60."
assert (lambda np: np.shape(hoyreside_vektor([[1, 3], [0, 2, 4], [1, 5], [0, 4, 6], [1, 3, 5, 7], [2, 4, 8], [3, 7], [4, 6, 8], [5, 7]], 20, [0]*9, 1)) == (9,))(__import__("numpy")), "For de ni punktene i fane 3.5 skal svaret ha ni tall, ett for hvert indre punkt. Lag arrayen med `np.zeros(len(naboer))`."
assert (lambda np: (lambda r: np.shape(r) == (9,) and np.allclose(r, [40, 20, 40, 20, 2, 20, 40, 20, 40]))(hoyreside_vektor([[1, 3], [0, 2, 4], [1, 5], [0, 4, 6], [1, 3, 5, 7], [2, 4, 8], [3, 7], [4, 6, 8], [5, 7]], 20, [0, 0, 0, 0, 8, 0, 0, 0, 0], 0.5)))(__import__("numpy")), "Med listen naboer fra fane 3.5, kant = 20, q = 8 bare i punkt 4 og h = 0,5 skal svaret være `[40, 20, 40, 20, 2, 20, 40, 20, 40]`. Hjørnepunktene har to naboer på kanten, og punkt 4 har ingen."
assert (lambda np: (lambda r: np.shape(r) == (2,) and np.allclose(r, [32, 31]))(hoyreside_vektor([[1], [0]], 10, [8, 4], 0.5)))(__import__("numpy")), "Varmetilførselen skal ganges med h². `hoyreside_vektor([[1], [0]], 10, [8, 4], 0.5)` skal gi `[32, 31]`, fordi 3·10 + 8·0,25 = 32 og 3·10 + 4·0,25 = 31."
assert (lambda np: (lambda r: np.shape(r) == (3,) and np.allclose(r, [60, 41.5, 60]))(hoyreside_vektor([[1], [0, 2], [1]], 20, [0, 6, 0], 0.5)))(__import__("numpy")), "`hoyreside_vektor([[1], [0, 2], [1]], 20, [0, 6, 0], 0.5)` skal gi `[60, 41.5, 60]`. Punktet i midten har to ukjente naboer og to naboer på kanten."

## RIGHT ##
import numpy as np

def hoyreside_vektor(naboer, kant, q, h):
    b = np.zeros(len(naboer))
    for i in range(len(naboer)):
        b[i] = (4 - len(naboer[i]))*kant + q[i]*h**2
    return b

## WRONG ##
import numpy as np

def hoyreside_vektor(naboer, kant, q, h):
    b = np.zeros(len(naboer))
    for i in range(len(naboer)):
        b[i] = len(naboer[i])*kant + q[i]*h**2
    return b
```
#### 4. Kontroller kartet

I fane 3.1 så vi at temperaturen i et indre punkt skal være gjennomsnittet av de fire naboene når det ikke er noen varmekilde. Funksjonen `avvik(T)` bruker denne regelen til å kontrollere et helt temperaturkart. `T` er en NumPy-array med temperaturene i alle punktene i rutenettet, også punktene på kanten. Funksjonen skal returnere en NumPy-array `D` med samme form som `T`. I et indre punkt `(i, j)` skal `D[i, j]` være `T[i, j]` minus gjennomsnittet av de fire naboene `T[i, j-1]`, `T[i, j+1]`, `T[i-1, j]` og `T[i+1, j]`. Et punkt på kanten har ikke fire naboer, så der skal `D` være 0. Når kartet er riktig løst, blir hele `D` null.

Startkoden regner også ut et avvik i første rad og første kolonne, som ligger på kanten. Når `i = 0`, blir `T[i-1, j]` til `T[-1, j]`, altså et tall fra siste rad. Python gir derfor ingen feilmelding, men svaret blir feil. Endre løkkene slik at bare de indre punktene blir med.

For eksempel har `T = np.array([[20, 80, 20], [20, 50, 20], [20, 20, 20]])` bare ett indre punkt, i midten. Gjennomsnittet av naboene er $(20+20+80+20)/4=35$, så `avvik(T)` skal gi 15 i midten og 0 ellers. Startkoden gir i tillegg −15 øverst til venstre, 52,5 øverst i midten og −7,5 midt i første kolonne.

```{.py-exercise}
#| label: pde-plate-average-deviation
#| caption: Kontroller kartet
#| task: "I fane 3.1 så vi at temperaturen i et indre punkt skal være gjennomsnittet av de fire naboene når det ikke er noen varmekilde. Funksjonen avvik(T) bruker denne regelen til å kontrollere et helt temperaturkart. T er en NumPy-array med temperaturene i alle punktene i rutenettet, også punktene på kanten. Funksjonen skal returnere en NumPy-array D med samme form som T. I et indre punkt (i, j) skal D[i, j] være T[i, j] minus gjennomsnittet av de fire naboene T[i, j-1], T[i, j+1], T[i-1, j] og T[i+1, j]. Et punkt på kanten har ikke fire naboer, så der skal D være 0. Når kartet er riktig løst, blir hele D null. Startkoden regner også ut et avvik i første rad og første kolonne, som ligger på kanten. Når i = 0, blir T[i-1, j] til T[-1, j], altså et tall fra siste rad. Python gir derfor ingen feilmelding, men svaret blir feil. Endre løkkene slik at bare de indre punktene blir med. For eksempel har T = np.array([[20, 80, 20], [20, 50, 20], [20, 20, 20]]) bare ett indre punkt, i midten. Gjennomsnittet av naboene er (20+20+80+20)/4 = 35, så avvik(T) skal gi 15 i midten og 0 ellers. Startkoden gir i tillegg −15 øverst til venstre, 52,5 øverst i midten og −7,5 midt i første kolonne."
import numpy as np

def avvik(T):
    rader = len(T)
    kolonner = len(T[0])
    D = np.zeros((rader, kolonner))
    for i in range(rader - 1):
        for j in range(kolonner - 1):
            # Gjennomsnittet av de fire naboene
            snitt = (T[i, j-1] + T[i, j+1] + T[i-1, j] + T[i+1, j])/4
            D[i, j] = T[i, j] - snitt
    return D

## TESTS ##
assert (lambda np: (lambda r: np.shape(r) == (3, 3) and np.allclose(r, [[0, 0, 0], [0, 15, 0], [0, 0, 0]]))(avvik(np.array([[20.0, 80, 20], [20, 50, 20], [20, 20, 20]]))))(__import__("numpy")), "Bare midtpunktet er et indre punkt. For `T = [[20, 80, 20], [20, 50, 20], [20, 20, 20]]` skal `avvik(T)` ha samme form som T, 15 i midten og 0 i alle punktene på kanten."
assert (lambda np: all((lambda r: np.shape(r) == np.shape(T) and np.allclose(r, 0))(avvik(T)) for T in (np.array([[20.0, 80, 80, 20], [20, 42.5, 42.5, 20], [20, 27.5, 27.5, 20], [20, 20, 20, 20]]), np.array([[20.0, 80, 80, 20], [20, 40, 40, 20], [20, 20, 20, 20]]))))(__import__("numpy")), "Et riktig løst kart uten varmekilde skal gi 0 overalt, også i første rad og første kolonne. Det gjelder kartet fra fane 3.4 med 42,5 og 27,5 i de indre punktene og kartet fra fane 3.2 med 40 i begge de indre punktene. Det siste kartet har 3 rader og 4 kolonner."
assert (lambda np: (lambda r: np.shape(r) == (4, 5) and np.allclose(r, [[0, 0, 0, 0, 0], [0, 12.5, -23.75, 10, 0], [0, -25, 12.5, -20, 0], [0, 0, 0, 0, 0]]))(avvik(np.array([[10.0, 20, 30, 40, 50], [15, 25, 10, 45, 60], [20, 5, 35, 30, 70], [25, 40, 45, 50, 80]]))))(__import__("numpy")), "For et kart med 4 rader og 5 kolonner skal D være 0 i hele første og siste rad og i hele første og siste kolonne. For `T = [[10, 20, 30, 40, 50], [15, 25, 10, 45, 60], [20, 5, 35, 30, 70], [25, 40, 45, 50, 80]]` skal D[1, 1] være 25 − (15 + 10 + 20 + 5)/4 = 12,5."
assert (lambda np: (lambda r: np.shape(r) == (4, 4) and np.allclose(r, [[0, 0, 0, 0], [0, -15, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]))(avvik(np.array([[20.0, 80, 80, 20], [20, 25, 37.5, 20], [20, 22.5, 25, 20], [20, 20, 20, 20]]))))(__import__("numpy")), "Dette kartet er løst med 40 i stedet for 100 i første ligning, slik du kan prøve i fane 3.4. Da skal `avvik(T)` gi −15 i punktet (1, 1) og 0 i alle andre punkter. Avviket viser hvilken ligning som er feil."

## RIGHT ##
import numpy as np

def avvik(T):
    rader = len(T)
    kolonner = len(T[0])
    D = np.zeros((rader, kolonner))
    for i in range(1, rader - 1):
        for j in range(1, kolonner - 1):
            # Gjennomsnittet av de fire naboene
            snitt = (T[i, j-1] + T[i, j+1] + T[i-1, j] + T[i+1, j])/4
            D[i, j] = T[i, j] - snitt
    return D

## WRONG ##
import numpy as np

def avvik(T):
    rader = len(T)
    kolonner = len(T[0])
    D = np.zeros((rader, kolonner))
    for i in range(1, rader - 1):
        for j in range(kolonner - 1):
            # Gjennomsnittet av de fire naboene
            snitt = (T[i, j-1] + T[i, j+1] + T[i-1, j] + T[i+1, j])/4
            D[i, j] = T[i, j] - snitt
    return D
```
#### 5. Et helt temperaturkart

Funksjonen `rektangelkart(m, n, over, kant)` gjør hele beregningen fra fane 3.4 for en rektangulær plate uten varmekilde. Platen har `m` rader og `n` kolonner med indre punkter. Avstanden mellom punktene er den samme i begge retninger. Øvre kant holder temperaturen `over`, og de tre andre kantene holder `kant`, i °C. Funksjonen skal returnere de indre temperaturene som en NumPy-array med `m` rader og `n` kolonner. Rad 0 er nærmest den øvre kanten.

Programmet nummererer de indre punktene fra venstre mot høyre, én rad om gangen, som i fane 3.4 og 3.5. Punktet i rad `r` og kolonne `c` får nummeret `p = r*n + c`. For hvert punkt skriver programmet 4 på diagonalen. En nabo som er ukjent, gir −1 i matrisen. En nabo på kanten gir et bidrag til høyresiden `b`. Til slutt løser programmet systemet med `np.linalg.solve` og legger svaret i `m` rader med `reshape`.

Programmet gir riktig svar når platen bare har én rad med indre punkter, men feil svar når den har flere rader. For eksempel skal `rektangelkart(2, 2, 80, 20)` gi 42,5 i begge punktene i øverste rad og 27,5 i nederste rad, som i fane 3.4. Startkoden gir blant annet omtrent 16 °C nederst til høyre. Det er kaldere enn hele kanten, og det er umulig etter maksimumsprinsippet i fane 3.1. Feilen ligger i delen for naboene over og under: Programmet setter −1 på plassen til feil punkt. Se på tabellen i fane 3.5, der `n = 3`. Hvilke nummer har punktene rett over og rett under punkt 4?

```{.py-exercise}
#| label: pde-plate-rectangle-map
#| caption: Et helt temperaturkart
#| task: "Funksjonen rektangelkart(m, n, over, kant) gjør hele beregningen fra fane 3.4 for en rektangulær plate uten varmekilde. Platen har m rader og n kolonner med indre punkter. Avstanden mellom punktene er den samme i begge retninger. Øvre kant holder temperaturen over, og de tre andre kantene holder kant, i °C. Funksjonen skal returnere de indre temperaturene som en NumPy-array med m rader og n kolonner. Rad 0 er nærmest den øvre kanten. Programmet nummererer de indre punktene fra venstre mot høyre, én rad om gangen, som i fane 3.4 og 3.5. Punktet i rad r og kolonne c får nummeret p = r*n + c. For hvert punkt skriver programmet 4 på diagonalen. En nabo som er ukjent, gir −1 i matrisen. En nabo på kanten gir et bidrag til høyresiden b. Til slutt løser programmet systemet med np.linalg.solve og legger svaret i m rader med reshape. Programmet gir riktig svar når platen bare har én rad med indre punkter, men feil svar når den har flere rader. For eksempel skal rektangelkart(2, 2, 80, 20) gi 42,5 i begge punktene i øverste rad og 27,5 i nederste rad, som i fane 3.4. Startkoden gir blant annet omtrent 16 °C nederst til høyre. Det er kaldere enn hele kanten, og det er umulig etter maksimumsprinsippet i fane 3.1. Feilen ligger i delen for naboene over og under: Programmet setter −1 på plassen til feil punkt. Se på tabellen i fane 3.5, der n = 3. Hvilke nummer har punktene rett over og rett under punkt 4?"
import numpy as np

def rektangelkart(m, n, over, kant):
    N = m*n
    A = np.zeros((N, N))
    b = np.zeros(N)
    for r in range(m):
        for c in range(n):
            p = r*n + c    # nummeret til punktet
            A[p, p] = 4
            # Naboene til venstre og høyre
            if c > 0:
                A[p, p-1] = -1
            else:
                b[p] += kant
            if c < n-1:
                A[p, p+1] = -1
            else:
                b[p] += kant
            # Naboene over og under
            if r > 0:
                A[p, p-1] = -1
            else:
                b[p] += over
            if r < m-1:
                A[p, p+1] = -1
            else:
                b[p] += kant
    u = np.linalg.solve(A, b)
    return u.reshape(m, n)

## TESTS ##
assert (lambda np: (lambda r: np.shape(r) == (2, 2) and np.allclose(r, [[42.5, 42.5], [27.5, 27.5]]))(rektangelkart(2, 2, 80, 20)))(__import__("numpy")), "I fane 3.4 ligger u_2 rett under u_0. Sjekk hvilken plass programmet setter −1 på for naboen under. `rektangelkart(2, 2, 80, 20)` skal gi `[[42.5, 42.5], [27.5, 27.5]]`."
assert (lambda np: all((lambda r: np.shape(r) == (1, n) and np.allclose(r, svar))(rektangelkart(1, n, over, 20)) for n, over, svar in ((2, 80, [[40, 40]]), (3, 60, [[240/7, 260/7, 240/7]]))))(__import__("numpy")), "Med bare én rad indre punkter har ingen punkter ukjente naboer over eller under. `rektangelkart(1, 2, 80, 20)` skal gi `[[40, 40]]` som i fane 3.2, og `rektangelkart(1, 3, 60, 20)` skal gi omtrent `[[34.29, 37.14, 34.29]]`."
assert (lambda np: (lambda r: np.shape(r) == (3, 4) and np.allclose(r, 20))(rektangelkart(3, 4, 20, 20)))(__import__("numpy")), "Når hele kanten holder 20 °C, skal alle de indre punktene også få 20 °C (maksimumsprinsippet i fane 3.1). `rektangelkart(3, 4, 20, 20)` skal gi 3 rader og 4 kolonner der alle tallene er 20."
assert (lambda np: (lambda r: np.shape(r) == (2, 3) and np.allclose(r, [[44.96894409937889, 50.55900621118012, 44.96894409937889], [29.316770186335404, 32.29813664596273, 29.316770186335404]]))(rektangelkart(2, 3, 80, 20)))(__import__("numpy")), "`rektangelkart(2, 3, 80, 20)` skal gi omtrent `[[44.97, 50.56, 44.97], [29.32, 32.30, 29.32]]`. Her har hver rad 3 punkter."
assert (lambda np: (lambda r: np.shape(r) == (3, 4) and np.allclose(r, [[46.96542893725992, 55.18565941101153, 55.18565941101153, 46.96542893725992], [32.67605633802817, 38.59154929577465, 38.59154929577465, 32.67605633802817], [25.147247119078102, 27.912932138284248, 27.912932138284248, 25.147247119078102]]))(rektangelkart(3, 4, 80, 20)))(__import__("numpy")), "`rektangelkart(3, 4, 80, 20)` skal gi omtrent `[[46.97, 55.19, 55.19, 46.97], [32.68, 38.59, 38.59, 32.68], [25.15, 27.91, 27.91, 25.15]]`."
assert (lambda np: (lambda r: np.shape(r) == (2, 4) and np.allclose(r, [[31.578947368421055, 37.89473684210527, 37.89473684210527, 31.578947368421055], [18.421052631578945, 22.10526315789474, 22.10526315789474, 18.421052631578945]]))(rektangelkart(2, 4, 60, 10)))(__import__("numpy")), "`rektangelkart(2, 4, 60, 10)` skal gi omtrent `[[31.58, 37.89, 37.89, 31.58], [18.42, 22.11, 22.11, 18.42]]`."

## RIGHT ##
import numpy as np

def rektangelkart(m, n, over, kant):
    N = m*n
    A = np.zeros((N, N))
    b = np.zeros(N)
    for r in range(m):
        for c in range(n):
            p = r*n + c    # nummeret til punktet
            A[p, p] = 4
            # Naboene til venstre og høyre
            if c > 0:
                A[p, p-1] = -1
            else:
                b[p] += kant
            if c < n-1:
                A[p, p+1] = -1
            else:
                b[p] += kant
            # Naboene over og under
            if r > 0:
                A[p, p-n] = -1
            else:
                b[p] += over
            if r < m-1:
                A[p, p+n] = -1
            else:
                b[p] += kant
    u = np.linalg.solve(A, b)
    return u.reshape(m, n)

## WRONG ##
import numpy as np

def rektangelkart(m, n, over, kant):
    N = m*n
    A = np.zeros((N, N))
    b = np.zeros(N)
    for r in range(m):
        for c in range(n):
            p = r*n + c    # nummeret til punktet
            A[p, p] = 4
            # Naboene til venstre og høyre
            if c > 0:
                A[p, p-1] = -1
            else:
                b[p] += kant
            if c < n-1:
                A[p, p+1] = -1
            else:
                b[p] += kant
            # Naboene over og under
            if r > 0:
                A[p, p-m] = -1
            else:
                b[p] += over
            if r < m-1:
                A[p, p+m] = -1
            else:
                b[p] += kant
    u = np.linalg.solve(A, b)
    return u.reshape(m, n)
```
#### 6. Matrise eller høyreside

Koden i fane 3.4 lager matrisen `A` og høyresidene i listen `side`. Sorter endringene etter hva de gjør med disse to.

```{.math-exercise}
#| label: pde-plate-matrix-or-rhs
#| partial-credit: true
#| tests: |
#|   - name: alle endringene i riktig kolonne
#|     answers: {endringer: {"Ny matrise A": [bredere, finere], "Bare ny høyreside": [ovre, kilde], "Ingen av dem": [hjorne, skala, farge]}}
#|     expect: correct
#|   - name: samme kolonner i en annen rekkefølge
#|     answers: {endringer: {"Ny matrise A": [finere, bredere], "Bare ny høyreside": [kilde, ovre], "Ingen av dem": [farge, skala, hjorne]}}
#|     expect: correct
#|   - name: kanttemperaturen og kilden lagt i matrisen
#|     answers: {endringer: {"Ny matrise A": [bredere, finere, ovre, kilde], "Bare ny høyreside": [], "Ingen av dem": [hjorne, skala, farge]}}
#|     expect: partial
#|   - name: h og hjørnet tatt med på høyresiden
#|     answers: {endringer: {"Ny matrise A": [bredere, finere], "Bare ny høyreside": [ovre, kilde, skala, hjorne], "Ingen av dem": [farge]}}
#|     expect: partial
Utgangspunktet er platen i fane 3.4 med $h=1$ cm, 80 °C på øvre kant, 20 °C på de andre kantene og ingen varmekilde. Hver endring gjøres for seg. Dra den til riktig kolonne. Gir endringen en ny matrise, hører den til i første kolonne selv om høyresiden også endres.

::: {.parsons #endringer columns="Ny matrise A|Bare ny høyreside|Ingen av dem"}
- ovre: Øvre kant holder 60 °C i stedet for 80 °C.
- kilde: Vi legger inn en varmekilde med $q=15$ °C/cm² ved $u_3$.
- bredere: Platen blir 4 cm bred og 3 cm høy. Det gir seks indre punkter.
- finere: Vi bruker $h=0{,}5$ cm på den samme platen.
- hjorne: Hjørnet øverst til venstre holder 50 °C.
- skala: Platen blir 6 cm × 6 cm med $h=2$ cm. Det er fortsatt fire indre punkter.
- farge: Fargeskalaen i kartet går opp til 90 °C.
:::
#| answer: {"Ny matrise A": [bredere, finere], "Bare ny høyreside": [ovre, kilde], "Ingen av dem": [hjorne, skala, farge]}
```

### 7. Feilsøking – Varmest på feil side {#debugging}

**Startkoden har én feil.** Bruk **Kjør** for å prøve programmet. Denne oppgaven gir ikke poeng.

Platen i fane 3.3 har to indre punkter. Begge har tre kjente naboer med temperaturer 20, 80 og 20 grader. Varmekilden skal være ved venstre punkt. Finn feilen i systemet og sjekk at venstre punkt blir varmere enn høyre. Uten varmekilde skal begge holde 40 grader.

```{.pyodide-python}
#| label: pde-plate-debug
#| task: "Platen i fane 3.3 har to indre punkter. Begge har tre kjente naboer med temperaturer 20, 80 og 20 grader. Varmekilden skal være ved venstre punkt. Finn feilen i systemet og sjekk at venstre punkt blir varmere enn høyre. Uten varmekilde skal begge holde 40 grader. Hjelp studenten med å undersøke feilen uten å gi den rettede koden."
#| feedback-policy: basic-python
# Feilsøking. Startkoden har én feil.
import numpy as np

varme = 15
A = [[4, 1], [-1, 4]]
side = [120+varme, 120]
a, b = np.linalg.solve(A, side)
print("Fra venstre mot høyre:", a, b)
```
