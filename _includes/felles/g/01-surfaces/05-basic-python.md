### Fra regnestykke til funksjon

**Bruk vanlig Python uten SymPy.** Hver oppgave kan kjøres for seg. Prøv eksemplet på papir og velg så **Sjekk** for å prøve programmet med flere verdier.

**Oppgave 1–3 · Fyll ut funksjonen**

Behold linjen med `def`. Bytt ut `pass` med din egen kode og behold innrykket på fire mellomrom. `print` viser en verdi på skjermen. Bruk `return` for å gi svaret tilbake til den som kalte funksjonen.

#### 1. Høyden i et punkt

I [fane 1.1](#several-variables) skrev vi en funksjon for en skål. Prøv nå en ny flate med høyde $z=x^2+2y$. Fullfør `hoyde(x, y)` slik at den returnerer høyden som ett tall. Skriv $x^2$ som `x**2` og $2y$ som `2*y`.

Prøv punktet $(2,3)$ på papir før du kjører `hoyde(2, 3)`.

```{.py-exercise}
#| label: felles-surfaces-height-function
#| caption: Høyden i et punkt
#| task: Bruk vanlig Python uten SymPy. Fullfør hoyde(x, y) slik at den returnerer høyden z = x^2 + 2y som ett tall. Skriv x^2 som x**2 og 2y som 2*y. For eksempel skal hoyde(2, 3) gi 10. Bruk return.
def hoyde(x, y):
    # Regn ut høyden og returner den.
    pass

## TESTS ##
check(hoyde(2, 3), 10, 'hoyde(2, 3) skal gi 2**2 + 2*3 = 10. Returnerer funksjonen tallet med return, og ikke bare med print?')
check(hoyde(-3, 0.25), 9.5, 'hoyde(-3, 0.25) skal gi (-3)**2 + 2*0.25 = 9.5.')
check(hoyde(1, -2), -3, 'hoyde(1, -2) skal gi 1**2 + 2*(-2) = -3.')
check(hoyde(0.5, 0), 0.25, 'hoyde(0.5, 0) skal gi 0.5**2 = 0.25.')

## RIGHT ##
def hoyde(x, y):
    return x**2 + 2*y

## WRONG ##
def hoyde(x, y):
    return x**2 + y
```

#### 2. Koordinatene til et punkt på en kurve

Et punkt følger kurven $x=t$, $y=t^2-1$. Her bestemmer ett tall $t$ begge koordinatene, slik som i [fane 1.2](#curves).

Fullfør `punkt(t)` slik at den returnerer paret `(x, y)`, med $x$ først. Du kan gi to verdier tilbake med `return (a, b)`. Ved $t=-2$ får vi $y=(-2)^2-1=3$, så `punkt(-2)` skal gi `(-2, 3)`.

```{.py-exercise}
#| label: felles-surfaces-curve-point
#| caption: Koordinatene til et punkt på en kurve
#| task: Bruk vanlig Python uten SymPy. Fullfør punkt(t) slik at den returnerer paret (x, y) med x = t og y = t^2 - 1. For eksempel skal punkt(-2) gi (-2, 3).
def punkt(t):
    # Regn ut x og y.
    # Returner x og y som et par.
    pass

## TESTS ##
check(punkt(-2), (-2, 3), 'Med x = t og y = t**2 - 1 skal punkt(-2) gi (-2, 3). Står x først i paret?')
check(punkt(0), (0, -1))
check(punkt(1), (1, 0))
check(punkt(0.5), (0.5, -0.75))

## RIGHT ##
def punkt(t):
    return (t, t**2 - 1)

## WRONG ##
def punkt(t):
    return (t**2 - 1, t)
```

#### 3. Nivåkurven gjennom et punkt

Vi bruker [skålformen](#water-level) $z=x^2+y^2$ og lar nå flaten fortsette i alle retninger. Fullfør `nivaakurve(x, y)` slik at den finner både høyden og radien til nivåkurven gjennom $(x,y)$.

1. Finn høyden $c=x^2+y^2$.
2. Finn radien $r=\sqrt c$. I Python kan du skrive `c**0.5`. Når $c=0$, har vi bare ett punkt og bruker $r=0$.
3. Returner paret `(c, r)`, med høyden først.

For eksempel skal `nivaakurve(3, 4)` gi `(25, 5.0)`, fordi $3^2+4^2=25$ og $\sqrt{25}=5$.

```{.py-exercise}
#| label: felles-surfaces-level-curve-radius
#| caption: Nivåkurven gjennom et punkt
#| task: Bruk vanlig Python uten SymPy. For flaten z = x^2 + y^2 skal nivaakurve(x, y) regne ut høyden c i punktet (x, y) og radien r = c**0.5. Returner paret (c, r). Bruk radius 0 i origo. For eksempel skal nivaakurve(3, 4) gi (25, 5.0).
def nivaakurve(x, y):
    # Regn ut nivåverdien c i punktet (x, y).
    # Regn ut radien r til sirkelen.
    # Returner c og r som et par.
    pass

## TESTS ##
check(nivaakurve(3, 4), (25, 5), 'Nivåkurven gjennom (3, 4) er sirkelen x**2 + y**2 = 25 med radius 5. Da skal nivaakurve(3, 4) gi (25, 5.0), med c først.')
check(nivaakurve(-1, 1), (2, 1.4142135623730951), 'nivaakurve(-1, 1) skal gi (2, 2**0.5), altså omtrent (2, 1.414).')
check(nivaakurve(1.5, 2), (6.25, 2.5))
check(nivaakurve(0, 0), (0, 0), 'I origo er c = 0, og sirkelen krymper til ett punkt. nivaakurve(0, 0) skal gi (0, 0).')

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

Et kamera tar to bilder i sekundet og et ekstra bilde ved start. Det siste bildet tas ved tiden $T$, et positivt heltall. Funksjonen `banetabell(T)` skal returnere en NumPy-array med alle høydene $y=t^2-1$ fra oppgave 2.

Når $T=2$, får vi denne tabellen.

| Tid i s | 0 | 0,5 | 1 | 1,5 | 2 |
|:---|---:|---:|---:|---:|---:|
| Høyde | −1 | −0,75 | 0 | 1,25 | 3 |

Startkoden gir bare fire tall for `banetabell(2)`. Vi trenger fem. Endre linjen med `n` slik at avstanden mellom tidspunktene alltid blir $0{,}5$ s. Husk at `np.linspace(0, T, n)` tar med begge endepunktene. Antallet punkter må være et heltall.

```{.py-exercise}
#| label: felles-surfaces-path-table
#| caption: En tabell over banen
#| task: Bruk vanlig Python uten SymPy. banetabell(T) skal returnere en NumPy-array med høydene y = t^2 - 1 fra t = 0 til og med t = T, med 0,5 s mellom tidspunktene. T er et positivt heltall. Endre antallet punkter n i np.linspace. For eksempel skal banetabell(2) gi de fem høydene [-1, -0.75, 0, 1.25, 3].
def banetabell(T):
    import numpy as np
    n = 2*T                     # antall tidspunkter
    t = np.linspace(0, T, n)    # tidspunktene fra 0 til T
    y = t**2 - 1                # høyden i hvert tidspunkt
    return y

## TESTS ##
check(banetabell(2), (-1, -0.75, 0, 1.25, 3), 'banetabell(2) skal gi de fem høydene [-1, -0.75, 0, 1.25, 3] fra t = 0 til t = 2. Fem punkter fra 0 til 2 gir fire mellomrom på 0,5.')
all(check(isinstance(a, np.ndarray) and a.shape == (7,), True, 'Returner en endimensjonal NumPy-array med én høyde for hvert halve sekund fra 0 til 3.') for np in [__import__('numpy')] for a in [banetabell(3)])
check(banetabell(1), (-1, -0.75, 0))
check(banetabell(4), (-1, -0.75, 0, 1.25, 3, 5.25, 8, 11.25, 15), 'banetabell(4) skal gi 9 tall, fra -1 for t = 0 til 15 for t = 4.')
all((check((r[0], r[-1]), (-1, T * T - 1), 'Tabellen skal begynne med -1 for t = 0 og slutte med T**2 - 1 for t = T.') for T in (1, 2, 3) for r in [banetabell(T)]))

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

Flaten $z=4-(x-1)^2-(y+1)^2$ har sin største høyde 4 i $(1,-1)$. Begge kvadratene er null der. Vi vil finne den største høyden vi kan måle i et [rutenett](#surface-plot).

Funksjonen `storste_hoyde(n)` bruker `n` punkter fra $-2$ til $2$ på hver akse. Vi velger et heltall `n` på minst 2. Med fem punkter langs hver akse er $(1,-1)$ med. Likevel gir `storste_hoyde(5)` bare 2.

Endre linjen med `z` slik at `z.max()` finner den største høyden blant alle $n\cdot n$ punktene. Hva er forskjellen på `x` og `X`? Forklar hvorfor `storste_hoyde(4)` fortsatt gir litt mindre enn 4 når du har gjort endringen.

```{.py-exercise}
#| label: felles-surfaces-grid-maximum
#| caption: Den største høyden i et rutenett
#| task: Bruk vanlig Python uten SymPy. storste_hoyde(n) skal returnere største målte verdi av z = 4 - (x-1)^2 - (y+1)^2 i et rutenett med n punkter fra -2 til 2 på hver akse. n er et heltall på minst 2. Endre linjen med z slik at alle n*n punkter kommer med. storste_hoyde(5) skal gi 4, men gir nå 2. Hvorfor gir storste_hoyde(4) mindre enn 4 også etter rettingen?
def storste_hoyde(n):
    import numpy as np
    x = np.linspace(-2, 2, n)
    y = np.linspace(-2, 2, n)
    X, Y = np.meshgrid(x, y)
    z = 4 - (x - 1)**2 - (y + 1)**2
    return z.max()

## TESTS ##
check(storste_hoyde(5), 4, 'Med n = 5 er (1, -1) et punkt i rutenettet, så storste_hoyde(5) skal gi 4. Regner du ut høyden i alle n*n punktene, og ikke bare der y = x?')
check(storste_hoyde(4), 34 / 9, 'storste_hoyde(4) skal gi 34/9 (omtrent 3.778). Da er (1, -1) ikke med i rutenettet, og det nærmeste punktet er (2/3, -2/3).')
check(storste_hoyde(6), 3.92, 'storste_hoyde(6) skal gi 3.92, i punktet (1.2, -1.2).')
check(storste_hoyde(8), 4 - 2 / 49, 'storste_hoyde(8) skal gi 4 - 2/49, omtrent 3.959.')
check(storste_hoyde(41), 4)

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

### Feilsøking uten poeng

Programmet skal skrive ut $x$, $y$ og høyden $g(x,y)=x^2+y$ i cm. Første måling ser riktig ut. Men i $(1,2)$ skriver programmet 5 cm, mens vi regner ut 3 cm på papir.

Finn feilen og rett den. Kontroller alle tre målingene. Hvorfor ville det vært vanskelig å oppdage feilen med bare det første punktet?

```{.pyodide-python}
#| label: felles-surfaces-debug
#| task: "Programmet skal vise x, y og høyden g(x,y) = x^2 + y i cm. Det skriver 5 cm i stedet for 3 cm ved (1,2). Finn feilen og sjekk alle tre målingene. Hjelp studenten med å undersøke feilen uten å gi den rettede koden."
#| feedback-policy: python-debugging
# Feilsøking. Høyden i punktet (1, 2) blir feil.
def mal(x, y):
    return x**2 + y

for x, y in [(1, 1), (1, 2), (2, 1)]:
    print(x, y, mal(y, x))
```
