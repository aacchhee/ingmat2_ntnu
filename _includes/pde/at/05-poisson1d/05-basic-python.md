### Poissonligningen i én dimensjon

De fem første oppgavene er uavhengige av hverandre. Bruk `return` for å gi svaret tilbake. **Sjekk** tester svaret ditt med flere verdier. I [oppgave 6](#debugging) skal du finne og rette en feil i et program.

**Oppgave 1–3 · Fyll ut funksjonen**

Behold linjen som begynner med `def`. Bytt ut `pass` med din egen kode. Behold innrykket på fire mellomrom.

#### 1. Steglengde i gitteret

Steglengden $h$ er avstanden mellom to nabopunkter i gitteret i fane 5.2. Vi har $m$ indre punkter mellom 0 og 1. Sammen med endepunktene 0 og 1 blir det $m+2$ punkter og $m+1$ like lange mellomrom, så $h=1/(m+1)$. Fullfør `avstand(m)` slik at den returnerer $h$ som et tall. Her er $m$ et heltall som er 0 eller større. For eksempel skal `avstand(3)` gi 0,25. Det er avstanden mellom punktene i `np.linspace(0, 1, 5)`, som gir `[0, 0.25, 0.5, 0.75, 1]`.

```{.py-exercise}
#| label: pde-poisson1d-grid-spacing
#| caption: Steglengde i gitteret
#| task: "Steglengden h er avstanden mellom to nabopunkter i gitteret i fane 5.2. Vi har m indre punkter mellom 0 og 1. Sammen med endepunktene 0 og 1 blir det m+2 punkter og m+1 like lange mellomrom, så h = 1/(m+1). Fullfør avstand(m) slik at den returnerer h som et tall. Her er m et heltall som er 0 eller større. For eksempel skal avstand(3) gi 0,25. Det er avstanden mellom punktene i np.linspace(0, 1, 5), som gir [0, 0.25, 0.5, 0.75, 1]."
def avstand(m):
    # Finn antall like lange mellomrom mellom 0 og 1.
    # Del lengden av intervallet på antall mellomrom og returner svaret.
    pass

## TESTS ##
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (0.25)) < 1e-8)(avstand(3)), "m indre punkter og de to endepunktene gir m + 1 mellomrom. avstand(3) skal gi 0.25."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (1/3)) < 1e-8)(avstand(2)), "To indre punkter gir tre mellomrom. avstand(2) skal gi 1/3, omtrent 0.3333. Ikke rund av svaret."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (1/6)) < 1e-8)(avstand(5)), "avstand(5) skal gi 1/6, omtrent 0.1667, som avstanden mellom punktene i np.linspace(0, 1, 7)."
assert all((lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - svar) < 1e-8)(avstand(m)) for m, svar in ((0, 1), (1, 0.5), (9, 0.1))), "Uten indre punkter er det ett mellomrom, så avstand(0) skal gi 1. avstand(1) skal gi 0.5, og avstand(9) skal gi 0.1."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (1/7)) < 1e-8)(avstand(6)), "avstand(6) skal gi 1/7, omtrent 0.1429. Del 1 på antall mellomrom uten å runde av."

## RIGHT ##
def avstand(m):
    return 1/(m + 1)

## WRONG ##
def avstand(m):
    return 1/m
```
#### 2. Andrederivert i alle indre punkter

I fane 5.2 tilnærmer vi den andrederiverte i det indre punktet $x_i$ med $(U_{i-1}-2U_i+U_{i+1})/h^2$. Fullfør `andrederivert(u, h)` slik at den bruker denne formelen i alle de indre punktene på én gang. Her er `u` en NumPy-array med verdiene $U_0, U_1, \dots, U_{m+1}$, randpunktene medregnet, og $U_i$ er `u[i]`. Avstanden mellom nabopunktene er $h>0$. Returner en NumPy-array med de $m$ tallene $(U_{i-1}-2U_i+U_{i+1})/h^2$ for $i=1, \dots, m$. Svaret har altså to tall mindre enn `u`. Bruk utsnitt av `u`. Utsnittet `u[1:-1]` gir verdiene i de indre punktene, som `x[1:-1]` i fane 5.4. Utsnittet `u[:-2]` gir naboene til venstre. Hvilket utsnitt gir naboene til høyre? For eksempel skal `andrederivert(np.array([0, 1, 0, 2]), 0.5)` gi `[-8, 12]`, fordi $(0-2\cdot 1+0)/0{,}25=-8$ og $(1-2\cdot 0+2)/0{,}25=12$.

```{.py-exercise}
#| label: pde-poisson1d-second-difference
#| caption: Andrederivert i alle indre punkter
#| task: "I fane 5.2 tilnærmer vi den andrederiverte i det indre punktet x_i med (U_(i-1) - 2U_i + U_(i+1))/h^2. Fullfør andrederivert(u, h) slik at den bruker denne formelen i alle de indre punktene på én gang. Her er u en NumPy-array med verdiene U_0, U_1, ..., U_(m+1), randpunktene medregnet, og U_i er u[i]. Avstanden mellom nabopunktene er h>0. Returner en NumPy-array med de m tallene (U_(i-1) - 2U_i + U_(i+1))/h^2 for i = 1, ..., m. Svaret har altså to tall mindre enn u. Bruk utsnitt av u. Utsnittet u[1:-1] gir verdiene i de indre punktene, som x[1:-1] i fane 5.4. Utsnittet u[:-2] gir naboene til venstre. Hvilket utsnitt gir naboene til høyre? For eksempel skal andrederivert(np.array([0, 1, 0, 2]), 0.5) gi [-8, 12], fordi (0 - 2·1 + 0)/0,25 = -8 og (1 - 2·0 + 2)/0,25 = 12."
import numpy as np

def andrederivert(u, h):
    # Lag utsnitt med verdiene til venstre, i midten og til høyre.
    # Bruk differanseformelen på alle de indre punktene samtidig.
    # Returner resultatet.
    pass

## TESTS ##
assert (lambda resultat, np=__import__("numpy"): np.ndim(resultat) == 1 and len(resultat) == 2 and np.allclose(resultat, [-8, 12]))(andrederivert(__import__("numpy").array([0, 1, 0, 2]), 0.5)), "Ta verdien til venstre minus to ganger verdien i midten pluss verdien til høyre, og del på h². andrederivert(np.array([0, 1, 0, 2]), 0.5) skal gi [-8, 12]."
assert (lambda resultat, np=__import__("numpy"): np.ndim(resultat) == 1 and len(resultat) == 5 and np.allclose(resultat, 0))(andrederivert(__import__("numpy").linspace(0, 1, 7), 1/6)), "Svaret skal ha ett tall for hvert indre punkt, altså to tall mindre enn u. Med u = np.linspace(0, 1, 7) og h = 1/6 skal du få fem tall, og alle skal være 0, siden en rett linje ikke krummer."
assert (lambda resultat, np=__import__("numpy"): np.ndim(resultat) == 1 and len(resultat) == 4 and np.allclose(resultat, 2))(andrederivert(__import__("numpy").linspace(0, 2, 6)**2, 0.4)), "Formelen er eksakt for andregradspolynomer. Med u = x**2 for x = np.linspace(0, 2, 6) og h = 0.4 skal du få fire tall som alle er 2."
assert (lambda resultat, np=__import__("numpy"): np.ndim(resultat) == 1 and len(resultat) == 199 and np.allclose(resultat, -np.pi**2*np.sin(np.pi*np.linspace(0, 2, 201)[1:-1]), rtol=0, atol=1e-2))(andrederivert(__import__("numpy").sin(__import__("numpy").pi*__import__("numpy").linspace(0, 2, 201)), 0.01)), "Med u = np.sin(np.pi*x) for x = np.linspace(0, 2, 201) og h = 0.01 skal svaret ligge nær den andrederiverte -π² sin(πx) i de 199 indre punktene."
assert (lambda resultat, np=__import__("numpy"): np.ndim(resultat) == 1 and len(resultat) == 1 and np.allclose(resultat, [0.5]))(andrederivert(__import__("numpy").array([1, 0, 1]), 2)), "En kurve som bøyer seg oppover, har positiv andrederivert. andrederivert(np.array([1, 0, 1]), 2) skal gi [0.5]."

## RIGHT ##
import numpy as np

def andrederivert(u, h):
    venstre = u[:-2]
    midt = u[1:-1]
    hoyre = u[2:]
    return (venstre - 2*midt + hoyre)/h**2

## WRONG ##
import numpy as np

def andrederivert(u, h):
    venstre = u[:-2]
    midt = u[1:-1]
    hoyre = u[2:]
    return (venstre - 2*midt + hoyre)/h
```
#### 3. Matrisen bygd med en løkke

I fane 5.2 samler vi koeffisientene fra differanseformelen i en matrise $L$ med $m$ rader og $m$ kolonner. Fullfør `poissonmatrise(m)` slik at den bygger $L$ for $m$ indre punkter på intervallet $[0,1]$ og returnerer den som en NumPy-array. Bruk $h=1/(m+1)$. Alle tallene på hoveddiagonalen skal være $-2/h^2$. Tallene rett over og rett under hoveddiagonalen skal være $1/h^2$. Resten skal være 0. Start med `np.zeros((m, m))` og fyll inn tallene med en `for`-løkke, som i fane 5.2. Her er $m\ge 1$ et heltall. For eksempel er $h=0{,}25$ og $1/h^2=16$ når $m=3$. Da skal `poissonmatrise(3)` gi `[[-32, 16, 0], [16, -32, 16], [0, 16, -32]]`.

```{.py-exercise}
#| label: pde-poisson1d-build-matrix
#| caption: Matrisen bygd med en løkke
#| task: "I fane 5.2 samler vi koeffisientene fra differanseformelen i en matrise L med m rader og m kolonner. Fullfør poissonmatrise(m) slik at den bygger L for m indre punkter på intervallet [0,1] og returnerer den som en NumPy-array. Bruk h = 1/(m+1). Alle tallene på hoveddiagonalen skal være -2/h^2. Tallene rett over og rett under hoveddiagonalen skal være 1/h^2. Resten skal være 0. Start med np.zeros((m, m)) og fyll inn tallene med en for-løkke, som i fane 5.2. Her er m ≥ 1 et heltall. For eksempel er h = 0,25 og 1/h^2 = 16 når m = 3. Da skal poissonmatrise(3) gi [[-32, 16, 0], [16, -32, 16], [0, 16, -32]]."
import numpy as np

def poissonmatrise(m):
    # Regn ut h og lag en matrise med m rader og m kolonner, bare nuller.
    # Gå gjennom radene og fyll inn tallene på og ved siden av hoveddiagonalen.
    # Ta med faktoren 1/h² og returner matrisen.
    pass

## TESTS ##
assert (lambda resultat, np=__import__("numpy"): np.shape(resultat) == (3, 3) and np.allclose(resultat, [[-32, 16, 0], [16, -32, 16], [0, 16, -32]]))(poissonmatrise(3)), "Husk faktoren 1/h² med h = 1/(m+1). Med m = 3 er 1/h² = 16, så poissonmatrise(3) skal gi [[-32, 16, 0], [16, -32, 16], [0, 16, -32]]."
assert (lambda resultat, np=__import__("numpy"): np.shape(resultat) == (5, 5))(poissonmatrise(5)), "Matrisen skal ha én rad og én kolonne for hvert indre punkt. poissonmatrise(5) skal ha formen (5, 5)."
assert (lambda resultat, np=__import__("numpy"): np.shape(resultat) == (1, 1) and np.allclose(resultat, [[-8]]))(poissonmatrise(1)), "Med m = 1 er h = 0.5, og poissonmatrise(1) skal gi [[-8]]. Pass på at løkken også fyller det siste tallet på hoveddiagonalen."
assert (lambda resultat, np=__import__("numpy"): np.shape(resultat) == (4, 4) and np.allclose(resultat, 25*np.array([[-2, 1, 0, 0], [1, -2, 1, 0], [0, 1, -2, 1], [0, 0, 1, -2]])))(poissonmatrise(4)), "Sammenlign med matrisen for m = 4 i fane 5.2. Med h = 0.2 er 1/h² = 25, så poissonmatrise(4) skal ha -50 på hele hoveddiagonalen, også nederst til høyre, og 25 rett over og rett under."
assert (lambda resultat, np=__import__("numpy"): np.shape(resultat) == (9, 9) and np.allclose(resultat, 100*(np.diag(8*[1], -1) - 2*np.eye(9) + np.diag(8*[1], 1))))(poissonmatrise(9)), "Med m = 9 er h = 0.1. poissonmatrise(9) skal ha -200 på hoveddiagonalen, 100 rett over og rett under og 0 ellers."

## RIGHT ##
import numpy as np

def poissonmatrise(m):
    h = 1/(m + 1)
    L = np.zeros((m, m))
    for i in range(m):
        L[i, i] = -2
    for i in range(m - 1):
        L[i, i + 1] = 1
        L[i + 1, i] = 1
    return L/h**2

## WRONG ##
import numpy as np

def poissonmatrise(m):
    h = 1/(m + 1)
    L = np.zeros((m, m))
    for i in range(m - 1):
        L[i, i] = -2
        L[i, i + 1] = 1
        L[i + 1, i] = 1
    return L/h**2
```
**Oppgave 4–5 · Endre startkoden**

#### 4. Randverdier i ligningssystemet

Vi løser $u_{xx}=f(x)$ med $u(0)=a$ og $u(1)=b$, som i fane 5.3 med $\omega=0$. Programmet under gjør dette for kildeleddet $f(x)=6x$ med $m$ indre punkter. `poisson_rand(a, b, m)` returnerer hele løsningen som en NumPy-array med $m+2$ tall, randverdiene medregnet. Nå setter programmet $a$ og $b$ inn i endene av svaret, men bruker dem ikke i ligningene. Det regner derfor ut de indre verdiene som om $a=b=0$. Endre høyresiden `F` før systemet løses. Flytt de kjente leddene $a/h^2$ og $b/h^2$ over på høyre side i den første og den siste ligningen, som i fane 5.3. Du trenger bare å legge til linjer rett etter `F = 6*x[1:-1]`. Løsningen av problemet er $u(x)=x^3+(b-a-1)x+a$. Feilen i differanseformelen i fane 5.2 avhenger av den fjerdederiverte $u^{(4)}$, som er null for et tredjegradspolynom. Derfor skal svaret treffe denne funksjonen i alle gitterpunktene. Her er $m\ge 1$ et heltall. For eksempel gir `poisson_rand(1, 2, 1)` nå `[1, -0.375, 2]`, men skal gi `[1, 1.125, 2]`. Da er $h=0{,}5$ og $u(x)=x^3+1$, så $u(0{,}5)=0{,}125+1=1{,}125$.

```{.py-exercise}
#| label: pde-poisson1d-boundary-terms
#| caption: Randverdier i ligningssystemet
#| task: "Vi løser u_xx = f(x) med u(0) = a og u(1) = b, som i fane 5.3 med ω = 0. Programmet under gjør dette for kildeleddet f(x) = 6x med m indre punkter. poisson_rand(a, b, m) returnerer hele løsningen som en NumPy-array med m+2 tall, randverdiene medregnet. Nå setter programmet a og b inn i endene av svaret, men bruker dem ikke i ligningene. Det regner derfor ut de indre verdiene som om a = b = 0. Endre høyresiden F før systemet løses. Flytt de kjente leddene a/h^2 og b/h^2 over på høyre side i den første og den siste ligningen, som i fane 5.3. Du trenger bare å legge til linjer rett etter F = 6*x[1:-1]. Løsningen av problemet er u(x) = x^3 + (b-a-1)x + a. Feilen i differanseformelen i fane 5.2 avhenger av den fjerdederiverte u^(4), som er null for et tredjegradspolynom. Derfor skal svaret treffe denne funksjonen i alle gitterpunktene. Her er m ≥ 1 et heltall. For eksempel gir poisson_rand(1, 2, 1) nå [1, -0.375, 2], men skal gi [1, 1.125, 2]. Da er h = 0,5 og u(x) = x^3 + 1, så u(0,5) = 0,125 + 1 = 1,125."
import numpy as np

def poisson_rand(a, b, m):
    x = np.linspace(0, 1, m + 2)
    h = x[1] - x[0]
    # Matrisen L fra fane 5.2
    L = (np.diag((m - 1)*[1], -1)
         + np.diag(m*[-2], 0)
         + np.diag((m - 1)*[1], 1))/h**2
    # Høyresiden f(x) = 6x i de indre punktene
    F = 6*x[1:-1]
    U = np.linalg.solve(L, F)
    # Sett randverdiene inn i endene av løsningen.
    u = np.concatenate(([a], U, [b]))
    return u

## TESTS ##
assert (lambda resultat, np=__import__("numpy"): np.ndim(resultat) == 1 and len(resultat) == 3 and np.allclose(resultat, [1, 1.125, 2]))(poisson_rand(1, 2, 1)), "Når et kjent ledd flyttes over på høyre side, skifter det fortegn. poisson_rand(1, 2, 1) skal gi [1, 1.125, 2]."
assert (lambda resultat, np=__import__("numpy"): np.ndim(resultat) == 1 and len(resultat) == 6 and np.allclose(resultat, [1, 0.808, 0.664, 0.616, 0.712, 1]))(poisson_rand(1, 1, 4)), "Svaret skal ha m + 2 tall og begynne med a og slutte med b, men randverdiene skal også brukes i ligningene. poisson_rand(1, 1, 4) skal gi [1, 0.808, 0.664, 0.616, 0.712, 1], altså x**3 - x + 1."
assert (lambda resultat, np=__import__("numpy"): np.ndim(resultat) == 1 and len(resultat) == 5 and np.allclose(resultat, [2, 1.265625, 0.625, 0.171875, 0]))(poisson_rand(2, 0, 3)), "Leddet a/h² hører til den første ligningen, F[0]. poisson_rand(2, 0, 3) skal gi [2, 1.265625, 0.625, 0.171875, 0], altså x**3 - 3*x + 2."
assert (lambda resultat, np=__import__("numpy"): np.ndim(resultat) == 1 and len(resultat) == 5 and np.allclose(resultat, [0, 0.265625, 0.625, 1.171875, 2]))(poisson_rand(0, 2, 3)), "Leddet b/h² hører til den siste ligningen, F[-1]. poisson_rand(0, 2, 3) skal gi [0, 0.265625, 0.625, 1.171875, 2], altså x**3 + x."
assert (lambda resultat, np=__import__("numpy"): np.ndim(resultat) == 1 and len(resultat) == 11 and np.allclose(resultat, np.linspace(0, 1, 11)**3 + np.linspace(0, 1, 11) - 1))(poisson_rand(-1, 1, 9)), "poisson_rand(-1, 1, 9) skal treffe u(x) = x**3 + x - 1 i alle punktene np.linspace(0, 1, 11)."

## RIGHT ##
import numpy as np

def poisson_rand(a, b, m):
    x = np.linspace(0, 1, m + 2)
    h = x[1] - x[0]
    # Matrisen L fra fane 5.2
    L = (np.diag((m - 1)*[1], -1)
         + np.diag(m*[-2], 0)
         + np.diag((m - 1)*[1], 1))/h**2
    # Høyresiden f(x) = 6x i de indre punktene
    F = 6*x[1:-1]
    F[0] -= a/h**2
    F[-1] -= b/h**2
    U = np.linalg.solve(L, F)
    # Sett randverdiene inn i endene av løsningen.
    u = np.concatenate(([a], U, [b]))
    return u

## WRONG ##
import numpy as np

def poisson_rand(a, b, m):
    x = np.linspace(0, 1, m + 2)
    h = x[1] - x[0]
    # Matrisen L fra fane 5.2
    L = (np.diag((m - 1)*[1], -1)
         + np.diag(m*[-2], 0)
         + np.diag((m - 1)*[1], 1))/h**2
    # Høyresiden f(x) = 6x i de indre punktene
    F = 6*x[1:-1]
    F[0] += a/h**2
    F[-1] += b/h**2
    U = np.linalg.solve(L, F)
    # Sett randverdiene inn i endene av løsningen.
    u = np.concatenate(([a], U, [b]))
    return u
```
#### 5. Feilen når h halveres

Vi vil se hvor raskt feilen avtar når vi bruker flere punkter, som i **Prøv selv** i fane 5.4. Der løser vi $u_{xx}=-\pi^2\sin(\pi x)$ med $u(0)=-1$ og $u(1)=1$. Den kjente løsningen er $u(x)=\sin(\pi x)+2x-1$. Programmet under løser problemet med $m$ indre punkter og regner ut den største absolutte feilen i de indre punktene. Nå gjør det dette bare for den første verdien `ms[0]` i listen `ms`. Endre `feiltabell(ms)` slik at den regner ut feilen for hver $m$ i `ms` og returnerer en liste med feilene i samme rekkefølge. Lag en tom liste før løkken. Bytt ut linjen `m = ms[0]` med en `for`-løkke over `ms`, og rykk inn linjene under, slik at hele utregningen av feilen skjer inne i løkken. Legg hver feil til i listen med `append`, og returner listen etter løkken. Her er `ms` en liste med heltall som er minst 1. For eksempel gir `feiltabell([9, 19])` nå bare feilen for $m=9$, omtrent `[0.0083]`, men skal gi omtrent `[0.0083, 0.0021]`. Den første feilen er den samme som fane 5.4 skriver ut med `m = 9`. Når $h$ halveres, blir feilen omtrent en firedel så stor, slik vi ventet i fane 5.2.

```{.py-exercise}
#| label: pde-poisson1d-error-table
#| caption: Feilen når h halveres
#| task: "Vi vil se hvor raskt feilen avtar når vi bruker flere punkter, som i Prøv selv i fane 5.4. Der løser vi u_xx = -π² sin(πx) med u(0) = -1 og u(1) = 1. Den kjente løsningen er u(x) = sin(πx) + 2x - 1. Programmet under løser problemet med m indre punkter og regner ut den største absolutte feilen i de indre punktene. Nå gjør det dette bare for den første verdien ms[0] i listen ms. Endre feiltabell(ms) slik at den regner ut feilen for hver m i ms og returnerer en liste med feilene i samme rekkefølge. Lag en tom liste før løkken. Bytt ut linjen m = ms[0] med en for-løkke over ms, og rykk inn linjene under, slik at hele utregningen av feilen skjer inne i løkken. Legg hver feil til i listen med append, og returner listen etter løkken. Her er ms en liste med heltall som er minst 1. For eksempel gir feiltabell([9, 19]) nå bare feilen for m = 9, omtrent [0.0083], men skal gi omtrent [0.0083, 0.0021]. Den første feilen er den samme som fane 5.4 skriver ut med m = 9. Når h halveres, blir feilen omtrent en firedel så stor, slik vi ventet i fane 5.2."
import numpy as np

def feiltabell(ms):
    a, b = -1, 1
    m = ms[0]
    # Gitteret og matrisen L fra fane 5.2
    x = np.linspace(0, 1, m + 2)
    h = x[1] - x[0]
    x_in = x[1:-1]
    L = (np.diag((m - 1)*[1], -1)
         + np.diag(m*[-2], 0)
         + np.diag((m - 1)*[1], 1))/h**2
    # Høyresiden med randverdiene, som i fane 5.4
    F = -np.pi**2*np.sin(np.pi*x_in)
    F[0] -= a/h**2
    F[-1] -= b/h**2
    U = np.linalg.solve(L, F)
    # Største absolutte feil i de indre punktene
    U_eksakt = np.sin(np.pi*x_in) + 2*x_in - 1
    feil = np.max(np.abs(U - U_eksakt))
    return [feil]

## TESTS ##
assert (lambda resultat, np=__import__("numpy"): np.ndim(resultat) == 1 and len(resultat) == 2 and np.allclose(resultat, [0.0082654170, 0.0020587068], rtol=1e-6, atol=0))(feiltabell([9, 19])), "Lag listen før løkken, og legg til én feil for hver m inne i løkken. feiltabell([9, 19]) skal gi omtrent [0.0083, 0.0021]."
assert (lambda resultat, np=__import__("numpy"): np.ndim(resultat) == 1 and len(resultat) == 1 and np.allclose(resultat, [0.0082654170], rtol=1e-6, atol=0))(feiltabell([9])), "Med bare én m i listen skal du få én feil. feiltabell([9]) skal gi omtrent [0.0083], som fane 5.4 med m = 9."
assert (lambda resultat, np=__import__("numpy"): np.ndim(resultat) == 1 and len(resultat) == 4 and np.allclose(resultat, [0.031915927, 0.0082654170, 0.0020587068, 0.00051420048], rtol=1e-6, atol=0))(feiltabell([4, 9, 19, 39])), "Du skal få én feil for hver m i ms, regnet ut med sin egen m. feiltabell([4, 9, 19, 39]) skal gi omtrent [0.032, 0.0083, 0.0021, 0.00051]."
assert (lambda resultat, np=__import__("numpy"): np.ndim(resultat) == 1 and len(resultat) == 3 and 3.5 < resultat[0]/resultat[1] < 4.5 and 3.5 < resultat[1]/resultat[2] < 4.5)(feiltabell([9, 19, 39])), "Med ms = [9, 19, 39] halveres h hver gang. Da skal hver feil være omtrent en firedel av den forrige."
assert (lambda resultat, np=__import__("numpy"): np.ndim(resultat) == 1 and len(resultat) == 2 and np.allclose(resultat, [0.00051420048, 0.0082654170], rtol=1e-6, atol=0))(feiltabell([39, 9])), "Feilene skal komme i samme rekkefølge som m-verdiene i ms. feiltabell([39, 9]) skal gi omtrent [0.00051, 0.0083]."

## RIGHT ##
import numpy as np

def feiltabell(ms):
    a, b = -1, 1
    feilene = []
    for m in ms:
        # Gitteret og matrisen L fra fane 5.2
        x = np.linspace(0, 1, m + 2)
        h = x[1] - x[0]
        x_in = x[1:-1]
        L = (np.diag((m - 1)*[1], -1)
             + np.diag(m*[-2], 0)
             + np.diag((m - 1)*[1], 1))/h**2
        # Høyresiden med randverdiene, som i fane 5.4
        F = -np.pi**2*np.sin(np.pi*x_in)
        F[0] -= a/h**2
        F[-1] -= b/h**2
        U = np.linalg.solve(L, F)
        # Største absolutte feil i de indre punktene
        U_eksakt = np.sin(np.pi*x_in) + 2*x_in - 1
        feil = np.max(np.abs(U - U_eksakt))
        feilene.append(feil)
    return feilene

## WRONG ##
import numpy as np

def feiltabell(ms):
    a, b = -1, 1
    for m in ms:
        feilene = []
        # Gitteret og matrisen L fra fane 5.2
        x = np.linspace(0, 1, m + 2)
        h = x[1] - x[0]
        x_in = x[1:-1]
        L = (np.diag((m - 1)*[1], -1)
             + np.diag(m*[-2], 0)
             + np.diag((m - 1)*[1], 1))/h**2
        # Høyresiden med randverdiene, som i fane 5.4
        F = -np.pi**2*np.sin(np.pi*x_in)
        F[0] -= a/h**2
        F[-1] -= b/h**2
        U = np.linalg.solve(L, F)
        # Største absolutte feil i de indre punktene
        U_eksakt = np.sin(np.pi*x_in) + 2*x_in - 1
        feil = np.max(np.abs(U - U_eksakt))
        feilene.append(feil)
    return feilene
```
### 6. Feilsøking – en kurve som ikke passer ved kanten {#debugging}

**Startkoden inneholder én feil.** Bruk **Kjør** for å undersøke hva som skjer. Du kan endre og kjøre koden så mange ganger du vil.

Vi skal løse $u''(x)=2$ med $u(0)=1$ og $u(1)=2$. En løsning er $u(x)=1+x^2$. Programmet setter de riktige verdiene i endene, men verdiene like innenfor passer ikke med kurven.

Regn ut $1+x^2$ for $x=0$, $0{,}1$ og $0{,}2$ før du kjører med ni indre punkter. Hvilke tre tall venter du å se i `u[:3]`?

Kjør koden. Finn ut hvorfor kurven avviker fra den kjente løsningen, og rett feilen. Med både 9 og 19 indre punkter skal den største absolutte feilen være under $10^{-10}$.

```{.pyodide-python}
#| label: pde-poisson1d-debug
#| task: Sammenlign den numeriske løsningen med den kjente kurven nær endepunktene. Bruk oppgaveteksten og elevens nåværende kode. Gi et hint uten å skrive rettingen. Hvis feilen allerede er rettet, bekreft det og foreslå en kontroll.
#| feedback-policy: basic-python
# Feilsøking 5. Startkoden har én feil.
def feil_kurve(m):
    import numpy as np

    x = np.linspace(0, 1, m + 2)
    dx = x[1] - x[0]
    a, b = 1.0, 2.0
    A = np.diag((m - 1)*[1], -1) + np.diag(m*[-2], 0) + np.diag((m - 1)*[1], 1)
    rhs = 2*dx**2*np.ones(m)
    rhs[0] += a
    rhs[-1] -= b
    U = np.linalg.solve(A, rhs)
    u = np.concatenate(([a], U, [b]))
    print("De tre første verdiene:", u[:3])
    return np.max(np.abs(u - (1 + x**2)))

print("Største feil:", feil_kurve(9))
```
