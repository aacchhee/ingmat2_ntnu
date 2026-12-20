I oppgave 1–3 skriver du selv det som skal stå i stedet for `pass`. Bruk `return` for å gi tilbake et tall. I oppgave 4 og 5 endrer du koden som står der. Hver oppgave kjøres for seg. I [oppgave 6](#debugging) skal du finne og rette en feil i et program.

#### 1. Temperatur ved tiden t

Funksjonen `linje(a, b, t)` skal gi temperaturen fra modellen $T(t)=at+b$ i fane 3.1. Her er $t$ tiden i minutter, $a$ stigningstallet i grader per minutt og $b$ starttemperaturen i grader. Fullfør funksjonen slik at den returnerer $at+b$. For eksempel skal `linje(0.5, 0, 3)` gi 1,5, som i fane 3.1. Funksjonen skal også virke når `t` er en NumPy-array med flere tider. Da gir den en array med én temperatur for hver tid, på samme måte som `modell` i kodevinduet i fane 3.1. Det skjer av seg selv når du bare bruker `*` og `+`.

```{.py-exercise}
#| label: optimisation-fit-line-model
#| caption: Temperatur ved tiden t
#| task: "Funksjonen linje(a, b, t) skal gi temperaturen fra modellen T(t) = a*t + b i fane 3.1. Her er t tiden i minutter, a stigningstallet i grader per minutt og b starttemperaturen i grader. Fullfør funksjonen slik at den returnerer a*t + b. For eksempel skal linje(0.5, 0, 3) gi 1,5, som i fane 3.1. Funksjonen skal også virke når t er en NumPy-array med flere tider. Da gir den en array med én temperatur for hver tid, på samme måte som modell i kodevinduet i fane 3.1. Det skjer av seg selv når du bare bruker * og +."
def linje(a, b, t):
    # Regn ut temperaturen fra modellen og returner den.
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (1.5)) < 1e-8)(linje(0.5, 0, 3)), "linje(0.5, 0, 3) skal gi 0.5*3 + 0 = 1.5, som i fane 3.1. Det er stigningstallet a som skal ganges med tiden t."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (7)) < 1e-8)(linje(2, 1, 3)), "linje(2, 1, 3) skal gi 2*3 + 1 = 7. Husk å legge til starttemperaturen b."
assert all((lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - svar) < 1e-8)(linje(a, b, t)) for a, b, t, svar in ((0.5, 0.5, 6, 3.5), (-1, 2, 3, -1), (0, 3, 2, 3))), "linje(0.5, 0.5, 6) skal gi 3.5, som anslaget ved seks minutter i fane 3.3. linje(-1, 2, 3) skal gi -1, og linje(0, 3, 2) skal gi 3."
assert (lambda v: getattr(v, "shape", None) == (5,) and __import__("numpy").allclose(v, [1, 1.5, 2, 2.5, 3]))(linje(0.5, 0.5, __import__("numpy").array([1, 2, 3, 4, 5]))), "Med t = np.array([1, 2, 3, 4, 5]) skal linje(0.5, 0.5, t) gi en array med de fem temperaturene 1, 1.5, 2, 2.5 og 3. Bruk bare * og + på t, ikke int, float eller math."

## RIGHT ##
def linje(a, b, t):
    return a*t + b

## WRONG ##
def linje(a, b, t):
    return a + b*t
```
#### 2. Kvadratsummen for en linje

Funksjonen `kvadratsum_linje(a, b, t, maalt)` skal måle hvor godt linjen $T(t)=at+b$ passer til målingene. Som mål bruker vi kvadratsummen $S(a,b)$ fra minste kvadraters metode i fane 3.1. Fullfør funksjonen slik at den returnerer $S(a,b)$ som et tall. Listen `t` inneholder måletidene $t_i$ i minutter. Listen `maalt` inneholder de målte temperaturene $T_i$ i samme rekkefølge. Avviket for måling nummer $i$ er modell minus måling, $at_i+b-T_i$. Kvadratsummen er summen av de kvadrerte avvikene, $S(a,b)=\sum_i (at_i+b-T_i)^2$. Gjør listene om til NumPy-arrays med `np.array`. Da regner `*`, `+` og `-` med alle målingene på én gang, som i kodevinduet i fane 3.1. Bruk `sum` til slutt. For eksempel skal `kvadratsum_linje(0.5, 0, [1, 2, 3, 4, 5], [1, 1, 3, 2, 3])` gi 2,75, som i tabellen i fane 3.1.

```{.py-exercise}
#| label: optimisation-fit-line-square-sum
#| caption: Kvadratsummen for en linje
#| task: "Funksjonen kvadratsum_linje(a, b, t, maalt) skal måle hvor godt linjen T(t) = a*t + b passer til målingene. Som mål bruker vi kvadratsummen S(a,b) fra minste kvadraters metode i fane 3.1. Fullfør funksjonen slik at den returnerer S(a,b) som et tall. Listen t inneholder måletidene t_i i minutter. Listen maalt inneholder de målte temperaturene T_i i samme rekkefølge. Avviket for måling nummer i er modell minus måling, a*t_i + b - T_i. Kvadratsummen er summen av de kvadrerte avvikene, S(a,b) = summen over i av (a*t_i + b - T_i)^2. Gjør listene om til NumPy-arrays med np.array. Da regner *, + og - med alle målingene på én gang, som i kodevinduet i fane 3.1. Bruk sum til slutt. For eksempel skal kvadratsum_linje(0.5, 0, [1, 2, 3, 4, 5], [1, 1, 3, 2, 3]) gi 2,75, som i tabellen i fane 3.1."
import numpy as np

def kvadratsum_linje(a, b, t, maalt):
    # Gjør t og maalt om til NumPy-arrays.
    # Regn ut avvikene, modell minus måling, for alle målingene.
    # Returner summen av de kvadrerte avvikene.
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (2.75)) < 1e-8)(kvadratsum_linje(0.5, 0, [1, 2, 3, 4, 5], [1, 1, 3, 2, 3])), "kvadratsum_linje(0.5, 0, [1, 2, 3, 4, 5], [1, 1, 3, 2, 3]) skal gi 0.25 + 0 + 2.25 + 0 + 0.25 = 2.75, som i tabellen i fane 3.1. Kvadrer hvert avvik før du legger sammen."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (1.5)) < 1e-8)(kvadratsum_linje(0.5, 0.5, [1, 2, 3, 4, 5], [1, 1, 3, 2, 3])), "kvadratsum_linje(0.5, 0.5, [1, 2, 3, 4, 5], [1, 1, 3, 2, 3]) skal gi 1.5. Avvikene er 0, 0.5, -1, 0.5 og 0. Summen av avvikene er 0, men summen av kvadratene er det ikke."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (1.9)) < 1e-8)(kvadratsum_linje(0.7, 0.1, [1, 2, 3, 4, 5], [1, 1, 3, 2, 4])), "kvadratsum_linje(0.7, 0.1, [1, 2, 3, 4, 5], [1, 1, 3, 2, 4]) skal gi 1.9. Det er linjen fra fane 3.3 når siste måling er 4."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (5)) < 1e-8)(kvadratsum_linje(0.5, 20, [0, 10, 20], [20, 27, 29])), "kvadratsum_linje(0.5, 20, [0, 10, 20], [20, 27, 29]) skal gi 5, fordi avvikene er 0, -2 og 1. Bruk målingene i t og maalt, uansett hvor mange de er."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (9)) < 1e-8)(kvadratsum_linje(2, 1, [3], [4])), "kvadratsum_linje(2, 1, [3], [4]) skal gi 9. Med én måling er avviket 2*3 + 1 - 4 = 3, og kvadratet er 9."

## RIGHT ##
import numpy as np

def kvadratsum_linje(a, b, t, maalt):
    t = np.array(t)
    maalt = np.array(maalt)
    avvik = a*t + b - maalt
    return sum(avvik**2)

## WRONG ##
import numpy as np

def kvadratsum_linje(a, b, t, maalt):
    t = np.array(t)
    maalt = np.array(maalt)
    avvik = a*t + b - maalt
    return sum(avvik)**2
```
#### 3. Flytt linjen opp og ned

Funksjonen `kvadratsummer(a, b_verdier, t, maalt)` skal lage en tabell med kvadratsummer for flere verdier av starttemperaturen $b$. I fane 3.1 gjør vi det samme for hånd når vi flytter linjen opp en halv grad. Stigningstallet $a$ er det samme hele tiden. Fullfør funksjonen slik at den returnerer en liste med kvadratsummen $S(a,b)=\sum_i (at_i+b-T_i)^2$ for hver $b$ i `b_verdier`, i samme rekkefølge. `b_verdier` er en liste eller en NumPy-array, for eksempel fra `np.linspace`. `t` og `maalt` er lister med måletider og målte temperaturer, som i oppgave 2. Lag en tom liste. Gå gjennom `b_verdier` med en `for`-løkke. For hver $b$ regner du ut kvadratsummen på samme måte som i oppgave 2 og legger den til i listen med `append`. Skriv beregningen inne i løkken. Funksjonen fra oppgave 2 finnes ikke her, fordi hver oppgave kjøres for seg. For eksempel skal `kvadratsummer(0.5, [0, 0.5, 1], [1, 2, 3, 4, 5], [1, 1, 3, 2, 3])` gi `[2.75, 1.5, 2.75]`. Kvadratsummen faller fra 2,75 til 1,5 når vi flytter linjen opp en halv grad. Den stiger igjen når vi flytter linjen en halv grad til.

```{.py-exercise}
#| label: optimisation-fit-square-sum-table
#| caption: Flytt linjen opp og ned
#| task: "Funksjonen kvadratsummer(a, b_verdier, t, maalt) skal lage en tabell med kvadratsummer for flere verdier av starttemperaturen b. I fane 3.1 gjør vi det samme for hånd når vi flytter linjen opp en halv grad. Stigningstallet a er det samme hele tiden. Fullfør funksjonen slik at den returnerer en liste med kvadratsummen S(a,b) = summen over i av (a*t_i + b - T_i)^2 for hver b i b_verdier, i samme rekkefølge. b_verdier er en liste eller en NumPy-array, for eksempel fra np.linspace. t og maalt er lister med måletider og målte temperaturer, som i oppgave 2. Lag en tom liste. Gå gjennom b_verdier med en for-løkke. For hver b regner du ut kvadratsummen på samme måte som i oppgave 2 og legger den til i listen med append. Skriv beregningen inne i løkken. Funksjonen fra oppgave 2 finnes ikke her, fordi hver oppgave kjøres for seg. For eksempel skal kvadratsummer(0.5, [0, 0.5, 1], [1, 2, 3, 4, 5], [1, 1, 3, 2, 3]) gi [2.75, 1.5, 2.75]. Kvadratsummen faller fra 2,75 til 1,5 når vi flytter linjen opp en halv grad. Den stiger igjen når vi flytter linjen en halv grad til."
import numpy as np

def kvadratsummer(a, b_verdier, t, maalt):
    # Gjør t og maalt om til NumPy-arrays, og lag en tom liste.
    # Gå gjennom hver b i b_verdier, regn ut kvadratsummen og legg den til i listen.
    # Returner listen.
    pass

## TESTS ##
assert (lambda v: isinstance(v, (list, tuple, __import__("numpy").ndarray)) and len(v) == 3 and all(isinstance(x, __import__("numbers").Real) and not isinstance(x, bool) and abs(x - y) < 1e-8 for x, y in zip(v, (2.75, 1.5, 2.75))))(kvadratsummer(0.5, [0, 0.5, 1], [1, 2, 3, 4, 5], [1, 1, 3, 2, 3])), "kvadratsummer(0.5, [0, 0.5, 1], [1, 2, 3, 4, 5], [1, 1, 3, 2, 3]) skal gi [2.75, 1.5, 2.75], én kvadratsum for hver b. Kvadrer hvert avvik før du legger sammen."
assert all((lambda v: isinstance(v, (list, tuple, __import__("numpy").ndarray)) and len(v) == n)(kvadratsummer(0.5, bv, [1, 2, 3, 4, 5], [1, 1, 3, 2, 3])) for bv, n in (([0, 0.5, 1, 1.5], 4), ([1], 1))), "Listen skal ha ett tall for hver verdi i b_verdier: fire tall for fire b-verdier og ett tall for én. Står return inne i løkken, stopper funksjonen etter første b."
assert (lambda v: isinstance(v, (list, tuple, __import__("numpy").ndarray)) and len(v) == 5 and all(isinstance(x, __import__("numbers").Real) and not isinstance(x, bool) and abs(x - y) < 1e-8 for x, y in zip(v, (2.1, 1.95, 1.9, 1.95, 2.1))))(kvadratsummer(0.7, __import__("numpy").linspace(-0.1, 0.3, 5), [1, 2, 3, 4, 5], [1, 1, 3, 2, 4])), "Med 4 som siste måling skal kvadratsummer(0.7, np.linspace(-0.1, 0.3, 5), [1, 2, 3, 4, 5], [1, 1, 3, 2, 4]) gi [2.1, 1.95, 1.9, 1.95, 2.1]. Den minste verdien 1.9 hører til linjen fra fane 3.3. Løkken skal virke også når b_verdier er en NumPy-array."
assert (lambda v: isinstance(v, (list, tuple, __import__("numpy").ndarray)) and len(v) == 3 and all(isinstance(x, __import__("numbers").Real) and not isinstance(x, bool) and abs(x - y) < 1e-8 for x, y in zip(v, (10, 5, 6))))(kvadratsummer(0.5, [19, 20, 21], [0, 10, 20], [20, 27, 29])), "kvadratsummer(0.5, [19, 20, 21], [0, 10, 20], [20, 27, 29]) skal gi [10, 5, 6]. Bruk t og maalt fra argumentene, ikke målingene fra fane 3.1."
assert (lambda v: isinstance(v, (list, tuple, __import__("numpy").ndarray)) and len(v) == 3 and all(isinstance(x, __import__("numbers").Real) and not isinstance(x, bool) and abs(x - y) < 1e-8 for x, y in zip(v, (10, 2, 1))))(kvadratsummer(1, [0, 1, 1.5], [0, 1, 2, 3], [1, 3, 3, 5])), "kvadratsummer(1, [0, 1, 1.5], [0, 1, 2, 3], [1, 3, 3, 5]) skal gi [10, 2, 1]. Her er det fire målinger, så hver kvadratsum har fire ledd."

## RIGHT ##
import numpy as np

def kvadratsummer(a, b_verdier, t, maalt):
    t = np.array(t)
    maalt = np.array(maalt)
    summer = []
    for b in b_verdier:
        avvik = a*t + b - maalt
        summer.append(sum(avvik**2))
    return summer

## WRONG ##
import numpy as np

def kvadratsummer(a, b_verdier, t, maalt):
    t = np.array(t)
    maalt = np.array(maalt)
    summer = []
    for b in b_verdier:
        avvik = a*t + b - maalt
        summer.append(sum(avvik**2))
        return summer
```
#### 4. Avvik i alle ligningene

Funksjonen `avvik_krav(A, b)` skal vise hvor godt hver ligning stemmer etter at `np.linalg.lstsq` har funnet verdiene av $x$ og $y$ som gir minst kvadratsum, som i fane 3.2. Der har vi tre ligninger, men bare to ukjente. `A` er en liste med rader, og `b` er en liste med høyresidene, som i kodevinduet i fane 3.2. Hvis rad nummer $i$ i `A` er $[p, q]$ og høyresiden er $b_i$, er avviket i ligning $i$ venstre side minus høyre side, $px+qy-b_i$. Funksjonen skal returnere en liste med ett avvik for hver ligning, i samme rekkefølge som radene i `A`. Startkoden finner $x$ og $y$ riktig, men returnerer alltid bare to avvik, like mange som det er ukjente. For eksempel skal `avvik_krav([[1, 1], [1, 2], [0, 1]], [1, 2, 2])` gi tre avvik, omtrent −1/3, 1/3 og −1/3, som i fane 3.2. Startkoden gir bare de to første. Endre koden slik at den virker for et hvilket som helst antall ligninger. Bruk `len` for å finne antallet.

```{.py-exercise}
#| label: optimisation-fit-equation-residuals
#| caption: Avvik i alle ligningene
#| task: "Funksjonen avvik_krav(A, b) skal vise hvor godt hver ligning stemmer etter at np.linalg.lstsq har funnet verdiene av x og y som gir minst kvadratsum, som i fane 3.2. Der har vi tre ligninger, men bare to ukjente. A er en liste med rader, og b er en liste med høyresidene, som i kodevinduet i fane 3.2. Hvis rad nummer i i A er [p, q] og høyresiden er b_i, er avviket i ligning i venstre side minus høyre side, p*x + q*y - b_i. Funksjonen skal returnere en liste med ett avvik for hver ligning, i samme rekkefølge som radene i A. Startkoden finner x og y riktig, men returnerer alltid bare to avvik, like mange som det er ukjente. For eksempel skal avvik_krav([[1, 1], [1, 2], [0, 1]], [1, 2, 2]) gi tre avvik, omtrent -1/3, 1/3 og -1/3, som i fane 3.2. Startkoden gir bare de to første. Endre koden slik at den virker for et hvilket som helst antall ligninger. Bruk len for å finne antallet."
import numpy as np

def avvik_krav(A, b):
    x, y = np.linalg.lstsq(A, b, rcond=None)[0]
    avvik = []
    for i in range(2):
        p, q = A[i]
        avvik.append(p*x + q*y - b[i])
    return avvik

## TESTS ##
assert (lambda v: isinstance(v, (list, tuple, __import__("numpy").ndarray)) and len(v) == 3 and all(isinstance(x, __import__("numbers").Real) and not isinstance(x, bool) and abs(x - y) < 1e-8 for x, y in zip(v, (-1/3, 1/3, -1/3))))(avvik_krav([[1, 1], [1, 2], [0, 1]], [1, 2, 2])), "avvik_krav([[1, 1], [1, 2], [0, 1]], [1, 2, 2]) skal gi tre avvik, omtrent -0.333, 0.333 og -0.333, som i fane 3.2. Listen skal ha ett avvik for hver ligning, ikke ett for hver ukjent."
assert (lambda v: isinstance(v, (list, tuple, __import__("numpy").ndarray)) and len(v) == 5 and all(isinstance(x, __import__("numbers").Real) and not isinstance(x, bool) and abs(x - y) < 1e-8 for x, y in zip(v, (0, 0.5, -1, 0.5, 0))))(avvik_krav([[1, 1], [2, 1], [3, 1], [4, 1], [5, 1]], [1, 1, 3, 2, 3])), "Med radene [[1, 1], [2, 1], [3, 1], [4, 1], [5, 1]] og b = [1, 1, 3, 2, 3] fra fane 3.3 skal avvik_krav gi fem avvik: 0, 0.5, -1, 0.5 og 0. Går løkken gjennom alle radene, også når det er fem?"
assert (lambda v: isinstance(v, (list, tuple, __import__("numpy").ndarray)) and len(v) == 4 and all(isinstance(x, __import__("numbers").Real) and not isinstance(x, bool) and abs(x - y) < 1e-8 for x, y in zip(v, (1/3, 1/3, -1/3, 0))))(avvik_krav([[1, 0], [0, 1], [1, 1], [1, -1]], [1, 1, 3, 0])), "avvik_krav([[1, 0], [0, 1], [1, 1], [1, -1]], [1, 1, 3, 0]) skal gi fire avvik, omtrent 0.333, 0.333, -0.333 og 0. Avviket er venstre side minus høyre side."
assert (lambda v: isinstance(v, (list, tuple, __import__("numpy").ndarray)) and len(v) == 3 and all(isinstance(x, __import__("numbers").Real) and not isinstance(x, bool) and abs(x) < 1e-8 for x in v))(avvik_krav([[1, 1], [1, 2], [0, 1]], [1, 2, 1])), "Når siste tall i b er 1, stemmer alle tre ligningene i fane 3.2. Da skal avvik_krav([[1, 1], [1, 2], [0, 1]], [1, 2, 1]) gi tre avvik som alle er 0."
assert (lambda v: isinstance(v, (list, tuple, __import__("numpy").ndarray)) and len(v) == 2 and all(isinstance(x, __import__("numbers").Real) and not isinstance(x, bool) and abs(x) < 1e-8 for x in v))(avvik_krav([[1, 1], [1, -1]], [3, 1])), "Med like mange ligninger som ukjente stemmer begge ligningene. avvik_krav([[1, 1], [1, -1]], [3, 1]) skal gi to avvik som begge er 0."

## RIGHT ##
import numpy as np

def avvik_krav(A, b):
    x, y = np.linalg.lstsq(A, b, rcond=None)[0]
    avvik = []
    for i in range(len(b)):
        p, q = A[i]
        avvik.append(p*x + q*y - b[i])
    return avvik

## WRONG ##
import numpy as np

def avvik_krav(A, b):
    x, y = np.linalg.lstsq(A, b, rcond=None)[0]
    avvik = []
    for i in range(3):
        p, q = A[i]
        avvik.append(p*x + q*y - b[i])
    return avvik
```
#### 5. Tilpass linjen og gi et anslag

Funksjonen `anslag_linje(t, maalt, t_ny)` skal tilpasse linjen $T(t)=at+b$ til en måleserie og bruke linjen til å anslå temperaturen ved tiden `t_ny`. I fane 3.3 gjør vi det samme for seks minutter. Funksjonen skal returnere anslaget $at_{ny}+b$ som et tall. Listen `t` inneholder måletidene i minutter, og `maalt` inneholder de målte temperaturene i grader. Hver måling gir én rad i matrisen `A`. Raden skal være $[t_i, 1]$, der $t_i$ er tiden for måling nummer $i$, som i tabellen i fane 3.3. Startkoden lager `A` med en løkke, finner $a$ og $b$ med `np.linalg.lstsq` og returnerer anslaget. Men radene blir feil, så både linjen og anslaget blir feil. For eksempel skal `anslag_linje([1, 2, 3, 4, 5], [1, 1, 3, 2, 3], 6)` gi 3,5, som i fane 3.3, men startkoden gir omtrent 4. Rett løkken som lager radene. Funksjonen skal virke for alle måletider, ikke bare for 1, 2, 3, 4 og 5.

```{.py-exercise}
#| label: optimisation-fit-line-forecast
#| caption: Tilpass linjen og gi et anslag
#| task: "Funksjonen anslag_linje(t, maalt, t_ny) skal tilpasse linjen T(t) = a*t + b til en måleserie og bruke linjen til å anslå temperaturen ved tiden t_ny. I fane 3.3 gjør vi det samme for seks minutter. Funksjonen skal returnere anslaget a*t_ny + b som et tall. Listen t inneholder måletidene i minutter, og maalt inneholder de målte temperaturene i grader. Hver måling gir én rad i matrisen A. Raden skal være [t_i, 1], der t_i er tiden for måling nummer i, som i tabellen i fane 3.3. Startkoden lager A med en løkke, finner a og b med np.linalg.lstsq og returnerer anslaget. Men radene blir feil, så både linjen og anslaget blir feil. For eksempel skal anslag_linje([1, 2, 3, 4, 5], [1, 1, 3, 2, 3], 6) gi 3,5, som i fane 3.3, men startkoden gir omtrent 4. Rett løkken som lager radene. Funksjonen skal virke for alle måletider, ikke bare for 1, 2, 3, 4 og 5."
import numpy as np

def anslag_linje(t, maalt, t_ny):
    A = []
    for i in range(len(t)):
        A.append([i, 1])
    a, b = np.linalg.lstsq(A, maalt, rcond=None)[0]
    return a*t_ny + b

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (3.5)) < 1e-8)(anslag_linje([1, 2, 3, 4, 5], [1, 1, 3, 2, 3], 6)), "anslag_linje([1, 2, 3, 4, 5], [1, 1, 3, 2, 3], 6) skal gi 3.5, som i fane 3.3. Hvilke tall står først i radene i A? Sammenlign med tidene i tabellen i fane 3.3."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (4.3)) < 1e-8)(anslag_linje([1, 2, 3, 4, 5], [1, 1, 3, 2, 4], 6)), "Med 4 som siste måling skal anslag_linje([1, 2, 3, 4, 5], [1, 1, 3, 2, 4], 6) gi 4.3, som i fane 3.3. Linjen er da T = 0.7t + 0.1. Tallet foran a står først i hver rad."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (3.5)) < 1e-8)(anslag_linje([2, 4, 6, 8, 10], [1, 1, 3, 2, 3], 12)), "Med målinger hvert andre minutt skal anslag_linje([2, 4, 6, 8, 10], [1, 1, 3, 2, 3], 12) gi 3.5. Stigningstallet blir 0.25 fordi tidene er doblet. Bruker radene tidene i t?"
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (40)) < 1e-8)(anslag_linje([0, 10, 20, 30], [20, 25, 30, 35], 40)), "Målingene 20, 25, 30 og 35 ved 0, 10, 20 og 30 minutter ligger nøyaktig på linjen T = 0.5t + 20. Da skal anslag_linje([0, 10, 20, 30], [20, 25, 30, 35], 40) gi 40."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (6.5)) < 1e-8)(anslag_linje([0, 1, 2, 3], [1, 2, 4, 5], 4)), "anslag_linje([0, 1, 2, 3], [1, 2, 4, 5], 4) skal gi 6.5. Her starter måletidene på 0, og linjen er T = 1.4t + 0.9."

## RIGHT ##
import numpy as np

def anslag_linje(t, maalt, t_ny):
    A = []
    for i in range(len(t)):
        A.append([t[i], 1])
    a, b = np.linalg.lstsq(A, maalt, rcond=None)[0]
    return a*t_ny + b

## WRONG ##
import numpy as np

def anslag_linje(t, maalt, t_ny):
    A = []
    for i in range(len(t)):
        A.append([i + 1, 1])
    a, b = np.linalg.lstsq(A, maalt, rcond=None)[0]
    return a*t_ny + b
```
### 6. Feilsøking – En linje med for stor kvadratsum {#debugging}

**Startkoden har én feil.** Bruk **Kjør** for å prøve programmet. Denne oppgaven gir ikke poeng.

Programmet skal finne linjen $T(t)=at+b$ som passer best til de fem temperaturmålingene. Først regner det ut summene fra tabellen i fane 3.3. Så setter det opp de to normalligningene og løser dem. Riktig svar er $a=0{,}5$ og $b=0{,}5$ med kvadratsum 1,5. Programmet finner en annen linje, og kvadratsummen blir større enn 1,5. Hvordan kan det skje når vi leter etter den minste kvadratsummen? Finn feilen. Kjør også med 4 som siste måling. Da skal linjen bli $T(t)=0{,}7t+0{,}1$.

```{.pyodide-python}
#| label: optimisation-fit-debug
#| task: "Programmet skal finne linjen $T(t)=at+b$ som passer best til de fem temperaturmålingene. Først regner det ut summene fra tabellen i fane 3.3. Så setter det opp de to normalligningene og løser dem. Riktig svar er $a=0{,}5$ og $b=0{,}5$ med kvadratsum 1,5. Programmet finner en annen linje, og kvadratsummen blir større enn 1,5. Hvordan kan det skje når vi leter etter den minste kvadratsummen? Finn feilen. Kjør også med 4 som siste måling. Da skal linjen bli $T(t)=0{,}7t+0{,}1$. Hjelp studenten med å undersøke feilen uten å gi den rettede koden."
#| feedback-policy: basic-python
# Feilsøking. Startkoden har én feil.
import numpy as np

t = np.array([1, 2, 3, 4, 5])
maalt = np.array([1, 1, 3, 2, 3])
# Normalligningene: tallene foran a og b, og høyresidene
venstre = [[sum(t**2), sum(t)],
           [sum(t), 1]]
hoyre = [sum(t*maalt), sum(maalt)]
a, b = np.linalg.lstsq(venstre, hoyre, rcond=None)[0]
print("a og b:", round(a, 2), round(b, 2))
print("Kvadratsum:", round(sum((a*t + b - maalt)**2), 2))
```
