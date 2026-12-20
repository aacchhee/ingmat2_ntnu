I oppgave 1–3 skriver du selv det som skal stå i stedet for `pass`. Bruk `return` for å gi tilbake et tall. I oppgave 4 og 5 endrer du koden som står der. I oppgave 6 drar du uttrykk på plass etter hva de anslår og hvor nøyaktige de er. Hver oppgave kjøres for seg.

#### 1. Avstand mellom naboer

Før vi kan regne med differanser, må vi kjenne avstanden $h$ mellom nabopunktene i gitteret fra fane 2.1. Fullfør `avstand(L, antall_punkter)` slik at den returnerer denne avstanden som et tall. Staven har lengde $L$ cm. Vi fordeler `antall_punkter` punkter jevnt fra 0 til $L$, og begge endene er med. Antallet mellomrom er én mindre enn antallet punkter. Avstanden er lengden $L$ delt på antallet mellomrom. Her er $L>0$, og `antall_punkter` er et helt tall som er minst 2. For eksempel gir fem punkter på en stav på 4 cm fire mellomrom, så `avstand(4, 5)` skal gi 1.

```{.py-exercise}
#| label: pde-grid-point-spacing
#| caption: Avstand mellom naboer
#| task: "Før vi kan regne med differanser, må vi kjenne avstanden h mellom nabopunktene i gitteret fra fane 2.1. Fullfør avstand(L, antall_punkter) slik at den returnerer denne avstanden som et tall. Staven har lengde L cm. Vi fordeler antall_punkter punkter jevnt fra 0 til L, og begge endene er med. Antallet mellomrom er én mindre enn antallet punkter. Avstanden er lengden L delt på antallet mellomrom. Her er L>0, og antall_punkter er et helt tall som er minst 2. For eksempel gir fem punkter på en stav på 4 cm fire mellomrom, så avstand(4, 5) skal gi 1."
def avstand(L, antall_punkter):
    # Finn antallet mellomrom.
    # Del lengden på antallet mellomrom og returner svaret.
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (1)) < 1e-8)(avstand(4, 5)), "Fem punkter gir fire mellomrom, ikke fem. `avstand(4, 5)` skal gi 1, som i fane 2.1."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (0.5)) < 1e-8)(avstand(4, 9)), "Ni punkter gir åtte mellomrom. `avstand(4, 9)` skal gi 0.5."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (1)) < 1e-8)(avstand(1, 2)), "Med bare de to endepunktene er det ett mellomrom. `avstand(1, 2)` skal gi 1."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (1/3)) < 1e-8)(avstand(1, 4)), "`avstand(1, 4)` skal gi 1/3, omtrent 0.3333. Behold alle desimalene."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (0.75)) < 1e-8)(avstand(3, 5)), "`avstand(3, 5)` skal gi 0.75: fire mellomrom på 3 cm."

## RIGHT ##
def avstand(L, antall_punkter):
    return L/(antall_punkter-1)

## WRONG ##
def avstand(L, antall_punkter):
    return L/antall_punkter
```
#### 2. Stigningstall i hvert punkt

Med temperaturene i alle punktene på et gitter kan vi anslå stigningen $u_x$ i hvert punkt, også i endene. Vi bruker de tre differansene fra fane 2.2. Fullfør `stigningstall(u, h)` slik at den returnerer en NumPy-array med ett anslag for hvert punkt, altså like mange tall som i `u`. Her er `u` en NumPy-array med minst tre temperaturer fra venstre mot høyre, og $h>0$ er avstanden mellom naboene. Det første punktet har bare en nabo til høyre. Der bruker du foroverdifferansen `(u[1] - u[0])/h`. Det siste punktet har bare en nabo til venstre. Der bruker du bakoverdifferansen `(u[-1] - u[-2])/h`. Et indre punkt `u[i]` har en nabo på hver side. Der bruker du den sentrale differansen `(u[i+1] - u[i-1])/(2*h)`. Lag først en array med nuller med `np.zeros(len(u))`, der `len(u)` er antallet tall i `u`. Sett inn anslagene for de to endene på plass 0 og plass -1, som `b[0]` og `b[-1]` i fane 2.5. Fyll så de indre plassene med en `for`-løkke over `range(1, len(u)-1)`, som gir `i` fra 1 til og med `len(u)-2`. For eksempel skal `stigningstall(np.array([60, 30, 20]), 1)` gi `[-30, -20, -10]`. Det er stigningstallene fra fane 2.2: $(30-60)/1=-30$ ved 0 cm, $(20-60)/2=-20$ ved 1 cm og $(20-30)/1=-10$ ved 2 cm.

```{.py-exercise}
#| label: pde-grid-slope-array
#| caption: Stigningstall i hvert punkt
#| task: "Med temperaturene i alle punktene på et gitter kan vi anslå stigningen u_x i hvert punkt, også i endene. Vi bruker de tre differansene fra fane 2.2. Fullfør stigningstall(u, h) slik at den returnerer en NumPy-array med ett anslag for hvert punkt, altså like mange tall som i u. Her er u en NumPy-array med minst tre temperaturer fra venstre mot høyre, og h>0 er avstanden mellom naboene. Det første punktet har bare en nabo til høyre. Der bruker du foroverdifferansen (u[1] - u[0])/h. Det siste punktet har bare en nabo til venstre. Der bruker du bakoverdifferansen (u[-1] - u[-2])/h. Et indre punkt u[i] har en nabo på hver side. Der bruker du den sentrale differansen (u[i+1] - u[i-1])/(2*h). Lag først en array med nuller med np.zeros(len(u)), der len(u) er antallet tall i u. Sett inn anslagene for de to endene på plass 0 og plass -1, som b[0] og b[-1] i fane 2.5. Fyll så de indre plassene med en for-løkke over range(1, len(u)-1), som gir i fra 1 til og med len(u)-2. For eksempel skal stigningstall(np.array([60, 30, 20]), 1) gi [-30, -20, -10]. Det er stigningstallene fra fane 2.2: (30-60)/1 = -30 ved 0 cm, (20-60)/2 = -20 ved 1 cm og (20-30)/1 = -10 ved 2 cm."
import numpy as np

def stigningstall(u, h):
    # Lag en array med like mange nuller som det er tall i u.
    # Sett inn foroverdifferansen først og bakoverdifferansen sist.
    # Fyll de indre plassene med sentrale differanser i en løkke, og returner arrayen.
    pass

## TESTS ##
assert (lambda np: (lambda r: np.ndim(r) == 1 and len(r) == 3)(stigningstall(np.array([60, 30, 20]), 1)))(__import__("numpy")), "Det skal være ett anslag i hvert punkt, også i de to endene. `stigningstall(np.array([60, 30, 20]), 1)` skal gi tre tall."
assert (lambda np: (lambda r: np.ndim(r) == 1 and len(r) == 3 and np.allclose(np.asarray(r, dtype=float), [-30, -20, -10], rtol=0, atol=1e-8))(stigningstall(np.array([60, 30, 20]), 1)))(__import__("numpy")), "I endene har vi bare én nabo og deler på h. I et indre punkt går vi fra naboen til venstre til naboen til høyre og deler på 2h. `stigningstall(np.array([60, 30, 20]), 1)` skal gi `[-30, -20, -10]`, som i fane 2.2."
assert (lambda np: (lambda r: np.ndim(r) == 1 and len(r) == 4 and np.allclose(np.asarray(r, dtype=float), [2, 4, 8, 10], rtol=0, atol=1e-8))(stigningstall(np.array([0, 4, 16, 36]), 2)))(__import__("numpy")), "Verdiene er x² for x = 0, 2, 4, 6. Med h = 2 deler du på 2 i endene og på 4 i de indre punktene. `stigningstall(np.array([0, 4, 16, 36]), 2)` skal gi `[2, 4, 8, 10]`."
assert (lambda np: (lambda r: np.ndim(r) == 1 and len(r) == 4 and np.allclose(np.asarray(r, dtype=float), [3, 3, 3, 3], rtol=0, atol=1e-8))(stigningstall(np.array([20, 21.5, 23, 24.5]), 0.5)))(__import__("numpy")), "Langs en rett linje gir alle tre differansene samme stigning. `stigningstall(np.array([20, 21.5, 23, 24.5]), 0.5)` skal gi `[3, 3, 3, 3]`."
assert (lambda np: (lambda r: np.ndim(r) == 1 and len(r) == 4 and np.allclose(np.asarray(r, dtype=float), [0.5, 0.75, 1.25, 1.5], rtol=0, atol=1e-8))(stigningstall(np.array([1, 2, 4, 7]), 2)))(__import__("numpy")), "`stigningstall(np.array([1, 2, 4, 7]), 2)` skal gi `[0.5, 0.75, 1.25, 1.5]`. Lag arrayen med `np.zeros(len(u))`, så kan den holde desimaltall."

## RIGHT ##
import numpy as np

def stigningstall(u, h):
    d = np.zeros(len(u))
    d[0] = (u[1] - u[0])/h
    d[-1] = (u[-1] - u[-2])/h
    for i in range(1, len(u)-1):
        d[i] = (u[i+1] - u[i-1])/(2*h)
    return d

## WRONG ##
import numpy as np

def stigningstall(u, h):
    d = np.zeros(len(u))
    d[0] = (u[1] - u[0])/h
    d[-1] = (u[-1] - u[-2])/h
    for i in range(1, len(u)-1):
        d[i] = (u[i+1] - u[i-1])/h
    return d
```
#### 3. Høyresiden i ligningssystemet

I fane 2.4 skrev vi Poissons ligning som et ligningssystem $A\mathbf u=\mathbf b$. Nå skal du lage høyresiden $\mathbf b$ for en stav med hvilken som helst oppdeling. Fullfør `hoyreside(L, n, venstre, hoyre, q)`. Staven har lengde $L$ cm og er delt i $n$ like lange intervaller, så $h=L/n$. Da er det $n-1$ indre punkter med ukjent temperatur. Endene holdes på temperaturene `venstre` og `hoyre` i °C, og kilden $q$ i °C/cm² er den samme overalt. Returner en NumPy-array med $n-1$ tall. Hver plass får $h^2q$. I tillegg legger du `venstre` til første plass og `hoyre` til siste plass, fordi de kjente endetemperaturene er flyttet over på høyre side. Med $n=2$ er første og siste plass den samme, og begge endetemperaturene skal legges til der. Lag arrayen med `np.zeros(n-1)` og kall den `b`. Når du legger et tall til en NumPy-array, legges det til på hver plass. Bruk `+=` på `b[0]` og `b[-1]`, som i fane 2.5. Her er $L>0$, og $n\ge2$ er et helt tall. For eksempel skal `hoyreside(4, 4, 20, 24, 2)` gi `[22, 2, 26]`, som er høyresiden i fane 2.4.

```{.py-exercise}
#| label: pde-grid-right-hand-side
#| caption: Høyresiden i ligningssystemet
#| task: "I fane 2.4 skrev vi Poissons ligning som et ligningssystem A u = b. Nå skal du lage høyresiden b for en stav med hvilken som helst oppdeling. Fullfør hoyreside(L, n, venstre, hoyre, q). Staven har lengde L cm og er delt i n like lange intervaller, så h = L/n. Da er det n-1 indre punkter med ukjent temperatur. Endene holdes på temperaturene venstre og hoyre i °C, og kilden q i °C/cm² er den samme overalt. Returner en NumPy-array med n-1 tall. Hver plass får h²q. I tillegg legger du venstre til første plass og hoyre til siste plass, fordi de kjente endetemperaturene er flyttet over på høyre side. Med n = 2 er første og siste plass den samme, og begge endetemperaturene skal legges til der. Lag arrayen med np.zeros(n-1) og kall den b. Når du legger et tall til en NumPy-array, legges det til på hver plass. Bruk += på b[0] og b[-1], som i fane 2.5. Her er L>0, og n≥2 er et helt tall. For eksempel skal hoyreside(4, 4, 20, 24, 2) gi [22, 2, 26], som er høyresiden i fane 2.4."
import numpy as np

def hoyreside(L, n, venstre, hoyre, q):
    # Finn h og lag en array med h²q på hver av de n-1 plassene.
    # Legg til endetemperaturene på første og siste plass.
    # Returner arrayen.
    pass

## TESTS ##
assert (lambda np: (lambda r: np.ndim(r) == 1 and len(r) == 3)(hoyreside(4, 4, 20, 24, 2)))(__import__("numpy")), "n intervaller gir n - 1 indre punkter med ukjent temperatur. `hoyreside(4, 4, 20, 24, 2)` skal gi tre tall."
assert (lambda np: (lambda r: np.ndim(r) == 1 and len(r) == 3 and np.allclose(np.asarray(r, dtype=float), [22, 2, 26], rtol=0, atol=1e-8))(hoyreside(4, 4, 20, 24, 2)))(__import__("numpy")), "Hver plass får h²q, og en kjent endetemperatur legges til plassen for nabopunktet. `hoyreside(4, 4, 20, 24, 2)` skal gi `[22, 2, 26]`, som i fane 2.4."
assert (lambda np: (lambda r: np.ndim(r) == 1 and len(r) == 3 and np.allclose(np.asarray(r, dtype=float), [1, 1, 11], rtol=0, atol=1e-8))(hoyreside(1, 4, 0, 10, 16)))(__import__("numpy")), "Husk faktoren h². Med L = 1 og n = 4 er h = 0,25 og h²q = 1. `hoyreside(1, 4, 0, 10, 16)` skal gi `[1, 1, 11]`."
assert (lambda np: (lambda r: np.ndim(r) == 1 and len(r) == 1 and np.allclose(np.asarray(r, dtype=float), [53], rtol=0, atol=1e-8))(hoyreside(1, 2, 20, 30, 12)))(__import__("numpy")), "Med n = 2 er det bare én ukjent, og begge endetemperaturene skal legges til den ene plassen. `hoyreside(1, 2, 20, 30, 12)` skal gi `[53]`."
assert (lambda np: (lambda r: np.ndim(r) == 1 and len(r) == 4 and np.allclose(np.asarray(r, dtype=float), [14, 4, 4, 34], rtol=0, atol=1e-8))(hoyreside(2, 5, 10, 30, 25)))(__import__("numpy")), "Venstre ende hører til første plass og høyre ende til siste. `hoyreside(2, 5, 10, 30, 25)` har h = 0,4 og skal gi `[14, 4, 4, 34]`."

## RIGHT ##
import numpy as np

def hoyreside(L, n, venstre, hoyre, q):
    h = L/n
    b = np.zeros(n-1) + h**2*q
    b[0] += venstre
    b[-1] += hoyre
    return b

## WRONG ##
import numpy as np

def hoyreside(L, n, venstre, hoyre, q):
    h = L/n
    b = np.zeros(n-1) + h**2*q
    b[0] = venstre
    b[-1] = hoyre
    return b
```
#### 4. Andrederivert i hvert indre punkt

Programmet nedenfor skal anslå den andrederiverte $u_{xx}$ i hvert indre punkt på et gitter med formelen $(V-2M+H)/h^2$ fra fane 2.3. Her er `u` en NumPy-array med minst tre verdier fra venstre mot høyre, og $h>0$ er avstanden mellom punktene. I det indre punktet `u[k]` er anslaget `(u[k-1] - 2*u[k] + u[k+1])/h**2`. Svaret `d` skal ha `len(u)-2` tall. Plass 0 i `d` hører til det første indre punktet `u[1]`, plass 1 hører til `u[2]`, og så videre. Det er samme forskyvning som i fane 2.4, der $u_1$ ligger i `u[0]`. Nå bruker løkka `u[i]` som midtpunkt på plass `i`. For `i = 0` blir da `u[i-1]` lik `u[-1]`, som er den siste verdien i arrayen. Endre løkka slik at plass `i` får anslaget i punktet `u[i+1]`. For eksempel er `np.array([0, 1, 8, 27, 64])` verdiene av $x^3$ for $x=0, 1, 2, 3, 4$. For denne funksjonen er $u_{xx}=6x$. Derfor skal `krumning(np.array([0, 1, 8, 27, 64]), 1)` gi `[6, 12, 18]`, men koden gir nå `[65, 6, 12]`.

```{.py-exercise}
#| label: pde-grid-curvature-array
#| caption: Andrederivert i hvert indre punkt
#| task: "Programmet nedenfor skal anslå den andrederiverte u_xx i hvert indre punkt på et gitter med formelen (V - 2M + H)/h² fra fane 2.3. Her er u en NumPy-array med minst tre verdier fra venstre mot høyre, og h>0 er avstanden mellom punktene. I det indre punktet u[k] er anslaget (u[k-1] - 2*u[k] + u[k+1])/h**2. Svaret d skal ha len(u)-2 tall. Plass 0 i d hører til det første indre punktet u[1], plass 1 hører til u[2], og så videre. Det er samme forskyvning som i fane 2.4, der u_1 ligger i u[0]. Nå bruker løkka u[i] som midtpunkt på plass i. For i = 0 blir da u[i-1] lik u[-1], som er den siste verdien i arrayen. Endre løkka slik at plass i får anslaget i punktet u[i+1]. For eksempel er np.array([0, 1, 8, 27, 64]) verdiene av x³ for x = 0, 1, 2, 3, 4. For denne funksjonen er u_xx = 6x. Derfor skal krumning(np.array([0, 1, 8, 27, 64]), 1) gi [6, 12, 18], men koden gir nå [65, 6, 12]."
import numpy as np

def krumning(u, h):
    m = len(u) - 2          # antall indre punkter
    d = np.zeros(m)
    for i in range(m):
        d[i] = (u[i-1] - 2*u[i] + u[i+1])/h**2
    return d

## TESTS ##
assert (lambda np: (lambda r: np.ndim(r) == 1 and len(r) == 3)(krumning(np.array([0, 1, 8, 27, 64]), 1)))(__import__("numpy")), "Det skal være ett anslag for hvert indre punkt. Med fem verdier skal `krumning(np.array([0, 1, 8, 27, 64]), 1)` gi tre tall."
assert (lambda np: (lambda r: np.ndim(r) == 1 and len(r) == 3 and np.allclose(np.asarray(r, dtype=float), [6, 12, 18], rtol=0, atol=1e-8))(krumning(np.array([0, 1, 8, 27, 64]), 1)))(__import__("numpy")), "Plass 0 i svaret skal være anslaget i det første indre punktet, `u[1]`, med naboene på hver side. For x³ er u_xx = 6x, så `krumning(np.array([0, 1, 8, 27, 64]), 1)` skal gi `[6, 12, 18]`."
assert (lambda np: (lambda r: np.ndim(r) == 1 and len(r) == 3 and np.allclose(np.asarray(r, dtype=float), [3, 6, 9], rtol=0, atol=1e-8))(krumning(np.array([0, 0.125, 1, 3.375, 8]), 0.5)))(__import__("numpy")), "Verdiene er x³ for x = 0; 0,5; 1; 1,5; 2. Del på h². `krumning(np.array([0, 0.125, 1, 3.375, 8]), 0.5)` skal gi `[3, 6, 9]`."
assert (lambda np: (lambda r: np.ndim(r) == 1 and len(r) == 1 and np.allclose(np.asarray(r, dtype=float), [5], rtol=0, atol=1e-8))(krumning(np.array([60, 30, 20]), 2)))(__import__("numpy")), "Med tre punkter er det bare ett indre punkt. `krumning(np.array([60, 30, 20]), 2)` skal gi `[5]`: stigningen øker fra -15 til -5 over 2 cm."
assert (lambda np: (lambda r: np.ndim(r) == 1 and len(r) == 1 and np.allclose(np.asarray(r, dtype=float), [-12], rtol=0, atol=1e-8))(krumning(np.array([20, 26.5, 30]), 0.5)))(__import__("numpy")), "Med h = 0,5 deler du på h² = 0,25. `krumning(np.array([20, 26.5, 30]), 0.5)` skal gi `[-12]`. Det passer med Poissons ligning -u'' = q for en stav med kilde q = 12."

## RIGHT ##
import numpy as np

def krumning(u, h):
    m = len(u) - 2          # antall indre punkter
    d = np.zeros(m)
    for i in range(m):
        d[i] = (u[i] - 2*u[i+1] + u[i+2])/h**2
    return d

## WRONG ##
import numpy as np

def krumning(u, h):
    m = len(u) - 2          # antall indre punkter
    d = np.zeros(m)
    for i in range(1, m):
        d[i] = (u[i-1] - 2*u[i] + u[i+1])/h**2
    return d
```
#### 5. Temperaturen i hele staven

Programmet nedenfor løser Poissons ligning $-u''=q$ for en stav, som i fane 2.4 og 2.5. Staven har lengde $L$ cm og er delt i $n$ like lange intervaller. Endene holdes på temperaturene `venstre` og `hoyre` i °C, og kilden $q$ i °C/cm² er den samme overalt. Løkka fyller matrisen `A` og høyresiden `b`. Så gir `np.linalg.solve` de $n-1$ ukjente temperaturene $u_1, \ldots, u_{n-1}$ i arrayen `u`. Nå returnerer funksjonen bare disse. Vi vil ha temperaturen i alle de $n+1$ gitterpunktene fra fane 2.1, slik at vi kan tegne hele profilen. Endre slutten av programmet slik at det returnerer en NumPy-array med $n+1$ tall: `venstre` først, så de indre temperaturene i samme rekkefølge, og `hoyre` sist. Lag arrayen med `np.zeros(n+1)`. Sett inn endetemperaturene, og fyll inn de indre temperaturene med en løkke. Husk at $u_1$ ligger i `u[0]`. Her er $L>0$, og $n\ge2$ er et helt tall. For eksempel gir `stavtemperatur(4, 4, 20, 24, 2)` nå `[24, 26, 26]`, men skal gi `[20, 24, 26, 26, 24]`.

```{.py-exercise}
#| label: pde-grid-rod-temperature
#| caption: Temperaturen i hele staven
#| task: "Programmet nedenfor løser Poissons ligning -u'' = q for en stav, som i fane 2.4 og 2.5. Staven har lengde L cm og er delt i n like lange intervaller. Endene holdes på temperaturene venstre og hoyre i °C, og kilden q i °C/cm² er den samme overalt. Løkka fyller matrisen A og høyresiden b. Så gir np.linalg.solve de n-1 ukjente temperaturene u_1, ..., u_(n-1) i arrayen u. Nå returnerer funksjonen bare disse. Vi vil ha temperaturen i alle de n+1 gitterpunktene fra fane 2.1, slik at vi kan tegne hele profilen. Endre slutten av programmet slik at det returnerer en NumPy-array med n+1 tall: venstre først, så de indre temperaturene i samme rekkefølge, og hoyre sist. Lag arrayen med np.zeros(n+1). Sett inn endetemperaturene, og fyll inn de indre temperaturene med en løkke. Husk at u_1 ligger i u[0]. Her er L>0, og n≥2 er et helt tall. For eksempel gir stavtemperatur(4, 4, 20, 24, 2) nå [24, 26, 26], men skal gi [20, 24, 26, 26, 24]."
import numpy as np

def stavtemperatur(L, n, venstre, hoyre, q):
    h = L/n
    A = np.zeros((n-1, n-1))
    b = np.zeros(n-1)
    for j in range(n-1):
        A[j, j] = 2
        if j > 0:
            A[j, j-1] = -1
        if j < n-2:
            A[j, j+1] = -1
        b[j] = h**2*q
    b[0] += venstre
    b[-1] += hoyre
    u = np.linalg.solve(A, b)
    return u

## TESTS ##
assert (lambda np: (lambda r: np.ndim(r) == 1 and len(r) == 5)(stavtemperatur(4, 4, 20, 24, 2)))(__import__("numpy")), "Fire intervaller gir fem gitterpunkter, og begge endene skal være med. `stavtemperatur(4, 4, 20, 24, 2)` skal gi fem tall."
assert (lambda np: (lambda r: np.ndim(r) == 1 and len(r) == 5 and np.allclose(np.asarray(r, dtype=float), [20, 24, 26, 26, 24], rtol=0, atol=1e-8))(stavtemperatur(4, 4, 20, 24, 2)))(__import__("numpy")), "Endetemperaturene står først og sist. De indre temperaturene fra np.linalg.solve står i midten i samme rekkefølge. `stavtemperatur(4, 4, 20, 24, 2)` skal gi `[20, 24, 26, 26, 24]`, som i fane 2.4."
assert (lambda np: (lambda r: np.ndim(r) == 1 and len(r) == 3 and np.allclose(np.asarray(r, dtype=float), [20, 26.5, 30], rtol=0, atol=1e-8))(stavtemperatur(1, 2, 20, 30, 12)))(__import__("numpy")), "Med n = 2 er det én ukjent mellom endene. `stavtemperatur(1, 2, 20, 30, 12)` skal gi `[20, 26.5, 30]`."
assert (lambda np: (lambda r: np.ndim(r) == 1 and len(r) == 4 and np.allclose(np.asarray(r, dtype=float), [10, 20, 30, 40], rtol=0, atol=1e-8))(stavtemperatur(3, 3, 10, 40, 0)))(__import__("numpy")), "Uten kilde ligger alle temperaturene på den rette linjen mellom endeverdiene. `stavtemperatur(3, 3, 10, 40, 0)` skal gi `[10, 20, 30, 40]`."
assert (lambda np: (lambda r: np.ndim(r) == 1 and len(r) == 11 and np.allclose(np.asarray(r, dtype=float), [20 + 10*x + 6*x*(1-x) for x in np.linspace(0, 1, 11)], rtol=0, atol=1e-8))(stavtemperatur(1, 10, 20, 30, 12)))(__import__("numpy")), "`stavtemperatur(1, 10, 20, 30, 12)` skal gi elleve tall som begynner med 20, har 26,5 i midten og slutter med 30. Med konstant kilde gir metoden nøyaktig 20 + 10x + 6x(1 - x) i punktene x = 0; 0,1; ...; 1."

## RIGHT ##
import numpy as np

def stavtemperatur(L, n, venstre, hoyre, q):
    h = L/n
    A = np.zeros((n-1, n-1))
    b = np.zeros(n-1)
    for j in range(n-1):
        A[j, j] = 2
        if j > 0:
            A[j, j-1] = -1
        if j < n-2:
            A[j, j+1] = -1
        b[j] = h**2*q
    b[0] += venstre
    b[-1] += hoyre
    u = np.linalg.solve(A, b)
    T = np.zeros(n+1)
    T[0] = venstre
    T[-1] = hoyre
    for j in range(n-1):
        T[j+1] = u[j]
    return T

## WRONG ##
import numpy as np

def stavtemperatur(L, n, venstre, hoyre, q):
    h = L/n
    A = np.zeros((n-1, n-1))
    b = np.zeros(n-1)
    for j in range(n-1):
        A[j, j] = 2
        if j > 0:
            A[j, j-1] = -1
        if j < n-2:
            A[j, j+1] = -1
        b[j] = h**2*q
    b[0] += venstre
    b[-1] += hoyre
    u = np.linalg.solve(A, b)
    T = np.zeros(n+1)
    T[0] = venstre
    T[-1] = hoyre
    for j in range(n-1):
        T[j] = u[j]
    return T
```
#### 6. Differanser og nøyaktighet

Uttrykkene nedenfor ligner dem du har programmert denne uken. Sorter dem etter hva de anslår og hvor nøyaktige de er.

```{.math-exercise}
#| label: pde-grid-difference-orders
#| partial-credit: true
#| tests: |
#|   - name: alle uttrykkene i riktig kolonne
#|     answers: {anslag: {"$u'$, første orden": [fram, bak], "$u'$, andre orden": [sentral], "$u''$, andre orden": [andre, nestet]}}
#|     expect: correct
#|   - name: samme uttrykk i en annen rekkefølge i kolonnene
#|     answers: {anslag: {"$u'$, første orden": [bak, fram], "$u'$, andre orden": [sentral], "$u''$, andre orden": [nestet, andre]}}
#|     expect: correct
#|   - name: den sentrale differansen regnet som første orden
#|     answers: {anslag: {"$u'$, første orden": [fram, bak, sentral], "$u'$, andre orden": [], "$u''$, andre orden": [andre, nestet]}}
#|     expect: partial
#|   - name: nevneren h i stedet for 2h, som i startkoden til oppgave 4
#|     answers: {anslag: {"$u'$, første orden": [fram, bak], "$u'$, andre orden": [sentral, dobbel], "$u''$, andre orden": [andre, nestet]}}
#|     expect: partial
#|   - name: delt på h bare én gang, som i startkoden til oppgave 5
#|     answers: {anslag: {"$u'$, første orden": [fram, bak], "$u'$, andre orden": [sentral], "$u''$, andre orden": [andre, nestet, liten]}}
#|     expect: partial
#|   - name: forover og bakover byttet med sentral
#|     answers: {anslag: {"$u'$, første orden": [sentral], "$u'$, andre orden": [fram, bak], "$u''$, andre orden": [andre, nestet]}}
#|     expect: wrong
$V$, $M$ og $H$ er verdiene i tre nabopunkter, fra venstre mot høyre. Avstanden mellom naboene er $h$. Fem av uttrykkene anslår $u'$ eller $u''$ i punktet med verdien $M$. Dra hvert av dem til kolonnen som viser hva det anslår og hvilken orden nøyaktigheten har. De to andre anslår verken $u'$ eller $u''$. La dem ligge igjen i listen.

::: {.parsons #anslag columns="$u'$, første orden|$u'$, andre orden|$u''$, andre orden"}
- sentral: $(H-V)/(2h)$
- liten: $(V-2M+H)/h$
- fram: $(H-M)/h$
- nestet: $\bigl((H-M)/h-(M-V)/h\bigr)/h$
- dobbel: $(H-V)/h$
- andre: $(V-2M+H)/h^2$
- bak: $(M-V)/h$
:::
#| answer: {"$u'$, første orden": [fram, bak], "$u'$, andre orden": [sentral], "$u''$, andre orden": [andre, nestet]}
```

### 7. Feilsøking – Samme kurve på tre gitter {#debugging}

**Startkoden har én feil.** Bruk **Kjør** for å prøve programmet. Denne oppgaven gir ikke poeng.

Kurven er $u(x)=x^2$. Vi anslår den andrederiverte ved $x=1$. Svaret skal være 2 for alle tre avstandene. Finn ut hvorfor det første forsøket virker og de to andre gir feil svar. Etter rettingen kan du endre kurven til $u(x)=x^4$. Da skal anslagene nærme seg $u''(1)=12$.

```{.pyodide-python}
#| label: pde-grid-second-difference-debug
#| task: "Kurven er $u(x)=x^2$. Vi anslår den andrederiverte ved $x=1$. Svaret skal være 2 for alle tre avstandene. Finn ut hvorfor det første forsøket virker og de to andre gir feil svar. Etter rettingen kan du endre kurven til $u(x)=x^4$. Da skal anslagene nærme seg $u''(1)=12$. Hjelp studenten med å undersøke feilen uten å gi den rettede koden."
#| feedback-policy: basic-python
# Feilsøking. Startkoden har én feil.
def andregrad(x):
    return x**2

x = 1
for h in [1, 0.5, 0.25]:
    venstre = andregrad(x-h)
    midtverdi = andregrad(x)
    hoyre = andregrad(x+h)
    verdi = (venstre - 2*midtverdi + hoyre)/h
    print(h, verdi)
```
