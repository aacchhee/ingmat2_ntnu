### Varme og tidssteg

De fem første oppgavene er uavhengige av hverandre. Bruk `return` for å gi svaret tilbake. **Sjekk** tester svaret ditt med flere verdier. I [oppgave 6](#debugging) skal du finne og rette en feil i et program.

**Oppgave 1–3 · Fyll ut funksjonen**

Behold linjen som begynner med `def`. Bytt ut `pass` med din egen kode. Behold innrykket på fire mellomrom.

#### 1. Tallet r og tidssteget

Tallet $r$ fra fane 6.3 forteller om forlengs Euler er stabil for staven. Fullfør `r_verdi(c, dt, h)` slik at den returnerer $r=c^2\Delta t/h^2$ som et tall. Her er $c^2$ diffusjonskoeffisienten, `dt` er tidssteget $\Delta t$ og `h` er avstanden mellom nabopunktene på staven. Funksjonen får `c`, så du må selv kvadrere den. Alle tre tallene er positive. Måler vi $c^2$ i $\mathrm{m}^2/\mathrm{s}$, `dt` i sekunder og `h` i meter, er $r$ et rent tall uten enhet. For eksempel skal `r_verdi(1, 0.001, 0.05)` gi 0,4, siden $0{,}001/0{,}05^2=0{,}001/0{,}0025=0{,}4$. Forlengs Euler er stabil når $r\le 0{,}5$.

```{.py-exercise}
#| label: pde-heat1d-stability-number
#| caption: Tallet r og tidssteget
#| task: "Tallet r fra fane 6.3 forteller om forlengs Euler er stabil for staven. Fullfør r_verdi(c, dt, h) slik at den returnerer r = c^2*dt/h^2 som et tall. Her er c^2 diffusjonskoeffisienten, dt er tidssteget Δt og h er avstanden mellom nabopunktene på staven. Funksjonen får c, så du må selv kvadrere den. Alle tre tallene er positive. Måler vi c^2 i m^2/s, dt i sekunder og h i meter, er r et rent tall uten enhet. For eksempel skal r_verdi(1, 0.001, 0.05) gi 0,4, siden 0,001/0,05^2 = 0,001/0,0025 = 0,4. Forlengs Euler er stabil når r <= 0,5."
def r_verdi(c, dt, h):
    # Kvadrer c og h.
    # Regn ut r og returner tallet.
    pass

## TESTS ##
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (0.4)) < 1e-8)(r_verdi(1, 0.001, 0.05)), "r er c**2 ganger dt delt på h**2. Husk å kvadrere h. r_verdi(1, 0.001, 0.05) skal gi 0.4."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (0.4)) < 1e-8)(r_verdi(3, 0.001, 0.15)), "Diffusjonskoeffisienten er c**2, ikke c. r_verdi(3, 0.001, 0.15) skal gi 9*0.001/0.0225 = 0.4."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (0.25*0.004/0.0036)) < 1e-8)(r_verdi(0.5, 0.004, 0.06)), "r_verdi(0.5, 0.004, 0.06) skal gi 0.25*0.004/0.0036, omtrent 0.2778, siden c**2 = 0.25 og h**2 = 0.0036. Ikke rund av svaret."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (9*0.001/0.0049)) < 1e-8)(r_verdi(3, 0.001, 0.07)), "r_verdi(3, 0.001, 0.07) skal gi 9*0.001/0.0049, omtrent 1.837. Da er r større enn 0,5, og forlengs Euler er ikke stabil."

## RIGHT ##
def r_verdi(c, dt, h):
    return c**2*dt/h**2

## WRONG ##
def r_verdi(c, dt, h):
    return c*dt/h**2
```
#### 2. Avvik fra den eksakte løsningen

I fane 6.3 starter staven med temperaturen $\sin(\pi x)$, og vi kjenner den eksakte løsningen $u(x,t)=e^{-\pi^2 t}\sin(\pi x)$. Fullfør `avvik(u, t)` slik at den måler hvor langt en numerisk løsning ligger fra den eksakte. Her er `u` en NumPy-array med temperaturene i de $m$ indre punktene ved tiden $t\ge 0$, slik som en rad `u[i]` i fane 6.3. Da er `m = len(u)`, og punktene er `x[1:-1]` med `x = np.linspace(0, 1, m + 2)`. Regn ut $e^{-\pi^2 t}\sin(\pi x)$ i de samme punktene med `np.exp`, `np.sin` og `np.pi`. Returner det største absolutte avviket som et tall, med `np.max(np.abs(...))` som i fane 5.4. For eksempel skal `avvik(np.array([0.5, 0.7, 0.5]), 0)` gi 0,3. Ved $t=0$ er den eksakte verdien 1 i midtpunktet $x=0{,}5$, og der er avviket størst.

```{.py-exercise}
#| label: pde-heat1d-exact-deviation
#| caption: Avvik fra den eksakte løsningen
#| task: "I fane 6.3 starter staven med temperaturen sin(pi*x), og vi kjenner den eksakte løsningen u(x,t) = e^(-pi^2*t)*sin(pi*x). Fullfør avvik(u, t) slik at den måler hvor langt en numerisk løsning ligger fra den eksakte. Her er u en NumPy-array med temperaturene i de m indre punktene ved tiden t >= 0, slik som en rad u[i] i fane 6.3. Da er m = len(u), og punktene er x[1:-1] med x = np.linspace(0, 1, m + 2). Regn ut e^(-pi^2*t)*sin(pi*x) i de samme punktene med np.exp, np.sin og np.pi. Returner det største absolutte avviket som et tall, med np.max(np.abs(...)) som i fane 5.4. For eksempel skal avvik(np.array([0.5, 0.7, 0.5]), 0) gi 0,3. Ved t = 0 er den eksakte verdien 1 i midtpunktet x = 0,5, og der er avviket størst."
import numpy as np

def avvik(u, t):
    # Lag de m indre punktene på staven.
    # Regn ut den eksakte løsningen i disse punktene.
    # Returner det største absolutte avviket fra u.
    pass

## TESTS ##
assert (lambda np=__import__("numpy"): (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (0.3)) < 1e-8)(avvik(np.array([0.5, 0.7, 0.5]), 0)))(), "Med m indre punkter har gitteret m + 2 punkter, og du skal bare bruke de indre. avvik(np.array([0.5, 0.7, 0.5]), 0) skal gi 0.3, for i x = 0,5 er den eksakte verdien sin(π/2) = 1."
assert (lambda np=__import__("numpy"): (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (0.02)) < 1e-8)(avvik(np.exp(-np.pi**2*0.1)*np.sin(np.pi*np.linspace(0, 1, 6)[1:-1]) + np.array([0, 0.01, -0.02, 0]), 0.1)))(), "Ta med faktoren e^(-π²t), og bruk absoluttverdien. Når u er den eksakte løsningen ved t = 0,1 pluss [0, 0.01, -0.02, 0], skal avvik(u, 0.1) gi 0.02."
assert (lambda np=__import__("numpy"): (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (0.5 - np.exp(-np.pi**2*0.1))) < 1e-8)(avvik(np.array([0.5]), 0.1)))(), "Med ett indre punkt ligger det i x = 0,5. avvik(np.array([0.5]), 0.1) skal gi 0.5 - e^(-π²·0,1), omtrent 0.1273."
assert (lambda np=__import__("numpy"): (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (np.exp(-np.pi**2*0.05))) < 1e-8)(avvik(np.zeros(9), 0.05)))(), "Avviket skal være positivt også når u ligger under den eksakte løsningen. avvik(np.zeros(9), 0.05) skal gi e^(-π²·0,05), omtrent 0.6105."

## RIGHT ##
import numpy as np

def avvik(u, t):
    m = len(u)
    x = np.linspace(0, 1, m + 2)
    eksakt = np.exp(-np.pi**2*t)*np.sin(np.pi*x[1:-1])
    return np.max(np.abs(u - eksakt))

## WRONG ##
import numpy as np

def avvik(u, t):
    m = len(u)
    x = np.linspace(0, 1, m)
    eksakt = np.exp(-np.pi**2*t)*np.sin(np.pi*x)
    return np.max(np.abs(u - eksakt))
```
#### 3. Ett Euler-steg for hele staven

I fane 6.3 skriver vi ett steg med forlengs Euler i et indre punkt som $u_i^{n+1}=r\,u_{i-1}^n+(1-2r)\,u_i^n+r\,u_{i+1}^n$, der $r$ er tallet fra oppgave 1. Fullfør `varmesteg(u, r)` slik at den tar ett slikt steg for hele staven på én gang. Her er `u` en NumPy-array med temperaturene langs staven, også i endene `u[0]` og `u[-1]`, og $r\ge 0$. Endene holdes på fast temperatur. Returner en ny NumPy-array med like mange tall som `u`. Endene skal ha samme verdi som i `u`, og de indre punktene får verdien fra formelen. Bruk utsnittene `u[:-2]` for venstre nabo, `u[1:-1]` for punktet selv og `u[2:]` for høyre nabo. Kall arrayen med de nye indre verdiene `indre`, og sett endene på plass med `np.concatenate(([u[0]], indre, [u[-1]]))`, slik `profil` gjør i fane 6.3. For eksempel skal `varmesteg(np.array([0.0, 1.0, 1.0, 1.0, 0.0]), 0.25)` gi `[0, 0.75, 1, 0.75, 0]`. Det første indre punktet får $0{,}25\cdot 0+0{,}5\cdot 1+0{,}25\cdot 1=0{,}75$.

```{.py-exercise}
#| label: pde-heat1d-euler-step
#| caption: Ett Euler-steg for hele staven
#| task: "I fane 6.3 skriver vi ett steg med forlengs Euler i et indre punkt som u_i^(n+1) = r*u_(i-1)^n + (1-2r)*u_i^n + r*u_(i+1)^n, der r er tallet fra oppgave 1. Fullfør varmesteg(u, r) slik at den tar ett slikt steg for hele staven på én gang. Her er u en NumPy-array med temperaturene langs staven, også i endene u[0] og u[-1], og r >= 0. Endene holdes på fast temperatur. Returner en ny NumPy-array med like mange tall som u. Endene skal ha samme verdi som i u, og de indre punktene får verdien fra formelen. Bruk utsnittene u[:-2] for venstre nabo, u[1:-1] for punktet selv og u[2:] for høyre nabo. Kall arrayen med de nye indre verdiene indre, og sett endene på plass med np.concatenate(([u[0]], indre, [u[-1]])), slik profil gjør i fane 6.3. For eksempel skal varmesteg(np.array([0.0, 1.0, 1.0, 1.0, 0.0]), 0.25) gi [0, 0.75, 1, 0.75, 0]. Det første indre punktet får 0,25*0 + 0,5*1 + 0,25*1 = 0,75."
import numpy as np

def varmesteg(u, r):
    # Regn ut de nye indre verdiene med de tre utsnittene.
    # Sett endene fra u foran og bak.
    # Returner den nye arrayen.
    pass

## TESTS ##
assert (lambda np=__import__("numpy"): (lambda resultat: np.ndim(resultat) == 1 and len(resultat) == 5 and np.allclose(resultat, [0, 0.75, 1, 0.75, 0]))(varmesteg(np.array([0.0, 1.0, 1.0, 1.0, 0.0]), 0.25)))(), "Hvert indre punkt får r ganger hver nabo pluss (1 - 2r) ganger sin egen verdi, og endene beholder verdien sin. varmesteg(np.array([0.0, 1.0, 1.0, 1.0, 0.0]), 0.25) skal gi [0, 0.75, 1, 0.75, 0]."
assert (lambda np=__import__("numpy"): (lambda resultat: np.ndim(resultat) == 1 and len(resultat) == 6 and np.allclose(resultat, np.linspace(1, 2, 6)))(varmesteg(np.linspace(1, 2, 6), 0.3)))(), "Svaret skal ha like mange tall som u, med endene på plass. En rett linje fra 1 til 2 er en likevekt, så varmesteg(np.linspace(1, 2, 6), 0.3) skal gi den samme linjen tilbake."
assert (lambda np=__import__("numpy"): (lambda resultat: np.ndim(resultat) == 1 and len(resultat) == 4 and np.allclose(resultat, [2, 1, 2, 4]))(varmesteg(np.array([2.0, 0.0, 0.0, 4.0]), 0.5)))(), "Endene beholder temperaturen sin også når den ikke er null. Med r = 0,5 blir hvert indre punkt gjennomsnittet av naboene, så varmesteg(np.array([2.0, 0.0, 0.0, 4.0]), 0.5) skal gi [2, 1, 2, 4]."
assert (lambda np=__import__("numpy"): (lambda resultat: np.ndim(resultat) == 1 and len(resultat) == 5 and np.allclose(resultat, [1, 2.7, 2.4, 4.2, 0]))(varmesteg(np.array([1.0, 3.0, 2.0, 5.0, 0.0]), 0.1)))(), "varmesteg(np.array([1.0, 3.0, 2.0, 5.0, 0.0]), 0.1) skal gi [1, 2.7, 2.4, 4.2, 0]. Punktet i midten får 0.1*3 + 0.8*2 + 0.1*5 = 2.4."

## RIGHT ##
import numpy as np

def varmesteg(u, r):
    indre = r*u[:-2] + (1 - 2*r)*u[1:-1] + r*u[2:]
    return np.concatenate(([u[0]], indre, [u[-1]]))

## WRONG ##
import numpy as np

def varmesteg(u, r):
    ny = np.zeros(len(u))
    ny[1:-1] = r*u[:-2] + (1 - 2*r)*u[1:-1] + r*u[2:]
    return ny
```
**Oppgave 4–5 · Endre startkoden**

#### 4. Mange Euler-steg etter hverandre

Programmet under kjøler ned staven med forlengs Euler. Det bruker formelen fra fane 6.3 og oppgave 3: $u_i^{n+1}=r\,u_{i-1}^n+(1-2r)\,u_i^n+r\,u_{i+1}^n$. Her er `u0` en NumPy-array med starttemperaturen langs hele staven, også i endene. Tallet $r$ er ikke negativt, og `antall` er antall steg, et heltall $\ge 0$. Endene holdes fast. Funksjonen `avkjol(u0, r, antall)` skal returnere en NumPy-array med temperaturene etter `antall` steg. Nå skriver den indre løkken den nye verdien rett inn i `u[i]`. Når løkken kommer til punkt `i`, er `u[i-1]` derfor allerede ny. Forlengs Euler skal bare bruke temperaturene fra forrige tidspunkt. Endre innholdet i den ytre løkken slik at alle nye verdier regnes ut fra de gamle. Du kan for eksempel lage en ny array `ny = np.zeros(len(u))` i hvert steg, slik som `unext` i `laxfrid` i fane 3.3. Sett endene og de indre verdiene i `ny`, og sett `u = ny` til slutt i steget. Du kan også bruke utsnittene fra oppgave 3. For eksempel gir `avkjol(np.array([0.0, 1.0, 1.0, 1.0, 0.0]), 0.25, 1)` nå `[0, 0.75, 0.9375, 0.734375, 0]`. Det skal gi `[0, 0.75, 1, 0.75, 0]`, som er symmetrisk slik som staven.

```{.py-exercise}
#| label: pde-heat1d-many-steps
#| caption: Mange Euler-steg etter hverandre
#| task: "Programmet under kjøler ned staven med forlengs Euler. Det bruker formelen fra fane 6.3 og oppgave 3: u_i^(n+1) = r*u_(i-1)^n + (1-2r)*u_i^n + r*u_(i+1)^n. Her er u0 en NumPy-array med starttemperaturen langs hele staven, også i endene. Tallet r er ikke negativt, og antall er antall steg, et heltall >= 0. Endene holdes fast. Funksjonen avkjol(u0, r, antall) skal returnere en NumPy-array med temperaturene etter antall steg. Nå skriver den indre løkken den nye verdien rett inn i u[i]. Når løkken kommer til punkt i, er u[i-1] derfor allerede ny. Forlengs Euler skal bare bruke temperaturene fra forrige tidspunkt. Endre innholdet i den ytre løkken slik at alle nye verdier regnes ut fra de gamle. Du kan for eksempel lage en ny array ny = np.zeros(len(u)) i hvert steg, slik som unext i laxfrid i fane 3.3. Sett endene og de indre verdiene i ny, og sett u = ny til slutt i steget. Du kan også bruke utsnittene fra oppgave 3. For eksempel gir avkjol(np.array([0.0, 1.0, 1.0, 1.0, 0.0]), 0.25, 1) nå [0, 0.75, 0.9375, 0.734375, 0]. Det skal gi [0, 0.75, 1, 0.75, 0], som er symmetrisk slik som staven."
import numpy as np

def avkjol(u0, r, antall):
    # Lag en kopi av starttemperaturen med flyttall.
    u = np.array(u0, dtype=float)
    for steg in range(antall):
        # Ett Euler-steg. Endene u[0] og u[-1] holdes fast.
        for i in range(1, len(u) - 1):
            u[i] = r*u[i-1] + (1 - 2*r)*u[i] + r*u[i+1]
    return u

## TESTS ##
assert (lambda np=__import__("numpy"): (lambda resultat: np.ndim(resultat) == 1 and len(resultat) == 5 and np.allclose(resultat, [0, 0.75, 1, 0.75, 0]))(avkjol(np.array([0.0, 1.0, 1.0, 1.0, 0.0]), 0.25, 1)))(), "Forlengs Euler bruker bare verdiene fra forrige steg, også for naboen til venstre. Staven er symmetrisk, så avkjol(np.array([0.0, 1.0, 1.0, 1.0, 0.0]), 0.25, 1) skal gi [0, 0.75, 1, 0.75, 0]."
assert (lambda np=__import__("numpy"): (lambda resultat: np.ndim(resultat) == 1 and len(resultat) == 5 and np.allclose(resultat, [1, 0.5, 1, 1.5, 3]))(avkjol(np.array([1.0, 0.0, 0.0, 0.0, 3.0]), 0.5, 2)))(), "Med r = 0,5 blir hvert indre punkt gjennomsnittet av de gamle verdiene til naboene. Første steg gir [1, 0.5, 0, 1.5, 3], så avkjol(np.array([1.0, 0.0, 0.0, 0.0, 3.0]), 0.5, 2) skal gi [1, 0.5, 1, 1.5, 3]."
assert (lambda np=__import__("numpy"): all(np.ndim(resultat) == 1 and len(resultat) == len(start) and np.allclose(resultat, start) for start, resultat in [(np.array([0.0, 1.0, 0.5, 0.0]), avkjol(np.array([0.0, 1.0, 0.5, 0.0]), 0.3, 0)), (np.array([2.0, 2.0, 2.0, 2.0]), avkjol(np.array([2.0, 2.0, 2.0, 2.0]), 0.4, 5)), (np.linspace(1, 3, 6), avkjol(np.linspace(1, 3, 6), 0.25, 4))]))(), "Svaret skal ha like mange tall som u0. Med antall = 0 skal du få starttemperaturen tilbake, og en konstant temperatur eller en rett linje mellom endene skal ikke endre seg."
assert (lambda np=__import__("numpy"): (lambda resultat: np.ndim(resultat) == 1 and len(resultat) == 5 and np.allclose(resultat, [1, 0.375, 0.25, 1.125, 3]))(avkjol(np.array([1.0, 0.0, 0.0, 0.0, 3.0]), 0.25, 2)))(), "Det andre steget skal starte fra resultatet av det første. avkjol(np.array([1.0, 0.0, 0.0, 0.0, 3.0]), 0.25, 2) skal gi [1, 0.375, 0.25, 1.125, 3]."
assert (lambda np=__import__("numpy"): (lambda resultat, x=np.linspace(0, 1, 11): np.ndim(resultat) == 1 and len(resultat) == 11 and np.allclose(resultat, resultat[::-1], rtol=0, atol=1e-10) and np.max(np.abs(np.array(resultat) - np.exp(-np.pi**2*0.2)*np.sin(np.pi*x))) < 0.005)(avkjol(np.sin(np.pi*np.linspace(0, 1, 11)), 0.4, 50)))(), "Med u0 = sin(πx) i 11 punkter, r = 0,4 og 50 steg er t = 50·0,4·0,1² = 0,2. Svaret skal være symmetrisk og ligge nær den eksakte løsningen e^(-π²·0,2)·sin(πx) fra fane 6.3, med avvik under 0,005."

## RIGHT ##
import numpy as np

def avkjol(u0, r, antall):
    # Lag en kopi av starttemperaturen med flyttall.
    u = np.array(u0, dtype=float)
    for steg in range(antall):
        # Ett Euler-steg. Endene u[0] og u[-1] holdes fast.
        ny = np.zeros(len(u))
        ny[0] = u[0]
        ny[-1] = u[-1]
        for i in range(1, len(u) - 1):
            ny[i] = r*u[i-1] + (1 - 2*r)*u[i] + r*u[i+1]
        u = ny
    return u

## WRONG ##
import numpy as np

def avkjol(u0, r, antall):
    # Lag en kopi av starttemperaturen med flyttall.
    u = np.array(u0, dtype=float)
    for steg in range(antall):
        # Ett Euler-steg. Endene u[0] og u[-1] holdes fast.
        gammel = u
        for i in range(1, len(u) - 1):
            u[i] = r*gammel[i-1] + (1 - 2*r)*gammel[i] + r*gammel[i+1]
    return u
```
#### 5. Baklengs Euler med store tidssteg

Programmet under løser $u_t=u_{xx}$ for en stav med `m` indre punkter, slik som i fane 6.2 og 6.3 med $c=1$. Endene holdes på temperaturene `a` og `b`. Programmet bygger matrisen $A$ og vektoren $\vec F$ fra fane 6.2 og tar `antall` tidssteg. Tidssteget `dt` er $\Delta t$ i formlene og er positivt. Her er `u0` en NumPy-array med starttemperaturen i de `m` indre punktene. Funksjonen `baklengs(u0, a, b, dt, antall)` skal returnere en NumPy-array med de `m` temperaturene etter `antall` steg. Nå bruker løkken forlengs Euler, $\vec u_{n+1}=\vec u_n+\Delta t\,(A\vec u_n-\vec F)$, som blir ustabil når tidssteget er for stort. Endre linjen i løkken slik at hvert steg bruker baklengs Euler fra fane 6.3. Da finner vi de nye temperaturene ved å løse det lineære systemet $(I-\Delta t\,A)\,\vec u_{n+1}=\vec u_n-\Delta t\,\vec F$. Bruk `np.eye(m)` for $I$ og `np.linalg.solve(M, v)` for å løse et system $M\vec u=\vec v$. Begge brukes i fane 5.3, der `np.linalg.solve` heter `la.solve`. For eksempel gir `baklengs(np.array([1.0]), 0, 0, 0.5, 1)` nå `[-3]`, altså kaldere enn begge endene. Det skal gi `[0.2]`. Med ett indre punkt er $h=0{,}5$ og $A=-2/h^2=-8$, så vi løser $(1+0{,}5\cdot 8)\,u=1$.

```{.py-exercise}
#| label: pde-heat1d-backward-euler
#| caption: Baklengs Euler med store tidssteg
#| task: "Programmet under løser u_t = u_xx for en stav med m indre punkter, slik som i fane 6.2 og 6.3 med c = 1. Endene holdes på temperaturene a og b. Programmet bygger matrisen A og vektoren F fra fane 6.2 og tar antall tidssteg. Tidssteget dt er Δt i formlene og er positivt. Her er u0 en NumPy-array med starttemperaturen i de m indre punktene. Funksjonen baklengs(u0, a, b, dt, antall) skal returnere en NumPy-array med de m temperaturene etter antall steg. Nå bruker løkken forlengs Euler, u_(n+1) = u_n + dt*(A u_n - F), som blir ustabil når tidssteget er for stort. Endre linjen i løkken slik at hvert steg bruker baklengs Euler fra fane 6.3. Da finner vi de nye temperaturene ved å løse det lineære systemet (I - dt*A) u_(n+1) = u_n - dt*F. Bruk np.eye(m) for I og np.linalg.solve(M, v) for å løse et system M u = v. Begge brukes i fane 5.3, der np.linalg.solve heter la.solve. For eksempel gir baklengs(np.array([1.0]), 0, 0, 0.5, 1) nå [-3], altså kaldere enn begge endene. Det skal gi [0.2]. Med ett indre punkt er h = 0,5 og A = -2/h^2 = -8, så vi løser (1 + 0,5*8)*u = 1."
import numpy as np

def baklengs(u0, a, b, dt, antall):
    m = len(u0)
    h = 1/(m + 1)
    # Matrisen A = c**2 L fra fane 6.2, med c = 1.
    A = (1 / h**2) * (
        np.diag((m - 1) * [1], -1) +
        np.diag(m * [-2], 0) +
        np.diag((m - 1) * [1], 1)
    )
    # Randtemperaturene a og b flyttes over i F. Her er f = 0.
    F = np.zeros(m)
    F[0] -= a / h**2
    F[-1] -= b / h**2
    u = u0
    for steg in range(antall):
        # Forlengs Euler
        u = u + dt * (A @ u - F)
    return u

## TESTS ##
assert (lambda np=__import__("numpy"): (lambda resultat: np.ndim(resultat) == 1 and len(resultat) == 1 and np.allclose(resultat, [0.2]))(baklengs(np.array([1.0]), 0, 0, 0.5, 1)))(), "Løs (I - dt*A) u_ny = u - dt*F med np.linalg.solve i hvert steg. baklengs(np.array([1.0]), 0, 0, 0.5, 1) skal gi [0.2]."
assert (lambda np=__import__("numpy"): (lambda resultat: np.ndim(resultat) == 1 and len(resultat) == 1 and np.allclose(resultat, [1.92]))(baklengs(np.array([0.0]), 1, 3, 0.5, 2)))(), "Høyresiden er u - dt*F, og F inneholder randtemperaturene. baklengs(np.array([0.0]), 1, 3, 0.5, 2) skal gi [1.92]. Det første steget gir (0 + 8)/5 = 1.6, og det andre steget starter derfra."
assert (lambda np=__import__("numpy"): (lambda resultat: np.ndim(resultat) == 1 and len(resultat) == 3 and np.allclose(resultat, [1, 2, 1]))(baklengs(np.array([0.0, 4.0, 0.0]), 1, 1, 0.0625, 1)))(), "Svaret skal ha m tall. baklengs(np.array([0.0, 4.0, 0.0]), 1, 1, 0.0625, 1) skal gi [1, 2, 1]."
assert (lambda np=__import__("numpy"): (lambda resultat: np.ndim(resultat) == 1 and len(resultat) == 3 and np.allclose(resultat, [8/7, 10/7, 8/7]))(baklengs(np.array([0.0, 4.0, 0.0]), 1, 1, 0.0625, 2)))(), "Hvert steg skal starte fra resultatet av forrige steg. baklengs(np.array([0.0, 4.0, 0.0]), 1, 1, 0.0625, 2) skal gi [8/7, 10/7, 8/7], omtrent [1.143, 1.429, 1.143]."
assert (lambda np=__import__("numpy"): (lambda resultat, x=np.linspace(0, 1, 11)[1:-1]: np.ndim(resultat) == 1 and len(resultat) == 9 and np.max(np.abs(np.array(resultat) - (1 + x))) < 1e-6)(baklengs(np.sin(np.pi*np.linspace(0, 1, 11)[1:-1]), 1, 2, 1.0, 20)))(), "Baklengs Euler er stabil for alle tidssteg. Med 9 indre punkter, u0 = sin(πx), a = 1, b = 2, dt = 1 og 20 steg skal temperaturene ligge nær likevekten, den rette linjen 1 + x, med avvik under 1e-6."

## RIGHT ##
import numpy as np

def baklengs(u0, a, b, dt, antall):
    m = len(u0)
    h = 1/(m + 1)
    # Matrisen A = c**2 L fra fane 6.2, med c = 1.
    A = (1 / h**2) * (
        np.diag((m - 1) * [1], -1) +
        np.diag(m * [-2], 0) +
        np.diag((m - 1) * [1], 1)
    )
    # Randtemperaturene a og b flyttes over i F. Her er f = 0.
    F = np.zeros(m)
    F[0] -= a / h**2
    F[-1] -= b / h**2
    u = u0
    for steg in range(antall):
        # Baklengs Euler: løs (I - dt*A) u_ny = u - dt*F.
        u = np.linalg.solve(np.eye(m) - dt * A, u - dt * F)
    return u

## WRONG ##
import numpy as np

def baklengs(u0, a, b, dt, antall):
    m = len(u0)
    h = 1/(m + 1)
    # Matrisen A = c**2 L fra fane 6.2, med c = 1.
    A = (1 / h**2) * (
        np.diag((m - 1) * [1], -1) +
        np.diag(m * [-2], 0) +
        np.diag((m - 1) * [1], 1)
    )
    # Randtemperaturene a og b flyttes over i F. Her er f = 0.
    F = np.zeros(m)
    F[0] -= a / h**2
    F[-1] -= b / h**2
    u = u0
    for steg in range(antall):
        # Baklengs Euler: løs (I - dt*A) u_ny = u.
        u = np.linalg.solve(np.eye(m) - dt * A, u)
    return u
```
### 6. Feilsøking – en stav som nesten ikke kjøles ned {#debugging}

**Startkoden inneholder én feil.** Bruk **Kjør** for å undersøke hva som skjer. Du kan endre og kjøre koden så mange ganger du vil.

En stav har starttemperatur $u(x,0)=\sin(\pi x)$ for $0\le x\le 1$. Endene holdes på null. Løsningen av $u_t=u_{xx}$ er $u(x,t)=e^{-\pi^2t}\sin(\pi x)$.

Se på `u[10]` før du kjører med 20 delintervaller. Verdien er 1, og begge naboene er omtrent 0,988. Anslå `u[10]` etter ett steg med $r=0{,}4$.

Kjør koden. Ved $t=0{,}1$ skal temperaturen i midten være omtrent 0,373. Programmet gir et annet svar selv om tidssteget er lite. Finn faktoren som er feil i Euler-steget. Kontroller at feilen er under 0,002 med både 20 og 40 delintervaller.

```{.pyodide-python}
#| label: pde-heat1d-debug
#| task: Sammenlign temperaturen i midten med den eksakte løsningen på begge rutenettene. Bruk oppgaveteksten og elevens nåværende kode. Gi et hint uten å skrive rettingen. Hvis feilen allerede er rettet, bekreft det og foreslå en kontroll.
#| feedback-policy: basic-python
# Feilsøking 6. Startkoden har én feil.
def stav_midt(n):
    import numpy as np

    x = np.linspace(0, 1, n + 1)
    dx = 1/n
    dt = 0.4 * dx**2
    r = dt / dx
    u = np.sin(np.pi*x)
    u[[0, -1]] = 0
    for steg in range(round(0.1/dt)):
        u[1:-1] += r * (u[:-2] - 2*u[1:-1] + u[2:])
    return u[n//2]

print("Temperatur i midten:", stav_midt(20))
```
