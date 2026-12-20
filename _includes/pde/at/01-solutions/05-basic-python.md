### Løsninger og transport

De fem første oppgavene er uavhengige av hverandre. Bruk `return` for å gi svaret tilbake. **Sjekk** tester svaret ditt med flere verdier. I [oppgave 6](#debugging) skal du finne og rette en feil i et program.

**Oppgave 1–3 · Fyll ut funksjonen**

Behold linjen som begynner med `def`. Bytt ut `pass` med din egen kode. Behold innrykket på fire mellomrom.

#### 1. Hvor startet signalet?

Her finner du hvor en verdi på profilen startet, som i fane 1.2. Løsningen av transportligningen $u_t=c\,u_x$ er $u(x,t)=g(x+ct)$. Verdien i posisjon $x$ ved tiden $t$ er altså startprofilen $g$ i punktet $x+ct$. Fullfør `startpunkt(x, t, c)` slik at den returnerer dette punktet, $x+ct$, som et tall. Her er $x$, $t$ og $c$ vanlige tall. For eksempel skal `startpunkt(1, 2, 3)` gi 7. Verdien som ligger i $x=1$ ved $t=2$, startet altså i $x=7$. Når $c>0$, flytter profilen seg mot venstre.

```{.py-exercise}
#| label: pde-solutions-start-position
#| caption: Hvor startet signalet?
#| task: "Her finner du hvor en verdi på profilen startet, som i fane 1.2. Løsningen av transportligningen u_t = c u_x er u(x,t) = g(x + ct). Verdien i posisjon x ved tiden t er altså startprofilen g i punktet x + ct. Fullfør startpunkt(x, t, c) slik at den returnerer dette punktet, x + ct, som et tall. Her er x, t og c vanlige tall. For eksempel skal startpunkt(1, 2, 3) gi 7. Verdien som ligger i x = 1 ved t = 2, startet altså i x = 7. Når c > 0, flytter profilen seg mot venstre."
def startpunkt(x, t, c):
    # Returner punktet der verdien lå ved tiden 0.
    pass

## TESTS ##
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (7)) < 1e-8)(startpunkt(1, 2, 3)), "Løsningen er u(x,t) = g(x + ct). Tallet inni g er startpunktet. startpunkt(1, 2, 3) skal gi 7."
assert all((lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - forventet) < 1e-8)(startpunkt(*argumenter)) for argumenter, forventet in (((3, 0, 2), 3), ((4, 2, 0), 4))), "Når t = 0 eller c = 0, har ingenting flyttet seg. startpunkt(3, 0, 2) skal gi 3, og startpunkt(4, 2, 0) skal gi 4."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (-2)) < 1e-8)(startpunkt(-1, 0.5, -2)), "Med c < 0 går profilen mot høyre, så verdien kom fra venstre. startpunkt(-1, 0.5, -2) skal gi -2."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (1.5)) < 1e-8)(startpunkt(0, 0.5, 3)), "startpunkt(0, 0.5, 3) skal gi 1.5."

## RIGHT ##
def startpunkt(x, t, c):
    return x + c*t

## WRONG ##
def startpunkt(x, t, c):
    return x - c*t
```
#### 2. Profilen ved én tid

Her lager du én rad i tabellen fra animasjonen i fane 1.2, altså hele profilen ved én tid. Som der bruker vi startprofilen $g(s)=\sin s$. Fullfør `profil(t, c, n)` slik at den returnerer en NumPy-array med verdiene $u(x,t)=\sin(x+ct)$ i $n$ punkter $x$ fra $0$ til $2\pi$. Lag punktene med `np.linspace(0, 2*np.pi, n)`. Bruk så `np.sin` på hele arrayen. Da trenger du ingen løkke. Her er $n\ge 2$ et helt tall.

For eksempel gir `np.linspace(0, 2*np.pi, 5)` punktene $0$, $\pi/2$, $\pi$, $3\pi/2$ og $2\pi$. Derfor skal `profil(0, 1, 5)` gi 0, 1, 0, −1, 0, og `profil(np.pi/2, 1, 5)` skal gi 1, 0, −1, 0, 1. Profilen har flyttet seg $\pi/2$ mot venstre. Små avrundingsfeil, som `1.2e-16` i stedet for 0, er greit.

```{.py-exercise}
#| label: pde-solutions-profile-row
#| caption: Profilen ved én tid
#| task: "Her lager du én rad i tabellen fra animasjonen i fane 1.2, altså hele profilen ved én tid. Som der bruker vi startprofilen g(s) = sin s. Fullfør profil(t, c, n) slik at den returnerer en NumPy-array med verdiene u(x,t) = sin(x + ct) i n punkter x fra 0 til 2π. Lag punktene med np.linspace(0, 2*np.pi, n). Bruk så np.sin på hele arrayen. Da trenger du ingen løkke. Her er n ≥ 2 et helt tall. For eksempel gir np.linspace(0, 2*np.pi, 5) punktene 0, π/2, π, 3π/2 og 2π. Derfor skal profil(0, 1, 5) gi 0, 1, 0, −1, 0, og profil(np.pi/2, 1, 5) skal gi 1, 0, −1, 0, 1. Profilen har flyttet seg π/2 mot venstre. Små avrundingsfeil, som 1.2e-16 i stedet for 0, er greit."
import numpy as np

def profil(t, c, n):
    # Lag n punkter x fra 0 til 2π.
    # Regn ut profilen i alle punktene på én gang.
    # Returner arrayen.
    pass

## TESTS ##
assert (lambda resultat, fasit: (isinstance(resultat, (list, tuple)) or getattr(resultat, "shape", None) == (len(fasit),)) and len(resultat) == len(fasit) and all(isinstance(a, __import__("numbers").Real) and not isinstance(a, bool) and abs(a - b) < 1e-8 for a, b in zip(resultat, fasit)))(profil(__import__("math").pi/2, 1, 5), (1, 0, -1, 0, 1)), "Regn ut sin(x + ct) i hvert punkt x. profil(np.pi/2, 1, 5) skal gi fem tall, 1, 0, -1, 0, 1: profilen har flyttet seg π/2 mot venstre."
assert all((lambda resultat, fasit: (isinstance(resultat, (list, tuple)) or getattr(resultat, "shape", None) == (len(fasit),)) and len(resultat) == len(fasit) and all(isinstance(a, __import__("numbers").Real) and not isinstance(a, bool) and abs(a - b) < 1e-8 for a, b in zip(resultat, fasit)))(profil(0, c, n), [__import__("math").sin(2*__import__("math").pi*j/(n - 1)) for j in range(n)]) for c, n in ((1, 5), (2, 9), (-1, 2))), "Du skal ha n tall, ett for hvert punkt fra np.linspace(0, 2*np.pi, n). Ved t = 0 er profilen sin x, så profil(0, 1, 5) skal gi 0, 1, 0, -1, 0."
assert (lambda resultat, fasit: (isinstance(resultat, (list, tuple)) or getattr(resultat, "shape", None) == (len(fasit),)) and len(resultat) == len(fasit) and all(isinstance(a, __import__("numbers").Real) and not isinstance(a, bool) and abs(a - b) < 1e-8 for a, b in zip(resultat, fasit)))(profil(__import__("math").pi/4, 2, 3), (1, -1, 1)), "Husk faktoren c foran t. profil(np.pi/4, 2, 3) skal gi 1, -1, 1."
assert (lambda resultat, fasit: (isinstance(resultat, (list, tuple)) or getattr(resultat, "shape", None) == (len(fasit),)) and len(resultat) == len(fasit) and all(isinstance(a, __import__("numbers").Real) and not isinstance(a, bool) and abs(a - b) < 1e-8 for a, b in zip(resultat, fasit)))(profil(1, -1, 9), [__import__("math").sin(2*__import__("math").pi*j/8 - 1) for j in range(9)]), "Med c < 0 går profilen mot høyre. profil(1, -1, 9) skal gi sin(x - 1) i de 9 punktene."
assert (lambda resultat, fasit: (isinstance(resultat, (list, tuple)) or getattr(resultat, "shape", None) == (len(fasit),)) and len(resultat) == len(fasit) and all(isinstance(a, __import__("numbers").Real) and not isinstance(a, bool) and abs(a - b) < 1e-8 for a, b in zip(resultat, fasit)))(profil(0.5, 3, 4), [__import__("math").sin(2*__import__("math").pi*j/3 + 1.5) for j in range(4)]), "profil(0.5, 3, 4) skal gi sin(x + 1.5) i de 4 punktene 0, 2π/3, 4π/3 og 2π."

## RIGHT ##
import numpy as np

def profil(t, c, n):
    x = np.linspace(0, 2*np.pi, n)
    return np.sin(x + c*t)

## WRONG ##
import numpy as np

def profil(t, c, n):
    x = np.linspace(0, 2*np.pi, n)
    return np.sin(x - c*t)
```
#### 3. Eulers metode steg for steg

Her regner du ut tallene fra Eulers metode i fane 1.1. Der ser vi at tallene kan vokse, selv om løsningen av $y'=-100y$ avtar. Med tidssteg $h$ gir ett steg

$$
y_{k+1}=y_k-h\cdot 100\,y_k.
$$

Fullfør `euler_liste(y0, h, n)` slik at den starter med `y0`, tar $n$ steg og returnerer en liste med alle de $n+1$ tallene $y_0, y_1, \ldots, y_n$. Bruk en `for`-løkke med `range(n)`. Med `liste.append(y)` legger du tallet `y` bakerst i listen `liste`. Her er $h>0$, og $n\ge 0$ er et helt tall.

For eksempel skal `euler_liste(1, 0.1, 3)` gi `[1, -9.0, 81.0, -729.0]`. Hvert steg ganger med $1-0{,}1\cdot 100=-9$, som i fane 1.1. Med et mindre steg avtar tallene: `euler_liste(2, 0.001, 2)` skal gi `[2, 1.8, 1.62]`.

```{.py-exercise}
#| label: pde-solutions-euler-list
#| caption: Eulers metode steg for steg
#| task: "Her regner du ut tallene fra Eulers metode i fane 1.1. Der ser vi at tallene kan vokse, selv om løsningen av y' = -100y avtar. Med tidssteg h gir ett steg y_(k+1) = y_k - h*100*y_k. Fullfør euler_liste(y0, h, n) slik at den starter med y0, tar n steg og returnerer en liste med alle de n + 1 tallene y_0, y_1, ..., y_n. Bruk en for-løkke med range(n). Med liste.append(y) legger du tallet y bakerst i listen liste. Her er h > 0, og n ≥ 0 er et helt tall. For eksempel skal euler_liste(1, 0.1, 3) gi [1, -9.0, 81.0, -729.0]. Hvert steg ganger med 1 - 0,1*100 = -9, som i fane 1.1. Med et mindre steg avtar tallene. euler_liste(2, 0.001, 2) skal gi [2, 1.8, 1.62]."
def euler_liste(y0, h, n):
    # Lag en liste som bare inneholder startverdien.
    # Ta n steg. Regn ut ny y fra forrige y, og legg den bakerst i listen.
    # Returner listen.
    pass

## TESTS ##
assert (lambda resultat, fasit: (isinstance(resultat, (list, tuple)) or getattr(resultat, "shape", None) == (len(fasit),)) and len(resultat) == len(fasit) and all(isinstance(a, __import__("numbers").Real) and not isinstance(a, bool) and abs(a - b) < 1e-8 for a, b in zip(resultat, fasit)))(euler_liste(1, 0.1, 3), (1, -9, 81, -729)), "Hvert nytt tall regnes ut fra det forrige med y_(k+1) = y_k - h*100*y_k. euler_liste(1, 0.1, 3) skal gi [1, -9, 81, -729]."
assert (lambda lang, tom: (isinstance(lang, (list, tuple)) or getattr(lang, "shape", None) == (5,)) and len(lang) == 5 and (isinstance(tom, (list, tuple)) or getattr(tom, "shape", None) == (1,)) and len(tom) == 1 and isinstance(tom[0], __import__("numbers").Real) and abs(tom[0] - 5) < 1e-8)(euler_liste(2, 0.01, 4), euler_liste(5, 0.02, 0)), "Listen skal ha n + 1 tall og begynne med y0. euler_liste(2, 0.01, 4) skal gi 5 tall, og euler_liste(5, 0.02, 0) skal gi [5]."
assert (lambda resultat, fasit: (isinstance(resultat, (list, tuple)) or getattr(resultat, "shape", None) == (len(fasit),)) and len(resultat) == len(fasit) and all(isinstance(a, __import__("numbers").Real) and not isinstance(a, bool) and abs(a - b) < 1e-8 for a, b in zip(resultat, fasit)))(euler_liste(2, 0.001, 2), (2, 1.8, 1.62)), "Med et lite steg avtar tallene. euler_liste(2, 0.001, 2) skal gi [2, 1.8, 1.62]."
assert (lambda resultat, fasit: (isinstance(resultat, (list, tuple)) or getattr(resultat, "shape", None) == (len(fasit),)) and len(resultat) == len(fasit) and all(isinstance(a, __import__("numbers").Real) and not isinstance(a, bool) and abs(a - b) < 1e-8 for a, b in zip(resultat, fasit)))(euler_liste(3, 0.02, 4), (3, -3, 3, -3, 3)), "Med h = 0.02 ganger hvert steg med 1 - 0.02*100 = -1. euler_liste(3, 0.02, 4) skal gi [3, -3, 3, -3, 3]."

## RIGHT ##
def euler_liste(y0, h, n):
    y = y0
    liste = [y]
    for k in range(n):
        y = y - h*100*y
        liste.append(y)
    return liste

## WRONG ##
def euler_liste(y0, h, n):
    y = y0
    liste = [y]
    for k in range(n):
        y = -h*100*y
        liste.append(y)
    return liste
```
**Oppgave 4–5 · Endre startkoden**

#### 4. Bilder til animasjonen

Programmet lager bildene til en animasjon som i fane 1.2. Bilde nummer $i$ skal være profilen $u(x,t_i)=\sin(x+c\,t_i)$ ved tiden $t_i=i\cdot dt$, for $i=0, 1, \ldots, n-1$. Punktene $x$ er de 9 tallene fra `np.linspace(0, 2*np.pi, 9)`. `bilder(c, dt, n)` returnerer en liste med $n$ NumPy-arrayer, én for hvert bilde. Her er $dt>0$, og $n\ge 1$ er et helt tall. Bilde nummer 0 skal altså være startprofilen $\sin x$.

Nå kommer hvert bilde ett tidssteg for sent. Det første bildet viser profilen ved $t=dt$ i stedet for ved $t=0$. Følg verdien av `t` gjennom de to første rundene i løkken. Endre så programmet slik at bilde nummer $i$ hører til tiden $i\cdot dt$. For eksempel skal `bilder(1, np.pi/2, 3)` gi bildene ved $t=0$, $\pi/2$ og $\pi$. Det første tallet i hvert bilde er $\sin(0+ct)$, så det skal være 0, 1 og 0. Startkoden gir 1, 0 og −1.

```{.py-exercise}
#| label: pde-solutions-animation-frames
#| caption: Bilder til animasjonen
#| task: "Programmet lager bildene til en animasjon som i fane 1.2. Bilde nummer i skal være profilen u(x, t_i) = sin(x + c t_i) ved tiden t_i = i*dt, for i = 0, 1, ..., n - 1. Punktene x er de 9 tallene fra np.linspace(0, 2*np.pi, 9). bilder(c, dt, n) returnerer en liste med n NumPy-arrayer, én for hvert bilde. Her er dt > 0, og n ≥ 1 er et helt tall. Bilde nummer 0 skal altså være startprofilen sin x. Nå kommer hvert bilde ett tidssteg for sent. Det første bildet viser profilen ved t = dt i stedet for ved t = 0. Følg verdien av t gjennom de to første rundene i løkken. Endre så programmet slik at bilde nummer i hører til tiden i*dt. For eksempel skal bilder(1, np.pi/2, 3) gi bildene ved t = 0, π/2 og π. Det første tallet i hvert bilde er sin(0 + ct), så det skal være 0, 1 og 0. Startkoden gir 1, 0 og −1."
import numpy as np

def bilder(c, dt, n):
    x = np.linspace(0, 2*np.pi, 9)
    liste = []
    t = 0
    for i in range(n):
        t = t + dt
        u = np.sin(x + c*t)
        liste.append(u)
    return liste

## TESTS ##
assert (lambda resultat, tider: (isinstance(resultat, (list, tuple)) or getattr(resultat, "ndim", None) == 2) and len(resultat) == len(tider) and all((isinstance(rad, (list, tuple)) or getattr(rad, "shape", None) == (9,)) and len(rad) == 9 and all(isinstance(a, __import__("numbers").Real) and not isinstance(a, bool) and abs(a - __import__("math").sin(2*__import__("math").pi*j/8 + 1*t)) < 1e-8 for j, a in enumerate(rad)) for rad, t in zip(resultat, tider)))(bilder(1, __import__("math").pi/2, 3), (0, __import__("math").pi/2, __import__("math").pi)), "Bilde nummer 0 skal være startprofilen ved t = 0. bilder(1, np.pi/2, 3) skal gi bildene ved t = 0, π/2 og π. Det første tallet i bildene skal være 0, 1 og 0."
assert all((lambda resultat: (isinstance(resultat, (list, tuple)) or getattr(resultat, "ndim", None) == 2) and len(resultat) == n and all((isinstance(rad, (list, tuple)) or getattr(rad, "shape", None) == (9,)) and len(rad) == 9 and all(isinstance(a, __import__("numbers").Real) and not isinstance(a, bool) and (c != 0 or abs(a - __import__("math").sin(2*__import__("math").pi*j/8)) < 1e-8) for j, a in enumerate(rad)) for rad in resultat))(bilder(c, dt, n)) for c, dt, n in ((2, 0.1, 4), (0, 0.3, 2), (1, 0.5, 1))), "Listen skal ha n bilder med 9 tall i hvert. bilder(2, 0.1, 4) skal gi 4 bilder. Med c = 0 står profilen stille, så alle bildene i bilder(0, 0.3, 2) skal være sin x."
assert (lambda resultat: (isinstance(resultat, (list, tuple)) or getattr(resultat, "ndim", None) == 2) and len(resultat) == 4 and (isinstance(resultat[0], (list, tuple)) or getattr(resultat[0], "shape", None) == (9,)) and len(resultat[0]) == 9 and all(isinstance(a, __import__("numbers").Real) and not isinstance(a, bool) and abs(a - __import__("math").sin(2*__import__("math").pi*j/8)) < 1e-8 for j, a in enumerate(resultat[0])))(bilder(2, 0.1, 4)), "Det første bildet skal være startprofilen. bilder(2, 0.1, 4)[0] skal gi sin x i de 9 punktene."
assert (lambda resultat: (isinstance(resultat, (list, tuple)) or getattr(resultat, "ndim", None) == 2) and len(resultat) == 4 and (isinstance(resultat[3], (list, tuple)) or getattr(resultat[3], "shape", None) == (9,)) and len(resultat[3]) == 9 and all(isinstance(a, __import__("numbers").Real) and not isinstance(a, bool) and abs(a - __import__("math").sin(2*__import__("math").pi*j/8 + 2*0.3)) < 1e-8 for j, a in enumerate(resultat[3])))(bilder(2, 0.1, 4)), "Bilde nummer 3 hører til tiden t = 3*0.1 = 0.3. bilder(2, 0.1, 4)[3] skal gi sin(x + 0.6)."
assert (lambda resultat: (isinstance(resultat, (list, tuple)) or getattr(resultat, "ndim", None) == 2) and len(resultat) == 5 and all((isinstance(rad, (list, tuple)) or getattr(rad, "shape", None) == (9,)) and len(rad) == 9 and all(isinstance(a, __import__("numbers").Real) and not isinstance(a, bool) and abs(a - __import__("math").sin(2*__import__("math").pi*j/8 - 0.5*i)) < 1e-8 for j, a in enumerate(rad)) for i, rad in enumerate(resultat)))(bilder(-1, 0.5, 5)), "Med c < 0 går profilen mot høyre. I bilder(-1, 0.5, 5) skal bilde nummer i være sin(x - 0.5*i)."

## RIGHT ##
import numpy as np

def bilder(c, dt, n):
    x = np.linspace(0, 2*np.pi, 9)
    liste = []
    t = 0
    for i in range(n):
        u = np.sin(x + c*t)
        liste.append(u)
        t = t + dt
    return liste

## WRONG ##
import numpy as np

def bilder(c, dt, n):
    x = np.linspace(0, 2*np.pi, 9)
    liste = []
    t = 0
    for i in range(n):
        u = np.sin(x + c*t)
        liste.append(u)
        t = dt
    return liste
```
#### 5. Er det en løsning?

Programmet sjekker ved innsetting, som i fane 1.1, om funksjonen $u(x,t)=\sin(x+kt)$ løser transportligningen $u_t=c\,u_x$ fra fane 1.2. Her er $k$ og $c$ vanlige tall. Rutenettet lages med `np.linspace` og `np.meshgrid`, som i fane 1.1 og 1.2. `X` og `T` er tabeller med 5 rader, én for hver tid $t$ fra 0 til 1, og 9 kolonner, én for hvert punkt $x$ fra 0 til $2\pi$. Programmet regner ut $u_t$ og $u_x$ i alle punktene og returnerer resten $u_t-c\,u_x$ som en NumPy-array. Er resten null i alle punktene, løser $u$ ligningen.

Startkoden har glemt den indre deriverte i én av linjene for `ut` og `ux`. Nå blir resten null når $c=1$, uansett hva $k$ er. Deriver $\sin(x+kt)$ med hensyn på $t$ og med hensyn på $x$, slik vi deriverer i eksempel 2 i fane 1.1, og rett linjen som er feil. Da blir resten null akkurat når $k=c$. Behold rutenettet. For eksempel skal `rest(2, 2)` gi bare nuller, fordi $\sin(x+2t)$ løser $u_t=2u_x$. `rest(2, 1)[0, 0]` er resten i punktet $(x,t)=(0,0)$. Den skal være 1, men startkoden gir 0.

```{.py-exercise}
#| label: pde-solutions-transport-residual
#| caption: Er det en løsning?
#| task: "Programmet sjekker ved innsetting, som i fane 1.1, om funksjonen u(x,t) = sin(x + kt) løser transportligningen u_t = c u_x fra fane 1.2. Her er k og c vanlige tall. Rutenettet lages med np.linspace og np.meshgrid, som i fane 1.1 og 1.2. X og T er tabeller med 5 rader, én for hver tid t fra 0 til 1, og 9 kolonner, én for hvert punkt x fra 0 til 2π. Programmet regner ut u_t og u_x i alle punktene og returnerer resten u_t - c u_x som en NumPy-array. Er resten null i alle punktene, løser u ligningen. Startkoden har glemt den indre deriverte i én av linjene for ut og ux. Nå blir resten null når c = 1, uansett hva k er. Deriver sin(x + kt) med hensyn på t og med hensyn på x, slik vi deriverer i eksempel 2 i fane 1.1, og rett linjen som er feil. Da blir resten null akkurat når k = c. Behold rutenettet. For eksempel skal rest(2, 2) gi bare nuller, fordi sin(x + 2t) løser u_t = 2u_x. rest(2, 1)[0, 0] er resten i punktet (x,t) = (0,0). Den skal være 1, men startkoden gir 0."
import numpy as np

def rest(k, c):
    x = np.linspace(0, 2*np.pi, 9)
    t = np.linspace(0, 1, 5)
    X, T = np.meshgrid(x, t)
    ut = np.cos(X + k*T)
    ux = np.cos(X + k*T)
    return ut - c*ux

## TESTS ##
assert (lambda np: (lambda X, T, resultat: np.shape(resultat) == (5, 9) and np.allclose(resultat, 0*X, rtol=0, atol=1e-8))(*np.meshgrid(np.linspace(0, 2*np.pi, 9), np.linspace(0, 1, 5)), rest(2, 2)))(__import__("numpy")), "Deriver sin(x + kt) med hensyn på t, og husk den indre deriverte. rest(2, 2) skal gi bare nuller, fordi sin(x + 2t) løser u_t = 2u_x."
assert (lambda np: (lambda X, T: np.shape(rest(1, 1)) == (5, 9) and np.allclose(rest(1, 1), 0*X, rtol=0, atol=1e-8) and np.shape(rest(1, 3)) == (5, 9) and np.allclose(rest(1, 3), -2*np.cos(X + T), rtol=0, atol=1e-8))(*np.meshgrid(np.linspace(0, 2*np.pi, 9), np.linspace(0, 1, 5))))(__import__("numpy")), "Behold rutenettet med 5 rader og 9 kolonner. rest(1, 1) skal gi bare nuller, og rest(1, 3) skal gi -2 i punktet (0, 0)."
assert (lambda np: (lambda X, T, resultat: np.shape(resultat) == (5, 9) and np.allclose(resultat, np.cos(X + 2*T), rtol=0, atol=1e-8))(*np.meshgrid(np.linspace(0, 2*np.pi, 9), np.linspace(0, 1, 5)), rest(2, 1)))(__import__("numpy")), "sin(x + 2t) løser ikke u_t = u_x. rest(2, 1) skal gi 1 i punktet (0, 0), ikke 0."
assert (lambda np: (lambda X, T, resultat: np.shape(resultat) == (5, 9) and np.allclose(resultat, 0*X, rtol=0, atol=1e-8))(*np.meshgrid(np.linspace(0, 2*np.pi, 9), np.linspace(0, 1, 5)), rest(-2, -2)))(__import__("numpy")), "Med k = c = -2 er u en løsning. rest(-2, -2) skal gi bare nuller."
assert (lambda np: (lambda X, T, resultat: np.shape(resultat) == (5, 9) and np.allclose(resultat, 3*np.cos(X + 3*T), rtol=0, atol=1e-8))(*np.meshgrid(np.linspace(0, 2*np.pi, 9), np.linspace(0, 1, 5)), rest(3, 0)))(__import__("numpy")), "Med c = 0 er resten bare u_t. rest(3, 0) skal gi 3 i punktet (0, 0)."

## RIGHT ##
import numpy as np

def rest(k, c):
    x = np.linspace(0, 2*np.pi, 9)
    t = np.linspace(0, 1, 5)
    X, T = np.meshgrid(x, t)
    ut = k*np.cos(X + k*T)
    ux = np.cos(X + k*T)
    return ut - c*ux

## WRONG ##
import numpy as np

def rest(k, c):
    x = np.linspace(0, 2*np.pi, 9)
    t = np.linspace(0, 1, 5)
    X, T = np.meshgrid(x, t)
    ut = np.cos(X + k*T)
    ux = k*np.cos(X + k*T)
    return ut - c*ux
```
### 6. Feilsøking – hvilken vei går bølgen? {#debugging}

**Startkoden inneholder én feil.** Bruk **Kjør** for å undersøke hva som skjer. Du kan endre og kjøre koden så mange ganger du vil.

En sensor følger en bølgetopp. Ved $t=0$ er høyden $u(x,0)=e^{-x^2}$. Vi skal løse $u_t=2u_x$ på hele tallinjen. Koden gir riktig startprofil, men beveger toppen seg riktig vei?

Se på `x` og `start` før du kjører programmet. Hvilken $x$-verdi gir størst høyde ved start? Ved $t=0{,}5$ skal toppen ha flyttet seg. Skal den ligge til venstre eller til høyre for startposisjonen?

Finn hvor toppen skal ligge ved $t=0{,}5$. Rett uttrykket for løsningen og kjør på nytt. Kontroller også ved $t=0{,}25$.

```{.pyodide-python}
#| label: pde-solutions-debug
#| task: Undersøk om bølgetoppen beveger seg slik transportligningen krever. Bruk oppgaveteksten og elevens nåværende kode. Gi et hint uten å skrive rettingen. Hvis feilen allerede er rettet, bekreft det og foreslå en kontroll.
#| feedback-policy: basic-python
# Feilsøking 1. Startkoden har én feil.
def bolgetopp(t):
    import numpy as np
    import matplotlib.pyplot as plt

    x = np.linspace(-3, 3, 601)
    start = np.exp(-x**2)
    u = np.exp(-(x - 2*t)**2)

    fig, ax = plt.subplots()
    ax.plot(x, start, "--", label="Start")
    ax.plot(x, u, label=f"t = {t}")
    ax.set(xlabel="x", ylabel="Høyde")
    ax.legend()
    plt.show()
    return x[np.argmax(u)]

print("Toppen ligger ved x =", bolgetopp(0.5))
```
