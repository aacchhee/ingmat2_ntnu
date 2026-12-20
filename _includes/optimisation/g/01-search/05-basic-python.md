I oppgave 1–3 erstatter du `pass` med din egen kode. Bruk `return` for å gi svaret tilbake. I oppgave 4 og 5 endrer du startkoden. Hver oppgave kjøres for seg. I [oppgave 6](#debugging) skal du finne og rette en feil i et program.

#### 1. Kostnaden for brua

Når vi skal velge hvor pilaren i fane 1.1 skal stå, trenger vi kostnaden for hver plassering. Elva er `bredde` meter bred, og pilaren står `x` meter fra venstre bredd. Da er det venstre spennet `x` meter langt og det høyre spennet `bredde - x` meter langt. I modellen er kostnaden for et spenn kvadratet av lengden. Fullfør `brukost(bredde, x)` slik at den returnerer den samlede kostnaden som et tall,

$$
K=x^2+(\mathrm{bredde}-x)^2.
$$

Her er `bredde` et positivt tall, og `x` ligger mellom 0 og `bredde`. For eksempel skal `brukost(30, 10)` gi $10^2+20^2=500$, som i fane 1.1.

```{.py-exercise}
#| label: optimisation-search-bridge-cost
#| caption: Kostnaden for brua
#| task: "Når vi skal velge hvor pilaren i fane 1.1 skal stå, trenger vi kostnaden for hver plassering. Elva er bredde meter bred, og pilaren står x meter fra venstre bredd. Da er det venstre spennet x meter langt og det høyre spennet bredde - x meter langt. I modellen er kostnaden for et spenn kvadratet av lengden. Fullfør brukost(bredde, x) slik at den returnerer den samlede kostnaden som et tall, K = x^2 + (bredde - x)^2. Her er bredde et positivt tall, og x ligger mellom 0 og bredde. For eksempel skal brukost(30, 10) gi 10^2 + 20^2 = 500, som i fane 1.1."
def brukost(bredde, x):
    # Finn lengden av det høyre spennet.
    # Returner summen av kvadratene av de to spennlengdene.
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (500)) < 1e-8)(brukost(30, 10)), "Legg sammen kvadratene av de to spennlengdene. `brukost(30, 10)` skal gi 10² + 20² = 500."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (208)) < 1e-8)(brukost(20, 12)), "Bruk bredden som kommer inn i funksjonen, ikke tallet 30 fra fane 1.1. `brukost(20, 12)` skal gi 12² + 8² = 208."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (312.5)) < 1e-8)(brukost(25, 12.5)), "Lengdene kan ha desimaler. `brukost(25, 12.5)` skal gi 12.5² + 12.5² = 312.5."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (40)) < 1e-8)(brukost(8, 2)) and (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (900)) < 1e-8)(brukost(30, 0)), "Det høyre spennet er bredde − x meter. `brukost(8, 2)` skal gi 2² + 6² = 40, og `brukost(30, 0)` skal gi 0² + 30² = 900."

## RIGHT ##
def brukost(bredde, x):
    hoyre = bredde - x
    return x**2 + hoyre**2

## WRONG ##
def brukost(bredde, x):
    return x**2 + (30 - x)**2
```
#### 2. En tabell med kostnader

I fane 1.1 regnet vi ut kostnaden for noen få plasseringer. Nå lager vi en hel tabell med jevnt fordelte plasseringer over elva, slik vi lagde gitteret i fane 1.3. Fullfør `kostnadstabell(bredde, n)` slik at den returnerer kostnaden

$$
K=x^2+(\mathrm{bredde}-x)^2
$$

for hver av `n` jevnt fordelte plasseringer `x` fra 0 til og med `bredde`. Svaret skal være en NumPy-array med `n` tall. Lag plasseringene med `np.linspace(0, bredde, n)`. Med en NumPy-array kan du regne ut alle kostnadene på én gang, slik vi regnet ut alle høydene på gitteret i fane 1.3. Her er `bredde` et positivt tall, og `n` er et helt tall, minst 2.

For eksempel gir `np.linspace(0, 30, 4)` plasseringene 0, 10, 20 og 30. Da skal `kostnadstabell(30, 4)` gi kostnadene 900, 500, 500 og 900. Med fire plasseringer bommer tabellen på midten $x=15$, akkurat som gitteret med fire verdier på hver akse i fane 1.3.

```{.py-exercise}
#| label: optimisation-search-cost-table
#| caption: En tabell med kostnader
#| task: "I fane 1.1 regnet vi ut kostnaden for noen få plasseringer. Nå lager vi en hel tabell med jevnt fordelte plasseringer over elva, slik vi lagde gitteret i fane 1.3. Fullfør kostnadstabell(bredde, n) slik at den returnerer kostnaden K = x^2 + (bredde - x)^2 for hver av n jevnt fordelte plasseringer x fra 0 til og med bredde. Svaret skal være en NumPy-array med n tall. Lag plasseringene med np.linspace(0, bredde, n). Med en NumPy-array kan du regne ut alle kostnadene på én gang, slik vi regnet ut alle høydene på gitteret i fane 1.3. Her er bredde et positivt tall, og n er et helt tall, minst 2. For eksempel gir np.linspace(0, 30, 4) plasseringene 0, 10, 20 og 30. Da skal kostnadstabell(30, 4) gi kostnadene 900, 500, 500 og 900. Med fire plasseringer bommer tabellen på midten x = 15, akkurat som gitteret med fire verdier på hver akse i fane 1.3."
import numpy as np

def kostnadstabell(bredde, n):
    # Lag n jevnt fordelte plasseringer fra 0 til bredde.
    # Regn ut kostnaden i alle plasseringene på én gang.
    # Returner kostnadene.
    pass

## TESTS ##
assert (lambda r: (isinstance(r, (list, tuple)) or getattr(r, "ndim", None) == 1) and len(r) == 4 and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in zip(r, (900, 500, 500, 900))))(kostnadstabell(30, 4)), "Regn ut kostnaden i hver av de n plasseringene fra 0 til bredde. `kostnadstabell(30, 4)` skal gi [900, 500, 500, 900] for plasseringene 0, 10, 20 og 30."
assert (lambda r: (isinstance(r, (list, tuple)) or getattr(r, "ndim", None) == 1) and len(r) == 7)(kostnadstabell(20, 7)), "Tabellen skal ha n tall, ett for hver plassering. `kostnadstabell(20, 7)` skal gi 7 tall. Har du gitt n til np.linspace?"
assert (lambda r: (isinstance(r, (list, tuple)) or getattr(r, "ndim", None) == 1) and len(r) == 5 and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in zip(r, (400, 250, 200, 250, 400))))(kostnadstabell(20, 5)), "Plasseringene går fra 0 til og med bredde. `kostnadstabell(20, 5)` skal gi [400, 250, 200, 250, 400] for plasseringene 0, 5, 10, 15 og 20."
assert (lambda r: (isinstance(r, (list, tuple)) or getattr(r, "ndim", None) == 1) and len(r) == 4 and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in zip(r, (144, 80, 80, 144))))(kostnadstabell(12, 4)) and (lambda r: (isinstance(r, (list, tuple)) or getattr(r, "ndim", None) == 1) and len(r) == 7 and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in zip(r, (900, 650, 500, 450, 500, 650, 900))))(kostnadstabell(30, 7)), "`kostnadstabell(12, 4)` skal gi [144, 80, 80, 144], og `kostnadstabell(30, 7)` skal gi [900, 650, 500, 450, 500, 650, 900]. Med sju plasseringer er midten x = 15 med."

## RIGHT ##
import numpy as np

def kostnadstabell(bredde, n):
    x = np.linspace(0, bredde, n)
    K = x**2 + (bredde - x)**2
    return K

## WRONG ##
import numpy as np

def kostnadstabell(bredde, n):
    x = np.linspace(0, bredde, n + 1)
    K = x**2 + (bredde - x)**2
    return K
```
#### 3. Alle bunnene i en tabell

Et lokalt søk kan ende i hvilken som helst bunn, som i fane 1.4. Her skal vi finne alle bunnene i en tabell med høyder. Fullfør `lokale_bunner(x, hoyde)` slik at den returnerer en liste med x-verdiene til alle de lokale minimumspunktene blant de indre punktene, i samme rekkefølge som i tabellen.

Her er `x` og `hoyde` lister eller NumPy-arrayer med like mange tall, minst tre, og `hoyde[i]` er høyden i `x[i]`. `len(hoyde)` er antall tall i `hoyde`. De indre punktene har plassene `i = 1, 2, ..., len(hoyde) - 2`. Det første og det siste punktet tar vi ikke med. Et indre punkt er et lokalt minimumspunkt når høyden der er lavere enn hos begge naboene, altså når `hoyde[i] < hoyde[i-1]` og `hoyde[i] < hoyde[i+1]`.

Start med en tom liste `[]`. Gå gjennom de indre plassene med en `for`-løkke. Husk at `range(a, b)` gir de hele tallene fra `a` til og med `b - 1`. Bruk `if` med `and` for å sammenligne med begge naboene. Med `liste.append(verdi)` legger du `verdi` til bakerst i `liste`. Finnes det ingen bunner, blir listen tom.

For eksempel har profilen i fane 1.2 et lokalt minimumspunkt i $x=1$ og et globalt minimumspunkt i $x=4$. Også punktet i $x=4$ er lavere enn begge naboene, så `lokale_bunner([0, 1, 2, 3, 4, 5], [2, 0, 1, 0, -1, 0])` skal gi `[1, 4]`.

```{.py-exercise}
#| label: optimisation-search-local-minima
#| caption: Alle bunnene i en tabell
#| task: "Et lokalt søk kan ende i hvilken som helst bunn, som i fane 1.4. Her skal vi finne alle bunnene i en tabell med høyder. Fullfør lokale_bunner(x, hoyde) slik at den returnerer en liste med x-verdiene til alle de lokale minimumspunktene blant de indre punktene, i samme rekkefølge som i tabellen. Her er x og hoyde lister eller NumPy-arrayer med like mange tall, minst tre, og hoyde[i] er høyden i x[i]. len(hoyde) er antall tall i hoyde. De indre punktene har plassene i = 1, 2, ..., len(hoyde) - 2. Det første og det siste punktet tar vi ikke med. Et indre punkt er et lokalt minimumspunkt når høyden der er lavere enn hos begge naboene, altså når hoyde[i] < hoyde[i-1] og hoyde[i] < hoyde[i+1]. Start med en tom liste []. Gå gjennom de indre plassene med en for-løkke. Husk at range(a, b) gir de hele tallene fra a til og med b - 1. Bruk if med and for å sammenligne med begge naboene. Med liste.append(verdi) legger du verdi til bakerst i liste. Finnes det ingen bunner, blir listen tom. For eksempel har profilen i fane 1.2 et lokalt minimumspunkt i x = 1 og et globalt minimumspunkt i x = 4. Også punktet i x = 4 er lavere enn begge naboene, så lokale_bunner([0, 1, 2, 3, 4, 5], [2, 0, 1, 0, -1, 0]) skal gi [1, 4]."
def lokale_bunner(x, hoyde):
    # Lag en tom liste.
    # Gå gjennom de indre plassene, og legg til x-verdien når høyden er lavere enn hos begge naboene.
    # Returner listen.
    pass

## TESTS ##
assert (lambda r: (isinstance(r, (list, tuple)) or getattr(r, "ndim", None) == 1) and len(r) == 2 and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in zip(r, (1, 4))))(lokale_bunner([0, 1, 2, 3, 4, 5], [2, 0, 1, 0, -1, 0])), "Et lokalt minimumspunkt er lavere enn begge naboene, men trenger ikke være lavest av alle. `lokale_bunner([0, 1, 2, 3, 4, 5], [2, 0, 1, 0, -1, 0])` skal gi [1, 4], som i fane 1.2."
assert (lambda r: (isinstance(r, (list, tuple)) or getattr(r, "ndim", None) == 1) and len(r) == 1 and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in zip(r, (4,))))(lokale_bunner([1, 2, 3, 4, 5, 6], [-2, 0, 1, 0, 1, -1])), "Det første og det siste punktet skal ikke være med, selv om de ligger lavest. `lokale_bunner([1, 2, 3, 4, 5, 6], [-2, 0, 1, 0, 1, -1])` skal gi [4]."
assert (lambda r: (isinstance(r, (list, tuple)) or getattr(r, "ndim", None) == 1) and len(r) == 0 and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in zip(r, ())))(lokale_bunner([1, 2, 3, 4, 5], [1, 2, 3, 4, 5])) and (lambda r: (isinstance(r, (list, tuple)) or getattr(r, "ndim", None) == 1) and len(r) == 0 and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in zip(r, ())))(lokale_bunner([1, 2, 3, 4, 5], [5, 4, 3, 2, 1])), "Sammenlign med begge naboene. En profil som bare stiger eller bare synker, har ingen indre bunn, så `lokale_bunner([1, 2, 3, 4, 5], [1, 2, 3, 4, 5])` og `lokale_bunner([1, 2, 3, 4, 5], [5, 4, 3, 2, 1])` skal begge gi en tom liste []."
assert (lambda r: (isinstance(r, (list, tuple)) or getattr(r, "ndim", None) == 1) and len(r) == 2 and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in zip(r, (0.5, 2.5))))(lokale_bunner([0, 0.5, 1, 1.5, 2, 2.5, 3], [3, 1, 2, 2.5, 1.5, 0, 5])), "Returner x-verdiene, ikke plassene i, og ta med alle de indre punktene. `lokale_bunner([0, 0.5, 1, 1.5, 2, 2.5, 3], [3, 1, 2, 2.5, 1.5, 0, 5])` skal gi [0.5, 2.5]."
assert (lambda r: (isinstance(r, (list, tuple)) or getattr(r, "ndim", None) == 1) and len(r) == 2 and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in zip(r, (1, 2.5))))(lokale_bunner(__import__("numpy").linspace(0, 3, 7), __import__("numpy").array([0, 1, -1, 2, 3, -2, 4]))), "Funksjonen skal også virke med NumPy-arrayer. Det første punktet skal ikke være med, men det siste indre punktet skal være med. `lokale_bunner(np.linspace(0, 3, 7), np.array([0, 1, -1, 2, 3, -2, 4]))` skal gi [1.0, 2.5]."

## RIGHT ##
def lokale_bunner(x, hoyde):
    bunner = []
    for i in range(1, len(hoyde) - 1):
        if hoyde[i] < hoyde[i-1] and hoyde[i] < hoyde[i+1]:
            bunner.append(x[i])
    return bunner

## WRONG ##
def lokale_bunner(x, hoyde):
    bunner = []
    for i in range(1, len(hoyde) - 1):
        if hoyde[i] < hoyde[i+1]:
            bunner.append(x[i])
    return bunner
```
#### 4. Krav fra båtene

I fane 1.1 trenger båtene minst 18 meter fri bredde til høyre for pilaren. Da ble den beste tillatte plasseringen $x=12$. Funksjonen `beste_pilar(bredde, fri)` skal gjøre det samme for ei elv som er `bredde` meter bred, når båtene trenger minst `fri` meter. Den skal finne den billigste tillatte plasseringen i hele meter og returnere et par `(x, K)` med plasseringen og kostnaden $K=x^2+(\mathrm{bredde}-x)^2$ der.

Programmet lager en NumPy-array `x` med plasseringene, regner ut alle kostnadene på én gang og finner plassen til den laveste kostnaden med `np.argmin`, som i fane 1.2. Nå prøver det alle plasseringene fra 0 til `bredde`, også plasseringer som ikke er tillatt. Som i fane 1.1 må begge spennene være minst 8 meter, og spennet til høyre må være minst `fri` meter:

$$
x\ge 8,\qquad \mathrm{bredde}-x\ge \mathrm{fri}.
$$

Endre linjen som lager `x`, slik at arrayen bare inneholder de tillatte plasseringene. Husk at `np.arange(a, b)` gir de hele tallene fra `a` til og med `b - 1`, akkurat som `range(a, b)`. Her er `bredde` og `fri` hele tall, `fri` er minst 8, og `bredde - fri` er minst 8.

For eksempel gir `beste_pilar(30, 18)` nå plasseringen 15 og kostnaden 450. Det skal gi plasseringen 12 og kostnaden 468, som i fane 1.1.

```{.py-exercise}
#| label: optimisation-search-best-pillar
#| caption: Krav fra båtene
#| task: "I fane 1.1 trenger båtene minst 18 meter fri bredde til høyre for pilaren. Da ble den beste tillatte plasseringen x = 12. Funksjonen beste_pilar(bredde, fri) skal gjøre det samme for ei elv som er bredde meter bred, når båtene trenger minst fri meter. Den skal finne den billigste tillatte plasseringen i hele meter og returnere et par (x, K) med plasseringen og kostnaden K = x^2 + (bredde - x)^2 der. Programmet lager en NumPy-array x med plasseringene, regner ut alle kostnadene på én gang og finner plassen til den laveste kostnaden med np.argmin, som i fane 1.2. Nå prøver det alle plasseringene fra 0 til bredde, også plasseringer som ikke er tillatt. Som i fane 1.1 må begge spennene være minst 8 meter, og spennet til høyre må være minst fri meter: x >= 8 og bredde - x >= fri. Endre linjen som lager x, slik at arrayen bare inneholder de tillatte plasseringene. Husk at np.arange(a, b) gir de hele tallene fra a til og med b - 1, akkurat som range(a, b). Her er bredde og fri hele tall, fri er minst 8, og bredde - fri er minst 8. For eksempel gir beste_pilar(30, 18) nå plasseringen 15 og kostnaden 450. Det skal gi plasseringen 12 og kostnaden 468, som i fane 1.1."
import numpy as np

def beste_pilar(bredde, fri):
    # Alle plasseringer i hele meter fra 0 til bredde
    x = np.arange(0, bredde + 1)
    K = x**2 + (bredde - x)**2
    # Plassen i arrayen der kostnaden er lavest
    i = np.argmin(K)
    return x[i], K[i]

## TESTS ##
assert (lambda r: (isinstance(r, (list, tuple)) or getattr(r, "ndim", None) == 1) and len(r) == 2 and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in zip(r, (12, 468))))(beste_pilar(30, 18)), "Bare plasseringer som oppfyller begge kravene, skal være med i x. `beste_pilar(30, 18)` skal gi (12, 468), som i fane 1.1."
assert (lambda r: (isinstance(r, (list, tuple)) or getattr(r, "ndim", None) == 1) and len(r) == 2 and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in zip(r, (15, 850))))(beste_pilar(40, 25)) and (lambda r: (isinstance(r, (list, tuple)) or getattr(r, "ndim", None) == 1) and len(r) == 2 and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in zip(r, (20, 800))))(beste_pilar(40, 12)), "Kravet bredde − x ≥ fri gir en øvre grense for x, men np.argmin skal fortsatt velge den billigste av de tillatte plasseringene. `beste_pilar(40, 25)` skal gi (15, 850), og `beste_pilar(40, 12)` skal gi (20, 800)."
assert (lambda r: (isinstance(r, (list, tuple)) or getattr(r, "ndim", None) == 1) and len(r) == 2 and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in zip(r, (8, 208))))(beste_pilar(20, 12)), "np.arange stopper før det andre tallet. Når bredde − fri er 8, er x = 8 den eneste tillatte plasseringen, så `beste_pilar(20, 12)` skal gi (8, 208)."
assert (lambda r: (isinstance(r, (list, tuple)) or getattr(r, "ndim", None) == 1) and len(r) == 2 and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in zip(r, (15, 450))))(beste_pilar(30, 10)) and (lambda r: (isinstance(r, (list, tuple)) or getattr(r, "ndim", None) == 1) and len(r) == 2 and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in zip(r, (13, 338))))(beste_pilar(26, 8)), "Når midten av elva er tillatt, er den fortsatt best. `beste_pilar(30, 10)` skal gi (15, 450), og `beste_pilar(26, 8)` skal gi (13, 338)."

## RIGHT ##
import numpy as np

def beste_pilar(bredde, fri):
    # Tillatte plasseringer: fra 8 til og med bredde - fri
    x = np.arange(8, bredde - fri + 1)
    K = x**2 + (bredde - x)**2
    # Plassen i arrayen der kostnaden er lavest
    i = np.argmin(K)
    return x[i], K[i]

## WRONG ##
import numpy as np

def beste_pilar(bredde, fri):
    # Båtene trenger fri meter, så pilaren står minst fri meter ut
    x = np.arange(fri, bredde + 1)
    K = x**2 + (bredde - x)**2
    # Plassen i arrayen der kostnaden er lavest
    i = np.argmin(K)
    return x[i], K[i]
```
#### 5. Hvor på gitteret er bunnen?

Vi bruker gittersøket fra fane 1.3 på skålen

$$
f(x,y)=(x-1)^2+(y-2)^2+4.
$$

Bunnen ligger i $(1,2)$ og har høyden 4. Funksjonen `skalbunn(a, b, n)` lager `n` jevnt fordelte verdier fra `a` til `b` med `np.linspace` og bruker dem både som $x$-verdier og som $y$-verdier. De to løkkene går gjennom alle gitterpunktene og samler høydene i listen `hoyder`. Nå returnerer funksjonen bare den laveste høyden. Som i fane 1.2 vil vi også vite hvor på gitteret den ligger. Endre programmet slik at det returnerer tre tall: $x$ og $y$ i gitterpunktet med lavest høyde, og høyden der.

Lag to lister til, én for $x$-verdiene og én for $y$-verdiene. Fyll dem i den indre løkken, på samme sted som `hoyder`. Da står samme gitterpunkt på samme plass i alle tre listene. Finn plassen til den laveste høyden med `np.argmin`, og hent punktet og høyden fra den plassen. Her er `a` mindre enn `b`, og `n` er et helt tall, minst 2.

For eksempel er verdiene på aksene $-1$, $0$, $1$, $2$ og $3$ når vi kaller `skalbunn(-1, 3, 5)`. Da er bunnen med i gitteret. Nå gir funksjonen bare høyden 4, men den skal gi $x=1$, $y=2$ og høyden 4. Med `skalbunn(0, 3, 3)` er verdiene $0$, $1{,}5$ og $3$. Da ligger bunnen mellom gitterpunktene, og svaret skal bli $x=1{,}5$, $y=1{,}5$ og høyden $4{,}5$.

```{.py-exercise}
#| label: optimisation-search-grid-bottom
#| caption: Hvor på gitteret er bunnen?
#| task: "Vi bruker gittersøket fra fane 1.3 på skålen f(x,y) = (x-1)^2 + (y-2)^2 + 4. Bunnen ligger i (1, 2) og har høyden 4. Funksjonen skalbunn(a, b, n) lager n jevnt fordelte verdier fra a til b med np.linspace og bruker dem både som x-verdier og som y-verdier. De to løkkene går gjennom alle gitterpunktene og samler høydene i listen hoyder. Nå returnerer funksjonen bare den laveste høyden. Som i fane 1.2 vil vi også vite hvor på gitteret den ligger. Endre programmet slik at det returnerer tre tall: x og y i gitterpunktet med lavest høyde, og høyden der. Lag to lister til, én for x-verdiene og én for y-verdiene. Fyll dem i den indre løkken, på samme sted som hoyder. Da står samme gitterpunkt på samme plass i alle tre listene. Finn plassen til den laveste høyden med np.argmin, og hent punktet og høyden fra den plassen. Her er a mindre enn b, og n er et helt tall, minst 2. For eksempel er verdiene på aksene -1, 0, 1, 2 og 3 når vi kaller skalbunn(-1, 3, 5). Da er bunnen med i gitteret. Nå gir funksjonen bare høyden 4, men den skal gi x = 1, y = 2 og høyden 4. Med skalbunn(0, 3, 3) er verdiene 0, 1,5 og 3. Da ligger bunnen mellom gitterpunktene, og svaret skal bli x = 1,5, y = 1,5 og høyden 4,5."
import numpy as np

def skalbunn(a, b, n):
    # n verdier fra a til b på hver akse, som i fane 1.3
    akse = np.linspace(a, b, n)
    hoyder = []
    for x in akse:
        for y in akse:
            hoyder.append((x-1)**2 + (y-2)**2 + 4)
    return np.min(hoyder)

## TESTS ##
assert (lambda r: (isinstance(r, (list, tuple)) or getattr(r, "ndim", None) == 1) and len(r) == 3 and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in zip(r, (1, 2, 4))))(skalbunn(-1, 3, 5)), "Returner tre tall: x og y i gitterpunktet med lavest høyde, og høyden der. `skalbunn(-1, 3, 5)` skal gi (1.0, 2.0, 4.0)."
assert (lambda r: (isinstance(r, (list, tuple)) or getattr(r, "ndim", None) == 1) and len(r) == 3 and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in zip(r, (1.5, 1.5, 4.5))))(skalbunn(0, 3, 3)), "Når bunnen ligger mellom gitterpunktene, skal du gi gitterpunktet med lavest høyde, ikke selve bunnen. `skalbunn(0, 3, 3)` skal gi (1.5, 1.5, 4.5)."
assert (lambda r: (isinstance(r, (list, tuple)) or getattr(r, "ndim", None) == 1) and len(r) == 3 and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in zip(r, (1.2, 1.8, 4.08))))(skalbunn(1.2, 3, 4)), "x skal stå først og y som nummer to. Står samme gitterpunkt på samme plass i alle tre listene? `skalbunn(1.2, 3, 4)` skal gi (1.2, 1.8, 4.08)."
assert (lambda r: (isinstance(r, (list, tuple)) or getattr(r, "ndim", None) == 1) and len(r) == 3 and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in zip(r, (1, 1.5, 4.25))))(skalbunn(-1, 1.5, 6)), "Bunnen kan ligge utenfor gitteret. Da ligger det laveste gitterpunktet på kanten. `skalbunn(-1, 1.5, 6)` skal gi (1.0, 1.5, 4.25)."

## RIGHT ##
import numpy as np

def skalbunn(a, b, n):
    # n verdier fra a til b på hver akse, som i fane 1.3
    akse = np.linspace(a, b, n)
    xs = []
    ys = []
    hoyder = []
    for x in akse:
        for y in akse:
            xs.append(x)
            ys.append(y)
            hoyder.append((x-1)**2 + (y-2)**2 + 4)
    i = np.argmin(hoyder)
    return xs[i], ys[i], hoyder[i]

## WRONG ##
import numpy as np

def skalbunn(a, b, n):
    # n verdier fra a til b på hver akse, som i fane 1.3
    akse = np.linspace(a, b, n)
    hoyder = []
    for x in akse:
        for y in akse:
            hoyder.append((x-1)**2 + (y-2)**2 + 4)
    return x, y, np.min(hoyder)
```
### 6. Feilsøking – Lavere enn bunnen av skålen {#debugging}

**Startkoden har én feil.** Bruk **Kjør** for å prøve programmet. Denne oppgaven gir ikke poeng.

Vi bruker gittersøket fra fane 1.3 på skålen fra oppgave 5, $f(x,y)=(x-1)^2+(y-2)^2+4$. Bunnen ligger i $(1,2)$ og har høyden 4. Ingen punkter i skålen ligger lavere. Med fem verdier fra $-1$ til $3$ på hver akse er bunnen med i gitteret. Programmet skal derfor finne høyden 4, men skriver ut 0. Finn ut hvorfor søket svarer med en høyde som ingen av punktene i gitteret har. Kjør også med `n = 4`. Da ligger bunnen mellom gitterpunktene, og svaret skal bli større enn 4.

```{.pyodide-python}
#| label: optimisation-search-debug
#| task: "Vi bruker gittersøket fra fane 1.3 på skålen fra oppgave 5, $f(x,y)=(x-1)^2+(y-2)^2+4$. Bunnen ligger i $(1,2)$ og har høyden 4. Ingen punkter i skålen ligger lavere. Med fem verdier fra $-1$ til $3$ på hver akse er bunnen med i gitteret. Programmet skal derfor finne høyden 4, men skriver ut 0. Finn ut hvorfor søket svarer med en høyde som ingen av punktene i gitteret har. Kjør også med `n = 4`. Da ligger bunnen mellom gitterpunktene, og svaret skal bli større enn 4. Hjelp studenten med å undersøke feilen uten å gi den rettede koden."
#| feedback-policy: basic-python
# Feilsøking. Startkoden har én feil.
import numpy as np

def flyttet_skal(x, y):
    return (x-1)**2 + (y-2)**2 + 4

n = 5
akse = np.linspace(-1, 3, n)
best = 0
for x in akse:
    for y in akse:
        best = min(best, flyttet_skal(x, y))
print("Minste verdi:", best)
```
