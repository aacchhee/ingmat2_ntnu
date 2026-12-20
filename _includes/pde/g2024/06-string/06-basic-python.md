I oppgave 1–3 skriver du selv det som skal stå i stedet for `pass`. Bruk `return` for å gi tilbake et tall. I oppgave 4 og 5 endrer du koden som står der. I oppgave 6 drar du riktig beskrivelse av strengen til hvert tidspunkt. Hver oppgave kjøres for seg.

#### 1. Slipp fra ro

Fullfør `forste(V, H)`. Funksjonen regner ut første utslag i ett indre punkt når strengen slippes fra ro, som i fane 6.1. Her er $\nu=1$. `V` og `H` er utslagene til de to naboene ved start, i cm. Da er det nye utslaget gjennomsnittet av naboene (fane 6.2):

$$
N=\frac{V+H}{2}.
$$

Returner $N$ som et tall. For eksempel skal `forste(2, 0)` gi 1.

```{.py-exercise}
#| label: pde-string-first-displacement
#| caption: Slipp fra ro
#| task: "Fullfør forste(V, H). Funksjonen regner ut første utslag i ett indre punkt når strengen slippes fra ro, som i fane 6.1. Her er ν = 1. V og H er utslagene til de to naboene ved start, i cm. Da er det nye utslaget gjennomsnittet av naboene (fane 6.2): N = (V + H)/2. Returner N som et tall. For eksempel skal forste(2, 0) gi 1."
def forste(V, H):
    # Returner gjennomsnittet av de to naboene.
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (1)) < 1e-8)(forste(2, 0)), "Første utslag er gjennomsnittet av de to naboene. `forste(2, 0)` skal gi (2 + 0)/2 = 1."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (1.5)) < 1e-8)(forste(1, 2)), "`forste(1, 2)` skal gi 1.5. Bruk vanlig divisjon med `/`, ikke `//`."
assert all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - f) < 1e-8 for v, f in ((forste(-2, 4), 1), (forste(-4, 2), -1), (forste(0, 0), 0))), "Gjennomsnittet kan også være negativt. `forste(-2, 4)` skal gi 1, `forste(-4, 2)` skal gi -1 og `forste(0, 0)` skal gi 0."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (-0.5)) < 1e-8)(forste(-3, 2)), "`forste(-3, 2)` skal gi -0.5. En nabo langt under hvilestillingen trekker punktet ned."

## RIGHT ##
def forste(V, H):
    return (V + H)/2

## WRONG ##
def forste(V, H):
    return V + H
```
#### 2. Første rad for hele strengen

Fullfør `forste_rad(start)`. Funksjonen tar det samme første tidssteget som i oppgave 1, men for alle punktene på strengen. Det er det koden i fane 6.1 og 6.3 gjør. `start` er en NumPy-array med utslagene i cm ved start. Strengen slippes fra ro, $\nu=1$, og begge endene står fast på null. Returner en NumPy-array `ny` med like mange tall som `start`:

- `ny[0]` og `ny[-1]` er 0.
- I hvert indre punkt `i` er `ny[i] = (start[i-1] + start[i+1])/2`, som i oppgave 1.

Lag `ny` med `np.zeros(len(start))`. Bruk så en `for`-løkke over de indre punktene, `i` = 1, 2, ..., `len(start)-2`, som i fane 6.3. For eksempel skal `forste_rad(np.array([0.0, 0.0, 2.0, 0.0, 0.0]))` gi `[0, 1, 0, 1, 0]`. Toppen i midten deler seg i to mindre topper.

```{.py-exercise}
#| label: pde-string-first-row
#| caption: Første rad for hele strengen
#| task: "Fullfør forste_rad(start). Funksjonen tar det samme første tidssteget som i oppgave 1, men for alle punktene på strengen. Det er det koden i fane 6.1 og 6.3 gjør. start er en NumPy-array med utslagene i cm ved start. Strengen slippes fra ro, ν = 1, og begge endene står fast på null. Returner en NumPy-array ny med like mange tall som start: ny[0] og ny[-1] er 0, og i hvert indre punkt i er ny[i] = (start[i-1] + start[i+1])/2, som i oppgave 1. Lag ny med np.zeros(len(start)). Bruk så en for-løkke over de indre punktene, i = 1, 2, ..., len(start)-2, som i fane 6.3. For eksempel skal forste_rad(np.array([0.0, 0.0, 2.0, 0.0, 0.0])) gi [0, 1, 0, 1, 0]. Toppen i midten deler seg i to mindre topper."
import numpy as np

def forste_rad(start):
    # Lag en array med like mange nuller som start har tall.
    # Gå gjennom de indre punktene og sett inn gjennomsnittet av naboene.
    # Returner arrayen.
    pass

## TESTS ##
assert (lambda r, f: (isinstance(r, (list, tuple)) or (isinstance(r, __import__("numpy").ndarray) and r.ndim == 1)) and len(r) == len(f) and all(isinstance(e, __import__("numbers").Real) and not isinstance(e, bool) and abs(e - g) < 1e-8 for e, g in zip(r, f)))(forste_rad(__import__("numpy").array([0.0, 0.0, 2.0, 0.0, 0.0])), [0, 1, 0, 1, 0]), "Hvert indre punkt får gjennomsnittet av naboene ved start, og endene er 0. `forste_rad(np.array([0.0, 0.0, 2.0, 0.0, 0.0]))` skal gi [0, 1, 0, 1, 0]."
assert (lambda r, f: (isinstance(r, (list, tuple)) or (isinstance(r, __import__("numpy").ndarray) and r.ndim == 1)) and len(r) == len(f) and all(isinstance(e, __import__("numbers").Real) and not isinstance(e, bool) and abs(e - g) < 1e-8 for e, g in zip(r, f)))(forste_rad(__import__("numpy").array([0.0, 1.0, 2.0, 4.0, 3.0, 1.0, 0.0])), [0, 1, 2.5, 2.5, 2.5, 1.5, 0]), "Bruk vanlig divisjon med `/`. `forste_rad(np.array([0.0, 1.0, 2.0, 4.0, 3.0, 1.0, 0.0]))` skal gi [0, 1, 2.5, 2.5, 2.5, 1.5, 0]."
assert (lambda r, f: (isinstance(r, (list, tuple)) or (isinstance(r, __import__("numpy").ndarray) and r.ndim == 1)) and len(r) == len(f) and all(isinstance(e, __import__("numbers").Real) and not isinstance(e, bool) and abs(e - g) < 1e-8 for e, g in zip(r, f)))(forste_rad(__import__("numpy").array([0.0, 1.0, 0.0, 0.0, 3.0, 0.0, 0.0])), [0, 0, 0.5, 1.5, 0, 1.5, 0]), "Ta med det siste indre punktet, i = len(start)-2, og la endene være 0. Husk at `range` stopper før det siste tallet. `forste_rad(np.array([0.0, 1.0, 0.0, 0.0, 3.0, 0.0, 0.0]))` skal gi [0, 0, 0.5, 1.5, 0, 1.5, 0]."
assert (lambda r, f: (isinstance(r, (list, tuple)) or (isinstance(r, __import__("numpy").ndarray) and r.ndim == 1)) and len(r) == len(f) and all(isinstance(e, __import__("numbers").Real) and not isinstance(e, bool) and abs(e - g) < 1e-8 for e, g in zip(r, f)))(forste_rad(__import__("numpy").array([0.0, 1.0, 2.0, 2.0, 1.0, 0.0])), [0, 1, 1.5, 1.5, 1, 0]), "Svaret skal ha like mange tall som `start`, og endene skal være 0. `forste_rad(np.array([0.0, 1.0, 2.0, 2.0, 1.0, 0.0]))` skal gi [0, 1, 1.5, 1.5, 1, 0]."

## RIGHT ##
import numpy as np

def forste_rad(start):
    ny = np.zeros(len(start))
    for i in range(1, len(start)-1):
        ny[i] = (start[i-1] + start[i+1])/2
    return ny

## WRONG ##
import numpy as np

def forste_rad(start):
    ny = np.zeros(len(start))
    for i in range(1, len(start)-2):
        ny[i] = (start[i-1] + start[i+1])/2
    return ny
```
#### 3. Stående bølge i punktene

Fullfør `staaende(p, t, n)`. Funksjonen skal gi utslaget til en stående bølge i `n` jevnt fordelte punkter langs strengen ved tiden `t`, som i fane 6.4. Vi bruker strengen fra eksempelet der: lengde $L=10$ m, bølgefart $c=1$ m/s og amplitude 2 cm. Utslaget i cm er

$$
u(x,t)=2\sin(kx)\cos(\omega t),\qquad k=\frac{p\pi}{10},\qquad \omega=ck.
$$

`p` er et helt tall, minst 1. `t` er tiden i sekunder, og `n` er antall punkter, minst 2. Lag punktene med `x = np.linspace(0, 10, n)`. Regn så ut utslaget i alle punktene på én gang med `np.sin` og `np.cos`, slik som i fane 6.4. Returner utslagene som en NumPy-array med `n` tall. For eksempel skal `staaende(2, 0, 5)` gi `[0, 2, 0, -2, 0]`. Da er `x = [0, 2.5, 5, 7.5, 10]`, $k=\pi/5$ og $\cos(0)=1$.

```{.py-exercise}
#| label: pde-string-standing-wave
#| caption: Stående bølge i punktene
#| task: "Fullfør staaende(p, t, n). Funksjonen skal gi utslaget til en stående bølge i n jevnt fordelte punkter langs strengen ved tiden t, som i fane 6.4. Vi bruker strengen fra eksempelet der: lengde L = 10 m, bølgefart c = 1 m/s og amplitude 2 cm. Utslaget i cm er u(x, t) = 2 sin(kx) cos(ωt) med k = pπ/10 og ω = ck. p er et helt tall, minst 1. t er tiden i sekunder, og n er antall punkter, minst 2. Lag punktene med x = np.linspace(0, 10, n). Regn så ut utslaget i alle punktene på én gang med np.sin og np.cos, slik som i fane 6.4. Returner utslagene som en NumPy-array med n tall. For eksempel skal staaende(2, 0, 5) gi [0, 2, 0, -2, 0]. Da er x = [0, 2.5, 5, 7.5, 10], k = π/5 og cos(0) = 1."
import numpy as np

def staaende(p, t, n):
    # Lag n jevnt fordelte punkter fra 0 til 10 m.
    # Regn ut k og omega.
    # Returner utslaget i alle punktene.
    pass

## TESTS ##
assert all((lambda r, f: (isinstance(r, (list, tuple)) or (isinstance(r, __import__("numpy").ndarray) and r.ndim == 1)) and len(r) == len(f) and all(isinstance(e, __import__("numbers").Real) and not isinstance(e, bool) and abs(e - g) < 1e-8 for e, g in zip(r, f)))(r, f) for r, f in ((staaende(2, 0, 5), [0, 2, 0, -2, 0]), (staaende(3, 0, 7), [0, 2, 0, -2, 0, 2, 0]))), "Ved t = 0 er cos(ωt) = 1, så utslaget er 2 sin(kx) med k = pπ/10. `staaende(2, 0, 5)` skal gi [0, 2, 0, -2, 0], og `staaende(3, 0, 7)` skal gi [0, 2, 0, -2, 0, 2, 0]."
assert (lambda r, f: (isinstance(r, (list, tuple)) or (isinstance(r, __import__("numpy").ndarray) and r.ndim == 1)) and len(r) == len(f) and all(isinstance(e, __import__("numbers").Real) and not isinstance(e, bool) and abs(e - g) < 1e-8 for e, g in zip(r, f)))(staaende(2, 2.5, 5), [0, 0, 0, 0, 0]), "Med p = 2 er perioden T = 2L/(pc) = 10 s. Ved t = T/4 = 2,5 s er hele strengen rett. `staaende(2, 2.5, 5)` skal gi fem nuller. Husk ω = ck i cosinusen."
assert (lambda r, f: (isinstance(r, (list, tuple)) or (isinstance(r, __import__("numpy").ndarray) and r.ndim == 1)) and len(r) == len(f) and all(isinstance(e, __import__("numbers").Real) and not isinstance(e, bool) and abs(e - g) < 1e-8 for e, g in zip(r, f)))(staaende(1, 10, 3), [0, -2, 0]), "Etter en halv periode har strengen snudd. Med p = 1 er T = 20 s, så `staaende(1, 10, 3)` skal gi [0, -2, 0]."
assert (lambda r, f: (isinstance(r, (list, tuple)) or (isinstance(r, __import__("numpy").ndarray) and r.ndim == 1)) and len(r) == len(f) and all(isinstance(e, __import__("numbers").Real) and not isinstance(e, bool) and abs(e - g) < 1e-8 for e, g in zip(r, f)))(staaende(3, 10/9, 7), [0, 1, 0, -1, 0, 1, 0]), "`staaende(3, 10/9, 7)` skal gi [0, 1, 0, -1, 0, 1, 0], fordi ωt = π/3 og cos(π/3) = 1/2."

## RIGHT ##
import numpy as np

def staaende(p, t, n):
    x = np.linspace(0, 10, n)
    c = 1
    k = p*np.pi/10
    omega = c*k
    return 2*np.sin(k*x)*np.cos(omega*t)

## WRONG ##
import numpy as np

def staaende(p, t, n):
    x = np.linspace(0, 10, n)
    k = p*np.pi/10
    return 2*np.sin(k*x)*np.cos(t)
```
#### 4. Neste rad med generell ν

Funksjonen `neste_rad(u, forrige, nu)` skal regne ut utslagene i hele strengen ved neste tidspunkt. Den skal brukes i alle tidssteg etter det første, med regelen fra fane 6.2:

$$
N=2M-F+\nu^2D,\qquad D=V-2M+H.
$$

Her er $M$ utslaget i punktet nå, $V$ og $H$ naboene nå og $F$ utslaget i punktet ved forrige tidspunkt. `u` og `forrige` er NumPy-arrayer med utslagene nå og ved forrige tidspunkt. `nu` er tallet $\nu$, med $0<\nu\le1$. Endene står fast på null. Funksjonen returnerer en NumPy-array med de nye utslagene.

Koden regner ut alle de indre punktene på én gang. `u[:-2]` er alle tallene i `u` unntatt de to siste, og `u[2:]` er alle fra plass 2. Det gir venstre nabo $V$ og høyre nabo $H$ til hvert indre punkt. `forrige[1:-1]` er alle tallene unntatt det første og det siste, altså $F$ i de indre punktene. Nå bruker koden den korte regelen $N=V+H-F$. Den gjelder bare når $\nu=1$, for da faller leddene med $M$ bort. Endre koden slik at den bruker den generelle regelen for alle $\nu$. Finn ut hvilken del av `u` som er $M$. Ta for eksempel `u = np.array([0.0, 0.0, 2.0, 0.0, 0.0])`, `forrige = np.array([0.0, 0.0, 2.0, 0.0, 0.0])` og `nu = 0.5`. Da gir `neste_rad(u, forrige, nu)` nå `[0, 2, -2, 2, 0]`. Det skal gi `[0, 0.5, 1, 0.5, 0]`.

```{.py-exercise}
#| label: pde-string-next-row
#| caption: Neste rad med generell ν
#| task: "Funksjonen neste_rad(u, forrige, nu) skal regne ut utslagene i hele strengen ved neste tidspunkt. Den skal brukes i alle tidssteg etter det første, med regelen fra fane 6.2: N = 2M - F + ν²D med D = V - 2M + H. Her er M utslaget i punktet nå, V og H naboene nå og F utslaget i punktet ved forrige tidspunkt. u og forrige er NumPy-arrayer med utslagene nå og ved forrige tidspunkt. nu er tallet ν, med 0 < ν ≤ 1. Endene står fast på null. Funksjonen returnerer en NumPy-array med de nye utslagene. Koden regner ut alle de indre punktene på én gang. u[:-2] er alle tallene i u unntatt de to siste, og u[2:] er alle fra plass 2. Det gir venstre nabo V og høyre nabo H til hvert indre punkt. forrige[1:-1] er alle tallene unntatt det første og det siste, altså F i de indre punktene. Nå bruker koden den korte regelen N = V + H - F. Den gjelder bare når ν = 1, for da faller leddene med M bort. Endre koden slik at den bruker den generelle regelen for alle ν. Finn ut hvilken del av u som er M. Ta for eksempel u = np.array([0.0, 0.0, 2.0, 0.0, 0.0]), forrige = np.array([0.0, 0.0, 2.0, 0.0, 0.0]) og nu = 0.5. Da gir neste_rad(u, forrige, nu) nå [0, 2, -2, 2, 0]. Det skal gi [0, 0.5, 1, 0.5, 0]."
import numpy as np

def neste_rad(u, forrige, nu):
    ny = np.zeros(len(u))
    V = u[:-2]
    H = u[2:]
    F = forrige[1:-1]
    ny[1:-1] = V + H - F
    return ny

## TESTS ##
assert (lambda r, f: (isinstance(r, (list, tuple)) or (isinstance(r, __import__("numpy").ndarray) and r.ndim == 1)) and len(r) == len(f) and all(isinstance(e, __import__("numbers").Real) and not isinstance(e, bool) and abs(e - g) < 1e-8 for e, g in zip(r, f)))(neste_rad(__import__("numpy").array([0.0, 0.0, 2.0, 0.0, 0.0]), __import__("numpy").array([0.0, 0.0, 2.0, 0.0, 0.0]), 0.5), [0, 0.5, 1, 0.5, 0]), "Bruk den generelle regelen N = 2M - F + ν²D med D = V - 2M + H. M er utslagene i de indre punktene nå. Med u og forrige lik [0, 0, 2, 0, 0] og nu = 0.5 skal `neste_rad(u, forrige, nu)` gi [0, 0.5, 1, 0.5, 0]."
assert (lambda r, f: (isinstance(r, (list, tuple)) or (isinstance(r, __import__("numpy").ndarray) and r.ndim == 1)) and len(r) == len(f) and all(isinstance(e, __import__("numbers").Real) and not isinstance(e, bool) and abs(e - g) < 1e-8 for e, g in zip(r, f)))(neste_rad(__import__("numpy").array([0.0, 0.0, 1.0, 0.0, 1.0, 0.0, 0.0]), __import__("numpy").array([0.0, 0.0, 0.0, 2.0, 0.0, 0.0, 0.0]), 1), [0, 1, 0, 0, 0, 1, 0]), "Med ν = 1 skal den generelle regelen gi det samme som den korte. `neste_rad(np.array([0.0, 0.0, 1.0, 0.0, 1.0, 0.0, 0.0]), np.array([0.0, 0.0, 0.0, 2.0, 0.0, 0.0, 0.0]), 1)` skal gi [0, 1, 0, 0, 0, 1, 0]. Toppene går hver sin vei."
assert (lambda r, f: (isinstance(r, (list, tuple)) or (isinstance(r, __import__("numpy").ndarray) and r.ndim == 1)) and len(r) == len(f) and all(isinstance(e, __import__("numbers").Real) and not isinstance(e, bool) and abs(e - g) < 1e-8 for e, g in zip(r, f)))(neste_rad(__import__("numpy").array([0.0, 0.25, 1.5, 0.25, 0.0]), __import__("numpy").array([0.0, 0.0, 2.0, 0.0, 0.0]), 0.5), [0, 0.75, 0.375, 0.75, 0]), "`neste_rad(np.array([0.0, 0.25, 1.5, 0.25, 0.0]), np.array([0.0, 0.0, 2.0, 0.0, 0.0]), 0.5)` skal gi [0, 0.75, 0.375, 0.75, 0]. Husk at ν skal opphøyes i andre."
assert (lambda r, f: (isinstance(r, (list, tuple)) or (isinstance(r, __import__("numpy").ndarray) and r.ndim == 1)) and len(r) == len(f) and all(isinstance(e, __import__("numbers").Real) and not isinstance(e, bool) and abs(e - g) < 1e-8 for e, g in zip(r, f)))(neste_rad(__import__("numpy").array([0.0, 1.0, 0.0, 0.0, 0.0, 0.0]), __import__("numpy").zeros(6), 0.5), [0, 1.5, 0.25, 0, 0, 0]), "Svaret skal ha like mange tall som `u`. `neste_rad(np.array([0.0, 1.0, 0.0, 0.0, 0.0, 0.0]), np.zeros(6), 0.5)` skal gi [0, 1.5, 0.25, 0, 0, 0]."

## RIGHT ##
import numpy as np

def neste_rad(u, forrige, nu):
    ny = np.zeros(len(u))
    V = u[:-2]
    M = u[1:-1]
    H = u[2:]
    F = forrige[1:-1]
    D = V - 2*M + H
    ny[1:-1] = 2*M - F + nu**2*D
    return ny

## WRONG ##
import numpy as np

def neste_rad(u, forrige, nu):
    ny = np.zeros(len(u))
    V = u[:-2]
    M = u[1:-1]
    H = u[2:]
    F = forrige[1:-1]
    D = V - 2*M + H
    ny[1:-1] = 2*M - F + nu*D
    return ny
```
#### 5. Svingning steg for steg

Funksjonen `slipp_streng(start, nu, steg)` skal regne ut hvordan strengen beveger seg når vi slipper den fra ro, som i fane 6.2 og 6.3. `start` er en NumPy-array med utslagene ved start, med null i begge ender. `nu` er tallet $\nu$, med $0<\nu\le1$, og `steg` er antall tidssteg, et helt tall, minst 1. Endene står fast på null. Funksjonen returnerer en NumPy-array med utslagene etter `steg` tidssteg.

Fra og med andre steg gjelder regelen $N=2M-F+\nu^2D$ med $D=V-2M+H$. Koden bruker denne regelen også i første steg. Der finnes ikke noe forrige tidspunkt, så koden setter `forrige = start`. Det gir $N=M+\nu^2D$ i første steg. Men fane 6.2 viser at første steg fra ro er

$$
N=M+\frac{\nu^2}{2}D.
$$

Endre koden slik at første steg (`j == 0`) bruker denne regelen, mens senere steg bruker den vanlige regelen. Du kan for eksempel bruke en `if`-test på `j` inne i løkken. For eksempel gir `slipp_streng(np.array([0.0, 0.0, 2.0, 0.0, 0.0]), 0.5, 1)` nå `[0, 0.5, 1, 0.5, 0]`. Det skal gi `[0, 0.25, 1.5, 0.25, 0]`.

```{.py-exercise}
#| label: pde-string-release-from-rest
#| caption: Svingning steg for steg
#| task: "Funksjonen slipp_streng(start, nu, steg) skal regne ut hvordan strengen beveger seg når vi slipper den fra ro, som i fane 6.2 og 6.3. start er en NumPy-array med utslagene ved start, med null i begge ender. nu er tallet ν, med 0 < ν ≤ 1, og steg er antall tidssteg, et helt tall, minst 1. Endene står fast på null. Funksjonen returnerer en NumPy-array med utslagene etter steg tidssteg. Fra og med andre steg gjelder regelen N = 2M - F + ν²D med D = V - 2M + H. Koden bruker denne regelen også i første steg. Der finnes ikke noe forrige tidspunkt, så koden setter forrige = start. Det gir N = M + ν²D i første steg. Men fane 6.2 viser at første steg fra ro er N = M + (ν²/2)D. Endre koden slik at første steg (j == 0) bruker denne regelen, mens senere steg bruker den vanlige regelen. Du kan for eksempel bruke en if-test på j inne i løkken. For eksempel gir slipp_streng(np.array([0.0, 0.0, 2.0, 0.0, 0.0]), 0.5, 1) nå [0, 0.5, 1, 0.5, 0]. Det skal gi [0, 0.25, 1.5, 0.25, 0]."
import numpy as np

def slipp_streng(start, nu, steg):
    n = len(start)
    forrige = start.copy()
    u = start.copy()
    for j in range(steg):
        ny = np.zeros(n)
        for i in range(1, n-1):
            D = u[i-1] - 2*u[i] + u[i+1]
            ny[i] = 2*u[i] - forrige[i] + nu**2*D
        forrige = u
        u = ny
    return u

## TESTS ##
assert (lambda r, f: (isinstance(r, (list, tuple)) or (isinstance(r, __import__("numpy").ndarray) and r.ndim == 1)) and len(r) == len(f) and all(isinstance(e, __import__("numbers").Real) and not isinstance(e, bool) and abs(e - g) < 1e-8 for e, g in zip(r, f)))(slipp_streng(__import__("numpy").array([0.0, 0.0, 2.0, 0.0, 0.0]), 0.5, 1), [0, 0.25, 1.5, 0.25, 0]), "I første steg fra ro gjelder N = M + (ν²/2)D. `slipp_streng(np.array([0.0, 0.0, 2.0, 0.0, 0.0]), 0.5, 1)` skal gi [0, 0.25, 1.5, 0.25, 0]."
assert (lambda r, f: (isinstance(r, (list, tuple)) or (isinstance(r, __import__("numpy").ndarray) and r.ndim == 1)) and len(r) == len(f) and all(isinstance(e, __import__("numbers").Real) and not isinstance(e, bool) and abs(e - g) < 1e-8 for e, g in zip(r, f)))(slipp_streng(__import__("numpy").array([0.0, 0.0, 2.0, 0.0, 0.0]), 1, 1), [0, 1, 0, 1, 0]), "Med ν = 1 gir første steg gjennomsnittet av naboene, som i fane 6.1. `slipp_streng(np.array([0.0, 0.0, 2.0, 0.0, 0.0]), 1, 1)` skal gi [0, 1, 0, 1, 0]."
assert (lambda r, f: (isinstance(r, (list, tuple)) or (isinstance(r, __import__("numpy").ndarray) and r.ndim == 1)) and len(r) == len(f) and all(isinstance(e, __import__("numbers").Real) and not isinstance(e, bool) and abs(e - g) < 1e-8 for e, g in zip(r, f)))(slipp_streng(__import__("numpy").array([0.0, 0.0, 2.0, 0.0, 0.0]), 0.5, 2), [0, 0.75, 0.375, 0.75, 0]), "Andre steg bruker den vanlige regelen N = 2M - F + ν²D, med startformen som F. `slipp_streng(np.array([0.0, 0.0, 2.0, 0.0, 0.0]), 0.5, 2)` skal gi [0, 0.75, 0.375, 0.75, 0]."
assert (lambda r, f: (isinstance(r, (list, tuple)) or (isinstance(r, __import__("numpy").ndarray) and r.ndim == 1)) and len(r) == len(f) and all(isinstance(e, __import__("numbers").Real) and not isinstance(e, bool) and abs(e - g) < 1e-8 for e, g in zip(r, f)))(slipp_streng(__import__("numpy").array([0.0, 0.0, 0.0, 1.0, 2.0, 1.0, 0.0, 0.0, 0.0]), 1, 6), [0, -0.5, -1, -0.5, 0, -0.5, -1, -0.5, 0]), "Toppene reflekteres ved de faste endene og kommer tilbake med motsatt fortegn, som i fane 6.3. `slipp_streng(np.array([0.0, 0.0, 0.0, 1.0, 2.0, 1.0, 0.0, 0.0, 0.0]), 1, 6)` skal gi [0, -0.5, -1, -0.5, 0, -0.5, -1, -0.5, 0]."
assert (lambda r, f: (isinstance(r, (list, tuple)) or (isinstance(r, __import__("numpy").ndarray) and r.ndim == 1)) and len(r) == len(f) and all(isinstance(e, __import__("numbers").Real) and not isinstance(e, bool) and abs(e - g) < 1e-8 for e, g in zip(r, f)))(slipp_streng(__import__("numpy").array([0.0, 0.0, 2.0, 0.0, 0.0]), 0.5, 3), [0, 0.96875, -0.5625, 0.96875, 0]), "Fra og med andre steg skal hvert steg bruke den vanlige regelen. `slipp_streng(np.array([0.0, 0.0, 2.0, 0.0, 0.0]), 0.5, 3)` skal gi [0, 0.96875, -0.5625, 0.96875, 0]."

## RIGHT ##
import numpy as np

def slipp_streng(start, nu, steg):
    n = len(start)
    forrige = start.copy()
    u = start.copy()
    for j in range(steg):
        ny = np.zeros(n)
        for i in range(1, n-1):
            D = u[i-1] - 2*u[i] + u[i+1]
            if j == 0:
                ny[i] = u[i] + nu**2/2*D
            else:
                ny[i] = 2*u[i] - forrige[i] + nu**2*D
        forrige = u
        u = ny
    return u

## WRONG ##
import numpy as np

def slipp_streng(start, nu, steg):
    n = len(start)
    forrige = start.copy()
    u = start.copy()
    for j in range(steg):
        ny = np.zeros(n)
        for i in range(1, n-1):
            D = u[i-1] - 2*u[i] + u[i+1]
            ny[i] = u[i] + nu**2/2*D
        forrige = u
        u = ny
    return u
```
#### 6. Følg toppene

Tenk deg animasjonen fra fane 6.3 med `topp = 3`. Finn ut hvordan strengen ser ut etter 2, 5, 10 og 20 sekunder.

```{.math-exercise}
#| label: pde-string-pulse-snapshots
#| partial-credit: true
#| tests: |
#|   - name: the right description at each time
#|     answers: {bilde: {Strengen: [split, daltopp, dal7, topp3]}}
#|     expect: correct
#|   - name: no change of sign at the fixed ends at 10 s
#|     answers: {bilde: {Strengen: [split, daltopp, topp7, topp3]}}
#|     expect: partial
#|   - name: the two troughs meet in the middle
#|     answers: {bilde: {Strengen: [split, daltopp, dal5, topp3]}}
#|     expect: partial
#|   - name: both tops reflected after 5 s
#|     answers: {bilde: {Strengen: [split, daler, dal7, topp3]}}
#|     expect: partial
#|   - name: the times mixed up
#|     answers: {bilde: {Strengen: [dal7, split, topp3, daltopp]}}
#|     expect: wrong
#|   - name: the first four items dragged in list order
#|     answers: {bilde: {Strengen: [dal5, topp3, daltopp, topp7]}}
#|     expect: wrong
Strengen er 10 m lang, endene står fast og $c=1$ m/s. Startformen er en trekant med høyde 2 cm og bredde 2 m, med toppen ved $x=3$ m. Vi slipper strengen fra ro. Dra riktig beskrivelse til hvert tidspunkt. Tre beskrivelser blir til overs.

::: {.parsons #bilde columns="Strengen" rows="4" index="Tid|$t=2$ s|$t=5$ s|$t=10$ s|$t=20$ s"}
- dal5: En bølgedal på 2 cm ved $x=5$ m
- topp3: En topp på 2 cm ved $x=3$ m
- daltopp: En bølgedal på 1 cm ved $x=2$ m og en topp på 1 cm ved $x=8$ m
- topp7: En topp på 2 cm ved $x=7$ m
- split: To topper på 1 cm ved $x=1$ m og $x=5$ m
- daler: To bølgedaler på 1 cm ved $x=2$ m og $x=8$ m
- dal7: En bølgedal på 2 cm ved $x=7$ m
:::
#| answer: {Strengen: [split, daltopp, dal7, topp3]}
```

### 7. Feilsøking – En streng som ikke svinger tilbake {#debugging}

**Startkoden har én feil.** Bruk **Kjør** for å prøve programmet. Denne oppgaven gir ikke poeng.

Strengen har fem punkter med faste ender. Den starter med en topp på 2 cm i midten og slippes uten starthastighet. De to første bildene er gitt. Her er $\nu=1$, så bølgen går ett mellomrom per tidssteg. Bruk regelen fra fane 6.2. Etter fire steg fra start skal toppen være tilbake i midten med motsatt fortegn. Etter rettingen kan du la løkken gå til og med steg 8. Da skal strengen ha samme form som ved start.

```{.pyodide-python}
#| label: pde-string-debug
#| task: "Strengen har fem punkter med faste ender. Den starter med en topp på 2 cm i midten og slippes uten starthastighet. De to første bildene er gitt. Her er ν=1, så bølgen går ett mellomrom per tidssteg. Bruk regelen fra fane 6.2. Etter fire steg fra start skal toppen være tilbake i midten med motsatt fortegn. Etter rettingen kan du la løkken gå til og med steg 8. Da skal strengen ha samme form som ved start. Hjelp studenten med å undersøke feilen uten å gi den rettede koden."
#| feedback-policy: basic-python
# Feilsøking. Startkoden har én feil.
forrige = [0, 0, 2, 0, 0]
u = [0, 1, 0, 1, 0]
for j in [2, 3, 4]:
    ny = [0, 0, 0, 0, 0]
    for i in range(1, 4):
        ny[i] = u[i-1] + u[i+1] + forrige[i]
    forrige = u
    u = ny
    print("Steg", j, u)
```
