### Transportligningen

De fem første oppgavene er uavhengige av hverandre. Bruk `return` for å gi svaret tilbake. **Sjekk** tester svaret ditt med flere verdier. I [oppgave 6](#debugging) skal du finne og rette en feil i et program.

**Oppgave 1–3 · Fyll ut funksjonen**

Behold linjen som begynner med `def`. Bytt ut `pass` med din egen kode. Behold innrykket på fire mellomrom.

#### 1. Følg signalet bakover

Når vi kjenner startprofilen, finner vi løsningen ved å følge signalet tilbake til start, som i fane 3.1. Et signal som startet ved $x_0$, er ved $x=x_0+at$ etter tiden $t$. Fullfør `fot(x, t, a)` som returnerer startposisjonen $x_0$ som et tall. Løs ligningen $x=x_0+at$ for $x_0$. Hastigheten `a` kan være negativ, og da går signalet mot venstre. For eksempel skal `fot(3, 2, 1)` gi 1, fordi signalet har flyttet seg 2 mot høyre siden start.

```{.py-exercise}
#| label: pde-transport-trace-back
#| caption: Følg signalet bakover
#| task: Når vi kjenner startprofilen, finner vi løsningen ved å følge signalet tilbake til start, som i fane 3.1. Et signal som startet ved x0, er ved x = x0 + a*t etter tiden t. Fullfør fot(x, t, a) som returnerer startposisjonen x0 som et tall. Løs ligningen x = x0 + a*t for x0. Hastigheten a kan være negativ, og da går signalet mot venstre. For eksempel skal fot(3, 2, 1) gi 1, fordi signalet har flyttet seg 2 mot høyre siden start.
def fot(x, t, a):
    # Løs x = x0 + a*t for x0.
    # Returner x0.
    pass

## TESTS ##
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (1)) < 1e-8)(fot(3, 2, 1)), "Signalet har flyttet seg a*t siden start. Trekk denne forflytningen fra x. `fot(3, 2, 1)` skal gi 1."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (1)) < 1e-8)(fot(-2, 1, -3)), "`fot(-2, 1, -3)` skal gi 1. Med a = -3 går signalet mot venstre, så det startet til høyre for x."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (-0.5)) < 1e-8)(fot(1, 0.5, 3)), "`fot(1, 0.5, 3)` skal gi -0.5."
assert all((lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - x) < 1e-8)(fot(x, 0, a)) for x, a in ((4, 3), (-2.5, -1))), "Ved t = 0 har signalet ikke flyttet seg: `fot(4, 0, 3)` skal gi 4."

## RIGHT ##
def fot(x, t, a):
    x0 = x - a*t
    return x0

## WRONG ##
def fot(x, t, a):
    x0 = x + a*t
    return x0
```
#### 2. Profilen på et rutenett

I første kodevindu i fane 3.1 regner vi ut løsningen $u(x,t)=f(x-at)$ i mange punkter på én gang. Her er startprofilen $f(x)=x^2$, så løsningen er $u(x,t)=(x-at)^2$. Fullfør `flyttet_profil(n, t, a)` som returnerer $u$ ved tiden `t` i `n` punkter fra 0 til 1. Skriv `import numpy as np` som første linje inne i funksjonen. Lag så punktene `x` med `np.linspace(0, 1, n)`, og regn ut $(x-at)^2$ for hele arrayen på én gang, slik eksemplet regner ut `f(X - a*T)`. Returner en NumPy-array med `n` tall. Her er `n` et heltall og $n\ge 2$. For eksempel gir `np.linspace(0, 1, 3)` punktene 0; 0,5 og 1. Med $t=0{,}25$ og $a=2$ er $at=0{,}5$, så $x-at$ blir $-0{,}5$; 0 og 0,5. Derfor skal `flyttet_profil(3, 0.25, 2)` gi `[0.25, 0, 0.25]`.

```{.py-exercise}
#| label: pde-transport-shifted-profile
#| caption: Profilen på et rutenett
#| task: I første kodevindu i fane 3.1 regner vi ut løsningen u(x,t) = f(x - a*t) i mange punkter på én gang. Her er startprofilen f(x) = x^2, så løsningen er u(x,t) = (x - a*t)^2. Fullfør flyttet_profil(n, t, a) som returnerer u ved tiden t i n punkter fra 0 til 1. Skriv import numpy as np som første linje inne i funksjonen. Lag så punktene x med np.linspace(0, 1, n), og regn ut (x - a*t)^2 for hele arrayen på én gang, slik eksemplet regner ut f(X - a*T). Returner en NumPy-array med n tall. Her er n et heltall og n ≥ 2. For eksempel gir np.linspace(0, 1, 3) punktene 0; 0,5 og 1. Med t = 0,25 og a = 2 er a*t = 0,5, så x - a*t blir -0,5; 0 og 0,5. Derfor skal flyttet_profil(3, 0.25, 2) gi [0.25, 0, 0.25].
def flyttet_profil(n, t, a):
    # Importer NumPy og lag n punkter x fra 0 til 1.
    # Regn ut løsningen u i alle punktene på én gang.
    # Returner arrayen.
    pass

## TESTS ##
assert (lambda resultat: isinstance(resultat, (list, tuple, __import__("numpy").ndarray)) and len(resultat) == 3 and all(isinstance(x, __import__("numbers").Real) and not isinstance(x, bool) and abs(x - y) < 1e-8 for x, y in zip(resultat, (0.25, 0, 0.25))))(flyttet_profil(3, 0.25, 2)), "Startprofilen skal brukes i x - a*t, ikke i x. `flyttet_profil(3, 0.25, 2)` skal gi [0.25, 0, 0.25]."
assert (lambda resultat: isinstance(resultat, (list, tuple, __import__("numpy").ndarray)) and len(resultat) == 5 and all(isinstance(x, __import__("numbers").Real) and not isinstance(x, bool) and abs(x - y) < 1e-8 for x, y in zip(resultat, (0, 0.0625, 0.25, 0.5625, 1))))(flyttet_profil(5, 0, 2)), "Ved t = 0 er u lik x**2 i punktene fra np.linspace(0, 1, n). `flyttet_profil(5, 0, 2)` skal gi 5 tall, [0, 0.0625, 0.25, 0.5625, 1]."
assert (lambda resultat: isinstance(resultat, (list, tuple, __import__("numpy").ndarray)) and len(resultat) == 3 and all(isinstance(x, __import__("numbers").Real) and not isinstance(x, bool) and abs(x - y) < 1e-8 for x, y in zip(resultat, (4, 6.25, 9))))(flyttet_profil(3, 1, -2)), "`flyttet_profil(3, 1, -2)` skal gi [4, 6.25, 9]. Med negativ a flytter profilen seg mot venstre."
assert (lambda resultat: isinstance(resultat, (list, tuple, __import__("numpy").ndarray)) and len(resultat) == 6 and all(isinstance(x, __import__("numbers").Real) and not isinstance(x, bool) and abs(x - y) < 1e-8 for x, y in zip(resultat, (0.01, 0.01, 0.09, 0.25, 0.49, 0.81))))(flyttet_profil(6, 0.05, 2)), "`flyttet_profil(6, 0.05, 2)` skal gi 6 tall, [0.01, 0.01, 0.09, 0.25, 0.49, 0.81]."

## RIGHT ##
def flyttet_profil(n, t, a):
    import numpy as np
    x = np.linspace(0, 1, n)
    u = (x - a*t)**2
    return u

## WRONG ##
def flyttet_profil(n, t, a):
    import numpy as np
    x = np.linspace(0, 1, n)
    u = (x + a*t)**2
    return u
```
#### 3. Signalet kommer inn fra venstre

I fane 3.2 kommer et signal inn ved venstre ende. Her er $a>0$. Ved start er $u=0$ for $0<x\le 1$, og ved $x=0$ kommer signalet $1+t$ inn. Når $x\le at$, har signalet i $x$ kommet inn fra randen. Det forlot randen ved tiden $t-x/a$, og da var randverdien $1+(t-x/a)$. Når $x>at$, kommer signalet fra startprofilen, og der er $u=0$. Formelen i fane 3.2 gir derfor

$$
u(x,t)=
\begin{cases}
1+t-x/a & x\le at,\\
0 & x>at.
\end{cases}
$$

Fullfør `innstromning(x, t, a)` som returnerer $u$ i alle punktene i NumPy-arrayen `x`, som en liste eller en NumPy-array med like mange tall som `x`. Start med en tom liste `u = []`. Gå gjennom punktene i `x` med en `for`-løkke, og velg formel med `if` og `else`. Med `u.append(verdi)` legger du tallet `verdi` bakerst i listen `u`. Du trenger ikke å importere NumPy i funksjonen. For eksempel er $at=0{,}4$ når $t=0{,}2$ og $a=2$. Punktene fra `np.linspace(0, 1, 5)` er 0; 0,25; 0,5; 0,75 og 1. Bare 0 og 0,25 ligger til venstre for 0,4. De får $1{,}2-x/2$, altså 1,2 og 1,075. Derfor skal `innstromning(np.linspace(0, 1, 5), 0.2, 2)` gi `[1.2, 1.075, 0, 0, 0]`.

```{.py-exercise}
#| label: pde-transport-inflow-values
#| caption: Signalet kommer inn fra venstre
#| task: I fane 3.2 kommer et signal inn ved venstre ende. Her er a > 0. Ved start er u = 0 for 0 < x ≤ 1, og ved x = 0 kommer signalet 1 + t inn. Når x ≤ a*t, har signalet i x kommet inn fra randen. Det forlot randen ved tiden t - x/a, og da var randverdien 1 + (t - x/a). Når x > a*t, kommer signalet fra startprofilen, og der er u = 0. Formelen i fane 3.2 gir derfor u(x,t) = 1 + t - x/a når x ≤ a*t, og u(x,t) = 0 når x > a*t. Fullfør innstromning(x, t, a) som returnerer u i alle punktene i NumPy-arrayen x, som en liste eller en NumPy-array med like mange tall som x. Start med en tom liste u = []. Gå gjennom punktene i x med en for-løkke, og velg formel med if og else. Med u.append(verdi) legger du tallet verdi bakerst i listen u. Du trenger ikke å importere NumPy i funksjonen. For eksempel er a*t = 0,4 når t = 0,2 og a = 2. Punktene fra np.linspace(0, 1, 5) er 0; 0,25; 0,5; 0,75 og 1. Bare 0 og 0,25 ligger til venstre for 0,4. De får 1,2 - x/2, altså 1,2 og 1,075. Derfor skal innstromning(np.linspace(0, 1, 5), 0.2, 2) gi [1.2, 1.075, 0, 0, 0].
def innstromning(x, t, a):
    # Lag en tom liste.
    # Gå gjennom punktene i x og legg til verdien av u i hvert punkt.
    # Returner listen.
    pass

## TESTS ##
assert (lambda resultat: isinstance(resultat, (list, tuple, __import__("numpy").ndarray)) and len(resultat) == 5 and all(isinstance(x, __import__("numbers").Real) and not isinstance(x, bool) and abs(x - y) < 1e-8 for x, y in zip(resultat, (1.2, 1.075, 0, 0, 0))))(innstromning(__import__("numpy").linspace(0, 1, 5), 0.2, 2)), "Signalet i x forlot randen ved tiden t - x/a. Bruk 1 + t - x/a når x <= a*t og 0 ellers. `innstromning(np.linspace(0, 1, 5), 0.2, 2)` skal gi [1.2, 1.075, 0, 0, 0]."
assert (lambda resultat: isinstance(resultat, (list, tuple, __import__("numpy").ndarray)) and len(resultat) == 3 and all(isinstance(x, __import__("numbers").Real) and not isinstance(x, bool) and abs(x - y) < 1e-8 for x, y in zip(resultat, (1, 0, 0))))(innstromning(__import__("numpy").linspace(0, 1, 3), 0, 1)), "Ved t = 0 har bare punktet x = 0 fått randverdien. Punktet på linjen x = a*t bruker den første formelen. `innstromning(np.linspace(0, 1, 3), 0, 1)` skal gi [1, 0, 0]."
assert (lambda resultat: isinstance(resultat, (list, tuple, __import__("numpy").ndarray)) and len(resultat) == 5 and all(isinstance(x, __import__("numbers").Real) and not isinstance(x, bool) and abs(x - y) < 1e-8 for x, y in zip(resultat, (2.2, 1.7, 1.2, 0, 0))))(innstromning(__import__("numpy").linspace(0, 1, 5), 1.2, 0.5)), "`innstromning(np.linspace(0, 1, 5), 1.2, 0.5)` skal gi [2.2, 1.7, 1.2, 0, 0]. Signalet bruker tiden x/a fra randen til x."
assert (lambda resultat: isinstance(resultat, (list, tuple, __import__("numpy").ndarray)) and len(resultat) == 3 and all(isinstance(x, __import__("numbers").Real) and not isinstance(x, bool) and abs(x - y) < 1e-8 for x, y in zip(resultat, (4, 3, 2))))(innstromning(__import__("numpy").linspace(0, 1, 3), 3, 0.5)), "Når a*t > 1, har signalet fra randen nådd hele intervallet. `innstromning(np.linspace(0, 1, 3), 3, 0.5)` skal gi [4, 3, 2]."

## RIGHT ##
def innstromning(x, t, a):
    u = []
    for xj in x:
        if xj <= a*t:
            u.append(1 + t - xj/a)
        else:
            u.append(0)
    return u

## WRONG ##
def innstromning(x, t, a):
    u = []
    for xj in x:
        if xj <= a*t:
            u.append(1 + t)
        else:
            u.append(0)
    return u
```
**Oppgave 4–5 · Endre startkoden**

#### 4. Ett steg med Lax–Friedrichs

Funksjonen `laxfrid` i fane 3.3 tar ett tidssteg med Lax–Friedrichs. I hvert indre punkt $j$ er den nye verdien

$$
\frac{1}{2}(u_{j+1}+u_{j-1})-\frac{r}{2}(u_{j+1}-u_{j-1}),
$$

der $r=ak/h$ med tidssteget $k$ og romsteget $h$ fra fane 3.3. Her er $-1\le r\le 1$. I koden er $u_{j+1}$ lik `u[j+1]` og $u_{j-1}$ lik `u[j-1]`. Startkoden går gjennom de indre punktene, men regner bare ut gjennomsnittet av de to naboene. Da flyter signalet utover, men det flytter seg ikke. Legg til transportleddet $-\frac{r}{2}(u_{j+1}-u_{j-1})$ i linjen inne i løkken. Endepunktene skal beholde verdiene sine i denne oppgaven. Funksjonen returnerer en NumPy-array med like mange tall som `u`. For eksempel gir `lf_steg(np.array([0, 0, 4, 0, 0]), 0.5)` nå `[0, 2, 0, 2, 0]`, men svaret skal være `[0, 1, 0, 3, 0]`. Med $r>0$ går mer av toppen mot høyre.

```{.py-exercise}
#| label: pde-transport-lax-friedrichs-loop
#| caption: Ett steg med Lax–Friedrichs
#| task: Funksjonen laxfrid i fane 3.3 tar ett tidssteg med Lax–Friedrichs. I hvert indre punkt j er den nye verdien (u[j+1] + u[j-1])/2 - r*(u[j+1] - u[j-1])/2, der r = a*k/h med tidssteget k og romsteget h fra fane 3.3. Her er -1 ≤ r ≤ 1. Startkoden går gjennom de indre punktene, men regner bare ut gjennomsnittet av de to naboene. Da flyter signalet utover, men det flytter seg ikke. Legg til transportleddet -r*(u[j+1] - u[j-1])/2 i linjen inne i løkken. Endepunktene skal beholde verdiene sine i denne oppgaven. Funksjonen returnerer en NumPy-array med like mange tall som u. For eksempel gir lf_steg(np.array([0, 0, 4, 0, 0]), 0.5) nå [0, 2, 0, 2, 0], men svaret skal være [0, 1, 0, 3, 0]. Med r > 0 går mer av toppen mot høyre.
def lf_steg(u, r):
    import numpy as np
    ny = np.zeros(len(u))
    # Endepunktene beholder verdiene sine.
    ny[0] = u[0]
    ny[-1] = u[-1]
    # Indre punkter j = 1, ..., len(u) - 2
    for j in range(1, len(u) - 1):
        ny[j] = (u[j+1] + u[j-1])/2
    return ny

## TESTS ##
assert (lambda resultat: isinstance(resultat, (list, tuple, __import__("numpy").ndarray)) and len(resultat) == 5 and all(isinstance(x, __import__("numbers").Real) and not isinstance(x, bool) and abs(x - y) < 1e-8 for x, y in zip(resultat, (0, 1, 0, 3, 0))))(lf_steg(__import__("numpy").array([0, 0, 4, 0, 0], dtype=float), 0.5)), "Gjennomsnittet alene flytter ikke signalet. Trekk fra transportleddet r*(u[j+1] - u[j-1])/2 i hvert indre punkt. `lf_steg(np.array([0, 0, 4, 0, 0]), 0.5)` skal gi [0, 1, 0, 3, 0]."
assert (lambda resultat: isinstance(resultat, (list, tuple, __import__("numpy").ndarray)) and len(resultat) == 5 and all(isinstance(x, __import__("numbers").Real) and not isinstance(x, bool) and abs(x - y) < 1e-8 for x, y in zip(resultat, (1, 1, 2, 3, 5))))(lf_steg(__import__("numpy").array([1, 2, 3, 4, 5], dtype=float), 1)), "Med r = 1 skal hvert indre punkt få verdien til venstre nabo. `lf_steg(np.array([1, 2, 3, 4, 5]), 1)` skal gi [1, 1, 2, 3, 5]."
assert (lambda resultat: isinstance(resultat, (list, tuple, __import__("numpy").ndarray)) and len(resultat) == 5 and all(isinstance(x, __import__("numbers").Real) and not isinstance(x, bool) and abs(x - y) < 1e-8 for x, y in zip(resultat, (0, 3, 0, 1, 0))))(lf_steg(__import__("numpy").array([0, 0, 4, 0, 0], dtype=float), -0.5)), "Med negativ r går signalet mot venstre. `lf_steg(np.array([0, 0, 4, 0, 0]), -0.5)` skal gi [0, 3, 0, 1, 0]."
assert (lambda resultat: isinstance(resultat, (list, tuple, __import__("numpy").ndarray)) and len(resultat) == 4 and all(isinstance(x, __import__("numbers").Real) and not isinstance(x, bool) and abs(x - y) < 1e-8 for x, y in zip(resultat, (2, 1.5, 6, 7))))(lf_steg(__import__("numpy").array([2, 5, 1, 7], dtype=float), 0)) and (lambda resultat: isinstance(resultat, (list, tuple, __import__("numpy").ndarray)) and len(resultat) == 5 and all(isinstance(x, __import__("numbers").Real) and not isinstance(x, bool) and abs(x - y) < 1e-8 for x, y in zip(resultat, (3, 3, 1, 3, 3))))(lf_steg(__import__("numpy").array([3, 1, 3, 1, 3], dtype=float), 0.8)), "Når r = 0 eller de to naboene er like, er transportleddet 0. Endepunktene skal være uendret. `lf_steg(np.array([2, 5, 1, 7]), 0)` skal gi [2, 1.5, 6, 7]."

## RIGHT ##
def lf_steg(u, r):
    import numpy as np
    ny = np.zeros(len(u))
    # Endepunktene beholder verdiene sine.
    ny[0] = u[0]
    ny[-1] = u[-1]
    # Indre punkter j = 1, ..., len(u) - 2
    for j in range(1, len(u) - 1):
        ny[j] = (u[j+1] + u[j-1])/2 - r*(u[j+1] - u[j-1])/2
    return ny

## WRONG ##
def lf_steg(u, r):
    import numpy as np
    ny = np.zeros(len(u))
    # Endepunktene beholder verdiene sine.
    ny[0] = u[0]
    ny[-1] = u[-1]
    # Indre punkter j = 1, ..., len(u) - 2
    for j in range(1, len(u) - 1):
        ny[j] = (u[j+1] + u[j-1])/2 + r*(u[j+1] - u[j-1])/2
    return ny
```
#### 5. Signalet går ut til høyre

Programmet følger et signal gjennom intervallet $[0,1]$ med Lax–Friedrichs, som i fane 3.3. Det bruker 11 punkter, og ved start er $u=0$ i alle. Hastigheten er positiv. Signalet med verdien 1 kommer derfor inn ved venstre ende og går ut ved høyre ende. Funksjonen tar `steg` tidssteg og returnerer `u` som en NumPy-array med 11 tall. Her er `steg` et heltall, og tallet $r=ak/h$ fra fane 3.3 oppfyller $0<r\le 1$. Linjen med `ny[1:-1]` gjør det samme som løkken i oppgave 4, for alle indre punkter på én gang.

Nå setter koden `ny[-1] = 0` i hvert steg. Men ved høyre ende går signalet ut, så der kjenner vi ikke verdien. Den påtvungne nullen gir et kunstig fall helt til høyre. Bytt ut denne linjen med bakoverdifferansen fra `laxfrid` i fane 3.3. Den nye siste verdien er den gamle siste verdien minus $r$ ganger forskjellen mellom den siste og den nest siste verdien. Bruk verdiene fra forrige steg, altså `u[-1]` og `u[-2]`. Med $r=1$ flytter hvert steg signalet ett punkt mot høyre. Etter 11 steg skal derfor alle verdiene være 1. Nå gir `lf_utstromning(11, 1)` 0 i siste punkt, men svaret skal være 11 enere.

```{.py-exercise}
#| label: pde-transport-outflow-boundary
#| caption: Signalet går ut til høyre
#| task: Programmet følger et signal gjennom intervallet [0, 1] med Lax–Friedrichs, som i fane 3.3. Det bruker 11 punkter, og ved start er u = 0 i alle. Hastigheten er positiv. Signalet med verdien 1 kommer derfor inn ved venstre ende og går ut ved høyre ende. Funksjonen tar steg tidssteg og returnerer u som en NumPy-array med 11 tall. Her er steg et heltall, og tallet r = a*k/h fra fane 3.3 oppfyller 0 < r ≤ 1. Linjen med ny[1:-1] gjør det samme som løkken i oppgave 4, for alle indre punkter på én gang. Nå setter koden ny[-1] = 0 i hvert steg. Men ved høyre ende går signalet ut, så der kjenner vi ikke verdien. Den påtvungne nullen gir et kunstig fall helt til høyre. Bytt ut denne linjen med bakoverdifferansen fra laxfrid i fane 3.3. Den nye siste verdien er den gamle siste verdien minus r ganger forskjellen mellom den siste og den nest siste verdien. Bruk verdiene fra forrige steg, altså u[-1] og u[-2]. Med r = 1 flytter hvert steg signalet ett punkt mot høyre. Etter 11 steg skal derfor alle verdiene være 1. Nå gir lf_utstromning(11, 1) 0 i siste punkt, men svaret skal være 11 enere.
def lf_utstromning(steg, r):
    import numpy as np
    u = np.zeros(11)          # u = 0 i alle punktene ved start
    for i in range(steg):
        ny = np.zeros(11)
        # Indre punkter: u[2:] er høyre naboer og u[:-2] venstre naboer.
        ny[1:-1] = (u[2:] + u[:-2])/2 - r*(u[2:] - u[:-2])/2
        ny[0] = 1             # signalet 1 kommer inn fra venstre
        ny[-1] = 0            # høyre ende
        u = ny
    return u

## TESTS ##
assert (lambda resultat: isinstance(resultat, (list, tuple, __import__("numpy").ndarray)) and len(resultat) == 11 and all(isinstance(x, __import__("numbers").Real) and not isinstance(x, bool) and abs(x - y) < 1e-8 for x, y in zip(resultat, (1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1))))(lf_utstromning(11, 1)), "Ved høyre ende går signalet ut. Der skal du ikke sette en fast verdi, men bruke bakoverdifferansen med u[-1] og u[-2] fra forrige steg. `lf_utstromning(11, 1)` skal gi 11 enere."
assert (lambda resultat: isinstance(resultat, (list, tuple, __import__("numpy").ndarray)) and len(resultat) == 11 and all(isinstance(x, __import__("numbers").Real) and not isinstance(x, bool) and abs(x - y) < 1e-8 for x, y in zip(resultat, (1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0))))(lf_utstromning(10, 1)) and (lambda resultat: isinstance(resultat, (list, tuple, __import__("numpy").ndarray)) and len(resultat) == 11 and all(isinstance(x, __import__("numbers").Real) and not isinstance(x, bool) and abs(x - y) < 1e-8 for x, y in zip(resultat, (1, 0.890625, 0.5625, 0.421875, 0, 0, 0, 0, 0, 0, 0))))(lf_utstromning(4, 0.5)), "Før signalet når høyre ende, skal siste verdi være 0. Bruk verdiene fra forrige steg, ikke de nye i ny. `lf_utstromning(10, 1)` skal gi ti enere og en null."
assert (lambda resultat: isinstance(resultat, (list, tuple, __import__("numpy").ndarray)) and len(resultat) == 11 and all(isinstance(x, __import__("numbers").Real) and not isinstance(x, bool) and abs(x - y) < 1e-8 for x, y in zip(resultat, (1, 0.9997065571, 0.9988307598, 0.9976335678, 0.9941045488, 0.990495655, 0.9802251185, 0.9712716349, 0.9484099068, 0.92925096, 0.8952991842))))(lf_utstromning(30, 0.5)), "Med r = 0,5 har signalet nådd høyre ende etter 30 steg, så siste verdi skal ikke være 0. `lf_utstromning(30, 0.5)` skal gi ca. 0.9293 og 0.8953 i de to siste punktene."
assert (lambda resultat: isinstance(resultat, (list, tuple, __import__("numpy").ndarray)) and len(resultat) == 11 and all(isinstance(x, __import__("numbers").Real) and not isinstance(x, bool) and abs(x - y) < 1e-8 for x, y in zip(resultat, (1, 0.9999735264, 0.9999199345, 0.9994376077, 0.9989747454, 0.9948089842, 0.9922159714, 0.9689408432, 0.9587227952, 0.8735789638, 0.8317143058))))(lf_utstromning(15, 0.8)), "`lf_utstromning(15, 0.8)` skal gi ca. 0.8736 og 0.8317 i de to siste punktene."

## RIGHT ##
def lf_utstromning(steg, r):
    import numpy as np
    u = np.zeros(11)          # u = 0 i alle punktene ved start
    for i in range(steg):
        ny = np.zeros(11)
        # Indre punkter: u[2:] er høyre naboer og u[:-2] venstre naboer.
        ny[1:-1] = (u[2:] + u[:-2])/2 - r*(u[2:] - u[:-2])/2
        ny[0] = 1             # signalet 1 kommer inn fra venstre
        ny[-1] = u[-1] - r*(u[-1] - u[-2])    # høyre ende
        u = ny
    return u

## WRONG ##
def lf_utstromning(steg, r):
    import numpy as np
    u = np.zeros(11)          # u = 0 i alle punktene ved start
    for i in range(steg):
        ny = np.zeros(11)
        # Indre punkter: u[2:] er høyre naboer og u[:-2] venstre naboer.
        ny[1:-1] = (u[2:] + u[:-2])/2 - r*(u[2:] - u[:-2])/2
        ny[0] = 1             # signalet 1 kommer inn fra venstre
        ny[-1] = 1            # høyre ende
        u = ny
    return u
```
### 6. Feilsøking – signalet kommer fra feil side {#debugging}

**Startkoden inneholder én feil.** Bruk **Kjør** for å undersøke hva som skjer. Du kan endre og kjøre koden så mange ganger du vil.

Vi løser $u_t+a u_x=0$ for $0<x<1$ med $a=-1$. Ved start er $u=0$ overalt. Fra tiden $t=0$ sender vi inn signalet $u=t$ fra den siden der signalet kommer inn i intervallet.

Se på endene `ny[0]` og `ny[-1]` før du kjører koden. Hvilken av dem skal ha verdien $0{,}01$ etter første steg når $a=-1$?

Kjør koden og undersøk hvilken ende som får en ny verdi. Rett plasseringen av randverdien. Etter 60 steg skal signalet ha nådd midtpunktet, der verdien skal være 0,1. Venstre ende skal fortsatt være 0, fordi signalet ikke har nådd $x=0$ ennå. Behold tidssteget og formelen for de indre punktene.

```{.pyodide-python}
#| label: pde-transport-debug
#| task: Undersøk hvilken rand som skal gi verdien til signalet som kommer inn. Bruk oppgaveteksten og elevens nåværende kode. Gi et hint uten å skrive rettingen. Hvis feilen allerede er rettet, bekreft det og foreslå en kontroll.
#| feedback-policy: basic-python
# Feilsøking 3. Startkoden har én feil.
def signal_midt(steg):
    import numpy as np

    x = np.linspace(0, 1, 101)
    dx = x[1] - x[0]
    dt, a = dx, -1
    r = a * dt / dx
    u = np.zeros_like(x)
    for n in range(1, steg + 1):
        ny = np.empty_like(u)
        ny[1:-1] = (u[2:] + u[:-2])/2 - r*(u[2:] - u[:-2])/2
        ny[0] = u[1]
        ny[-1] = 0
        ny[0] = n * dt
        u = ny
    print("Venstre og høyre ende:", u[0], u[-1])
    return u[50]

print("Midtpunktet:", signal_midt(60))
```
