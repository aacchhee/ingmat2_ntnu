I oppgave 1–3 skriver du selv det som skal stå i stedet for `pass`. Bruk `return` for å gi tilbake et tall. I oppgave 4 og 5 endrer du koden som står der. Hver oppgave kjøres for seg. I [oppgave 6](#debugging) skal du finne og rette en feil i et program.

#### 1. Fra tid til frekvens

Frekvensen sier hvor mange svingninger det er på ett sekund, som i fane 1.1. Fullfør `hertz(T)` slik at den returnerer frekvensen $1/T$ i hertz som et tall. Her er `T` grunnperioden i sekunder, og `T` er positiv. For eksempel skal `hertz(0.005)` gi 200, fordi det går 200 svingninger på ett sekund.

```{.py-exercise}
#| label: fourier-series-frequency-in-hertz
#| caption: Fra tid til frekvens
#| task: "Frekvensen sier hvor mange svingninger det er på ett sekund, som i fane 1.1. Fullfør hertz(T) slik at den returnerer frekvensen $1/T$ i hertz som et tall. Her er T grunnperioden i sekunder, og T er positiv. For eksempel skal hertz(0.005) gi 200, fordi det går 200 svingninger på ett sekund."
def hertz(T):
    # Returner antall svingninger per sekund.
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - 200) < 1e-8)(hertz(0.005)), "Hvor mange perioder på 0,005 s får plass i ett sekund? `hertz(0.005)` skal gi 200."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - 50) < 1e-8)(hertz(0.02)), "En periode på 0,02 s gir 50 svingninger per sekund. `hertz(0.02)` skal gi 50."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - 0.5) < 1e-8)(hertz(2)), "En lang periode gir lav frekvens. `hertz(2)` skal gi 0,5."
assert all((lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - f) < 1e-8)(hertz(T)) for T, f in ((0.25, 4), (1, 1), (0.1, 10))), "`hertz(0.25)` skal gi 4, `hertz(1)` skal gi 1 og `hertz(0.1)` skal gi 10."

## RIGHT ##
def hertz(T):
    return 1/T

## WRONG ##
def hertz(T):
    return T
```
#### 2. Verdier av en gjentatt kurve

I fane 1.2 gjentar vi stykket $f(x)=x^2$ på $[0,1)$ med periode 1. Fullfør `utvidelse(start, slutt, antall)` slik at den returnerer verdiene til denne periodiske utvidelsen i `antall` jevnt fordelte punkter fra `start` til og med `slutt`. Svaret skal være en NumPy-array med `antall` tall. Lag først en array `x` med disse punktene. Bruk `np.linspace`. Regn så ut kvadratet av `x % 1` for hele arrayen på én gang. Som i fane 1.2 gir `x % 1` den delen av tallet som ligger i $[0,1)$. Her er `antall` et helt tall, minst 2. For eksempel gir `np.linspace(-1, 1, 5)` tallene $-1$, $-0{,}5$, $0$, $0{,}5$ og $1$. Da skal `utvidelse(-1, 1, 5)` gi `[0, 0.25, 0, 0.25, 0]`. I heltallene blir verdien 0, slik vi valgte i skjøten.

```{.py-exercise}
#| label: fourier-series-extension-values
#| caption: Verdier av en gjentatt kurve
#| task: "I fane 1.2 gjentar vi stykket $f(x)=x^2$ på $[0,1)$ med periode 1. Fullfør utvidelse(start, slutt, antall) slik at den returnerer verdiene til denne periodiske utvidelsen i antall jevnt fordelte punkter fra start til og med slutt. Svaret skal være en NumPy-array med antall tall. Lag først en array x med disse punktene. Bruk np.linspace. Regn så ut kvadratet av x % 1 for hele arrayen på én gang. Som i fane 1.2 gir x % 1 den delen av tallet som ligger i $[0,1)$. Her er antall et helt tall, minst 2. For eksempel gir np.linspace(-1, 1, 5) tallene $-1$, $-0{,}5$, $0$, $0{,}5$ og $1$. Da skal utvidelse(-1, 1, 5) gi [0, 0.25, 0, 0.25, 0]. I heltallene blir verdien 0, slik vi valgte i skjøten."
import numpy as np

def utvidelse(start, slutt, antall):
    # Lag x-verdiene med np.linspace.
    # Regn ut verdien av utvidelsen i alle punktene på én gang.
    # Returner arrayen.
    pass

## TESTS ##
assert (lambda r: (isinstance(r, (list, tuple)) or getattr(r, "ndim", None) == 1) and len(r) == 5 and all(isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - y) < 1e-8 for v, y in zip(r, (0, 0.25, 0, 0.25, 0))))(utvidelse(-1, 1, 5)), "Kurven gjentar seg med periode 1, og i heltallene er verdien 0. `utvidelse(-1, 1, 5)` skal gi [0, 0.25, 0, 0.25, 0]."
assert (lambda r: isinstance(r, __import__('numpy').ndarray) and r.shape == (9,))(utvidelse(-1, 1, 9)), "Returner en NumPy-array med `antall` tall. `utvidelse(-1, 1, 9)` skal gi en array med 9 tall."
assert (lambda r: (isinstance(r, (list, tuple)) or getattr(r, "ndim", None) == 1) and len(r) == 9 and all(isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - y) < 1e-8 for v, y in zip(r, (0, 0.0625, 0.25, 0.5625, 0, 0.0625, 0.25, 0.5625, 0))))(utvidelse(-1, 1, 9)), "Fra −1 til 0 skal verdiene være de samme som fra 0 til 1. `utvidelse(-1, 1, 9)` skal gi [0, 0.0625, 0.25, 0.5625, 0, 0.0625, 0.25, 0.5625, 0]."
assert all((lambda r: (isinstance(r, (list, tuple)) or getattr(r, "ndim", None) == 1) and len(r) == 3 and all(isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - y) < 1e-8 for v, y in zip(r, forventet)))(utvidelse(a, b, 3)) for a, b, forventet in ((-0.2, 1.8, (0.64, 0.64, 0.64)), (2.5, 3.5, (0.25, 0, 0.25)))), "For −0,2 går vi én periode fram til 0,8, som i fane 1.2. `utvidelse(-0.2, 1.8, 3)` skal gi [0.64, 0.64, 0.64], og `utvidelse(2.5, 3.5, 3)` skal gi [0.25, 0, 0.25]."

## RIGHT ##
import numpy as np

def utvidelse(start, slutt, antall):
    x = np.linspace(start, slutt, antall)
    return (x % 1)**2

## WRONG ##
import numpy as np

def utvidelse(start, slutt, antall):
    x = np.linspace(start, slutt, antall)
    return x**2
```
#### 3. Koeffisientene i en liste

Når vi regner med mange ledd i en fourierrekke, er det nyttig å samle koeffisientene i en liste. Sagtannen $f(x)=x$ på $(-\pi,\pi)$ i fane 1.5 har bare sinusledd, med koeffisientene $b_n=2(-1)^{n+1}/n$. Fullfør `sinuskoeff(N)` slik at den returnerer en liste med de `N` første koeffisientene $b_1, b_2, \dots, b_N$. Her er `N` et helt tall, $N\ge1$. Lag en tom liste, og gå gjennom $n=1,\dots,N$ med `range(1, N+1)`, som i fane 1.4. Med `liste.append(tall)` legger du et tall bakerst i en liste. Skriv $(-1)^{n+1}$ som `(-1)**(n+1)`, med parentes rundt $-1$. For eksempel skal `sinuskoeff(3)` gi `[2, -1, 2/3]`. Det er tallene foran $\sin x$, $\sin(2x)$ og $\sin(3x)$ i rekken $2\sin x-\sin(2x)+\tfrac23\sin(3x)$.

```{.py-exercise}
#| label: fourier-series-sine-coefficients
#| caption: Koeffisientene i en liste
#| task: "Når vi regner med mange ledd i en fourierrekke, er det nyttig å samle koeffisientene i en liste. Sagtannen $f(x)=x$ på $(-\\pi,\\pi)$ i fane 1.5 har bare sinusledd, med koeffisientene $b_n=2(-1)^{n+1}/n$. Fullfør sinuskoeff(N) slik at den returnerer en liste med de N første koeffisientene $b_1, b_2, \\dots, b_N$. Her er N et helt tall, $N\\ge1$. Lag en tom liste, og gå gjennom $n=1,\\dots,N$ med range(1, N+1), som i fane 1.4. Med liste.append(tall) legger du et tall bakerst i en liste. Skriv $(-1)^{n+1}$ som (-1)**(n+1), med parentes rundt $-1$. For eksempel skal sinuskoeff(3) gi [2, -1, 2/3]. Det er tallene foran $\\sin x$, $\\sin(2x)$ og $\\sin(3x)$ i rekken $2\\sin x-\\sin(2x)+\\tfrac23\\sin(3x)$."
def sinuskoeff(N):
    # Lag en tom liste.
    # Gå gjennom n = 1, ..., N og legg til b_n bakerst i listen.
    # Returner listen.
    pass

## TESTS ##
assert (lambda r: (isinstance(r, (list, tuple)) or getattr(r, "ndim", None) == 1) and len(r) == 3 and all(isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - y) < 1e-8 for v, y in zip(r, (2, -1, 2/3))))(sinuskoeff(3)), "Rekken i fane 1.5 begynner med 2 sin x − sin(2x) + 2/3 sin(3x), og fortegnet skifter fra ledd til ledd. `sinuskoeff(3)` skal gi [2, -1, 2/3]."
assert (lambda r: (isinstance(r, (list, tuple)) or getattr(r, "ndim", None) == 1) and len(r) == 6)(sinuskoeff(6)), "Listen skal ha ett tall for hver n = 1, ..., N. `sinuskoeff(6)` skal gi en liste med 6 tall."
assert (lambda r: (isinstance(r, (list, tuple)) or getattr(r, "ndim", None) == 1) and len(r) == 6 and all(isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - y) < 1e-8 for v, y in zip(r, (2, -1, 2/3, -1/2, 2/5, -1/3))))(sinuskoeff(6)), "`sinuskoeff(6)` skal gi [2, -1, 2/3, -1/2, 2/5, -1/3]."
assert (lambda r, s: (isinstance(r, (list, tuple)) or getattr(r, "ndim", None) == 1) and len(r) == 1 and isinstance(r[0], __import__('numbers').Real) and not isinstance(r[0], bool) and abs(r[0] - 2) < 1e-8 and (isinstance(s, (list, tuple)) or getattr(s, "ndim", None) == 1) and len(s) == 10 and isinstance(s[9], __import__('numbers').Real) and not isinstance(s[9], bool) and abs(s[9] + 0.2) < 1e-8)(sinuskoeff(1), sinuskoeff(10)), "`sinuskoeff(1)` skal gi [2], og det siste tallet i `sinuskoeff(10)` skal være b_10 = −0,2."

## RIGHT ##
def sinuskoeff(N):
    b = []
    for n in range(1, N+1):
        b.append(2*(-1)**(n+1)/n)
    return b

## WRONG ##
def sinuskoeff(N):
    b = []
    for n in range(1, N+1):
        b.append(2*(-1)**n/n)
    return b
```
#### 4. Én bølge om gangen

I fane 1.4 bygger vi opp sagtannen $f(x)=x$ på $[0,2)$. Vi starter med gjennomsnittet 1 og legger til én bølge om gangen. Funksjonen `delsum(x, N)` skal returnere delsummen

$$
S_N(x)=1-\frac2\pi\sum_{n=1}^{N}\frac{\sin(n\pi x)}{n}.
$$

Her er `N` et helt tall, $N\ge1$, og `x` er et tall eller en NumPy-array. Koden bruker `np.sin` og `np.pi`, så den virker for begge. Er `x` en array, blir svaret en array med like mange tall. Nå tar koden bare med gjennomsnittet og den siste bølgen. For eksempel gir `delsum(0.25, 2)` nå $1-1/\pi\approx0{,}682$. Den skal gi $S_2=1-\sqrt2/\pi-1/\pi\approx0{,}232$, som i fane 1.4. Rett koden slik at hver runde legger den nye bølgen til summen så langt. Se på linjen som oppdaterer `s` i løkken.

```{.py-exercise}
#| label: fourier-series-partial-sum
#| caption: Én bølge om gangen
#| task: "I fane 1.4 bygger vi opp sagtannen $f(x)=x$ på $[0,2)$. Vi starter med gjennomsnittet 1 og legger til én bølge om gangen. Funksjonen delsum(x, N) skal returnere delsummen $S_N(x)=1-\\frac2\\pi\\sum_{n=1}^{N}\\frac{\\sin(n\\pi x)}{n}.$ Her er N et helt tall, $N\\ge1$, og x er et tall eller en NumPy-array. Koden bruker np.sin og np.pi, så den virker for begge. Er x en array, blir svaret en array med like mange tall. Nå tar koden bare med gjennomsnittet og den siste bølgen. For eksempel gir delsum(0.25, 2) nå $1-1/\\pi\\approx0{,}682$. Den skal gi $S_2=1-\\sqrt2/\\pi-1/\\pi\\approx0{,}232$, som i fane 1.4. Rett koden slik at hver runde legger den nye bølgen til summen så langt. Se på linjen som oppdaterer s i løkken."
import numpy as np

def delsum(x, N):
    s = 1
    for n in range(1, N+1):
        bolge = -2*np.sin(n*np.pi*x)/(n*np.pi)
        s = 1 + bolge
    return s

## TESTS ##
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - 0.23153195573765628) < 1e-8)(delsum(0.25, 2)), "Hver runde skal legge en ny bølge til summen så langt. `delsum(0.25, 2)` skal gi S_2 ≈ 0,2315, som i fane 1.4."
assert all((lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - y) < 1e-8)(delsum(x, N)) for x, N, y in ((0.25, 1, 0.549841841921447), (2, 5, 1), (0, 3, 1))), "`delsum(0.25, 1)` skal gi S_1 ≈ 0,5498. I x = 0 og x = 2 er alle sinusleddene null, så summen skal være 1."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - 0.5755868184216124) < 1e-8)(delsum(0.5, 3)), "`delsum(0.5, 3)` skal gi 1 − 4/(3π) ≈ 0,5756."
assert (lambda r: getattr(r, "shape", None) == (3,) and all(abs(v - y) < 1e-8 for v, y in zip(r, (0.5755868184216124, 1, 1.4244131815783876))))(delsum(__import__('numpy').array([0.5, 1.0, 1.5]), 3)), "`x` kan være en NumPy-array. `delsum(np.array([0.5, 1.0, 1.5]), 3)` skal gi en array med omtrent [0.5756, 1, 1.4244]."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - 0.5031827807109132) < 1e-8)(delsum(0.5, 99)), "Med mange bølger nærmer summen seg sagtannen. `delsum(0.5, 99)` skal gi omtrent 0,5032."

## RIGHT ##
import numpy as np

def delsum(x, N):
    s = 1
    for n in range(1, N+1):
        bolge = -2*np.sin(n*np.pi*x)/(n*np.pi)
        s = s + bolge
    return s

## WRONG ##
import numpy as np

def delsum(x, N):
    s = 1
    for n in range(1, N+1):
        bolge = -2*np.sin(n*np.pi*x)/(n*np.pi)
        s = s + 1 + bolge
    return s
```
#### 5. Effekt fra koeffisientene

Med Parsevals identitet fra fane 1.6 finner vi gjennomsnittseffekten direkte fra fourierkoeffisientene. Funksjonen `parseval(a0, a, b)` skal returnere tallet

$$
M=\frac{a_0^2}{4}+\frac12\sum_{n=1}^{N}(a_n^2+b_n^2).
$$

Med en motstand på 1 ohm er $M$ gjennomsnittseffekten i watt. Listene `a` og `b` har like mange tall, $N$. Python teller fra 0, så `a[0]` er $a_1$, `a[1]` er $a_2$ og så videre. Det samme gjelder `b`. For spenningen $v(t)=\cos t-\tfrac13\sin(2t)+\tfrac12\cos(3t)$ volt i fane 1.6 er `a0 = 0`, `a = [1, 0, 0.5]` og `b = [0, -1/3, 0]`. Da skal `parseval(0, [1, 0, 0.5], [0, -1/3, 0])` gi $49/72\approx0{,}681$. Nå gir koden bare $13/72\approx0{,}181$. Rett koden slik at alle bølgene kommer med. Se på hvilke indekser løkken går gjennom.

```{.py-exercise}
#| label: fourier-series-parseval-power
#| caption: Effekt fra koeffisientene
#| task: "Med Parsevals identitet fra fane 1.6 finner vi gjennomsnittseffekten direkte fra fourierkoeffisientene. Funksjonen parseval(a0, a, b) skal returnere tallet $M=\\frac{a_0^2}{4}+\\frac12\\sum_{n=1}^{N}(a_n^2+b_n^2).$ Med en motstand på 1 ohm er $M$ gjennomsnittseffekten i watt. Listene a og b har like mange tall, $N$. Python teller fra 0, så a[0] er $a_1$, a[1] er $a_2$ og så videre. Det samme gjelder b. For spenningen $v(t)=\\cos t-\\tfrac13\\sin(2t)+\\tfrac12\\cos(3t)$ volt i fane 1.6 er a0 = 0, a = [1, 0, 0.5] og b = [0, -1/3, 0]. Da skal parseval(0, [1, 0, 0.5], [0, -1/3, 0]) gi $49/72\\approx0{,}681$. Nå gir koden bare $13/72\\approx0{,}181$. Rett koden slik at alle bølgene kommer med. Se på hvilke indekser løkken går gjennom."
def parseval(a0, a, b):
    M = a0**2/4
    for n in range(1, len(a)):
        M = M + (a[n]**2 + b[n]**2)/2
    return M

## TESTS ##
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - 49/72) < 1e-8)(parseval(0, [1, 0, 0.5], [0, -1/3, 0])), "Den første bølgen ligger i a[0] og b[0]. `parseval(0, [1, 0, 0.5], [0, -1/3, 0])` skal gi 49/72 ≈ 0,681."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - 12.5) < 1e-8)(parseval(0, [3], [4])), "Spenningen 3 cos t + 4 sin t har bare én bølge. `parseval(0, [3], [4])` skal gi (3² + 4²)/2 = 12,5."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - (4 + 49/72)) < 1e-8)(parseval(4, [1, 0, 0.5], [0, -1/3, 0])), "Med 2 volt ekstra er a0 = 4, og effekten øker med (a0/2)² = 4. `parseval(4, [1, 0, 0.5], [0, -1/3, 0])` skal gi 4 + 49/72 ≈ 4,681."
assert all((lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - y) < 1e-8)(parseval(a0, a, b)) for a0, a, b, y in ((4, [0], [0], 4), (-2, [0, 0], [0, 0], 1))), "Konstantleddet står alene og gir (a0/2)². `parseval(4, [0], [0])` skal gi 4, og `parseval(-2, [0, 0], [0, 0])` skal gi 1."
assert (lambda v: isinstance(v, __import__('numbers').Real) and not isinstance(v, bool) and abs(v - 7.5) < 1e-8)(parseval(-2, [3, 0, 1], [1, 1, -1])), "Kvadrer hvert tall for seg før du legger sammen. `parseval(-2, [3, 0, 1], [1, 1, -1])` skal gi 1 + 13/2 = 7,5."

## RIGHT ##
def parseval(a0, a, b):
    M = a0**2/4
    for n in range(len(a)):
        M = M + (a[n]**2 + b[n]**2)/2
    return M

## WRONG ##
def parseval(a0, a, b):
    M = a0**2/2
    for n in range(len(a)):
        M = M + (a[n]**2 + b[n]**2)/2
    return M
```
### 6. Feilsøking – For lite effekt fra bølgene {#debugging}

**Startkoden har én feil.** Bruk **Kjør** for å prøve programmet. Denne oppgaven gir ikke poeng.

Vi bruker spenningen $v(t)=\cos t-\tfrac13\sin(2t)+\tfrac12\cos(3t)$ volt fra fane 1.6. Motstanden er 1 ohm. Programmet skal finne fourierkoeffisientene $a_1$, $b_2$ og $a_3$ fra 1000 målinger med metoden i fane 1.3. De skal bli $a_1=1$, $b_2=-1/3$ og $a_3=1/2$. Da blir effekten fra bølgene den samme som fra målingene, $49/72\approx0{,}681$ W. Programmet gir for lite effekt fra bølgene. Sammenlign utskriften med disse tallene, og finn feilen. Kjør også med 100 målinger.

```{.pyodide-python}
#| label: fourier-series-debug
#| task: "Vi bruker spenningen v(t) = cos t - sin(2t)/3 + cos(3t)/2 volt fra fane 1.6. Motstanden er 1 ohm. Programmet skal finne fourierkoeffisientene a1, b2 og a3 fra 1000 målinger med metoden i fane 1.3. De skal bli a1 = 1, b2 = -1/3 og a3 = 1/2. Da blir effekten fra bølgene den samme som fra målingene, 49/72 ≈ 0,681 W. Programmet gir for lite effekt fra bølgene. Sammenlign utskriften med disse tallene, og finn feilen. Kjør også med 100 målinger. Hjelp studenten med å undersøke feilen uten å gi den rettede koden."
#| feedback-policy: basic-python
# Feilsøking. Startkoden har én feil.
import numpy as np

tid = np.linspace(0, 2*np.pi, 1000, endpoint=False)
spenning = np.cos(tid) - np.sin(2*tid)/3 + np.cos(3*tid)/2

def koeff_fra_maaling(bolge):
    return np.mean(spenning*bolge)

a1 = koeff_fra_maaling(np.cos(tid))
b2 = koeff_fra_maaling(np.sin(2*tid))
a3 = koeff_fra_maaling(np.cos(3*tid))
print("a1, b2, a3:", a1, b2, a3)
print("Fra målingene:", np.mean(spenning**2), "W")
print("Fra bølgene:", (a1**2 + b2**2 + a3**2)/2, "W")
```
