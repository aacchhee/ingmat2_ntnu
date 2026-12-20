### Funksjoner og koordinater

**Bruk vanlig Python uten SymPy.** Finn først uttrykket du trenger. Skriv så beregningen i Python. Hver oppgave er uavhengig av de andre. **Sjekk** tester svaret ditt med flere verdier. Bruk `return` for å gi svaret tilbake.

**Oppgave 1–3 · Fyll ut funksjonen**

Behold linjen som begynner med `def`. Bytt ut `pass` med din egen kode. Behold innrykket på fire mellomrom. I Python skriver du $x^2$ som `x**2`. Du kan returnere et par med `return (a, b)`.

#### 1. Høyden i et punkt

En funksjon av to variabler kan gi høyden over et kart, som i fane 1.1. Fullfør `hoyde(x, y)` slik at den returnerer høyden $z=x^2+2y$ i punktet $(x,y)$ som et tall. I Python skriver du $x^2$ som `x**2` og $2y$ som `2*y`. For eksempel skal `hoyde(2, 3)` gi $2^2+2\cdot 3=10$. Bruk `return`. Det holder ikke å skrive ut tallet med `print`.

```{.py-exercise}
#| label: felles-surfaces-height-function
#| caption: Høyden i et punkt
#| task: Bruk vanlig Python uten SymPy. En funksjon av to variabler kan gi høyden over et kart, som i fane 1.1. Fullfør hoyde(x, y) slik at den returnerer høyden z = x^2 + 2y i punktet (x, y) som et tall. I Python skriver du x^2 som x**2 og 2y som 2*y. For eksempel skal hoyde(2, 3) gi 2^2 + 2*3 = 10. Bruk return. Det holder ikke å skrive ut tallet med print.
def hoyde(x, y):
    # Regn ut høyden og returner den.
    pass

## TESTS ##
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (10)) < 1e-8)(hoyde(2, 3)), "hoyde(2, 3) skal gi 2**2 + 2*3 = 10. Returnerer funksjonen tallet med return, og ikke bare med print?"
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (11)) < 1e-8)(hoyde(-3, 1)), "hoyde(-3, 1) skal gi (-3)**2 + 2*1 = 11."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (-3)) < 1e-8)(hoyde(1, -2)), "hoyde(1, -2) skal gi 1**2 + 2*(-2) = -3."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (0.25)) < 1e-8)(hoyde(0.5, 0)), "hoyde(0.5, 0) skal gi 0.5**2 = 0.25."

## RIGHT ##
def hoyde(x, y):
    return x**2 + 2*y

## WRONG ##
def hoyde(x, y):
    return x**2 + y
```
#### 2. Koordinatene til et punkt på en kurve

En kurve i planet kan beskrives med en parameter $t$, som i fane 1.2. Ett tall $t$ inn gir et punkt $(x,y)$ ut. Her er $x=t$ og $y=t^2-1$. Fullfør `punkt(t)` slik at den returnerer punktet som et par `(x, y)`, med $x$ først. Et par returnerer du med `return (a, b)`. For eksempel skal `punkt(-2)` gi `(-2, 3)`, fordi $(-2)^2-1=3$.

```{.py-exercise}
#| label: felles-surfaces-curve-point
#| caption: Koordinatene til et punkt på en kurve
#| task: Bruk vanlig Python uten SymPy. En kurve i planet kan beskrives med en parameter t, som i fane 1.2. Ett tall t inn gir et punkt (x, y) ut. Her er x = t og y = t^2 - 1. Fullfør punkt(t) slik at den returnerer punktet som et par (x, y), med x først. Et par returnerer du med return (a, b). For eksempel skal punkt(-2) gi (-2, 3), fordi (-2)^2 - 1 = 3.
def punkt(t):
    # Regn ut x og y.
    # Returner x og y som et par.
    pass

## TESTS ##
assert (lambda resultat: (isinstance(resultat, (tuple, list)) or getattr(resultat, "shape", None) == (2,)) and len(resultat) == 2 and all(isinstance(x, __import__("numbers").Real) and not isinstance(x, bool) and abs(x-y) < 1e-8 for x, y in zip(resultat, (-2, 3))))(punkt(-2)), "Med x = t og y = t**2 - 1 skal punkt(-2) gi (-2, 3). Står x først i paret?"
assert (lambda resultat: (isinstance(resultat, (tuple, list)) or getattr(resultat, "shape", None) == (2,)) and len(resultat) == 2 and all(isinstance(x, __import__("numbers").Real) and not isinstance(x, bool) and abs(x-y) < 1e-8 for x, y in zip(resultat, (0, -1))))(punkt(0)), "punkt(0) skal gi (0, -1)."
assert (lambda resultat: (isinstance(resultat, (tuple, list)) or getattr(resultat, "shape", None) == (2,)) and len(resultat) == 2 and all(isinstance(x, __import__("numbers").Real) and not isinstance(x, bool) and abs(x-y) < 1e-8 for x, y in zip(resultat, (1, 0))))(punkt(1)), "punkt(1) skal gi (1, 0)."
assert (lambda resultat: (isinstance(resultat, (tuple, list)) or getattr(resultat, "shape", None) == (2,)) and len(resultat) == 2 and all(isinstance(x, __import__("numbers").Real) and not isinstance(x, bool) and abs(x-y) < 1e-8 for x, y in zip(resultat, (0.5, -0.75))))(punkt(0.5)), "punkt(0.5) skal gi (0.5, -0.75)."

## RIGHT ##
def punkt(t):
    return (t, t**2 - 1)

## WRONG ##
def punkt(t):
    return (t**2 - 1, t)
```
#### 3. Nivåkurven gjennom et punkt

Fullfør `nivaakurve(x, y)` slik at den finner nivåkurven gjennom punktet $(x,y)$ for skålen $z=x^2+y^2$ fra fane 1.2. Fyller vi skålen med vann til høyden $c\ge 0$, er vannkanten nivåkurven $x^2+y^2=c$. Det er en sirkel med sentrum i origo og radius $\sqrt{c}$. Regn først ut nivåverdien $c=x^2+y^2$ i punktet. Regn så ut radien $r=\sqrt{c}$. Kvadratroten av `c` kan du skrive som `c**0.5`. Returner paret `(c, r)`, med $c$ først. For eksempel skal `nivaakurve(3, 4)` gi `(25, 5.0)`, fordi $3^2+4^2=25$ og $\sqrt{25}=5$.

```{.py-exercise}
#| label: felles-surfaces-level-curve-radius
#| caption: Nivåkurven gjennom et punkt
#| task: Bruk vanlig Python uten SymPy. Fullfør nivaakurve(x, y) slik at den finner nivåkurven gjennom punktet (x, y) for skålen z = x^2 + y^2 fra fane 1.2. Fyller vi skålen med vann til høyden c >= 0, er vannkanten nivåkurven x^2 + y^2 = c. Det er en sirkel med sentrum i origo og radius kvadratroten av c. Regn først ut nivåverdien c = x^2 + y^2 i punktet. Regn så ut radien r = kvadratroten av c. Kvadratroten av c kan du skrive som c**0.5. Returner paret (c, r), med c først. For eksempel skal nivaakurve(3, 4) gi (25, 5.0), fordi 3^2 + 4^2 = 25 og kvadratroten av 25 er 5.
def nivaakurve(x, y):
    # Regn ut nivåverdien c i punktet (x, y).
    # Regn ut radien r til sirkelen.
    # Returner c og r som et par.
    pass

## TESTS ##
assert (lambda resultat: (isinstance(resultat, (tuple, list)) or getattr(resultat, "shape", None) == (2,)) and len(resultat) == 2 and all(isinstance(x, __import__("numbers").Real) and not isinstance(x, bool) and abs(x-y) < 1e-8 for x, y in zip(resultat, (25, 5))))(nivaakurve(3, 4)), "Nivåkurven gjennom (3, 4) er sirkelen x**2 + y**2 = 25 med radius 5. Da skal nivaakurve(3, 4) gi (25, 5.0), med c først."
assert (lambda resultat: (isinstance(resultat, (tuple, list)) or getattr(resultat, "shape", None) == (2,)) and len(resultat) == 2 and all(isinstance(x, __import__("numbers").Real) and not isinstance(x, bool) and abs(x-y) < 1e-8 for x, y in zip(resultat, (2, 1.4142135623730951))))(nivaakurve(-1, 1)), "nivaakurve(-1, 1) skal gi (2, 2**0.5), altså omtrent (2, 1.414)."
assert (lambda resultat: (isinstance(resultat, (tuple, list)) or getattr(resultat, "shape", None) == (2,)) and len(resultat) == 2 and all(isinstance(x, __import__("numbers").Real) and not isinstance(x, bool) and abs(x-y) < 1e-8 for x, y in zip(resultat, (6.25, 2.5))))(nivaakurve(1.5, 2)), "nivaakurve(1.5, 2) skal gi (6.25, 2.5)."
assert (lambda resultat: (isinstance(resultat, (tuple, list)) or getattr(resultat, "shape", None) == (2,)) and len(resultat) == 2 and all(isinstance(x, __import__("numbers").Real) and not isinstance(x, bool) and abs(x-y) < 1e-8 for x, y in zip(resultat, (0, 0))))(nivaakurve(0, 0)), "I origo er c = 0, og sirkelen krymper til ett punkt. nivaakurve(0, 0) skal gi (0, 0)."

## RIGHT ##
def nivaakurve(x, y):
    c = x**2 + y**2
    r = c**0.5
    return (c, r)

## WRONG ##
def nivaakurve(x, y):
    c = x**2 + y**2
    r = c
    return (c, r)
```
**Oppgave 4–5 · Endre startkoden**

#### 4. En tabell over banen

Vi vil lage en tabell over høyden til et punkt som beveger seg langs kurven $x=t$, $y=t^2-1$ fra oppgave 2. Funksjonen `banetabell(T)` skal returnere en NumPy-array med høyden $y$ for $t=0;\ 0{,}5;\ 1;\ \ldots;\ T$, altså med $0{,}5$ mellom nabotidspunktene. Her er $T$ et positivt heltall. Som i fane 1.2 lager koden tidspunktene med `np.linspace(0, T, n)`, der `n` er antallet punkter. Husk at `np.linspace(0, 3, 4)` gir de fire tidspunktene 0, 1, 2 og 3, med tre mellomrom. Startkoden velger feil `n`. Nå gir `banetabell(2)` bare fire høyder, fordi tidspunktene blir 0, 2/3, 4/3 og 2. Den skal gi de fem høydene `[-1, -0.75, 0, 1.25, 3]` for $t=0;\ 0{,}5;\ 1;\ 1{,}5;\ 2$. Endre linjen med `n` slik at det blir $0{,}5$ mellom nabotidspunktene for alle $T$. Tallet `n` må være et heltall.

```{.py-exercise}
#| label: felles-surfaces-path-table
#| caption: En tabell over banen
#| task: Bruk vanlig Python uten SymPy. Vi vil lage en tabell over høyden til et punkt som beveger seg langs kurven x = t, y = t^2 - 1 fra oppgave 2. Funksjonen banetabell(T) skal returnere en NumPy-array med høyden y for t = 0; 0,5; 1; ...; T, altså med 0,5 mellom nabotidspunktene. Her er T et positivt heltall. Som i fane 1.2 lager koden tidspunktene med np.linspace(0, T, n), der n er antallet punkter. Husk at np.linspace(0, 3, 4) gir de fire tidspunktene 0, 1, 2 og 3, med tre mellomrom. Startkoden velger feil n. Nå gir banetabell(2) bare fire høyder, fordi tidspunktene blir 0, 2/3, 4/3 og 2. Den skal gi de fem høydene [-1, -0.75, 0, 1.25, 3] for t = 0; 0,5; 1; 1,5; 2. Endre linjen med n slik at det blir 0,5 mellom nabotidspunktene for alle T. Tallet n må være et heltall.
def banetabell(T):
    import numpy as np
    n = 2*T                     # antall tidspunkter
    t = np.linspace(0, T, n)    # tidspunktene fra 0 til T
    y = t**2 - 1                # høyden i hvert tidspunkt
    return y

## TESTS ##
assert (lambda resultat: hasattr(resultat, "__len__") and len(resultat) == 5 and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in zip(resultat, (-1, -0.75, 0, 1.25, 3))))(banetabell(2)), "banetabell(2) skal gi de fem høydene [-1, -0.75, 0, 1.25, 3] for t = 0; 0,5; 1; 1,5; 2. Fem punkter fra 0 til 2 gir fire mellomrom på 0,5."
assert (lambda resultat: hasattr(resultat, "__len__") and len(resultat) == 7)(banetabell(3)), "banetabell(3) skal gi 7 tall, ett for hvert tidspunkt 0; 0,5; 1; ...; 3."
assert (lambda resultat: hasattr(resultat, "__len__") and len(resultat) == 3 and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in zip(resultat, (-1, -0.75, 0))))(banetabell(1)), "banetabell(1) skal gi [-1, -0.75, 0]."
assert (lambda resultat: hasattr(resultat, "__len__") and len(resultat) == 9 and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in zip(resultat, (-1, -0.75, 0, 1.25, 3, 5.25, 8, 11.25, 15))))(banetabell(4)), "banetabell(4) skal gi 9 tall, fra -1 for t = 0 til 15 for t = 4."
assert all((lambda resultat: hasattr(resultat, "__len__") and len(resultat) > 0 and abs(resultat[0] + 1) < 1e-8 and abs(resultat[-1] - (T*T - 1)) < 1e-8)(banetabell(T)) for T in (1, 2, 3)), "Tabellen skal begynne med -1 for t = 0 og slutte med T**2 - 1 for t = T."

## RIGHT ##
def banetabell(T):
    import numpy as np
    n = 2*T + 1
    t = np.linspace(0, T, n)
    y = t**2 - 1
    return y

## WRONG ##
def banetabell(T):
    import numpy as np
    t = np.arange(0, T, 0.5)
    y = t**2 - 1
    return y
```
#### 5. Den største høyden i et rutenett

Vi vil finne toppen av en flate ved å regne ut høyden i alle punktene i et rutenett og ta den største med `z.max()`, som i overflateplottet i fane 1.2. Flaten er $z=4-(x-1)^2-(y+1)^2$ over kvadratet der $-2\le x\le 2$ og $-2\le y\le 2$. Den virkelige toppen er $z=4$ i punktet $(1,-1)$. Funksjonen `storste_hoyde(n)` skal lage et rutenett med `n` punkter langs hver akse, altså $n\cdot n$ punkter i alt. Her er `n` et heltall, minst 2. Funksjonen skal returnere den største høyden i rutenettet som et tall. Startkoden lager tabellene `X` og `Y` med `np.meshgrid`. De inneholder koordinatene til hvert punkt i rutenettet. Men formelen for `z` bruker aksene `x` og `y`, som har bare `n` tall hver. Da regner koden bare ut høyden i de `n` punktene der $y=x$. Med $n=5$ ligger nabopunktene 1 fra hverandre, og $(1,-1)$ er med i rutenettet. Likevel gir `storste_hoyde(5)` nå 2, men den skal gi 4. Endre linjen med `z` slik at høyden regnes ut i hvert punkt i rutenettet. Prøv så `storste_hoyde(4)`. Hvorfor blir svaret litt mindre enn 4?

```{.py-exercise}
#| label: felles-surfaces-grid-maximum
#| caption: Den største høyden i et rutenett
#| task: Bruk vanlig Python uten SymPy. Vi vil finne toppen av en flate ved å regne ut høyden i alle punktene i et rutenett og ta den største med z.max(), som i overflateplottet i fane 1.2. Flaten er z = 4 - (x-1)^2 - (y+1)^2 over kvadratet der -2 <= x <= 2 og -2 <= y <= 2. Den virkelige toppen er z = 4 i punktet (1, -1). Funksjonen storste_hoyde(n) skal lage et rutenett med n punkter langs hver akse, altså n*n punkter i alt. Her er n et heltall, minst 2. Funksjonen skal returnere den største høyden i rutenettet som et tall. Startkoden lager tabellene X og Y med np.meshgrid. De inneholder koordinatene til hvert punkt i rutenettet. Men formelen for z bruker aksene x og y, som har bare n tall hver. Da regner koden bare ut høyden i de n punktene der y = x. Med n = 5 ligger nabopunktene 1 fra hverandre, og (1, -1) er med i rutenettet. Likevel gir storste_hoyde(5) nå 2, men den skal gi 4. Endre linjen med z slik at høyden regnes ut i hvert punkt i rutenettet. Prøv så storste_hoyde(4). Hvorfor blir svaret litt mindre enn 4?
def storste_hoyde(n):
    import numpy as np
    x = np.linspace(-2, 2, n)
    y = np.linspace(-2, 2, n)
    X, Y = np.meshgrid(x, y)
    z = 4 - (x - 1)**2 - (y + 1)**2
    return z.max()

## TESTS ##
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (4)) < 1e-8)(storste_hoyde(5)), "Med n = 5 er (1, -1) et punkt i rutenettet, så storste_hoyde(5) skal gi 4. Regner du ut høyden i alle n*n punktene, og ikke bare der y = x?"
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (34/9)) < 1e-8)(storste_hoyde(4)), "storste_hoyde(4) skal gi 34/9 (omtrent 3.778). Da er (1, -1) ikke med i rutenettet, og det nærmeste punktet er (2/3, -2/3)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (3.92)) < 1e-8)(storste_hoyde(6)), "storste_hoyde(6) skal gi 3.92, i punktet (1.2, -1.2)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (4 - 2/49)) < 1e-8)(storste_hoyde(8)), "storste_hoyde(8) skal gi 4 - 2/49, omtrent 3.959."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (4)) < 1e-8)(storste_hoyde(41)), "storste_hoyde(41) skal gi 4."

## RIGHT ##
def storste_hoyde(n):
    import numpy as np
    x = np.linspace(-2, 2, n)
    y = np.linspace(-2, 2, n)
    X, Y = np.meshgrid(x, y)
    z = 4 - (X - 1)**2 - (Y + 1)**2
    return z.max()

## WRONG ##
def storste_hoyde(n):
    import numpy as np
    x = np.linspace(-2, 2, n)
    y = np.linspace(-2, 2, n)
    X, Y = np.meshgrid(x, y)
    z = 4 - (X - 1)**2 - (y + 1)**2
    return z.max()
```