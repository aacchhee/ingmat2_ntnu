I oppgave 1–3 skriver du selv det som skal stå i stedet for `pass`. Bruk `return` for å gi tilbake et tall. I oppgave 4 og 5 endrer du koden som står der. Hver oppgave kjøres for seg. I [oppgave 6](#debugging) skal du finne og rette en feil i et program.

#### 1. Måling i et tidsvindu

Vi skriver målingen i fane 2.1 som en funksjon av tiden. Måleren viser $t$ ved tiden $t$, men vi tar bare med målingene fra og med tiden 1 til rett før tiden 4. Fullfør `maaling(t)` slik at den returnerer det målte signalet $f(t)=t\,(u_1-u_4)$ som et tall. Svaret er altså $t$ når $1\le t<4$ og 0 ellers. Bruk en `if`-test med betingelsen `1 <= t < 4`. For eksempel skal `maaling(2.5)` gi 2,5, `maaling(1)` gi 1 og `maaling(4)` gi 0.

```{.py-exercise}
#| label: laplace-rules-window-measurement
#| caption: Måling i et tidsvindu
#| task: "Vi skriver målingen i fane 2.1 som en funksjon av tiden. Måleren viser t ved tiden t, men vi tar bare med målingene fra og med tiden 1 til rett før tiden 4. Fullfør maaling(t) slik at den returnerer det målte signalet f(t) = t(u_1 - u_4) som et tall. Svaret er altså t når 1 ≤ t < 4 og 0 ellers. Bruk en if-test med betingelsen 1 <= t < 4. For eksempel skal maaling(2.5) gi 2,5, maaling(1) gi 1 og maaling(4) gi 0."
def maaling(t):
    # Sjekk om t ligger i vinduet fra og med 1 til rett før 4.
    # Returner i så fall t, og ellers 0.
    pass

## TESTS ##
assert all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in [(maaling(2.5), 2.5), (maaling(1), 1), (maaling(4), 0)]), "Vinduet går fra og med t = 1 til rett før t = 4, og der skal du returnere selve målingen t. `maaling(2.5)` skal gi 2.5, `maaling(1)` skal gi 1 og `maaling(4)` skal gi 0."
assert all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in [(maaling(3.999), 3.999), (maaling(4), 0), (maaling(4.5), 0)]), "Målingen slutter rett før t = 4. `maaling(3.999)` skal gi 3.999, mens `maaling(4)` og `maaling(4.5)` skal gi 0."
assert all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in [(maaling(0.999), 0), (maaling(1), 1), (maaling(1.001), 1.001)]), "Målingen starter ved t = 1 og viser da allerede 1. `maaling(0.999)` skal gi 0, `maaling(1)` skal gi 1 og `maaling(1.001)` skal gi 1.001."
assert all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in [(maaling(-1), 0), (maaling(0), 0), (maaling(0.5), 0), (maaling(5), 0), (maaling(3.14159), 3.14159)]), "Utenfor vinduet skal svaret være 0, og inne i vinduet skal du ikke runde av. `maaling(-1)`, `maaling(0)`, `maaling(0.5)` og `maaling(5)` skal gi 0, og `maaling(3.14159)` skal gi 3.14159."

## RIGHT ##
def maaling(t):
    if 1 <= t < 4:
        return t
    else:
        return 0

## WRONG ##
def maaling(t):
    if 1 <= t <= 4:
        return t
    else:
        return 0
```
#### 2. Målinger i et tidsvindu med NumPy

Funksjonen `maalinger(t, fra, til)` skal regne ut målingen i et tidsvindu for mange tider på én gang. Kodevinduet i fane 2.1 gjør det samme for trekantpulsen med `np.heaviside`. Her er `t` en NumPy-array med tider. Måleren viser $t$ ved tiden $t$, og vi tar med målingene fra og med tiden `fra` til rett før tiden `til`. Returner en NumPy-array med verdiene av $f(t)=t\,(u_{\text{fra}}-u_{\text{til}})$, ett tall for hver tid. Enhetsspranget $u_d=u(t-d)$ er 0 før tiden $d$ og 1 fra og med tiden $d$. For alle tidene i `t` på én gang får du det med `np.heaviside(t - d, 1.0)`. Det andre argumentet, `1.0`, gir verdien akkurat i skiftet $t=d$, som i fane 1.3. Du trenger ingen løkke. Anta at `fra` er mindre enn `til`. For eksempel skal `maalinger(np.array([0, 1, 2.5, 4, 5]), 1, 4)` gi `[0, 1, 2.5, 0, 0]`, som i oppgave 1.

```{.py-exercise}
#| label: laplace-rules-window-with-numpy
#| caption: Målinger i et tidsvindu med NumPy
#| task: "Funksjonen maalinger(t, fra, til) skal regne ut målingen i et tidsvindu for mange tider på én gang. Kodevinduet i fane 2.1 gjør det samme for trekantpulsen med np.heaviside. Her er t en NumPy-array med tider. Måleren viser t ved tiden t, og vi tar med målingene fra og med tiden fra til rett før tiden til. Returner en NumPy-array med verdiene av f(t) = t(u_fra - u_til), ett tall for hver tid. Enhetsspranget u_d = u(t - d) er 0 før tiden d og 1 fra og med tiden d. For alle tidene i t på én gang får du det med np.heaviside(t - d, 1.0). Det andre argumentet, 1.0, gir verdien akkurat i skiftet t = d, som i fane 1.3. Du trenger ingen løkke. Anta at fra er mindre enn til. For eksempel skal maalinger(np.array([0, 1, 2.5, 4, 5]), 1, 4) gi [0, 1, 2.5, 0, 0], som i oppgave 1."
import numpy as np

def maalinger(t, fra, til):
    # Lag sprangene u(t - fra) og u(t - til) for alle tidene i t.
    # Gang tidene med forskjellen mellom de to sprangene.
    # Returner arrayen.
    pass

## TESTS ##
assert (lambda r: (isinstance(r, (list, tuple)) or getattr(r, "ndim", None) == 1) and len(r) == 5 and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in zip(r, [0, 1, 2.5, 0, 0])))(maalinger(__import__("numpy").array([0, 1, 2.5, 4, 5]), 1, 4)), "Vinduet u_fra - u_til er 1 fra og med t = fra til rett før t = til og 0 ellers. Der skal du få selve tiden t. `maalinger(np.array([0, 1, 2.5, 4, 5]), 1, 4)` skal gi [0, 1, 2.5, 0, 0]."
assert (lambda r: (isinstance(r, (list, tuple)) or getattr(r, "ndim", None) == 1) and len(r) == 13 and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in zip(r, [0, 0, 0, 0, 2, 2.5, 3, 3.5, 4, 4.5, 0, 0, 0])))(maalinger(__import__("numpy").linspace(0, 6, 13), 2, 5)), "Vinduet skal følge tallene fra og til. `maalinger(np.linspace(0, 6, 13), 2, 5)` skal gi 13 tall: 0 for t < 2, selve tiden t for 2 ≤ t < 5 og 0 fra t = 5."
assert (lambda r: (isinstance(r, (list, tuple)) or getattr(r, "ndim", None) == 1) and len(r) == 4 and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in zip(r, [0, 0.5, 2.999, 0])))(maalinger(__import__("numpy").array([0.499, 0.5, 2.999, 3]), 0.5, 3)), "Sjekk endene av vinduet. `maalinger(np.array([0.499, 0.5, 2.999, 3]), 0.5, 3)` skal gi [0, 0.5, 2.999, 0]. Det andre argumentet i np.heaviside gir verdien akkurat i skiftet."
assert (lambda r: (isinstance(r, (list, tuple)) or getattr(r, "ndim", None) == 1) and len(r) == 3 and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in zip(r, [0, 1.2345, 0])))(maalinger(__import__("numpy").array([-2, 1.2345, 6]), 1, 4)), "Utenfor vinduet skal svaret være 0, også for negative tider, og du skal ikke runde av. `maalinger(np.array([-2, 1.2345, 6]), 1, 4)` skal gi [0, 1.2345, 0]."

## RIGHT ##
import numpy as np

def maalinger(t, fra, til):
    u_fra = np.heaviside(t - fra, 1.0)
    u_til = np.heaviside(t - til, 1.0)
    return t*(u_fra - u_til)

## WRONG ##
import numpy as np

def maalinger(t, fra, til):
    u_fra = np.heaviside(t - fra, 0.0)
    u_til = np.heaviside(t - til, 0.0)
    return t*(u_fra - u_til)
```
#### 3. Transformene av potenser av t

Vi lager en tabell over transformene av $1, t, t^2, t^3, \dots$ med regelen for faktoren $t$ fra fane 2.2. Der starter vi med konstanten 1, som har transformen $1/s$, og får $\mathcal L\{t^k\}=k!/s^{k+1}$ for $k=0,1,2,\dots$. Fullfør `potenser(s, n)` slik at den returnerer en liste med de $n$ første transformene, altså verdiene av $k!/s^{k+1}$ for $k=0,1,\dots,n-1$ i denne rekkefølgen. Det første tallet er $1/s$. Bruk en `for`-løkke over `range(n)`, legg til ett tall om gangen med `append`, og regn ut $k!$ med `math.factorial(k)`. Anta at $s>0$ og at $n\ge1$ er et helt tall. For eksempel skal `potenser(2, 4)` gi `[0.5, 0.25, 0.25, 0.375]`, altså $1/2$, $1/2^2$, $2/2^3$ og $6/2^4$.

```{.py-exercise}
#| label: laplace-rules-power-transforms
#| caption: Transformene av potenser av t
#| task: "Vi lager en tabell over transformene av 1, t, t^2, t^3, ... med regelen for faktoren t fra fane 2.2. Der starter vi med konstanten 1, som har transformen 1/s, og får L{t^k} = k!/s^(k+1) for k = 0, 1, 2 og så videre. Fullfør potenser(s, n) slik at den returnerer en liste med de n første transformene, altså verdiene av k!/s^(k+1) for k = 0, 1, ..., n-1 i denne rekkefølgen. Det første tallet er 1/s. Bruk en for-løkke over range(n), legg til ett tall om gangen med append, og regn ut k! med math.factorial(k). Anta at s > 0 og at n ≥ 1 er et helt tall. For eksempel skal potenser(2, 4) gi [0.5, 0.25, 0.25, 0.375], altså 1/2, 1/2^2, 2/2^3 og 6/2^4."
import math

def potenser(s, n):
    # Lag en tom liste.
    # Gå gjennom k = 0, 1, ..., n-1 og legg til k!/s^(k+1).
    # Returner listen.
    pass

## TESTS ##
assert (lambda r: (isinstance(r, (list, tuple)) or getattr(r, "ndim", None) == 1) and len(r) == 4 and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in zip(r, [0.5, 0.25, 0.25, 0.375])))(potenser(2, 4)), "Listen starter med k = 0, altså transformen 1/s av konstanten 1, og tall nummer k er k!/s^(k+1). `potenser(2, 4)` skal gi [0.5, 0.25, 0.25, 0.375]."
assert (lambda r: (isinstance(r, (list, tuple)) or getattr(r, "ndim", None) == 1) and len(r) == 1 and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in zip(r, [1.0])))(potenser(1, 1)) and (lambda r: (isinstance(r, (list, tuple)) or getattr(r, "ndim", None) == 1) and len(r) == 6)(potenser(3, 6)), "Listen skal ha n tall. `potenser(1, 1)` skal gi [1.0], og `potenser(3, 6)` skal gi 6 tall."
assert (lambda r: (isinstance(r, (list, tuple)) or getattr(r, "ndim", None) == 1) and len(r) == 5 and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in zip(r, [2, 4, 16, 96, 768])))(potenser(0.5, 5)), "`potenser(0.5, 5)` skal gi [2, 4, 16, 96, 768]. Telleren er k! og nevneren er s opphøyd i k + 1."
assert (lambda r: (isinstance(r, (list, tuple)) or getattr(r, "ndim", None) == 1) and len(r) == 3 and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in zip(r, [0.3333333333333333, 0.1111111111111111, 0.07407407407407407])))(potenser(3, 3)), "Ikke rund av tallene. `potenser(3, 3)` skal gi omtrent [0.333333, 0.111111, 0.074074]."

## RIGHT ##
import math

def potenser(s, n):
    verdier = []
    for k in range(n):
        verdier.append(math.factorial(k) / s**(k+1))
    return verdier

## WRONG ##
import math

def potenser(s, n):
    verdier = []
    for k in range(n):
        verdier.append(math.factorial(k) / s**k)
    return verdier
```
#### 4. Transformen av en høyere derivert

Programmet `hoyere_derivert(s, F, startverdier)` skal finne transformen av den $n$-te deriverte $f^{(n)}$ ved $s$ og returnere den som et tall. Det bruker formelen fra fane 2.3, der hver ny derivasjon gir en ny startverdi:

$$
\mathcal L\{f^{(n)}\}=s^nF-\sum_{k=0}^{n-1}s^{n-1-k}f^{(k)}(0).
$$

Her er `F` verdien av $F(s)$, og listen `startverdier` er $[f(0), f'(0), \dots, f^{(n-1)}(0)]$. Altså er `startverdier[k]` lik $f^{(k)}(0)$, og $n\ge1$ er lengden av listen. Løkken trekker fra ett ledd for hver startverdi. Programmet gir riktig svar for $n=1$, men feil svar når $n\ge2$. Et eksempel: For $f(t)=e^{-t}$ er $F(s)=1/(s+1)$, så $F(3)=0{,}25$. Startverdiene er $f(0)=1$ og $f'(0)=-1$. Siden $f''(t)=e^{-t}$ igjen, skal `hoyere_derivert(3, 0.25, [1, -1])` gi 0,25. Programmet gir nå 4,25. Skriv opp leddene i formelen for $n=2$, og sammenlign med det løkken trekker fra for $k=0$ og $k=1$. Rett programmet slik at det virker for alle $n\ge1$.

```{.py-exercise}
#| label: laplace-rules-higher-derivative
#| caption: Transformen av en høyere derivert
#| task: "Programmet hoyere_derivert(s, F, startverdier) skal finne transformen av den n-te deriverte f^(n) ved s og returnere den som et tall. Det bruker formelen fra fane 2.3, der hver ny derivasjon gir en ny startverdi: L{f^(n)} = s^n F - (summen for k = 0, ..., n-1 av s^(n-1-k) f^(k)(0)). Her er F verdien av F(s), og listen startverdier er [f(0), f'(0), ..., f^(n-1)(0)]. Altså er startverdier[k] lik f^(k)(0), og n ≥ 1 er lengden av listen. Løkken trekker fra ett ledd for hver startverdi. Programmet gir riktig svar for n = 1, men feil svar når n ≥ 2. Et eksempel: For f(t) = e^(-t) er F(s) = 1/(s+1), så F(3) = 0,25. Startverdiene er f(0) = 1 og f'(0) = -1. Siden f''(t) = e^(-t) igjen, skal hoyere_derivert(3, 0.25, [1, -1]) gi 0,25. Programmet gir nå 4,25. Skriv opp leddene i formelen for n = 2, og sammenlign med det løkken trekker fra for k = 0 og k = 1. Rett programmet slik at det virker for alle n ≥ 1."
def hoyere_derivert(s, F, startverdier):
    n = len(startverdier)     # antall derivasjoner
    G = s**n * F              # første ledd i formelen
    for k in range(n):
        # Trekk fra leddet med startverdien f^(k)(0).
        G = G - s**k * startverdier[k]
    return G

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (0.25)) < 1e-8)(hoyere_derivert(3, 0.25, [1, -1])), "For n = 2 er formelen s²F - s·f(0) - f'(0). Hvilken potens av s skal startverdier[k] ganges med? `hoyere_derivert(3, 0.25, [1, -1])` skal gi 0.25."
assert all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in [(hoyere_derivert(2, 4, [1]), 7), (hoyere_derivert(0.5, 1, [4]), -3.5), (hoyere_derivert(3, 0, [-2]), 2)]), "For n = 1 er regelen sF - f(0). `hoyere_derivert(2, 4, [1])` skal gi 7, `hoyere_derivert(0.5, 1, [4])` skal gi -3.5 og `hoyere_derivert(3, 0, [-2])` skal gi 2."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (0.3076923076923077)) < 1e-8)(hoyere_derivert(1.5, 1.5/3.25, [1, 0, -1])), "For f(t) = cos t er F(s) = s/(s²+1) og startverdiene [1, 0, -1]. Den tredje deriverte er sin t, så `hoyere_derivert(1.5, 1.5/3.25, [1, 0, -1])` skal gi 1/3.25 ≈ 0.307692."
assert all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in [(hoyere_derivert(1.7, 0.35, [0.25, -1.1]), 1.6865), (hoyere_derivert(2, 0.2, [0, 1]), -0.2), (hoyere_derivert(3, 0.25, [1, -1, 1, -1]), 0.25)]), "Ikke rund av svaret. `hoyere_derivert(1.7, 0.35, [0.25, -1.1])` skal gi 1.6865. For f(t) = sin t skal `hoyere_derivert(2, 0.2, [0, 1])` gi -0.2, og for f(t) = e^(-t) skal `hoyere_derivert(3, 0.25, [1, -1, 1, -1])` gi 0.25."

## RIGHT ##
def hoyere_derivert(s, F, startverdier):
    n = len(startverdier)
    G = s**n * F
    for k in range(n):
        G = G - s**(n-1-k) * startverdier[k]
    return G

## WRONG ##
def hoyere_derivert(s, F, startverdier):
    n = len(startverdier)
    G = s**n * F
    for k in range(n):
        G = G - s**(n-k) * startverdier[k]
    return G
```
#### 5. Strømmen fra en ladet kondensator

Kapitlet begynte med en kondensator som er ladet før vi slår på bryteren. Programmet `strom_tabell(kilde, start, s_verdier)` skal ta med den ladningen når det regner ut transformen $I(s)$ av strømmen i kretsen fra fane 2.4. Det skal returnere en liste med ett tall $I(s)$ for hver $s$ i listen `s_verdier`. I fane 2.4 ga motstanden og kondensatoren i serie ligningen

$$
V(s)=\left(R+\frac{1}{sC}\right)I(s)+\frac{v_C(0)}{s}.
$$

Startspenningen $v_C(0)$ virker som en ekstra spenningskilde i serie. Kilden er en konstant spenning `kilde` i volt som slås på ved $t=0$, så $V(s)=\text{kilde}/s$. Kondensatoren holder allerede spenningen `start` i volt, altså er $v_C(0)=\text{start}$. Som i kodevinduet i fane 2.4 er $R=2$ ohm og $C=0{,}5$ farad, og alle $s$ i listen er positive. Programmet gir riktig svar for en uladet kondensator, men feil svar når den er ladet. For eksempel gir `strom_tabell(5, 3, [1, 3])` nå `[1.25, 0.625]`, men svaret skal være `[0.5, 0.25]`. Løs ligningen for $I(s)$ for hånd, og rett linjen som regner ut `I`. En kondensator som allerede holder kildespenningen, gir ingen strøm. Derfor skal `strom_tabell(4, 4, [1, 2])` gi `[0, 0]`.

```{.py-exercise}
#| label: laplace-rules-current-table
#| caption: Strømmen fra en ladet kondensator
#| task: "Kapitlet begynte med en kondensator som er ladet før vi slår på bryteren. Programmet strom_tabell(kilde, start, s_verdier) skal ta med den ladningen når det regner ut transformen I(s) av strømmen i kretsen fra fane 2.4. Det skal returnere en liste med ett tall I(s) for hver s i listen s_verdier. I fane 2.4 ga motstanden og kondensatoren i serie ligningen V(s) = (R + 1/(sC)) I(s) + v_C(0)/s. Startspenningen v_C(0) virker som en ekstra spenningskilde i serie. Kilden er en konstant spenning kilde i volt som slås på ved t = 0, så V(s) = kilde/s. Kondensatoren holder allerede spenningen start i volt, altså er v_C(0) = start. Som i kodevinduet i fane 2.4 er R = 2 ohm og C = 0,5 farad, og alle s i listen er positive. Programmet gir riktig svar for en uladet kondensator, men feil svar når den er ladet. For eksempel gir strom_tabell(5, 3, [1, 3]) nå [1.25, 0.625], men svaret skal være [0.5, 0.25]. Løs ligningen for I(s) for hånd, og rett linjen som regner ut I. En kondensator som allerede holder kildespenningen, gir ingen strøm. Derfor skal strom_tabell(4, 4, [1, 2]) gi [0, 0]."
def strom_tabell(kilde, start, s_verdier):
    R, C = 2, 0.5              # ohm og farad
    tabell = []
    for s in s_verdier:
        V = kilde / s          # transformen av den konstante kilden
        Z = R + 1/(s*C)        # impedansen til motstanden og kondensatoren
        I = V / Z              # transformen I(s) av strømmen
        tabell.append(I)
    return tabell

## TESTS ##
assert (lambda r: (isinstance(r, (list, tuple)) or getattr(r, "ndim", None) == 1) and len(r) == 2 and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in zip(r, [0.5, 0.25])))(strom_tabell(5, 3, [1, 3])), "Startspenningen er en ekstra kilde start/s i serie, så V(s) = Z·I(s) + start/s. Løs denne ligningen for I(s). `strom_tabell(5, 3, [1, 3])` skal gi [0.5, 0.25]."
assert (lambda r: (isinstance(r, (list, tuple)) or getattr(r, "ndim", None) == 1) and len(r) == 3 and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in zip(r, [0.6666666666666666, 0.3333333333333333, 0.2])))(strom_tabell(5, 3, [0.5, 2, 4])), "`strom_tabell(5, 3, [0.5, 2, 4])` skal gi omtrent [0.666667, 0.333333, 0.2], ett tall for hver s i listen."
assert (lambda r: (isinstance(r, (list, tuple)) or getattr(r, "ndim", None) == 1) and len(r) == 2 and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in zip(r, [-0.75, -0.375])))(strom_tabell(2, 5, [1, 3])) and (lambda r: (isinstance(r, (list, tuple)) or getattr(r, "ndim", None) == 1) and len(r) == 2 and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in zip(r, [0, 0])))(strom_tabell(4, 4, [1, 2])), "Holder kondensatoren mer enn kildespenningen, går strømmen motsatt vei. Holder den akkurat kildespenningen, går det ingen strøm. `strom_tabell(2, 5, [1, 3])` skal gi [-0.75, -0.375], og `strom_tabell(4, 4, [1, 2])` skal gi [0, 0]."
assert (lambda r: (isinstance(r, (list, tuple)) or getattr(r, "ndim", None) == 1) and len(r) == 3 and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in zip(r, [2.5, 1.6666666666666667, 1.0])))(strom_tabell(10, 0, [1, 2, 4])), "For en uladet kondensator er I(s) = V(s)/Z. `strom_tabell(10, 0, [1, 2, 4])` skal gi omtrent [2.5, 1.666667, 1.0]."

## RIGHT ##
def strom_tabell(kilde, start, s_verdier):
    R, C = 2, 0.5
    tabell = []
    for s in s_verdier:
        V = kilde / s
        Z = R + 1/(s*C)
        I = (V - start/s) / Z
        tabell.append(I)
    return tabell

## WRONG ##
def strom_tabell(kilde, start, s_verdier):
    R, C = 2, 0.5
    tabell = []
    for s in s_verdier:
        V = kilde / s
        Z = R + 1/(s*C)
        I = (V + start/s) / Z
        tabell.append(I)
    return tabell
```
### 6. Feilsøking – Et tidsvindu med for stor transform {#debugging}

**Startkoden har én feil.** Bruk **Kjør** for å prøve programmet. Denne oppgaven gir ikke poeng.

Programmet skal finne transformen $F(s)$ av målingen i fane 2.1. Målingen er $t$ fra og med tiden 1 til rett før 4. Funksjonen `kant` skal gi transformen av $t\,u(t-d)$. For positive $s$ er vekten $e^{-st}$ aldri større enn 1. Den går mot 1 når $s$ går mot null. Derfor kan $F(s)$ ikke bli større enn arealet 7,5 under målingen, men skal nærme seg det for små $s$. Startkoden gir tall som vokser uten grense. Finn ut hvilket signal koden egentlig transformerer. Kjør også med vinduet fra 2 til 5. Da er arealet 10,5.

```{.pyodide-python}
#| label: laplace-rules-debug
#| task: "Programmet skal finne transformen F(s) av målingen i fane 2.1. Målingen er t fra og med tiden 1 til rett før 4. Funksjonen kant skal gi transformen av t·u(t-d). For positive s er vekten e^(-st) aldri større enn 1. Den går mot 1 når s går mot null. Derfor kan F(s) ikke bli større enn arealet 7,5 under målingen, men skal nærme seg det for små s. Startkoden gir tall som vokser uten grense. Finn ut hvilket signal koden egentlig transformerer. Kjør også med vinduet fra 2 til 5. Da er arealet 10,5. Hjelp studenten med å undersøke feilen uten å gi den rettede koden."
#| feedback-policy: basic-python
# Feilsøking. Startkoden har én feil.
import numpy as np

fra, til = 1, 4

def kant(s, d):
    # Transformen av t*u(t-d), altså målingen t fra og med tiden d.
    return np.exp(-d*s) / s**2

def vindu_transform(s):
    return kant(s, fra) - kant(s, til)

print("Areal under målingen:", (til**2 - fra**2)/2)
for s in (1, 0.1, 0.01, 0.001):
    print(f"s = {s}: F(s) = {vindu_transform(s):.3f}")
```
