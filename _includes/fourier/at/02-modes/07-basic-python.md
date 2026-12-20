I oppgave 1–3 skriver du selv det som skal stå i stedet for `pass`. Bruk `return` for å gi tilbake et tall. I oppgave 4 og 5 endrer du koden som står der. Hver oppgave kjøres for seg. I [oppgave 6](#debugging) skal du finne og rette en feil i et program.

#### 1. Odde utvidelse

I fane 2.1 speiler vi en kurve som er gitt for $0<x<1$, slik at vi får en odde funksjon på $-1<x<1$. Her er kurven $f(x)=x^2$. Fullfør `odde(x)` slik at den returnerer verdien av den odde utvidelsen i punktet `x` som et tall. Regelen er: Hvis $0\le x<1$, er verdien $f(x)=x^2$. Hvis $-1<x<0$, er verdien $-f(-x)$. Bruk `if` og `else` for å velge regel. For eksempel skal `odde(-0.5)` gi $-0{,}25$, og `odde(0.5)` skal gi $0{,}25$.

```{.py-exercise}
#| label: fourier-modes-odd-extension
#| caption: Odde utvidelse
#| task: "I fane 2.1 speiler vi en kurve som er gitt for 0 < x < 1, slik at vi får en odde funksjon på -1 < x < 1. Her er kurven f(x) = x^2. Fullfør odde(x) slik at den returnerer verdien av den odde utvidelsen i punktet x som et tall. Regelen er: Hvis 0 ≤ x < 1, er verdien f(x) = x^2. Hvis -1 < x < 0, er verdien -f(-x). Bruk if og else for å velge regel. For eksempel skal odde(-0.5) gi -0,25, og odde(0.5) skal gi 0,25."
def odde(x):
    # Sjekk om x er negativ.
    # Velg regelen som passer, og returner verdien.
    pass

## TESTS ##
assert (lambda p: all(isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in p))([(odde(-0.5), -0.25), (odde(0.5), 0.25)]), "For negative x er verdien -f(-x), så den blir negativ. `odde(-0.5)` skal gi -0.25, og `odde(0.5)` skal gi 0.25."
assert (lambda p: all(isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in p))([(odde(x), x**2) for x in (0, 0.2, 0.9)]), "For 0 ≤ x < 1 skal du beholde f(x) = x². `odde(0.2)` skal gi 0.04, og `odde(0)` skal gi 0."
assert (lambda p: all(isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and isinstance(w, __import__('numbers').Real) and not isinstance(w, bool) and abs(v + w) < 1e-8 for v, w in p))([(odde(-x), odde(x)) for x in (0.1, 0.3, 0.8)]), "En odde funksjon har odde(-x) = -odde(x). `odde(-0.3)` skal gi -0.09 når `odde(0.3)` gir 0.09."
assert (lambda p: all(isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in p))([(odde(-0.75), -0.5625), (odde(-0.1), -0.01)]), "Sjekk den negative siden: `odde(-0.75)` skal gi -0.5625, og `odde(-0.1)` skal gi -0.01."

## RIGHT ##
def odde(x):
    if x < 0:
        return -x**2
    else:
        return x**2

## WRONG ##
def odde(x):
    return x**2
```
#### 2. Summen for firkantbølgen

I fane 2.2 bygger vi opp firkantbølgen ved å legge sammen sinusledd i en løkke. Firkantbølgen er den odde utvidelsen av $f(x)=1$, og bare odde $n$ er med. Leddet for $n$ er
$$
\frac{4\sin(n\pi x)}{n\pi},\qquad n=1,3,5,\ldots
$$
Fullfør `firkantsum(x, N)` slik at den returnerer summen av de `N` første leddene, altså $n=1,3,\ldots,2N-1$, som et tall. Bruk en `for`-løkke over `range(1, 2*N, 2)` som i fane 2.2, og bruk `np.sin` og `np.pi`. Her er `x` et tall og `N` et helt tall med $N\ge1$. For eksempel skal `firkantsum(0.5, 2)` gi $\frac{4}{\pi}\sin\frac{\pi}{2}+\frac{4}{3\pi}\sin\frac{3\pi}{2}=\frac{8}{3\pi}\approx0{,}8488$.

```{.py-exercise}
#| label: fourier-modes-square-partial-sum
#| caption: Summen for firkantbølgen
#| task: "I fane 2.2 bygger vi opp firkantbølgen ved å legge sammen sinusledd i en løkke. Firkantbølgen er den odde utvidelsen av f(x) = 1, og bare odde n er med. Leddet for n er 4 sin(nπx)/(nπ) for n = 1, 3, 5, ... Fullfør firkantsum(x, N) slik at den returnerer summen av de N første leddene, altså n = 1, 3, ..., 2N-1, som et tall. Bruk en for-løkke over range(1, 2*N, 2) som i fane 2.2, og bruk np.sin og np.pi. Her er x et tall og N et helt tall med N ≥ 1. For eksempel skal firkantsum(0.5, 2) gi (4/π) sin(π/2) + (4/(3π)) sin(3π/2) = 8/(3π) ≈ 0,8488."
import numpy as np

def firkantsum(x, N):
    # Start med summen 0.
    # Gå gjennom n = 1, 3, ..., 2N-1 og legg til leddet for hver n.
    # Returner summen.
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.8488263631567752)) < 1e-8)(firkantsum(0.5, 2)), "Med N = 2 er leddene n = 1 og n = 3. Legg hvert ledd til summen inne i løkken. `firkantsum(0.5, 2)` skal gi 8/(3π) ≈ 0.8488."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (1.2004217548761416)) < 1e-8)(firkantsum(0.25, 2)), "Bare odde n skal være med. `firkantsum(0.25, 2)` skal gi omtrent 1.2004."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (1.0203584916447201)) < 1e-8)(firkantsum(0.25, 3)), "N er antall ledd, så N = 3 gir n = 1, 3 og 5. `firkantsum(0.25, 3)` skal gi omtrent 1.0204."
assert (lambda p: all(isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in p))([(firkantsum(0.5, 1), 1.2732395447351628), (firkantsum(-0.3, 10), -0.9608509078354212)]), "`firkantsum(0.5, 1)` skal gi 4/π ≈ 1.2732, og `firkantsum(-0.3, 10)` skal gi omtrent -0.9609."

## RIGHT ##
import numpy as np

def firkantsum(x, N):
    s = 0
    for n in range(1, 2*N, 2):
        s = s + 4*np.sin(n*np.pi*x)/(n*np.pi)
    return s

## WRONG ##
import numpy as np

def firkantsum(x, N):
    s = 0
    for n in range(1, N+1):
        s = s + 4*np.sin(n*np.pi*x)/(n*np.pi)
    return s
```
#### 3. Koeffisientene for trekanten

I fane 2.3 fant vi sinuskoeffisientene for en streng som er trukket opp en fjerdedel av veien fra venstre ende:
$$
b_n=\frac{8\sin(n\pi/4)}{3\pi n^2},\qquad n=1,2,3,\ldots
$$
Fullfør `trekant(N)` slik at den returnerer en NumPy-array med de `N` første koeffisientene $b_1,b_2,\ldots,b_N$. Lag først en NumPy-array `n` med de hele tallene $1,2,\ldots,N$. Bruk `np.arange(start, stopp)`. Den gir de hele tallene fra `start` til og med `stopp-1`, så tallet `stopp` er ikke med. Regn så ut alle koeffisientene på én gang med `np.sin` og `np.pi`, slik vi regner med hele arrayen `x` i fane 2.3. Her er `N` et helt tall med $N\ge1$. For eksempel skal `trekant(4)` gi omtrent `[0.6002, 0.2122, 0.0667, 0]`. Det fjerde tallet er null fordi $\sin(\pi)=0$. Python skriver det kanskje som et svært lite tall, for eksempel `6.5e-18`.

```{.py-exercise}
#| label: fourier-modes-triangle-coefficients
#| caption: Koeffisientene for trekanten
#| task: "I fane 2.3 fant vi sinuskoeffisientene for en streng som er trukket opp en fjerdedel av veien fra venstre ende: b_n = 8 sin(nπ/4)/(3π n^2) for n = 1, 2, 3, ... Fullfør trekant(N) slik at den returnerer en NumPy-array med de N første koeffisientene b_1, b_2, ..., b_N. Lag først en NumPy-array n med de hele tallene 1, 2, ..., N. Bruk np.arange(start, stopp). Den gir de hele tallene fra start til og med stopp-1, så tallet stopp er ikke med. Regn så ut alle koeffisientene på én gang med np.sin og np.pi, slik vi regner med hele arrayen x i fane 2.3. Her er N et helt tall med N ≥ 1. For eksempel skal trekant(4) gi omtrent [0.6002, 0.2122, 0.0667, 0]. Det fjerde tallet er null fordi sin(π) = 0. Python skriver det kanskje som et svært lite tall, for eksempel 6.5e-18."
import numpy as np

def trekant(N):
    # Lag en array med n = 1, 2, ..., N.
    # Regn ut b_n for alle n på én gang, og returner arrayen.
    pass

## TESTS ##
assert (lambda r: (isinstance(r, (list, tuple)) or getattr(r, 'ndim', None) == 1) and len(r) == 4 and all(isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in zip(r, [0.6002108774380707, 0.2122065907891938, 0.06669009749311898, 0])))(trekant(4)), "Koeffisientene starter på n = 1, ikke på n = 0. `trekant(4)` skal gi fire tall, omtrent [0.6002, 0.2122, 0.0667, 0]."
assert (lambda r: (isinstance(r, (list, tuple)) or getattr(r, 'ndim', None) == 1) and len(r) == 1 and all(isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in zip(r, [0.6002108774380707])))(trekant(1)), "`trekant(1)` skal gi bare b_1, altså én verdi omtrent 0.6002. Husk at `np.arange(start, stopp)` ikke tar med `stopp`."
assert (lambda r: (isinstance(r, (list, tuple)) or getattr(r, 'ndim', None) == 1) and len(r) == 8 and all(isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in zip(r, [0.6002108774380707, 0.2122065907891938, 0.06669009749311898, 0, -0.024008435097522828, -0.0235785100876882, -0.012249201580368792, 0])))(trekant(8)), "`trekant(8)` skal gi 8 tall. De fire siste er omtrent [-0.0240, -0.0236, -0.0122, 0]."
assert (lambda r: (isinstance(r, (list, tuple)) or getattr(r, 'ndim', None) == 1) and len(r) == 20 and all(isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - 8*__import__('math').sin(k*__import__('math').pi/4)/(3*__import__('math').pi*k**2)) < 1e-8 for k, v in zip(range(1, 21), r)))(trekant(20)), "`trekant(20)` skal gi 20 tall, der tall nummer n er 8 sin(nπ/4)/(3πn²). Husk n² i nevneren. Tall nummer 9 er omtrent 0.0074."

## RIGHT ##
import numpy as np

def trekant(N):
    n = np.arange(1, N+1)
    return 8*np.sin(n*np.pi/4)/(3*np.pi*n**2)

## WRONG ##
import numpy as np

def trekant(N):
    n = np.arange(1, N)
    return 8*np.sin(n*np.pi/4)/(3*np.pi*n**2)
```
#### 4. Strengen sluppet fra ro

Strengen i fane 2.4 er festet i begge ender og slippes fra ro. Startformen har sinuskoeffisientene $b_1,b_2,\ldots,b_N$. Da er utslaget
$$
u(x,t)=\sum_{n=1}^{N} b_n\sin(n\pi x)\cos(n\pi t).
$$
Funksjonen `streng(b, x, t)` får de $N$ koeffisientene i listen `b`, et sted `x` mellom 0 og 1 og en tid `t`. Den skal returnere utslaget $u(x,t)$ som et tall. Legg merke til at `b[0]` er $b_1$, `b[1]` er $b_2$ og så videre. Startkoden gir feil svar. Løkken går gjennom `n = 0, 1, ..., N-1` og ganger `b[n]` med $\sin(n\pi x)\cos(n\pi t)$. Startformen $g(x)=\sin(4\pi x)-3\sin(\pi x)$ fra fane 2.4 har `b = [-3, 0, 0, 1]`. Ved $t=0$ skal utslaget være lik startformen, så `streng([-3, 0, 0, 1], 0.5, 0)` skal gi $g(0{,}5)=-3$. Startkoden gir $-1$. Rett løkken slik at `b[0]` blir ganget med leddet for $n=1$, `b[1]` med leddet for $n=2$, og så videre. Alle tallene i listen skal være med.

```{.py-exercise}
#| label: fourier-modes-string-displacement
#| caption: Strengen sluppet fra ro
#| task: "Strengen i fane 2.4 er festet i begge ender og slippes fra ro. Startformen har sinuskoeffisientene b_1, b_2, ..., b_N. Da er utslaget u(x,t) = summen av b_n sin(nπx) cos(nπt) for n = 1, ..., N. Funksjonen streng(b, x, t) får de N koeffisientene i listen b, et sted x mellom 0 og 1 og en tid t. Den skal returnere utslaget u(x,t) som et tall. Legg merke til at b[0] er b_1, b[1] er b_2 og så videre. Startkoden gir feil svar. Løkken går gjennom n = 0, 1, ..., N-1 og ganger b[n] med sin(nπx) cos(nπt). Startformen g(x) = sin(4πx) - 3 sin(πx) fra fane 2.4 har b = [-3, 0, 0, 1]. Ved t = 0 skal utslaget være lik startformen, så streng([-3, 0, 0, 1], 0.5, 0) skal gi g(0,5) = -3. Startkoden gir -1. Rett løkken slik at b[0] blir ganget med leddet for n = 1, b[1] med leddet for n = 2, og så videre. Alle tallene i listen skal være med."
import numpy as np

def streng(b, x, t):
    u = 0
    for n in range(len(b)):
        u = u + b[n]*np.sin(n*np.pi*x)*np.cos(n*np.pi*t)
    return u

## TESTS ##
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (-3)) < 1e-8)(streng([-3, 0, 0, 1], 0.5, 0)), "`b[0]` er b_1 og hører til sin(πx). Ved t = 0 skal du få startformen: `streng([-3, 0, 0, 1], 0.5, 0)` skal gi -3."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (-0.6464466094067258)) < 1e-8)(streng([1, 2], 0.25, 1/3)), "Hvert ledd har sin egen n: b_1 hører til sin(πx) cos(πt) og b_2 til sin(2πx) cos(2πt). `streng([1, 2], 0.25, 1/3)` skal gi omtrent -0.6464."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (1)) < 1e-8)(streng([-3, 0, 0, 1], 0.125, 0.5)), "Ved t = 0,5 er bare den korte bølgen igjen, som i fane 2.4. `streng([-3, 0, 0, 1], 0.125, 0.5)` skal gi 1."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (0.7775819345574605)) < 1e-8)(streng([1, 0.5, 0.25], 0.3, 0.2)), "Alle tallene i listen skal være med, også det siste. `streng([1, 0.5, 0.25], 0.3, 0.2)` skal gi omtrent 0.7776."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (1)) < 1e-8)(streng([2], 0.5, 1/3)), "Listen kan ha bare ett tall. Da er u = b_1 sin(πx) cos(πt), og `streng([2], 0.5, 1/3)` skal gi 2·sin(π/2)·cos(π/3) = 1."

## RIGHT ##
import numpy as np

def streng(b, x, t):
    u = 0
    for n in range(1, len(b)+1):
        u = u + b[n-1]*np.sin(n*np.pi*x)*np.cos(n*np.pi*t)
    return u

## WRONG ##
import numpy as np

def streng(b, x, t):
    u = 0
    for n in range(1, len(b)):
        u = u + b[n-1]*np.sin(n*np.pi*x)*np.cos(n*np.pi*t)
    return u
```
#### 5. Varme i en stav

Staven i fane 2.5 har startprofilen $g(x)=x/2$, og endene holdes på referansetemperaturen. Sinuskoeffisientene er $b_n=(-1)^{n+1}/(n\pi)$. Med $N$ ledd er temperaturforskjellen
$$
u(x,t)=\sum_{n=1}^{N} b_n\sin(n\pi x)\,e^{-(n\pi)^2t}.
$$
Funksjonen `stav(x, t, N)` får en NumPy-array `x` med steder mellom 0 og 1, tiden $t\ge0$ og antall ledd $N\ge1$. Den skal returnere en NumPy-array med $u(x,t)$ for hvert sted i `x`. Startkoden regner ut tidsfaktoren `T` én gang, før løkken, med $n=1$. Da dempes alle leddene like raskt. Men hvert ledd skal ha sin egen tidsfaktor $e^{-(n\pi)^2t}$, slik at korte bølger dempes raskere enn lange. Rett programmet. For eksempel skal `stav(np.array([0.25, 0.5]), 0.01, 2)` gi omtrent `[0.0967, 0.2884]`, men startkoden gir `[0.0597, 0.2884]`. Ved $x=0{,}25$ er riktig svar $\frac{1}{\pi}\sin\frac{\pi}{4}\,e^{-\pi^2\cdot0{,}01}-\frac{1}{2\pi}\sin\frac{\pi}{2}\,e^{-4\pi^2\cdot0{,}01}\approx0{,}0967$.

```{.py-exercise}
#| label: fourier-modes-rod-temperature
#| caption: Varme i en stav
#| task: "Staven i fane 2.5 har startprofilen g(x) = x/2, og endene holdes på referansetemperaturen. Sinuskoeffisientene er b_n = (-1)^(n+1)/(nπ). Med N ledd er temperaturforskjellen u(x,t) = summen av b_n sin(nπx) e^(-(nπ)^2 t) for n = 1, ..., N. Funksjonen stav(x, t, N) får en NumPy-array x med steder mellom 0 og 1, tiden t ≥ 0 og antall ledd N ≥ 1. Den skal returnere en NumPy-array med u(x,t) for hvert sted i x. Startkoden regner ut tidsfaktoren T én gang, før løkken, med n = 1. Da dempes alle leddene like raskt. Men hvert ledd skal ha sin egen tidsfaktor e^(-(nπ)^2 t), slik at korte bølger dempes raskere enn lange. Rett programmet. For eksempel skal stav(np.array([0.25, 0.5]), 0.01, 2) gi omtrent [0.0967, 0.2884], men startkoden gir [0.0597, 0.2884]. Ved x = 0,25 er riktig svar (1/π) sin(π/4) e^(-π^2·0,01) - (1/(2π)) sin(π/2) e^(-4π^2·0,01) ≈ 0,0967."
import numpy as np

def stav(x, t, N):
    u = np.zeros_like(x)
    T = np.exp(-np.pi**2*t)
    for n in range(1, N+1):
        b = (-1)**(n+1)/(n*np.pi)
        u = u + b*np.sin(n*np.pi*x)*T
    return u

## TESTS ##
assert (lambda r: (isinstance(r, (list, tuple)) or getattr(r, 'ndim', None) == 1) and len(r) == 2 and all(isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in zip(r, [0.0966830582453171, 0.2883945042186314])))(stav(__import__('numpy').array([0.25, 0.5]), 0.01, 2)), "Hvert ledd skal ha sin egen tidsfaktor e^(-(nπ)²t). Regn den ut inne i løkken. `stav(np.array([0.25, 0.5]), 0.01, 2)` skal gi omtrent [0.0967, 0.2884]."
assert (lambda r: (isinstance(r, (list, tuple)) or getattr(r, 'ndim', None) == 1) and len(r) == 5 and all(isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in zip(r, [0, 0.12519384838543596, 0.24333534639334384, 0.26971950425250957, 0])))(stav(__import__('numpy').linspace(0, 1, 5), 0.02, 3)), "Hele nπ står i andre potens i eksponenten, så leddet for n = 3 får faktoren e^(-9π²t). `stav(np.linspace(0, 1, 5), 0.02, 3)` skal gi omtrent [0, 0.1252, 0.2433, 0.2697, 0]."
assert (lambda r: (isinstance(r, (list, tuple)) or getattr(r, 'ndim', None) == 1) and len(r) == 3 and all(isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in zip(r, [0.03752826175550741, 0.16313440528648887, 0.36916153515622935])))(stav(__import__('numpy').array([0.1, 0.3, 0.7]), 0.005, 4)), "Ta med alle leddene n = 1, 2, ..., N. `stav(np.array([0.1, 0.3, 0.7]), 0.005, 4)` skal gi omtrent [0.0375, 0.1631, 0.3692]."
assert (lambda r: (isinstance(r, (list, tuple)) or getattr(r, 'ndim', None) == 1) and len(r) == 5 and all(isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in zip(r, [0, 0.14095049562714002, 0.21220659078919382, 0.4592603818109306, 0])))(stav(__import__('numpy').linspace(0, 1, 5), 0, 4)), "Ved t = 0 er alle tidsfaktorene 1, og svaret skal ha like mange tall som x. `stav(np.linspace(0, 1, 5), 0, 4)` skal gi omtrent [0, 0.1410, 0.2122, 0.4593, 0]."

## RIGHT ##
import numpy as np

def stav(x, t, N):
    u = np.zeros_like(x)
    for n in range(1, N+1):
        b = (-1)**(n+1)/(n*np.pi)
        T = np.exp(-(n*np.pi)**2*t)
        u = u + b*np.sin(n*np.pi*x)*T
    return u

## WRONG ##
import numpy as np

def stav(x, t, N):
    u = np.zeros_like(x)
    for n in range(1, N+1):
        b = (-1)**(n+1)/(n*np.pi)
        T = np.exp(-n*np.pi**2*t)
        u = u + b*np.sin(n*np.pi*x)*T
    return u
```
### 6. Feilsøking – Strengen får feil koeffisienter {#debugging}

**Startkoden har én feil.** Bruk **Kjør** for å prøve programmet. Denne oppgaven gir ikke poeng.

Strengen i fane 2.4 er festet i begge ender. Den starter med formen $g(x)=\sin(4\pi x)-3\sin(\pi x)$ for $0<x<1$. Der leste vi av $b_1=-3$ og $b_4=1$, mens $b_2$ og $b_3$ er null. Programmet skal finne de samme fire tallene ved å regne ut integralene fra 0 til $a=1$. Ingen av tallene i utskriften stemmer. Finn feilen. Kjør også med startprofilen $g(x)=x/2$ fra fane 2.5. Da skal du få omtrent $0{,}318$ for $n=1$ og $-0{,}159$ for $n=2$.

```{.pyodide-python}
#| label: fourier-modes-debug
#| task: "Strengen i fane 2.4 er festet i begge ender. Den starter med formen g(x) = sin(4πx) - 3 sin(πx) for 0 < x < 1. Der leste vi av b_1 = -3 og b_4 = 1, mens b_2 og b_3 er null. Programmet skal finne de samme fire tallene ved å regne ut integralene fra 0 til a = 1. Ingen av tallene i utskriften stemmer. Finn feilen. Kjør også med startprofilen g(x) = x/2 fra fane 2.5. Da skal du få omtrent 0,318 for n = 1 og -0,159 for n = 2. Hjelp studenten med å undersøke feilen uten å gi den rettede koden."
#| feedback-policy: basic-python
# Feilsøking. Startkoden har én feil.
import numpy as np

a = 1
x = np.linspace(0, a, 1000, endpoint=False)
g = np.sin(4*np.pi*x) - 3*np.sin(np.pi*x)
for n in range(1, 5):
    k = n*np.pi/a
    # Integralet fra 0 til a er a ganger gjennomsnittet.
    integral = a*np.mean(g*np.cos(k*x))
    b = 2/a*integral
    print(n, round(b, 3))
```
