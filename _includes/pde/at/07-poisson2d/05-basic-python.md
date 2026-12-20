### Rutenett i to dimensjoner

De fem første oppgavene er uavhengige av hverandre. Bruk `return` for å gi svaret tilbake. **Sjekk** tester svaret ditt med flere verdier. I [oppgave 6](#debugging) skal du finne og rette en feil i et program.

**Oppgave 1–3 · Fyll ut funksjonen**

Behold linjen som begynner med `def`. Bytt ut `pass` med din egen kode. Behold innrykket på fire mellomrom.

#### 1. Fra rute til vektor

Når vi løser $L\vec{u}=\vec{F}$, legger vi radene i tabellen med ukjente etter hverandre i én vektor, som i [fane 7.2](#row-by-row). Fullfør `indeks(i, j, n)` som returnerer plassen i vektoren til verdien i rad `i` og kolonne `j` når hver rad har `n` verdier. Alle indekser teller fra 0. Før rad `i` ligger `i` hele rader med `n` verdier i hver. Deretter kommer `j` verdier i samme rad. Plassen er derfor $p=i\cdot n+j$. Returner et heltall. For eksempel skal `indeks(1, 2, 3)` gi 5. Med tre kolonner har rad 0 plassene 0, 1 og 2, og rad 1 har plassene 3, 4 og 5.

```{.py-exercise}
#| label: pde-poisson2d-vector-index
#| caption: Fra rute til vektor
#| task: "Når vi løser $L\\vec{u}=\\vec{F}$, legger vi radene i tabellen med ukjente etter hverandre i én vektor, som i fane 7.2. Fullfør indeks(i, j, n) som returnerer plassen i vektoren til verdien i rad i og kolonne j når hver rad har n verdier. Alle indekser teller fra 0. Før rad i ligger i hele rader med n verdier i hver. Deretter kommer j verdier i samme rad. Plassen er derfor $p=i\\cdot n+j$. Returner et heltall. For eksempel skal indeks(1, 2, 3) gi 5. Med tre kolonner har rad 0 plassene 0, 1 og 2, og rad 1 har plassene 3, 4 og 5."
def indeks(i, j, n):
    pass

## TESTS ##
assert (lambda resultat: isinstance(resultat, __import__("numbers").Integral) and not isinstance(resultat, bool) and resultat == 5)(indeks(1, 2, 3)), "Før rad 1 ligger hele rad 0 med 3 verdier. Derfor skal `indeks(1, 2, 3)` gi 3 + 2 = 5."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Integral) and not isinstance(resultat, bool) and resultat == 3)(indeks(0, 3, 4)), "`indeks(0, 3, 4)` skal gi 3. I rad 0 er plassen lik kolonneindeksen j."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Integral) and not isinstance(resultat, bool) and resultat == 4)(indeks(1, 0, 4)), "`indeks(1, 0, 4)` skal gi 4. Den første verdien i rad 1 kommer rett etter de fire verdiene i rad 0."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Integral) and not isinstance(resultat, bool) and resultat == 7)(indeks(3, 1, 2)), "`indeks(3, 1, 2)` skal gi 7. Før rad 3 ligger tre rader med to verdier i hver."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Integral) and not isinstance(resultat, bool) and resultat == 7)(indeks(2, 1, 3)), "`indeks(2, 1, 3)` skal gi 7."

## RIGHT ##
def indeks(i, j, n):
    return i*n + j

## WRONG ##
def indeks(i, j, n):
    return j*n + i
```
#### 2. Nummerer de indre punktene

Figuren i [fane 7.2](#row-by-row) skriver plassen i vektoren ved hvert indre punkt. Nå skal vi lagre de samme tallene i en tabell. Fullfør `indekstabell(m, n)` som returnerer en NumPy-array med `m` rader og `n` kolonner. Tallet i rad `i` og kolonne `j` skal være plassen $i\cdot n+j$ fra oppgave 1. Her er `m` og `n` positive heltall. Lag først en tabell med nuller med `np.zeros((m, n))`. Bruk så to `for`-løkker inni hverandre. Den ytre løkken går gjennom radene med `range(m)`, og den indre går gjennom kolonnene med `range(n)`. Kaller du tabellen `tabell`, er tallet i rad `i` og kolonne `j` elementet `tabell[i, j]`. For eksempel skal `indekstabell(2, 3)` gi en tabell med radene `[0, 1, 2]` og `[3, 4, 5]`.

```{.py-exercise}
#| label: pde-poisson2d-index-table
#| caption: Nummerer de indre punktene
#| task: "Figuren i fane 7.2 skriver plassen i vektoren ved hvert indre punkt. Nå skal vi lagre de samme tallene i en tabell. Fullfør indekstabell(m, n) som returnerer en NumPy-array med m rader og n kolonner. Tallet i rad i og kolonne j skal være plassen $i\\cdot n+j$ fra oppgave 1. Her er m og n positive heltall. Lag først en tabell med nuller med np.zeros((m, n)). Bruk så to for-løkker inni hverandre. Den ytre løkken går gjennom radene med range(m), og den indre går gjennom kolonnene med range(n). Kaller du tabellen tabell, er tallet i rad i og kolonne j elementet tabell[i, j]. For eksempel skal indekstabell(2, 3) gi en tabell med radene [0, 1, 2] og [3, 4, 5]."
import numpy as np

def indekstabell(m, n):
    # Lag en tabell med m rader og n kolonner fylt med nuller.
    # Gå gjennom alle rader og kolonner og sett inn plassen i vektoren.
    # Returner tabellen.
    pass

## TESTS ##
assert (lambda np: (lambda r: np.shape(r) == (2, 3) and np.allclose(r, [[0, 1, 2], [3, 4, 5]]))(indekstabell(2, 3)))(__import__("numpy")), "Fyll tabellen rad for rad. Hver rad har n verdier, så `indekstabell(2, 3)` skal gi radene [0, 1, 2] og [3, 4, 5]."
assert (lambda np: np.shape(indekstabell(3, 2)) == (3, 2))(__import__("numpy")), "`indekstabell(3, 2)` skal ha 3 rader og 2 kolonner. Lag tabellen med np.zeros((m, n))."
assert (lambda np: (lambda r: np.shape(r) == (3, 2) and np.allclose(r, [[0, 1], [2, 3], [4, 5]]))(indekstabell(3, 2)))(__import__("numpy")), "`indekstabell(3, 2)` skal gi radene [0, 1], [2, 3] og [4, 5]. Gang radnummeret i med antall kolonner n."
assert (lambda np: (lambda r: np.shape(r) == (3, 4) and np.allclose(r, [[0, 1, 2, 3], [4, 5, 6, 7], [8, 9, 10, 11]]))(indekstabell(3, 4)))(__import__("numpy")), "`indekstabell(3, 4)` skal gi radene [0, 1, 2, 3], [4, 5, 6, 7] og [8, 9, 10, 11]."

## RIGHT ##
import numpy as np

def indekstabell(m, n):
    tabell = np.zeros((m, n))
    for i in range(m):
        for j in range(n):
            tabell[i, j] = i*n + j
    return tabell

## WRONG ##
import numpy as np

def indekstabell(m, n):
    tabell = np.zeros((m, n))
    for i in range(m):
        for j in range(n):
            tabell[i, j] = j*m + i
    return tabell
```
#### 3. Fempunktsformelen i hele rutenettet

Med fempunktsformelen fra [fane 7.1](#grid) får vi en tilnærming til $\Delta u=u_{xx}+u_{yy}$ i hvert indre punkt. Her er `U` en NumPy-array med verdiene i alle punktene i rutenettet, også randpunktene. Steglengden `h` er den samme i begge retninger. Fullfør `fempunkt(U, h)` som returnerer en NumPy-array med samme form som `U`. I et indre punkt `(i, j)` skal svaret være

$$
\frac{U_{i-1,j}+U_{i+1,j}+U_{i,j-1}+U_{i,j+1}-4U_{i,j}}{h^2}.
$$

I Python er $U_{i-1,j}$ elementet `U[i-1, j]`. Et punkt er indre når verken `i` eller `j` er første eller siste indeks. I randpunktene ligger noen av naboene utenfor rutenettet. Der skal svaret være 0. Antall rader er `U.shape[0]` og antall kolonner er `U.shape[1]`, som i [fane 7.1](#grid). Lag svaret med `np.zeros(U.shape)`. Bruk to `for`-løkker over de indre indeksene, fra 1 til og med nest siste indeks. For eksempel har `np.array([[0, 0, 0], [0, 1, 0], [0, 0, 0]])` bare ett indre punkt. Med `h = 0.5` blir verdien der $(0+0+0+0-4\cdot 1)/0{,}25=-16$. Svaret skal altså ha −16 i midten og 0 ellers.

```{.py-exercise}
#| label: pde-poisson2d-five-point
#| caption: Fempunktsformelen i hele rutenettet
#| task: "Med fempunktsformelen fra fane 7.1 får vi en tilnærming til $\\Delta u=u_{xx}+u_{yy}$ i hvert indre punkt. Her er U en NumPy-array med verdiene i alle punktene i rutenettet, også randpunktene. Steglengden h er den samme i begge retninger. Fullfør fempunkt(U, h) som returnerer en NumPy-array med samme form som U. I et indre punkt (i, j) skal svaret være $(U_{i-1,j}+U_{i+1,j}+U_{i,j-1}+U_{i,j+1}-4U_{i,j})/h^2$. I Python er $U_{i-1,j}$ elementet U[i-1, j]. Et punkt er indre når verken i eller j er første eller siste indeks. I randpunktene ligger noen av naboene utenfor rutenettet. Der skal svaret være 0. Antall rader er U.shape[0] og antall kolonner er U.shape[1], som i fane 7.1. Lag svaret med np.zeros(U.shape). Bruk to for-løkker over de indre indeksene, fra 1 til og med nest siste indeks. For eksempel har np.array([[0, 0, 0], [0, 1, 0], [0, 0, 0]]) bare ett indre punkt. Med h = 0.5 blir verdien der $(0+0+0+0-4\\cdot 1)/0{,}25=-16$. Svaret skal altså ha −16 i midten og 0 ellers."
import numpy as np

def fempunkt(U, h):
    # Lag en tabell med nuller med samme form som U.
    # Gå gjennom alle indre punkter og regn ut fempunktsformelen der.
    # Returner tabellen.
    pass

## TESTS ##
assert (lambda np: (lambda r: np.shape(r) == (3, 3) and np.allclose(r, [[0, 0, 0], [0, -16, 0], [0, 0, 0]]))(fempunkt(np.array([[0.0, 0, 0], [0, 1, 0], [0, 0, 0]]), 0.5)))(__import__("numpy")), "Midtpunktet er med i begge retningene og får vekten −4. Del så på h². For tabellen med 1 i midten og h = 0,5 skal svaret ha −16 i midten og 0 ellers."
assert (lambda np: (lambda r: np.shape(r) == (5, 4) and np.allclose(r, np.zeros((5, 4))))(fempunkt(np.ones((5, 4)), 0.25)))(__import__("numpy")), "Svaret skal ha samme form som U og være 0 på randen. `fempunkt(np.ones((5, 4)), 0.25)` skal gi en tabell med 5 rader og 4 kolonner med bare nuller, fordi U er konstant."
assert (lambda np: (lambda r: np.shape(r) == (5, 4) and np.allclose(r, np.pad(np.full((3, 2), 4.0), 1)))(fempunkt(np.add.outer(np.linspace(0, 1, 5)**2, np.linspace(0, 0.75, 4)**2), 0.25)))(__import__("numpy")), "Når U har verdiene x² + y² og h = 0,25, skal svaret være 4 i alle de indre punktene, fordi u_xx + u_yy = 2 + 2 = 4. På randen skal svaret være 0."
assert (lambda np: (lambda r: np.shape(r) == (4, 5) and np.allclose(r, [[0, 0, 0, 0, 0], [0, -192, 80, 128, 0], [0, -48, -128, 0, 0], [0, 0, 0, 0, 0]]))(fempunkt(np.array([[1.0, 2, 0, 3, 1], [2, 5, 1, 0, 2], [0, 3, 4, 2, 1], [1, 0, 2, 3, 0]]), 0.25)))(__import__("numpy")), "For U = [[1, 2, 0, 3, 1], [2, 5, 1, 0, 2], [0, 3, 4, 2, 1], [1, 0, 2, 3, 0]] og h = 0,25 skal de indre verdiene være −192, 80 og 128 i rad 1 og −48, −128 og 0 i rad 2."

## RIGHT ##
import numpy as np

def fempunkt(U, h):
    rader, kolonner = U.shape
    svar = np.zeros(U.shape)
    for i in range(1, rader - 1):
        for j in range(1, kolonner - 1):
            svar[i, j] = (U[i-1, j] + U[i+1, j] + U[i, j-1] + U[i, j+1] - 4*U[i, j]) / h**2
    return svar

## WRONG ##
import numpy as np

def fempunkt(U, h):
    rader, kolonner = U.shape
    svar = np.zeros(U.shape)
    for i in range(1, rader - 1):
        for j in range(1, kolonner - 1):
            svar[i, j] = (U[i-1, j] + U[i+1, j] + U[i, j-1] + U[i, j+1] - 2*U[i, j]) / h**2
    return svar
```
**Oppgave 4–5 · Endre startkoden**

#### 4. Største feil i de indre punktene

I [fane 7.4](#pointwise-error) sammenligner vi den numeriske løsningen med den eksakte løsningen

$$
u(x,y)=\frac{\sin(\pi x)\sinh(\pi y)}{\sinh(\pi)}.
$$

`U` er en NumPy-array med de numeriske verdiene i de indre punktene. Den har $m$ rader og $n$ kolonner. Radene følger $x$ og kolonnene følger $y$. `maksfeil(U)` skal returnere den største absolutte feilen $|U_{i,j}-u(x_i,y_j)|$ som et tall. De indre punktene er $x_i=ih$ for $i=1,\ldots,m$ med $h=1/(m+1)$ og $y_j=jk$ for $j=1,\ldots,n$ med $k=1/(n+1)$.

Startkoden lager `x` med `np.linspace(0, 1, m)`. Da ligger de $m$ punktene jevnt fordelt fra og med 0 til og med 1, også på randen. Derfor regner programmet ut $u$ i feil punkter. Endre linjene som lager `x` og `y`. Når vi tar med randpunktene, har hele rutenettet $m+2$ punkter i $x$-retningen og $n+2$ punkter i $y$-retningen. Lag det med `np.linspace`, som i [fane 7.3](#matrix), og behold bare de indre punktene med `[1:-1]`. For eksempel er det bare ett indre punkt, $(0{,}5;\,0{,}5)$, når $m=n=1$. Der er $u\approx 0{,}1993$. Da skal `maksfeil(np.zeros((1, 1)))` gi omtrent 0,1993. Startkoden gir 0, fordi den bruker punktet $(0,0)$.

```{.py-exercise}
#| label: pde-poisson2d-max-error
#| caption: Største feil i de indre punktene
#| task: "I fane 7.4 sammenligner vi den numeriske løsningen med den eksakte løsningen $u(x,y)=\\sin(\\pi x)\\sinh(\\pi y)/\\sinh(\\pi)$. U er en NumPy-array med de numeriske verdiene i de indre punktene. Den har m rader og n kolonner. Radene følger x og kolonnene følger y. maksfeil(U) skal returnere den største absolutte feilen $|U_{i,j}-u(x_i,y_j)|$ som et tall. De indre punktene er $x_i=ih$ for $i=1,\\ldots,m$ med $h=1/(m+1)$ og $y_j=jk$ for $j=1,\\ldots,n$ med $k=1/(n+1)$. Startkoden lager x med np.linspace(0, 1, m). Da ligger de m punktene jevnt fordelt fra og med 0 til og med 1, også på randen. Derfor regner programmet ut u i feil punkter. Endre linjene som lager x og y. Når vi tar med randpunktene, har hele rutenettet m+2 punkter i x-retningen og n+2 punkter i y-retningen. Lag det med np.linspace, som i fane 7.3, og behold bare de indre punktene med [1:-1]. For eksempel er det bare ett indre punkt, (0,5; 0,5), når m=n=1. Der er u ≈ 0,1993. Da skal maksfeil(np.zeros((1, 1))) gi omtrent 0,1993. Startkoden gir 0, fordi den bruker punktet (0,0)."
import numpy as np

def maksfeil(U):
    m, n = U.shape
    # Punktene der vi sammenligner
    x = np.linspace(0, 1, m)
    y = np.linspace(0, 1, n)
    X, Y = np.meshgrid(x, y, indexing="ij")
    # Eksakt løsning i de samme punktene
    fasit = np.sin(np.pi*X) * np.sinh(np.pi*Y) / np.sinh(np.pi)
    E = np.abs(U - fasit)
    return np.max(E)

## TESTS ##
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - 0.19926840766919338) < 1e-8)(maksfeil(__import__("numpy").zeros((1, 1)))), "Med m = n = 1 ligger det eneste indre punktet i (0,5; 0,5), ikke i (0, 0). `maksfeil(np.zeros((1, 1)))` skal gi u(0,5; 0,5) ≈ 0,1993."
assert (lambda np: (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat) < 1e-8)(maksfeil(np.outer(np.sin(np.pi*np.arange(1, 4)/4), np.sinh(np.pi*np.arange(1, 5)/5)) / np.sinh(np.pi))))(__import__("numpy")), "Når U er lik den eksakte løsningen i de indre punktene, skal svaret være 0. Med m = 3 og n = 4 skal x være 0,25, 0,5 og 0,75, og y skal være 0,2, 0,4, 0,6 og 0,8."
assert (lambda np: (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - 0.03) < 1e-8)(maksfeil(np.outer(np.sin(np.pi*np.arange(1, 5)/5), np.sinh(np.pi*np.arange(1, 3)/3)) / np.sinh(np.pi) + np.array([[0, 0.01], [0, 0], [0, 0], [-0.03, 0]]))))(__import__("numpy")), "Med m = 4 og n = 2 er U lik den eksakte løsningen, bortsett fra +0,01 i ett punkt og −0,03 i et annet. Da skal svaret være 0,03."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - 0.3920390232200957) < 1e-8)(maksfeil(__import__("numpy").zeros((2, 3)))), "`maksfeil(np.zeros((2, 3)))` skal gi den største verdien av u i de seks indre punktene, omtrent 0,3920."

## RIGHT ##
import numpy as np

def maksfeil(U):
    m, n = U.shape
    # Punktene der vi sammenligner
    x = np.linspace(0, 1, m + 2)[1:-1]
    y = np.linspace(0, 1, n + 2)[1:-1]
    X, Y = np.meshgrid(x, y, indexing="ij")
    # Eksakt løsning i de samme punktene
    fasit = np.sin(np.pi*X) * np.sinh(np.pi*Y) / np.sinh(np.pi)
    E = np.abs(U - fasit)
    return np.max(E)

## WRONG ##
import numpy as np

def maksfeil(U):
    m, n = U.shape
    # Punktene der vi sammenligner
    x = np.linspace(0, 1, m + 1)[1:]
    y = np.linspace(0, 1, n + 1)[1:]
    X, Y = np.meshgrid(x, y, indexing="ij")
    # Eksakt løsning i de samme punktene
    fasit = np.sin(np.pi*X) * np.sinh(np.pi*Y) / np.sinh(np.pi)
    E = np.abs(U - fasit)
    return np.max(E)
```
#### 5. Bare ekte naboer i matrisen

Programmet bygger matrisen $L$ fra [fane 7.2](#row-by-row) med en løkke over alle de $mn$ ukjente. Her er `m` antall indre punkter i $x$-retningen og `n` antall indre punkter i $y$-retningen. `h` er steglengden i $x$-retningen og `k` steglengden i $y$-retningen. Punktet på plass `p` står i rad `i = p // n` og kolonne `j = p % n` i tabellen. Naboene i $x$-retningen har plassene `p - n` og `p + n`. Naboene i $y$-retningen har plassene `p - 1` og `p + 1`. En nabo skal bare være med i $L$ hvis den er et indre punkt.

Startkoden tar med `p - 1` og `p + 1` så lenge plassen finnes i vektoren. Men når punktet står sist i en rad, altså når `j == n - 1`, er `p + 1` det første punktet i neste rad. Det er ikke en nabo, for den virkelige naboen ligger på randen. På samme måte er `p - 1` ikke en nabo når `j == 0`. Endre de to betingelsene for naboene i $y$-retningen. Funksjonen skal fortsatt returnere en NumPy-array med $mn$ rader og $mn$ kolonner. For eksempel står punkt 1 sist i rad 0 og punkt 2 først i rad 1 når `m = n = 2`. Derfor skal `laplacematrise(2, 2, 1, 1)[1, 2]` være 0. Startkoden gir 1.

```{.py-exercise}
#| label: pde-poisson2d-laplace-matrix
#| caption: Bare ekte naboer i matrisen
#| task: "Programmet bygger matrisen L fra fane 7.2 med en løkke over alle de mn ukjente. Her er m antall indre punkter i x-retningen og n antall indre punkter i y-retningen. h er steglengden i x-retningen og k steglengden i y-retningen. Punktet på plass p står i rad i = p // n og kolonne j = p % n i tabellen. Naboene i x-retningen har plassene p - n og p + n. Naboene i y-retningen har plassene p - 1 og p + 1. En nabo skal bare være med i L hvis den er et indre punkt. Startkoden tar med p - 1 og p + 1 så lenge plassen finnes i vektoren. Men når punktet står sist i en rad, altså når j == n - 1, er p + 1 det første punktet i neste rad. Det er ikke en nabo, for den virkelige naboen ligger på randen. På samme måte er p - 1 ikke en nabo når j == 0. Endre de to betingelsene for naboene i y-retningen. Funksjonen skal fortsatt returnere en NumPy-array med mn rader og mn kolonner. For eksempel står punkt 1 sist i rad 0 og punkt 2 først i rad 1 når m = n = 2. Derfor skal laplacematrise(2, 2, 1, 1)[1, 2] være 0. Startkoden gir 1."
import numpy as np

def laplacematrise(m, n, h, k):
    N = m * n
    L = np.zeros((N, N))
    for p in range(N):
        i = p // n    # rad i tabellen, x-retning
        j = p % n     # kolonne i tabellen, y-retning

        # Naboene i x-retningen
        if i > 0:
            L[p, p - n] = 1 / h**2
        if i < m - 1:
            L[p, p + n] = 1 / h**2

        # Naboene i y-retningen
        if p > 0:
            L[p, p - 1] = 1 / k**2
        if p < N - 1:
            L[p, p + 1] = 1 / k**2

        L[p, p] = -2 / h**2 - 2 / k**2
    return L

## TESTS ##
assert (lambda np: (lambda r: np.shape(r) == (4, 4) and np.allclose(r, [[-4, 1, 1, 0], [1, -4, 0, 1], [1, 0, -4, 1], [0, 1, 1, -4]]))(laplacematrise(2, 2, 1, 1)))(__import__("numpy")), "Punkt 1 står sist i rad 0 og punkt 2 først i rad 1. De er ikke naboer, så `laplacematrise(2, 2, 1, 1)` skal ha 0 på plassene [1, 2] og [2, 1]."
assert (lambda np: (lambda T: (lambda r: np.shape(r) == (6, 6) and np.allclose(r, np.kron(T(2)/0.5**2, np.eye(3)) + np.kron(np.eye(2), T(3)/0.25**2)))(laplacematrise(2, 3, 0.5, 0.25)))(lambda q: np.diag(q*[-2.0]) + np.diag((q-1)*[1.0], 1) + np.diag((q-1)*[1.0], -1)))(__import__("numpy")), "`laplacematrise(2, 3, 0.5, 0.25)` skal være en 6×6-matrise med −40 på diagonalen, 4 for naboene i x-retningen og 16 for naboene i y-retningen. Punkt 2 og punkt 3 er ikke naboer."
assert (lambda np: (lambda r: np.shape(r) == (3, 3) and np.allclose(r, [[-40, 4, 0], [4, -40, 4], [0, 4, -40]]))(laplacematrise(3, 1, 0.5, 0.25)))(__import__("numpy")), "Med n = 1 har hver rad i tabellen bare ett punkt, så ingen punkter har indre naboer i y-retningen. `laplacematrise(3, 1, 0.5, 0.25)` skal ha −40 på diagonalen og 4 = 1/h² rett ved siden av."
assert (lambda np: (lambda T: all((lambda r: np.shape(r) == (m*n, m*n) and np.allclose(r, np.kron(T(m)/h**2, np.eye(n)) + np.kron(np.eye(m), T(n)/k**2)))(laplacematrise(m, n, h, k)) for m, n, h, k in ((3, 4, 0.25, 0.5), (1, 3, 1, 0.5))))(lambda q: np.diag(q*[-2.0]) + np.diag((q-1)*[1.0], 1) + np.diag((q-1)*[1.0], -1)))(__import__("numpy")), "`laplacematrise(3, 4, 0.25, 0.5)` og `laplacematrise(1, 3, 1, 0.5)` skal være lik matrisen L = Lx ⊗ I_n + I_m ⊗ Ly fra fane 7.3. Med n = 4 er for eksempel punkt 3 og punkt 4 ikke naboer."

## RIGHT ##
import numpy as np

def laplacematrise(m, n, h, k):
    N = m * n
    L = np.zeros((N, N))
    for p in range(N):
        i = p // n    # rad i tabellen, x-retning
        j = p % n     # kolonne i tabellen, y-retning

        # Naboene i x-retningen
        if i > 0:
            L[p, p - n] = 1 / h**2
        if i < m - 1:
            L[p, p + n] = 1 / h**2

        # Naboene i y-retningen
        if j > 0:
            L[p, p - 1] = 1 / k**2
        if j < n - 1:
            L[p, p + 1] = 1 / k**2

        L[p, p] = -2 / h**2 - 2 / k**2
    return L

## WRONG ##
import numpy as np

def laplacematrise(m, n, h, k):
    N = m * n
    L = np.zeros((N, N))
    for p in range(N):
        i = p // n    # rad i tabellen, x-retning
        j = p % n     # kolonne i tabellen, y-retning

        # Naboene i x-retningen
        if i > 0:
            L[p, p - n] = 1 / h**2
        if i < m - 1:
            L[p, p + n] = 1 / h**2

        # Naboene i y-retningen
        if p > 0:
            L[p, p - 1] = 1 / k**2
        if j < n - 1:
            L[p, p + 1] = 1 / k**2

        L[p, p] = -2 / h**2 - 2 / k**2
    return L
```
### 6. Feilsøking – når rutene er avlange {#debugging}

**Startkoden inneholder én feil.** Bruk **Kjør** for å undersøke hva som skjer. Du kan endre og kjøre koden så mange ganger du vil.

Vi løser $u_{xx}+u_{yy}=0$ på enhetskvadratet. Langs alle kantene bruker vi verdiene fra $u(x,y)=x^2-y^2$. Denne funksjonen løser også ligningen inne i kvadratet.

Som i [7.1](#grid) kommer $x$ først, så `u[i, j]` er verdien i punktet $(x_i,y_j)$. Finn naboen over `u[1, 1]` i $xy$-planet før du kjører koden. Hvilken indeks øker? Når vi bruker 10 intervaller langs $x$ og 5 langs $y$, hvilken nabo ligger nærmest, den over eller den til høyre?

Programmet erstatter hvert indre tall med et gjennomsnitt av naboene mange ganger. Kjør først med 10 intervaller i begge retninger. Bytt så til 10 i $x$-retningen og 5 i $y$-retningen. Finn hvorfor feilen blir større, og rett vektene i gjennomsnittet. Etter 500 runder skal feilen være under $10^{-8}$ i begge tilfeller.

```{.pyodide-python}
#| label: pde-poisson2d-debug
#| task: Undersøk hvorfor rutenett med ulike steglengder påvirker feilen. Bruk oppgaveteksten og elevens nåværende kode. Gi et hint uten å skrive rettingen. Hvis feilen allerede er rettet, bekreft det og foreslå en kontroll.
#| feedback-policy: basic-python
# Feilsøking 7. Startkoden har én feil.
def feil_rutenett(nx, ny):
    import numpy as np

    x = np.linspace(0, 1, nx + 1)
    y = np.linspace(0, 1, ny + 1)
    # Første indeks følger x, andre indeks følger y.
    X, Y = np.meshgrid(x, y, indexing="ij")
    fasit = X**2 - Y**2
    u = fasit.copy()
    u[1:-1, 1:-1] = 0
    vx = 1 / (x[1] - x[0])**2
    vy = vx
    for steg in range(500):
        vannrett = u[:-2, 1:-1] + u[2:, 1:-1]
        loddrett = u[1:-1, :-2] + u[1:-1, 2:]
        u[1:-1, 1:-1] = (vx*vannrett + vy*loddrett) / (2*(vx + vy))
    return np.max(np.abs(u - fasit))

print("Største feil:", feil_rutenett(10, 10))
```
