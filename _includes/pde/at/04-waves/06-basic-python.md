### Fluks og bevaringslover

De fem første oppgavene er uavhengige av hverandre. Bruk `return` for å gi svaret tilbake. **Sjekk** tester svaret ditt med flere verdier. I [oppgave 6](#debugging) skal du finne og rette en feil i et program.

**Oppgave 1–3 · Fyll ut funksjonen**

Behold linjen som begynner med `def`. Bytt ut `pass` med din egen kode. Behold innrykket på fire mellomrom.

#### 1. Fluks for Burgers ligning

Lax–Friedrichs-metoden i fane 4.2 bruker fluksen $f(u)$ i hvert punkt på rutenettet. I Burgers ligning er fluksen $f(u)=u^2/2$, som i `flux_burgers` i fane 4.2. Fullfør `fluks(u)` slik at den returnerer $u^2/2$. Bruk `**` for kvadratet. Da virker funksjonen både når `u` er et tall og når `u` er en NumPy-array, og den gir et tall eller en array tilbake. For eksempel skal `fluks(-2)` gi 2, og `fluks(np.array([-1.0, 0.0, 2.0]))` skal gi en array med verdiene 0,5, 0 og 2.

```{.py-exercise}
#| label: pde-waves-flux-function
#| caption: Fluks for Burgers ligning
#| task: "Lax–Friedrichs-metoden i fane 4.2 bruker fluksen f(u) i hvert punkt på rutenettet. I Burgers ligning er fluksen f(u) = u^2/2, som i flux_burgers i fane 4.2. Fullfør fluks(u) slik at den returnerer u^2/2. Bruk ** for kvadratet. Da virker funksjonen både når u er et tall og når u er en NumPy-array, og den gir et tall eller en array tilbake. For eksempel skal fluks(-2) gi 2, og fluks(np.array([-1.0, 0.0, 2.0])) skal gi en array med verdiene 0,5, 0 og 2."
def fluks(u):
    # Returner halvparten av u i andre.
    pass

## TESTS ##
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (2)) < 1e-8)(fluks(-2)), "Fluksen er halvparten av kvadratet: `fluks(-2)` skal gi (-2)**2/2 = 2."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (4.5)) < 1e-8)(fluks(3)), "`fluks(3)` skal gi 4.5. Del kvadratet på 2."
assert all(isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - fasit) < 1e-8 for resultat, fasit in ((fluks(0.5), 0.125), (fluks(0), 0))), "`fluks(0.5)` skal gi 0.125, og `fluks(0)` skal gi 0."
assert (lambda resultat, fasit: (isinstance(resultat, (list, tuple)) or (isinstance(resultat, __import__("numpy").ndarray) and resultat.ndim == 1)) and len(resultat) == len(fasit) and all(isinstance(e, __import__("numbers").Real) and not isinstance(e, bool) and abs(e - f) < 1e-8 for e, f in zip(resultat, fasit)))(fluks(__import__("numpy").array([-1.0, 0.0, 2.0])), [0.5, 0, 2]), "`fluks(np.array([-1.0, 0.0, 2.0]))` skal gi en array med verdiene 0.5, 0 og 2. Bruk `**`, så virker koden for hele arrayen."

## RIGHT ##
def fluks(u):
    return u**2/2

## WRONG ##
def fluks(u):
    return u**2
```
#### 2. Mengden steg for steg

I fane 4.1 så vi at fluksen inn minus fluksen ut gir endringen i mengde per tidsenhet. Fullfør `mengde(M0, inn, ut, dt)` som regner ut mengden etter hvert tidssteg. `M0` er mengden ved start. `inn` og `ut` er like lange lister med fluksen inn og fluksen ut i hvert tidssteg, målt i enheter per sekund. `dt` er lengden av ett tidssteg i sekunder. I steg nummer `k` er den nye mengden lik forrige mengde pluss `(inn[k] - ut[k])*dt`. Returner en liste med startmengden først og deretter mengden etter hvert steg. Listen får altså ett tall mer enn `inn`. Bruk en `for`-løkke over `range(len(inn))` og `append`. For eksempel skal `mengde(10, [3, 3], [1, 2], 2)` gi `[10, 14, 16]`, fordi 10 + (3 - 1)·2 = 14 og 14 + (3 - 2)·2 = 16.

```{.py-exercise}
#| label: pde-waves-amount-balance
#| caption: Mengden steg for steg
#| task: "I fane 4.1 så vi at fluksen inn minus fluksen ut gir endringen i mengde per tidsenhet. Fullfør mengde(M0, inn, ut, dt) som regner ut mengden etter hvert tidssteg. M0 er mengden ved start. inn og ut er like lange lister med fluksen inn og fluksen ut i hvert tidssteg, målt i enheter per sekund. dt er lengden av ett tidssteg i sekunder. I steg nummer k er den nye mengden lik forrige mengde pluss (inn[k] - ut[k])*dt. Returner en liste med startmengden først og deretter mengden etter hvert steg. Listen får altså ett tall mer enn inn. Bruk en for-løkke over range(len(inn)) og append. For eksempel skal mengde(10, [3, 3], [1, 2], 2) gi [10, 14, 16], fordi 10 + (3 - 1)·2 = 14 og 14 + (3 - 2)·2 = 16."
def mengde(M0, inn, ut, dt):
    # Lag en liste som bare inneholder startmengden.
    # Gå gjennom stegene k og legg den nye mengden til i listen.
    # Returner listen.
    pass

## TESTS ##
assert (lambda resultat, fasit: (isinstance(resultat, (list, tuple)) or (isinstance(resultat, __import__("numpy").ndarray) and resultat.ndim == 1)) and len(resultat) == len(fasit) and all(isinstance(e, __import__("numbers").Real) and not isinstance(e, bool) and abs(e - f) < 1e-8 for e, f in zip(resultat, fasit)))(mengde(10, [3, 3], [1, 2], 2), [10, 14, 16]), "Hver ny mengde er forrige mengde pluss (inn[k] - ut[k])*dt. `mengde(10, [3, 3], [1, 2], 2)` skal gi [10, 14, 16]."
assert (lambda resultat, fasit: (isinstance(resultat, (list, tuple)) or (isinstance(resultat, __import__("numpy").ndarray) and resultat.ndim == 1)) and len(resultat) == len(fasit) and all(isinstance(e, __import__("numbers").Real) and not isinstance(e, bool) and abs(e - f) < 1e-8 for e, f in zip(resultat, fasit)))(mengde(0, [1, 1, 1, 1], [0, 0, 0, 0], 0.5), [0, 0.5, 1, 1.5, 2]), "Med fire tidssteg skal listen ha fem tall, og det første tallet er M0. `mengde(0, [1, 1, 1, 1], [0, 0, 0, 0], 0.5)` skal gi [0, 0.5, 1, 1.5, 2]."
assert (lambda resultat, fasit: (isinstance(resultat, (list, tuple)) or (isinstance(resultat, __import__("numpy").ndarray) and resultat.ndim == 1)) and len(resultat) == len(fasit) and all(isinstance(e, __import__("numbers").Real) and not isinstance(e, bool) and abs(e - f) < 1e-8 for e, f in zip(resultat, fasit)))(mengde(5, [1, 0], [4, 2], 0.5), [5, 3.5, 2.5]), "Mengden minker når mer strømmer ut enn inn. `mengde(5, [1, 0], [4, 2], 0.5)` skal gi [5, 3.5, 2.5]."
assert (lambda resultat, fasit: (isinstance(resultat, (list, tuple)) or (isinstance(resultat, __import__("numpy").ndarray) and resultat.ndim == 1)) and len(resultat) == len(fasit) and all(isinstance(e, __import__("numbers").Real) and not isinstance(e, bool) and abs(e - f) < 1e-8 for e, f in zip(resultat, fasit)))(mengde(2, [1, 2, 0], [1, 1, 3], 1), [2, 2, 3, 0]), "Når fluksen inn og ut er like, endrer ikke mengden seg. `mengde(2, [1, 2, 0], [1, 1, 3], 1)` skal gi [2, 2, 3, 0]."

## RIGHT ##
def mengde(M0, inn, ut, dt):
    M = M0
    liste = [M]
    for k in range(len(inn)):
        M = M + (inn[k] - ut[k])*dt
        liste.append(M)
    return liste

## WRONG ##
def mengde(M0, inn, ut, dt):
    M = M0
    liste = [M]
    for k in range(len(inn)):
        M = M + (ut[k] - inn[k])*dt
        liste.append(M)
    return liste
```
#### 3. Startprofil med sprang på et rutenett

I fane 4.4 og 4.5 er startprofilen for Burgers ligning et sprang ved $x=0$, med verdien `v` til venstre og verdien `h` til høyre. Fullfør `startprofil(v, h, n)` som lager rutenettet og startverdiene for et slikt forsøk på intervallet $[-1,1]$. Skriv `import numpy as np` som første linje i funksjonen. Lag `x` med `np.linspace(-1, 1, n)`, der `n` er et helt tall, minst 2. Lag så `u` med `np.where`, slik `u0` lages i fane 4.4. `u` skal være `v` der $x<0$ og `h` der $x\ge 0$. Ved $x=0$ bruker vi altså `h`, som i fane 4.3. Returner paret `(x, u)` med to NumPy-arrayer. For eksempel skal `startprofil(0, -1, 5)` gi `x` lik `[-1, -0.5, 0, 0.5, 1]` og `u` lik `[0, 0, -1, -1, -1]`.

```{.py-exercise}
#| label: pde-waves-jump-profile
#| caption: Startprofil med sprang på et rutenett
#| task: "I fane 4.4 og 4.5 er startprofilen for Burgers ligning et sprang ved x = 0, med verdien v til venstre og verdien h til høyre. Fullfør startprofil(v, h, n) som lager rutenettet og startverdiene for et slikt forsøk på intervallet [-1, 1]. Skriv import numpy as np som første linje i funksjonen. Lag x med np.linspace(-1, 1, n), der n er et helt tall, minst 2. Lag så u med np.where, slik u0 lages i fane 4.4. u skal være v der x < 0 og h der x >= 0. Ved x = 0 bruker vi altså h, som i fane 4.3. Returner paret (x, u) med to NumPy-arrayer. For eksempel skal startprofil(0, -1, 5) gi x lik [-1, -0.5, 0, 0.5, 1] og u lik [0, 0, -1, -1, -1]."
def startprofil(v, h, n):
    # Importer NumPy og lag rutenettet x med n punkter fra -1 til 1.
    # Lag u: v der x er negativ, ellers h.
    # Returner paret (x, u).
    pass

## TESTS ##
assert (lambda par, sjekk: isinstance(par, (tuple, list)) and len(par) == 2 and sjekk(par[0], [-1, -0.5, 0, 0.5, 1]) and sjekk(par[1], [0, 0, -1, -1, -1]))(startprofil(0, -1, 5), (lambda resultat, fasit: (isinstance(resultat, (list, tuple)) or (isinstance(resultat, __import__("numpy").ndarray) and resultat.ndim == 1)) and len(resultat) == len(fasit) and all(isinstance(e, __import__("numbers").Real) and not isinstance(e, bool) and abs(e - f) < 1e-8 for e, f in zip(resultat, fasit)))), "`startprofil(0, -1, 5)` skal gi paret (x, u) med x = [-1, -0.5, 0, 0.5, 1] og u = [0, 0, -1, -1, -1]. Bruk v der x < 0 og h der x >= 0."
assert (lambda par, sjekk: isinstance(par, (tuple, list)) and len(par) == 2 and sjekk(par[0], list(__import__("numpy").linspace(-1, 1, 8))) and sjekk(par[1], [2, 2, 2, 2, 1, 1, 1, 1]))(startprofil(2, 1, 8), (lambda resultat, fasit: (isinstance(resultat, (list, tuple)) or (isinstance(resultat, __import__("numpy").ndarray) and resultat.ndim == 1)) and len(resultat) == len(fasit) and all(isinstance(e, __import__("numbers").Real) and not isinstance(e, bool) and abs(e - f) < 1e-8 for e, f in zip(resultat, fasit)))), "`startprofil(2, 1, 8)` skal gi 8 jevnt fordelte punkter fra -1 til 1 i x og u = [2, 2, 2, 2, 1, 1, 1, 1]."
assert (lambda par, sjekk: isinstance(par, (tuple, list)) and len(par) == 2 and sjekk(par[0], [-1, 0, 1]) and sjekk(par[1], [-1, 0, 0]))(startprofil(-1, 0, 3), (lambda resultat, fasit: (isinstance(resultat, (list, tuple)) or (isinstance(resultat, __import__("numpy").ndarray) and resultat.ndim == 1)) and len(resultat) == len(fasit) and all(isinstance(e, __import__("numbers").Real) and not isinstance(e, bool) and abs(e - f) < 1e-8 for e, f in zip(resultat, fasit)))), "Ved x = 0 skal du bruke h. `startprofil(-1, 0, 3)` skal gi x = [-1, 0, 1] og u = [-1, 0, 0]."
assert (lambda par, sjekk: isinstance(par, (tuple, list)) and len(par) == 2 and sjekk(par[0], [-1, -0.75, -0.5, -0.25, 0, 0.25, 0.5, 0.75, 1]) and sjekk(par[1], [1, 1, 1, 1, 3, 3, 3, 3, 3]))(startprofil(1, 3, 9), (lambda resultat, fasit: (isinstance(resultat, (list, tuple)) or (isinstance(resultat, __import__("numpy").ndarray) and resultat.ndim == 1)) and len(resultat) == len(fasit) and all(isinstance(e, __import__("numbers").Real) and not isinstance(e, bool) and abs(e - f) < 1e-8 for e, f in zip(resultat, fasit)))), "`startprofil(1, 3, 9)` skal gi u = [1, 1, 1, 1, 3, 3, 3, 3, 3], med verdien h også ved x = 0."

## RIGHT ##
def startprofil(v, h, n):
    import numpy as np
    x = np.linspace(-1, 1, n)
    u = np.where(x < 0, v, h)
    return x, u

## WRONG ##
def startprofil(v, h, n):
    import numpy as np
    x = np.linspace(-1, 1, n)
    u = np.where(x <= 0, v, h)
    return x, u
```
**Oppgave 4–5 · Endre startkoden**

#### 4. Sjokk eller fortynningsbølge

Funksjonen `eksakt(x, t, v, h)` skal gi den eksakte løsningen av Burgers ligning ved tiden $t>0$, slik fane 4.4 og 4.5 beskriver den. Startprofilen er `v` for $x<0$ og `h` for $x\ge 0$. `x` er en NumPy-array med posisjoner, og funksjonen returnerer en NumPy-array med like mange verdier.

Nå behandler koden alle tilfeller som et sjokk som går med farten $s=(v+h)/2$. Det stemmer bare når $v>h$, som i fane 4.4. Når $v<h$, går karakteristikkene fra hverandre, og vi får en fortynningsbølge som i fane 4.5:

- $u=v$ der $x<v\,t$,
- $u=x/t$ der $v\,t\le x\le h\,t$,
- $u=h$ der $x>h\,t$.

Endre koden slik at den bruker sjokket når $v>h$ og fortynningsbølgen ellers. Legg til en `if`-test på `v` og `h`, og gå gjennom alle `j` i begge tilfellene. For eksempel gir `eksakt(np.array([-6.0, -2.0, 0.0, 2.0, 6.0]), 4, -1, 1)` nå `[-1, -1, 1, 1, 1]`. Det skal gi `[-1, -0.5, 0, 0.5, 1]`, fordi viften går fra $x=-4$ til $x=4$ og $u=x/4$ der.

```{.py-exercise}
#| label: pde-waves-exact-riemann
#| caption: Sjokk eller fortynningsbølge
#| task: "Funksjonen eksakt(x, t, v, h) skal gi den eksakte løsningen av Burgers ligning ved tiden t > 0, slik fane 4.4 og 4.5 beskriver den. Startprofilen er v for x < 0 og h for x >= 0. x er en NumPy-array med posisjoner, og funksjonen returnerer en NumPy-array med like mange verdier. Nå behandler koden alle tilfeller som et sjokk som går med farten s = (v + h)/2. Det stemmer bare når v > h, som i fane 4.4. Når v < h, går karakteristikkene fra hverandre, og vi får en fortynningsbølge som i fane 4.5: u = v der x < v*t, u = x/t der v*t <= x <= h*t, og u = h der x > h*t. Endre koden slik at den bruker sjokket når v > h og fortynningsbølgen ellers. Legg til en if-test på v og h, og gå gjennom alle j i begge tilfellene. For eksempel gir eksakt(np.array([-6.0, -2.0, 0.0, 2.0, 6.0]), 4, -1, 1) nå [-1, -1, 1, 1, 1]. Det skal gi [-1, -0.5, 0, 0.5, 1], fordi viften går fra x = -4 til x = 4 og u = x/4 der."
def eksakt(x, t, v, h):
    import numpy as np
    u = np.zeros(len(x))
    # Sjokkfarten fra fane 4.4: s = (f(h) - f(v))/(h - v) = (v + h)/2.
    s = (v + h)/2
    for j in range(len(x)):
        if x[j] < s*t:
            u[j] = v
        else:
            u[j] = h
    return u

## TESTS ##
assert (lambda resultat, fasit: (isinstance(resultat, (list, tuple)) or (isinstance(resultat, __import__("numpy").ndarray) and resultat.ndim == 1)) and len(resultat) == len(fasit) and all(isinstance(e, __import__("numbers").Real) and not isinstance(e, bool) and abs(e - f) < 1e-8 for e, f in zip(resultat, fasit)))(eksakt(__import__("numpy").array([-6.0, -2.0, 0.0, 2.0, 6.0]), 4, -1, 1), [-1, -0.5, 0, 0.5, 1]), "Når v < h, får vi en fortynningsbølge med u = x/t mellom x = v*t og x = h*t. `eksakt(np.array([-6.0, -2.0, 0.0, 2.0, 6.0]), 4, -1, 1)` skal gi [-1, -0.5, 0, 0.5, 1]."
assert all((lambda resultat, fasit: (isinstance(resultat, (list, tuple)) or (isinstance(resultat, __import__("numpy").ndarray) and resultat.ndim == 1)) and len(resultat) == len(fasit) and all(isinstance(e, __import__("numbers").Real) and not isinstance(e, bool) and abs(e - f) < 1e-8 for e, f in zip(resultat, fasit)))(resultat, fasit) for resultat, fasit in ((eksakt(__import__("numpy").array([-2.0, -1.0, -0.6, -0.4, 0.0, 1.0]), 1, 0, -1), [0, 0, 0, -1, -1, -1]), (eksakt(__import__("numpy").array([0.0, 1.9, 2.1, 3.0]), 2, 2, 0), [2, 2, 0, 0]), (eksakt(__import__("numpy").array([-1.0, 1.0]), 1, 2, 2), [2, 2]))), "Når v > h, skal sjokket med farten (v + h)/2 stå uendret, og når v = h, er u lik v overalt. `eksakt(np.array([-0.6, -0.4]), 1, 0, -1)` skal fortsatt gi [0, -1], og `eksakt(np.array([-1.0, 1.0]), 1, 2, 2)` skal gi [2, 2]."
assert (lambda resultat, fasit: (isinstance(resultat, (list, tuple)) or (isinstance(resultat, __import__("numpy").ndarray) and resultat.ndim == 1)) and len(resultat) == len(fasit) and all(isinstance(e, __import__("numbers").Real) and not isinstance(e, bool) and abs(e - f) < 1e-8 for e, f in zip(resultat, fasit)))(eksakt(__import__("numpy").array([-2.0, -1.2, -0.8, 0.0, 1.0]), 1.6, -1, 0), [-1, -0.75, -0.5, 0, 0]), "Fortynningsbølgen fra fane 4.5 ved t = 1,6 går fra x = -1,6 til x = 0. `eksakt(np.array([-2.0, -1.2, -0.8, 0.0, 1.0]), 1.6, -1, 0)` skal gi [-1, -0.75, -0.5, 0, 0]."
assert (lambda resultat, fasit: (isinstance(resultat, (list, tuple)) or (isinstance(resultat, __import__("numpy").ndarray) and resultat.ndim == 1)) and len(resultat) == len(fasit) and all(isinstance(e, __import__("numbers").Real) and not isinstance(e, bool) and abs(e - f) < 1e-8 for e, f in zip(resultat, fasit)))(eksakt(__import__("numpy").array([0.0, 1.0, 2.0, 3.0, 4.0, 5.0]), 2, 0.5, 2), [0.5, 0.5, 1, 1.5, 2, 2]), "Viften går fra x = v*t til x = h*t. `eksakt(np.array([0.0, 1.0, 2.0, 3.0, 4.0, 5.0]), 2, 0.5, 2)` skal gi [0.5, 0.5, 1, 1.5, 2, 2]."

## RIGHT ##
def eksakt(x, t, v, h):
    import numpy as np
    u = np.zeros(len(x))
    # Sjokkfarten fra fane 4.4: s = (f(h) - f(v))/(h - v) = (v + h)/2.
    s = (v + h)/2
    if v > h:
        for j in range(len(x)):
            if x[j] < s*t:
                u[j] = v
            else:
                u[j] = h
    else:
        # Fortynningsbølge mellom x = v*t og x = h*t.
        for j in range(len(x)):
            if x[j] < v*t:
                u[j] = v
            elif x[j] > h*t:
                u[j] = h
            else:
                u[j] = x[j]/t
    return u

## WRONG ##
def eksakt(x, t, v, h):
    import numpy as np
    u = np.zeros(len(x))
    # Sjokkfarten fra fane 4.4: s = (f(h) - f(v))/(h - v) = (v + h)/2.
    s = (v + h)/2
    if v < h:
        for j in range(len(x)):
            if x[j] < s*t:
                u[j] = v
            else:
                u[j] = h
    else:
        # Fortynningsbølge mellom x = v*t og x = h*t.
        for j in range(len(x)):
            if x[j] < v*t:
                u[j] = v
            elif x[j] > h*t:
                u[j] = h
            else:
                u[j] = x[j]/t
    return u
```
#### 5. Tidssteg med Lax–Friedrichs

Funksjonen `burgers(u0, r, steg)` løser Burgers ligning med Lax–Friedrichs-metoden fra fane 4.2. `u0` er startverdiene i rompunktene, `r` er forholdet $k/h$ mellom tidssteg og romsteg, og `steg` er antall tidssteg, minst 1. Endeverdiene `u[0]` og `u[-1]` holdes faste. Vi antar at CFL-betingelsen $r\max|u|\le 1$ holder. I hvert indre punkt `j` er den nye verdien

$$
\frac{u_{j-1}+u_{j+1}}{2}-\frac{r}{2}\big(f(u_{j+1})-f(u_{j-1})\big), \qquad f(u)=\frac{u^2}{2},
$$

der begge naboene er verdier fra **forrige** tidssteg.

Nå skriver løkken den nye verdien rett inn i `u`. Når neste punkt regnes ut, er venstre nabo `u[j-1]` allerede byttet ut med en ny verdi. Endre koden inne i løkken over `n` slik at de nye verdiene skrives inn i en kopi av `u`. Lag kopien med `u.copy()` før løkken over `j`, og la `u` bli kopien når løkken over `j` er ferdig. Returner en NumPy-array med like mange verdier som `u0`. For eksempel gir `burgers([1, 1, 0, 0], 0.5, 1)` nå `[1, 0.625, 0.361328125, 0]`. Det skal gi `[1, 0.625, 0.625, 0]`, fordi punktet med `j = 2` skal bruke de gamle naboene 1 og 0: $(1+0)/2-0{,}25\cdot(0-0{,}5)=0{,}625$.

```{.py-exercise}
#| label: pde-waves-burgers-steps
#| caption: Tidssteg med Lax–Friedrichs
#| task: "Funksjonen burgers(u0, r, steg) løser Burgers ligning med Lax–Friedrichs-metoden fra fane 4.2. u0 er startverdiene i rompunktene, r er forholdet k/h mellom tidssteg og romsteg, og steg er antall tidssteg, minst 1. Endeverdiene u[0] og u[-1] holdes faste. Vi antar at CFL-betingelsen r*max|u| <= 1 holder. I hvert indre punkt j er den nye verdien (u[j-1] + u[j+1])/2 - (r/2)*(f(u[j+1]) - f(u[j-1])) med f(u) = u^2/2, der begge naboene er verdier fra forrige tidssteg. Nå skriver løkken den nye verdien rett inn i u. Når neste punkt regnes ut, er venstre nabo u[j-1] allerede byttet ut med en ny verdi. Endre koden inne i løkken over n slik at de nye verdiene skrives inn i en kopi av u. Lag kopien med u.copy() før løkken over j, og la u bli kopien når løkken over j er ferdig. Returner en NumPy-array med like mange verdier som u0. For eksempel gir burgers([1, 1, 0, 0], 0.5, 1) nå [1, 0.625, 0.361328125, 0]. Det skal gi [1, 0.625, 0.625, 0], fordi punktet med j = 2 skal bruke de gamle naboene 1 og 0: (1 + 0)/2 - 0,25*(0 - 0,5) = 0,625."
def burgers(u0, r, steg):
    import numpy as np
    u = np.array(u0, dtype=float)
    for n in range(steg):
        # Ett tidssteg i de indre punktene. Endepunktene står fast.
        for j in range(1, len(u) - 1):
            u[j] = (u[j-1] + u[j+1])/2 - r/2*(u[j+1]**2/2 - u[j-1]**2/2)
    return u

## TESTS ##
assert (lambda resultat, fasit: (isinstance(resultat, (list, tuple)) or (isinstance(resultat, __import__("numpy").ndarray) and resultat.ndim == 1)) and len(resultat) == len(fasit) and all(isinstance(e, __import__("numbers").Real) and not isinstance(e, bool) and abs(e - f) < 1e-8 for e, f in zip(resultat, fasit)))(burgers([1, 1, 0, 0], 0.5, 1), [1, 0.625, 0.625, 0]), "Begge naboene skal være verdier fra forrige tidssteg. `burgers([1, 1, 0, 0], 0.5, 1)` skal gi [1, 0.625, 0.625, 0]."
assert all((lambda resultat, fasit: (isinstance(resultat, (list, tuple)) or (isinstance(resultat, __import__("numpy").ndarray) and resultat.ndim == 1)) and len(resultat) == len(fasit) and all(isinstance(e, __import__("numbers").Real) and not isinstance(e, bool) and abs(e - f) < 1e-8 for e, f in zip(resultat, fasit)))(resultat, fasit) for resultat, fasit in ((burgers([2, 2, 2, 2, 2], 0.4, 3), [2, 2, 2, 2, 2]), (burgers([0, 0, 0], 1, 1), [0, 0, 0]))), "En konstant profil skal ikke endre seg, og endeverdiene står fast. `burgers([2, 2, 2, 2, 2], 0.4, 3)` skal gi fem verdier lik 2."
assert (lambda resultat, fasit: (isinstance(resultat, (list, tuple)) or (isinstance(resultat, __import__("numpy").ndarray) and resultat.ndim == 1)) and len(resultat) == len(fasit) and all(isinstance(e, __import__("numbers").Real) and not isinstance(e, bool) and abs(e - f) < 1e-8 for e, f in zip(resultat, fasit)))(burgers([1, 1, 1, 0, 0, 0], 0.5, 2), [1, 0.888671875, 0.888671875, 0.361328125, 0.361328125, 0]), "Hvert nytt tidssteg skal starte fra resultatet av forrige steg. `burgers([1, 1, 1, 0, 0, 0], 0.5, 2)` skal gi [1, 0.888671875, 0.888671875, 0.361328125, 0.361328125, 0]."
assert (lambda resultat, fasit: (isinstance(resultat, (list, tuple)) or (isinstance(resultat, __import__("numpy").ndarray) and resultat.ndim == 1)) and len(resultat) == len(fasit) and all(isinstance(e, __import__("numbers").Real) and not isinstance(e, bool) and abs(e - f) < 1e-8 for e, f in zip(resultat, fasit)))(burgers([0, 0, 1, 1, 1], 0.5, 2), [0, 0.169921875, 0.580078125, 0.580078125, 1]), "Fortynningsbølge over to tidssteg: `burgers([0, 0, 1, 1, 1], 0.5, 2)` skal gi [0, 0.169921875, 0.580078125, 0.580078125, 1]."
assert (lambda resultat, fasit: (isinstance(resultat, (list, tuple)) or (isinstance(resultat, __import__("numpy").ndarray) and resultat.ndim == 1)) and len(resultat) == len(fasit) and all(isinstance(e, __import__("numbers").Real) and not isinstance(e, bool) and abs(e - f) < 1e-8 for e, f in zip(resultat, fasit)))(burgers([0, 0, 0, -1, -1, -1], 1, 3), [0, -0.32427978515625, -0.92578125, -0.92578125, -0.99993896484375, -1]), "Hvert av de tre tidsstegene skal bruke verdiene fra steget før. `burgers([0, 0, 0, -1, -1, -1], 1, 3)` skal gi omtrent [0, -0.3243, -0.9258, -0.9258, -0.9999, -1]."

## RIGHT ##
def burgers(u0, r, steg):
    import numpy as np
    u = np.array(u0, dtype=float)
    for n in range(steg):
        # Ett tidssteg i de indre punktene. Endepunktene står fast.
        ny = u.copy()
        for j in range(1, len(u) - 1):
            ny[j] = (u[j-1] + u[j+1])/2 - r/2*(u[j+1]**2/2 - u[j-1]**2/2)
        u = ny
    return u

## WRONG ##
def burgers(u0, r, steg):
    import numpy as np
    u = np.array(u0, dtype=float)
    for n in range(steg):
        # Ett tidssteg i de indre punktene. Endepunktene står fast.
        ny = u
        for j in range(1, len(u) - 1):
            ny[j] = (u[j-1] + u[j+1])/2 - r/2*(u[j+1]**2/2 - u[j-1]**2/2)
        u = ny
    return u
```
### 6. Feilsøking – et sjokk som går for fort {#debugging}

**Startkoden inneholder én feil.** Bruk **Kjør** for å undersøke hva som skjer. Du kan endre og kjøre koden så mange ganger du vil.

I Burgers ligning går verdien fra 1 til 0 ved $x=0$. Sjokket skal ha hastighet $1/2$. Programmet bruker Lax–Friedrichs-metoden på $[-1,1]$ med faste verdier ved endene.

Kjør koden og sammenlign den beregnede posisjonen ved $t=0{,}4$ med $x=0{,}2$. Hvilken hastighet gir programmet? Bruk formelen for sjokkets hastighet i [4.4](#shock-speed) til å finne feilen i modellen. Behold tidssteget. Kontroller også ved $t=0{,}2$. Et avvik på inntil to romsteg er greit.

```{.pyodide-python}
#| label: pde-waves-debug
#| task: Sammenlign den beregnede sjokkfarten med farten i Burgers ligning. Bruk oppgaveteksten og elevens nåværende kode. Gi et hint uten å skrive rettingen. Hvis feilen allerede er rettet, bekreft det og foreslå en kontroll.
#| feedback-policy: basic-python
# Feilsøking 4. Startkoden har én feil.
def sjokkposisjon(steg):
    import numpy as np

    def fluks(u):
        return u**2

    x = np.linspace(-1, 1, 201)
    dx, dt = x[1] - x[0], 0.004
    u = np.where(x < 0, 1.0, 0.0)
    for n in range(steg):
        v, h = u[:-2], u[2:]
        u[1:-1] = (v + h)/2 - dt/(2*dx)*(fluks(h) - fluks(v))
    # Første punkt der høyden er under halvparten.
    return x[np.where(u < 0.5)[0][0]]

print(f"Sjokkets posisjon: {sjokkposisjon(100):.2f}")
```
