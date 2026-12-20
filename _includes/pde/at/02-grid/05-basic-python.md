### Rutenett og differanser

De fem første oppgavene er uavhengige av hverandre. Bruk `return` for å gi svaret tilbake. **Sjekk** tester svaret ditt med flere verdier. I [oppgave 6](#debugging) skal du finne og rette en feil i et program.

**Oppgave 1–3 · Fyll ut funksjonen**

Behold linjen som begynner med `def`. Bytt ut `pass` med din egen kode. Behold innrykket på fire mellomrom.

#### 1. Steglengde

Steglengden $h$ er avstanden mellom to nabopunkter i rutenettet. Vi trenger den i alle differanseformlene i fane 2.3. Fullfør `steg(a, b, n)` slik at den returnerer $h$ som et tall. Intervallet fra `a` til `b` deles i `n` like lange deler, så $h=(b-a)/n$. Her er $a<b$, og $n$ er et positivt heltall. Legg merke til at $n$ deler gir $n+1$ punkter. For eksempel skal `steg(0, 1, 4)` gi 0,25. Det er avstanden mellom punktene i `np.linspace(0, 1, 5)`, som gir `[0, 0.25, 0.5, 0.75, 1]`.

```{.py-exercise}
#| label: pde-grid-step-length
#| caption: Steglengde
#| task: Steglengden h er avstanden mellom to nabopunkter i rutenettet. Vi trenger den i alle differanseformlene i fane 2.3. Fullfør steg(a, b, n) slik at den returnerer h som et tall. Intervallet fra a til b deles i n like lange deler, så h = (b-a)/n. Her er a<b, og n er et positivt heltall. Legg merke til at n deler gir n+1 punkter. For eksempel skal steg(0, 1, 4) gi 0,25. Det er avstanden mellom punktene i np.linspace(0, 1, 5), som gir [0, 0.25, 0.5, 0.75, 1].
def steg(a, b, n):
    # Finn lengden av intervallet.
    # Del lengden på antall deler og returner svaret.
    pass

## TESTS ##
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (0.25)) < 1e-8)(steg(0, 1, 4)), "n er antall deler, ikke antall punkter. steg(0, 1, 4) skal gi 0.25, som avstanden mellom punktene i np.linspace(0, 1, 5)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (2)) < 1e-8)(steg(-2, 4, 3)), "Lengden av intervallet er b - a. steg(-2, 4, 3) skal gi 6/3 = 2."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (2.5)) < 1e-8)(steg(2, 7, 2)), "steg(2, 7, 2) skal gi 2.5. Bruk vanlig divisjon /, ikke //."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (1/3)) < 1e-8)(steg(1, 2, 3)), "steg(1, 2, 3) skal gi 1/3, omtrent 0.3333. Ikke rund av svaret."

## RIGHT ##
def steg(a, b, n):
    return (b - a)/n

## WRONG ##
def steg(a, b, n):
    return (b - a)/(n + 1)
```
#### 2. Forlengs differanser for en hel array

Forlengs differanser gir et anslag for den deriverte $f'(x_i)$ i punktene på et rutenett. I fane 2.3 regner vi dem ut for en hel array på én gang med NumPy. Fullfør `forlengs(f, h)` slik at den gjør det samme. Her er `f` en NumPy-array med funksjonsverdiene $f_0, f_1, \dots, f_n$ i punkter med fast avstand $h>0$, og $f_i$ er `f[i]`. Returner en NumPy-array med de $n$ tallene $(f_{i+1}-f_i)/h$ for $i=0, 1, \dots, n-1$. Svaret har altså ett tall mindre enn `f`. Bruk utsnittene `f[1:]` og `f[:-1]` fra fane 2.3. Du trenger ikke å importere NumPy i funksjonen, fordi `f` allerede er en NumPy-array. For eksempel skal `forlengs(np.array([2, 5, 9, 10]), 0.5)` gi `[6, 8, 2]`. Differansene er 3, 4 og 1, og vi deler dem på `h`, som her er 0,5.

```{.py-exercise}
#| label: pde-grid-forward-differences
#| caption: Forlengs differanser for en hel array
#| task: "Forlengs differanser gir et anslag for den deriverte f'(x_i) i punktene på et rutenett. I fane 2.3 regner vi dem ut for en hel array på én gang med NumPy. Fullfør forlengs(f, h) slik at den gjør det samme. Her er f en NumPy-array med funksjonsverdiene f_0, f_1, ..., f_n i punkter med fast avstand h>0, og f_i er f[i]. Returner en NumPy-array med de n tallene (f_(i+1) - f_i)/h for i = 0, 1, ..., n-1. Svaret har altså ett tall mindre enn f. Bruk utsnittene f[1:] og f[:-1] fra fane 2.3. Du trenger ikke å importere NumPy i funksjonen, fordi f allerede er en NumPy-array. For eksempel skal forlengs(np.array([2, 5, 9, 10]), 0.5) gi [6, 8, 2]. Differansene er 3, 4 og 1, og vi deler dem på h, som her er 0,5."
def forlengs(f, h):
    # Lag alle differansene: neste verdi minus verdien før.
    # Del differansene på h.
    # Returner resultatet.
    pass

## TESTS ##
assert (lambda resultat, np=__import__("numpy"): np.ndim(resultat) == 1 and len(resultat) == 3 and np.allclose(resultat, [6, 8, 2]))(forlengs(__import__("numpy").array([2, 5, 9, 10]), 0.5)), "Ta neste verdi minus denne verdien og del på h. forlengs(np.array([2, 5, 9, 10]), 0.5) skal gi [6, 8, 2]."
assert (lambda resultat, np=__import__("numpy"): np.ndim(resultat) == 1 and len(resultat) == 4)(forlengs(__import__("numpy").array([1.0, 2.0, 4.0, 7.0, 11.0]), 1)), "Svaret skal ha ett tall mindre enn f, ett for hvert par av naboer. Med fem verdier i f skal du få fire tall."
assert (lambda resultat, np=__import__("numpy"): np.ndim(resultat) == 1 and len(resultat) == 2 and np.allclose(resultat, [-1, 0.5]))(forlengs(__import__("numpy").array([5, 3, 4]), 2)), "Ta verdien til høyre minus verdien til venstre. forlengs(np.array([5, 3, 4]), 2) skal gi [-1, 0.5]."
assert (lambda resultat, np=__import__("numpy"): np.ndim(resultat) == 1 and len(resultat) == 3 and np.allclose(resultat, [2, 6, 10]))(forlengs(__import__("numpy").array([0, 0.5, 2, 4.5]), 0.25)), "forlengs(np.array([0, 0.5, 2, 4.5]), 0.25) skal gi [2, 6, 10]. Del hver differanse på h, ikke på et fast tall."

## RIGHT ##
def forlengs(f, h):
    differanser = f[1:] - f[:-1]
    return differanser/h

## WRONG ##
def forlengs(f, h):
    return f[1:] - f[:-1]
```
#### 3. Tabell over et rutenett

I fane 2.2 lagrer vi funksjonsverdiene på et rutenett i en tabell $F$ med $F[i,j]=f(x_j,y_i)$. Rad $i$ hører til $y_i$, og kolonne $j$ hører til $x_j$. Fullfør `tabell(x, y)` slik at den lager denne tabellen for funksjonen $f(x,y)=x^2+y$. Her er `x` og `y` NumPy-arrayer med koordinatene langs de to aksene, så $x_j$ er `x[j]` og $y_i$ er `y[i]`. Returner en NumPy-array med `len(y)` rader og `len(x)` kolonner. Skriv `import numpy as np` som første linje inne i funksjonen, og bruk `X, Y = np.meshgrid(x, y)` som i fane 2.2. Da er `X[i, j]` lik `x[j]` og `Y[i, j]` lik `y[i]`, og du kan regne med `X` og `Y` som med tall. For eksempel skal `tabell(np.array([0, 1, 2]), np.array([0, 10]))` gi `[[0, 1, 4], [10, 11, 14]]`.

```{.py-exercise}
#| label: pde-grid-value-table
#| caption: Tabell over et rutenett
#| task: I fane 2.2 lagrer vi funksjonsverdiene på et rutenett i en tabell F med F[i,j] = f(x_j, y_i). Rad i hører til y_i, og kolonne j hører til x_j. Fullfør tabell(x, y) slik at den lager denne tabellen for funksjonen f(x,y) = x^2 + y. Her er x og y NumPy-arrayer med koordinatene langs de to aksene, så x_j er x[j] og y_i er y[i]. Returner en NumPy-array med len(y) rader og len(x) kolonner. Skriv import numpy as np som første linje inne i funksjonen, og bruk X, Y = np.meshgrid(x, y) som i fane 2.2. Da er X[i, j] lik x[j] og Y[i, j] lik y[i], og du kan regne med X og Y som med tall. For eksempel skal tabell(np.array([0, 1, 2]), np.array([0, 10])) gi [[0, 1, 4], [10, 11, 14]].
def tabell(x, y):
    # Importer NumPy og lag rutenettet med np.meshgrid, med x langs kolonnene.
    # Regn ut funksjonsverdiene i alle punktene på én gang.
    # Returner tabellen.
    pass

## TESTS ##
assert (lambda resultat, np=__import__("numpy"): np.shape(resultat) == (2, 3) and np.allclose(resultat, [[0, 1, 4], [10, 11, 14]]))(tabell(__import__("numpy").array([0, 1, 2]), __import__("numpy").array([0, 10]))), "Rad i hører til y[i], og kolonne j hører til x[j]. tabell(np.array([0, 1, 2]), np.array([0, 10])) skal gi [[0, 1, 4], [10, 11, 14]]."
assert (lambda resultat, np=__import__("numpy"): np.shape(resultat) == (3, 5))(tabell(__import__("numpy").linspace(0, 1, 5), __import__("numpy").linspace(0, 2, 3))), "Tabellen skal ha én rad for hver y-verdi og én kolonne for hver x-verdi. Med 5 x-verdier og 3 y-verdier skal formen være (3, 5)."
assert (lambda resultat, np=__import__("numpy"): np.shape(resultat) == (3, 5) and abs(resultat[2][1] - 2.0625) < 1e-8 and abs(resultat[1][4] - 2) < 1e-8)(tabell(__import__("numpy").linspace(0, 1, 5), __import__("numpy").linspace(0, 2, 3))), "Med x = np.linspace(0, 1, 5) og y = np.linspace(0, 2, 3) skal F[2, 1] være f(0.25, 2) = 2.0625 og F[1, 4] være f(1, 1) = 2."
assert (lambda resultat, np=__import__("numpy"): np.shape(resultat) == (2, 2) and np.allclose(resultat, [[6, 9], [8, 11]]))(tabell(__import__("numpy").array([1, 2]), __import__("numpy").array([5, 7]))), "tabell(np.array([1, 2]), np.array([5, 7])) skal gi [[6, 9], [8, 11]]. Den første raden hører til y = 5."

## RIGHT ##
def tabell(x, y):
    import numpy as np
    X, Y = np.meshgrid(x, y)
    F = X**2 + Y
    return F

## WRONG ##
def tabell(x, y):
    import numpy as np
    X, Y = np.meshgrid(x, y, indexing="ij")
    F = X**2 + Y
    return F
```
**Oppgave 4–5 · Endre startkoden**

#### 4. Sentral differanse i de indre punktene

Programmet under anslår den deriverte $f'(x)$ i de indre punktene $x_1, \dots, x_{n-1}$ av rutenettet `x = np.linspace(a, b, n+1)`. Nå bruker koden punktet selv og naboen til høyre, altså en forlengs differanse. Endre koden slik at den bruker den sentrale differansen fra fane 2.3, $f'(x_i)\approx \big(f(x_{i+1})-f(x_{i-1})\big)/(2h)$ for $i=1, \dots, n-1$, der $h=(b-a)/n$. Svaret skal fortsatt være en NumPy-array med $n-1$ tall. Her er $a<b$ og $n\ge 2$, og `f` er en funksjon som regner på en hel array. Uttrykket `lambda x: x**2` er en kort måte å skrive funksjonen $x^2$ på. Du trenger bare å endre de to siste linjene. I koden gir `verdier[2:]` verdiene i naboene til høyre for de indre punktene. Hvilket utsnitt gir verdiene i naboene til venstre? For eksempel gir `derivert_indre(lambda x: x**2, 0, 1, 4)` nå `[0.75, 1.25, 1.75]`, men skal gi `[0.5, 1, 1.5]`.

```{.py-exercise}
#| label: pde-grid-central-interior
#| caption: Sentral differanse i de indre punktene
#| task: "Programmet under anslår den deriverte f'(x) i de indre punktene x_1, ..., x_(n-1) av rutenettet x = np.linspace(a, b, n+1). Nå bruker koden punktet selv og naboen til høyre, altså en forlengs differanse. Endre koden slik at den bruker den sentrale differansen fra fane 2.3, f'(x_i) ≈ (f(x_(i+1)) - f(x_(i-1)))/(2h) for i = 1, ..., n-1, der h = (b-a)/n. Svaret skal fortsatt være en NumPy-array med n-1 tall. Her er a<b og n ≥ 2, og f er en funksjon som regner på en hel array. Uttrykket lambda x: x**2 er en kort måte å skrive funksjonen x^2 på. Du trenger bare å endre de to siste linjene. I koden gir verdier[2:] verdiene i naboene til høyre for de indre punktene. Hvilket utsnitt gir verdiene i naboene til venstre? For eksempel gir derivert_indre(lambda x: x**2, 0, 1, 4) nå [0.75, 1.25, 1.75], men skal gi [0.5, 1, 1.5]."
def derivert_indre(f, a, b, n):
    import numpy as np
    x = np.linspace(a, b, n+1)
    h = (b - a)/n
    verdier = f(x)
    # De indre punktene er x[1], ..., x[n-1].
    hoyre = verdier[2:]
    midt = verdier[1:-1]
    return (hoyre - midt)/h

## TESTS ##
assert (lambda resultat, np=__import__("numpy"): np.ndim(resultat) == 1 and len(resultat) == 3 and np.allclose(resultat, [0.5, 1, 1.5]))(derivert_indre(lambda x: x**2, 0, 1, 4)), "Bruk naboen til venstre og naboen til høyre. Avstanden mellom dem er 2h. derivert_indre(lambda x: x**2, 0, 1, 4) skal gi [0.5, 1, 1.5]."
assert (lambda resultat, np=__import__("numpy"): np.ndim(resultat) == 1 and len(resultat) == 9)(derivert_indre(__import__("numpy").sin, 0, 1, 10)), "Det er n - 1 indre punkter. derivert_indre(np.sin, 0, 1, 10) skal gi 9 tall."
assert (lambda resultat, np=__import__("numpy"): np.ndim(resultat) == 1 and len(resultat) == 1 and abs(resultat[0] - 16) < 1e-8)(derivert_indre(lambda x: x**3, 0, 4, 2)), "derivert_indre(lambda x: x**3, 0, 4, 2) har bare det indre punktet x = 2, og h = 2. Svaret skal være [16.0], altså (64 - 0)/(2*2)."
assert (lambda resultat, np=__import__("numpy"): np.ndim(resultat) == 1 and len(resultat) == 99 and np.allclose(resultat, np.cos(np.linspace(0, np.pi, 101)[1:-1]), rtol=0, atol=1e-3))(derivert_indre(__import__("numpy").sin, 0, __import__("numpy").pi, 100)), "Med np.sin på [0, π] og n = 100 skal svaret ligge nær cos(x) i de indre punktene, med feil under 0,001. En sentral differanse er mer nøyaktig enn en forlengs."

## RIGHT ##
def derivert_indre(f, a, b, n):
    import numpy as np
    x = np.linspace(a, b, n+1)
    h = (b - a)/n
    verdier = f(x)
    # De indre punktene er x[1], ..., x[n-1].
    hoyre = verdier[2:]
    venstre = verdier[:-2]
    return (hoyre - venstre)/(2*h)

## WRONG ##
def derivert_indre(f, a, b, n):
    import numpy as np
    x = np.linspace(a, b, n+1)
    h = (b - a)/n
    verdier = f(x)
    # De indre punktene er x[1], ..., x[n-1].
    hoyre = verdier[2:]
    venstre = verdier[:-2]
    return (hoyre - venstre)/h
```
#### 5. Den partiellderiverte i y-retningen

Programmet under følger koden i fane 2.4. Det lager et rutenett på kvadratet $[0,1]\times[0,1]$ med `nx` punkter langs $x$ og `ny` punkter langs $y$, og regner ut tabellen `Z` med $Z[i,j]=f(x_j,y_i)$. Så tar det forlengs differanser i $x$-retningen og returnerer et anslag for $f_x$. Endre programmet slik at det i stedet returnerer et anslag for $f_y$, med forlengs differanser $(Z[i+1,j]-Z[i,j])/k$, der `k` er avstanden mellom $y$-verdiene. Husk fra fane 2.2 at radindeksen $i$ følger $y$. Svaret skal være en NumPy-array med `ny-1` rader og `nx` kolonner. Du trenger bare å endre linjen med `return`. Her er `nx` og `ny` heltall som er minst 2, og `f` er en funksjon av to variabler som regner på hele arrayer. Uttrykket `lambda x, y: x + 3*y` er funksjonen $f(x,y)=x+3y$. For eksempel gir `partiell_y(lambda x, y: x + 3*y, 2, 3)` nå `[[1], [1], [1]]`, men skal gi `[[3, 3], [3, 3]]`, siden $f_y=3$.

```{.py-exercise}
#| label: pde-grid-partial-in-y
#| caption: Den partiellderiverte i y-retningen
#| task: "Programmet under følger koden i fane 2.4. Det lager et rutenett på kvadratet [0,1]x[0,1] med nx punkter langs x og ny punkter langs y, og regner ut tabellen Z med Z[i,j] = f(x_j, y_i). Så tar det forlengs differanser i x-retningen og returnerer et anslag for f_x. Endre programmet slik at det i stedet returnerer et anslag for f_y, med forlengs differanser (Z[i+1,j] - Z[i,j])/k, der k er avstanden mellom y-verdiene. Husk fra fane 2.2 at radindeksen i følger y. Svaret skal være en NumPy-array med ny-1 rader og nx kolonner. Du trenger bare å endre linjen med return. Her er nx og ny heltall som er minst 2, og f er en funksjon av to variabler som regner på hele arrayer. Uttrykket lambda x, y: x + 3*y er funksjonen f(x,y) = x+3y. For eksempel gir partiell_y(lambda x, y: x + 3*y, 2, 3) nå [[1], [1], [1]], men skal gi [[3, 3], [3, 3]], siden f_y = 3."
def partiell_y(f, nx, ny):
    import numpy as np
    x = np.linspace(0, 1, nx)
    y = np.linspace(0, 1, ny)
    h = x[1] - x[0]
    k = y[1] - y[0]
    X, Y = np.meshgrid(x, y)
    Z = f(X, Y)
    # Forlengs differanser mellom nabopunkter i x-retningen
    return (Z[:, 1:] - Z[:, :-1])/h

## TESTS ##
assert (lambda resultat, np=__import__("numpy"): np.shape(resultat) == (2, 2) and np.allclose(resultat, 3))(partiell_y(lambda x, y: x + 3*y, 2, 3)), "I y-retningen går vi fra én rad til neste og deler på k. partiell_y(lambda x, y: x + 3*y, 2, 3) skal gi [[3, 3], [3, 3]]."
assert (lambda resultat, np=__import__("numpy"): np.shape(resultat) == (2, 5))(partiell_y(lambda x, y: x*y, 5, 3)), "Vi mister den siste raden, ikke den siste kolonnen. Med nx = 5 og ny = 3 skal svaret ha formen (2, 5)."
assert (lambda resultat, np=__import__("numpy"): np.shape(resultat) == (2, 5) and np.allclose(resultat, [[0, 0.25, 0.5, 0.75, 1]]*2))(partiell_y(lambda x, y: x*y, 5, 3)), "For f(x, y) = x*y er f_y = x. Med nx = 5 og ny = 3 skal begge radene være [0, 0.25, 0.5, 0.75, 1]."
assert (lambda resultat, np=__import__("numpy"): np.shape(resultat) == (4, 3) and np.allclose(resultat, [[0.25]*3, [0.75]*3, [1.25]*3, [1.75]*3]))(partiell_y(lambda x, y: y**2, 3, 5)), "For f(x, y) = y**2 med nx = 3 og ny = 5 er k = 0.25. Svaret skal ha 4 rader, og den første raden skal være [0.25, 0.25, 0.25]."

## RIGHT ##
def partiell_y(f, nx, ny):
    import numpy as np
    x = np.linspace(0, 1, nx)
    y = np.linspace(0, 1, ny)
    h = x[1] - x[0]
    k = y[1] - y[0]
    X, Y = np.meshgrid(x, y)
    Z = f(X, Y)
    # Forlengs differanser mellom nabopunkter i y-retningen
    return (Z[1:, :] - Z[:-1, :])/k

## WRONG ##
def partiell_y(f, nx, ny):
    import numpy as np
    x = np.linspace(0, 1, nx)
    y = np.linspace(0, 1, ny)
    h = x[1] - x[0]
    k = y[1] - y[0]
    X, Y = np.meshgrid(x, y)
    Z = f(X, Y)
    # Forlengs differanser mellom nabopunkter i y-retningen
    return (Z[1:, :] - Z[:-1, :])/h
```
### 6. Feilsøking – stemmer stigningen i begge retninger? {#debugging}

**Startkoden inneholder én feil.** Bruk **Kjør** for å undersøke hva som skjer. Du kan endre og kjøre koden så mange ganger du vil.

Flaten $u(x,y)=(x+y)^2$ løser $u_x=u_y$. Koden sammenligner de to deriverte i hvert indre punkt. På et kvadratisk rutenett ser alt riktig ut.

Se på `u[1:-1, 2:]` før du kjører koden. Hvilken nabo til `u[1, 1]` kommer først i dette utsnittet? Når du går fra 21 til 41 punkter langs $y$, hva skjer med avstanden til naboen over?

Kjør med 21 punkter i hver retning. Endre deretter bare antallet i $y$-retningen til 41. Finn årsaken til at forskjellen øker, og rett koden slik at begge rutenettene gir en største forskjell under $10^{-10}$.

```{.pyodide-python}
#| label: pde-grid-debug
#| task: Sammenlign de to deriverte når rutenettet har ulik avstand i de to retningene. Bruk oppgaveteksten og elevens nåværende kode. Gi et hint uten å skrive rettingen. Hvis feilen allerede er rettet, bekreft det og foreslå en kontroll.
#| feedback-policy: basic-python
# Feilsøking 2. Startkoden har én feil.
def sjekk_stigning(nx, ny):
    import numpy as np

    x = np.linspace(0, 1, nx)
    y = np.linspace(0, 1, ny)
    dx, dy = x[1] - x[0], y[1] - y[0]
    X, Y = np.meshgrid(x, y)
    u = (X + Y)**2
    ux = (u[1:-1, 2:] - u[1:-1, :-2]) / (2*dx)
    uy = (u[2:, 1:-1] - u[:-2, 1:-1]) / (2*dx)
    return np.max(np.abs(ux - uy))

print("Største forskjell:", sjekk_stigning(21, 21))
```
