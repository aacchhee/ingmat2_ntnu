### Rutenett og differanser

De fem første oppgavene er uavhengige av hverandre. Bruk `return` for å gi svaret tilbake. **Sjekk** tester svaret ditt med flere verdier. I [oppgave 6](#feilsoking) skal du finne og rette en feil i et program.

**Oppgave 1–3 · Fyll ut funksjonen**

Behold linjen som begynner med `def`. Bytt ut `pass` med din egen kode. Behold innrykket på fire mellomrom.

#### 1. Steglengde

Intervallet fra $a$ til $b$ deles i $n$ like lange deler. Her er $a<b$ og $n$ et positivt heltall. Fullfør `steg(a, b, n)` som returnerer lengden av én del.

```{py-exercise}
#| label: pde-2-steg
#| caption: Steglengde
#| task: Intervallet fra a til b deles i n like lange deler. Her er a<b og n et positivt heltall. Fullfør steg(a, b, n) som returnerer lengden av én del.
#| show-test-hints: true
def steg(a, b, n):
    pass

## TESTS ##
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (0.25)) < 1e-8)(steg(0, 1, 4)), "Her teller n mellomrommene, ikke punktene."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (2)) < 1e-8)(steg(-2, 4, 3)), "Sjekk verdien av steg(-2, 4, 3)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (5)) < 1e-8)(steg(2, 7, 1)), "Sjekk verdien av steg(2, 7, 1)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (1/3)) < 1e-8)(steg(0, 1, 3)), "Unngå å runde av svaret når du deler strekningen i tre."

## RIGHT ##
def steg(a, b, n):
    return (b-a)/n

## WRONG ##
def steg(a, b, n):
    return (b-a)/(n+1)
```

#### 2. Forlengs differanse

Du får funksjonsverdien `f0` ved $x$ og `f1` ved $x+h$, der $h>0$. Fullfør `frem(f0, f1, h)` som returnerer stigningstallet til linjen gjennom de to punktene på grafen.

```{py-exercise}
#| label: pde-2-frem
#| caption: Forlengs differanse
#| task: Du får funksjonsverdien f0 ved x og f1 ved x+h, der h>0. Fullfør frem(f0, f1, h) som returnerer stigningstallet til linjen gjennom de to punktene på grafen.
#| show-test-hints: true
def frem(f0, f1, h):
    pass

## TESTS ##
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (4)) < 1e-8)(frem(1, 3, 0.5)), "Hele verdiendringen skal deles på avstanden."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (-1)) < 1e-8)(frem(3, 1, 2)), "Sjekk verdien av frem(3, 1, 2)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (0)) < 1e-8)(frem(2, 2, 0.1)), "Sjekk verdien av frem(2, 2, 0.1)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (0.5)) < 1e-8)(frem(0,1,2)), "frem(0,1,2) skal gi 0.5."

## RIGHT ##
def frem(f0, f1, h):
    return (f1-f0)/h

## WRONG ##
def frem(f0, f1, h):
    return f1-f0
```

#### 3. Hent en verdi fra rutenettet

En flate er lagret som en liste av rader. Bruk to sett med hakeparenteser, ett for raden og ett for kolonnen. Fullfør `verdi(z, i, j)` som henter verdien i rad `i`, kolonne `j`. Begge indeksene starter på null. Her er `z[i]` en hel rad. For eksempel skal `verdi([[1, 2, 3], [4, 5, 6]], 1, 2)` gi 6.

```{py-exercise}
#| label: pde-2-verdi
#| caption: Hent en verdi fra rutenettet
#| task: En flate er lagret som en liste av rader. Bruk to sett med hakeparenteser, ett for raden og ett for kolonnen. Fullfør verdi(z, i, j) som henter verdien i rad i, kolonne j. Begge indeksene starter på null. Her er z[i] en hel rad. For eksempel skal verdi([[1, 2, 3], [4, 5, 6]], 1, 2) gi 6.
#| show-test-hints: true
def verdi(z, i, j):
    pass

## TESTS ##
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (2)) < 1e-8)(verdi([[1, 2], [3, 4]], 0, 1)), "Velg først raden og deretter kolonnen."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (3)) < 1e-8)(verdi([[1, 2], [3, 4]], 1, 0)), "Sjekk verdien av verdi([[1, 2], [3, 4]], 1, 0)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (2)) < 1e-8)(verdi([[0, 1, 3], [4, 2, 7]], 1, 1)), "Sjekk verdien av verdi([[0, 1, 3], [4, 2, 7]], 1, 1)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (9)) < 1e-8)(verdi([[9, 5], [2, 1]], 0, 0)), "Sjekk verdien av verdi([[9, 5], [2, 1]], 0, 0)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (0.5)) < 1e-8)(verdi([[.5]],0,0)), "verdi([[.5]],0,0) skal gi 0.5."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (6)) < 1e-8)(verdi([[1, 2, 3], [4, 5, 6]], 1, 2)), "verdi([[1, 2, 3], [4, 5, 6]], 1, 2) skal gi 6."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (-2.5)) < 1e-8)(verdi([[4, -2.5], [0, 1]], 0, 1)), "Ta med fortegnet på verdien i rutenettet."

## RIGHT ##
def verdi(z, i, j):
    return z[i][j]

## WRONG ##
def verdi(z, i, j):
    return z[j][i]
```

**Oppgave 4–5 · Endre startkoden**

#### 4. Bruk begge naboene

Startkoden anslår den deriverte ved $x$ med verdiene ved $x$ og $x+h$. Endre `sentral` slik at den i stedet bruker verdiene `venstre` ved $x-h$ og `hoyre` ved $x+h$. Returner stigningstallet til linjen gjennom disse punktene. Her er $h>0$. Behold argumentet `midt` selv om du ikke trenger det i beregningen.

```{py-exercise}
#| label: pde-2-sentral
#| caption: Bruk begge naboene
#| task: Startkoden anslår den deriverte ved x med verdiene ved x og x+h. Endre sentral slik at den i stedet bruker verdiene venstre ved x-h og hoyre ved x+h. Returner stigningstallet til linjen gjennom disse punktene. Her er h>0. Behold argumentet midt selv om du ikke trenger det i beregningen.
#| show-test-hints: true
def sentral(venstre, midt, hoyre, h):
    return (hoyre-midt)/h

## TESTS ##
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (4)) < 1e-8)(sentral(1, 4, 9, 1)), "Avstanden fra venstre til høyre er to steg."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (-3)) < 1e-8)(sentral(4, 2, 1, 0.5)), "Sjekk verdien av sentral(4, 2, 1, 0.5)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (0)) < 1e-8)(sentral(2, 5, 2, 2)), "Sjekk verdien av sentral(2, 5, 2, 2)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (0.5)) < 1e-8)(sentral(0,0,1,1)), "sentral(0,0,1,1) skal gi 0.5."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (1.25)) < 1e-8)(sentral(1, 4, 6, 2)), "sentral(1, 4, 6, 2) skal gi 1.25."

## RIGHT ##
def sentral(venstre, midt, hoyre, h):
    return (hoyre-venstre)/(2*h)

## WRONG ##
def sentral(venstre, midt, hoyre, h):
    return (hoyre-midt)/h
```

#### 5. Den deriverte i y-retningen

Startkoden anslår den deriverte i $x$-retningen. Endre `partiell(f, x, y, h)` slik at den anslår den deriverte i $y$-retningen i punktet $(x,y)$. Bruk en forlengs differanse med verdiene av `f` i $(x,y)$ og $(x,y+h)$, der $h>0$. Du får funksjonen `f` som argument og kan kalle den med `f(x, y)`.

```{py-exercise}
#| label: pde-2-partiell
#| caption: Den deriverte i y-retningen
#| task: Startkoden anslår den deriverte i x-retningen. Endre partiell(f, x, y, h) slik at den anslår den deriverte i y-retningen i punktet (x,y). Bruk en forlengs differanse med verdiene av f i (x,y) og (x,y+h), der h>0. Du får funksjonen f som argument og kan kalle den med f(x, y).
#| show-test-hints: true
def partiell(f, x, y, h):
    return (f(x+h, y) - f(x, y))/h

## TESTS ##
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (3)) < 1e-8)(partiell(lambda x,y: x+3*y, 1, 2, 0.5)), "Flytt punktet langs y-aksen og behold x."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (-2)) < 1e-8)(partiell(lambda x,y: x*y, -2, 1, 0.25)), "For f(x, y) = x*y blir stigningstallet i y lik x."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (5)) < 1e-8)(partiell(lambda x,y: y*y, 1, 2, 1)), "For f(x, y) = y**2 og y = 2 skal et steg på 1 gi 5."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (0.5)) < 1e-8)(partiell(lambda x,y: y/2,0,0,1)), "For f(x, y) = y/2 er stigningstallet 0.5."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (4.5)) < 1e-8)(partiell(lambda x,y: y*y, 1, 2, 0.5)), "For f(x, y) = y**2 og y = 2 skal et steg på 0.5 gi 4.5."

## RIGHT ##
def partiell(f, x, y, h):
    return (f(x, y+h) - f(x, y))/h

## WRONG ##
def partiell(f, x, y, h):
    return (f(x+h, y) - f(x, y))/h
```

### 6. Feilsøking – stemmer stigningen i begge retninger? {#feilsoking}

**Startkoden inneholder én feil.** Bruk **Kjør** for å undersøke hva som skjer. Du kan endre og kjøre koden så mange ganger du vil.

Flaten $u(x,y)=(x+y)^2$ løser $u_x=u_y$. Koden sammenligner de to deriverte i hvert indre punkt. På et kvadratisk rutenett ser alt riktig ut.

Se på `u[1:-1, 2:]` før du kjører koden. Hvilken nabo til `u[1, 1]` kommer først i dette utsnittet? Når du går fra 21 til 41 punkter langs $y$, hva skjer med avstanden til naboen over?

Kjør med 21 punkter i hver retning. Endre deretter bare antallet i $y$-retningen til 41. Finn årsaken til at forskjellen øker, og rett koden slik at begge rutenettene gir en største forskjell under $10^{-10}$.

```{pyodide-python}
#| label: debug-pde-2
#| task: Sammenlign de to deriverte når rutenettet har ulik avstand i de to retningene. Bruk oppgaveteksten og elevens nåværende kode. Gi et hint uten å skrive rettingen. Hvis feilen allerede er rettet, bekreft det og foreslå en kontroll.
#| feedback-policy: basic-python
# Feilsøking 2. Startkoden har én feil.
def sjekk_stigning(nx, ny):
    import numpy as np

    x = np.linspace(0, 1, nx)
    y = np.linspace(0, 1, ny)
    dx, dy = x[1] - x[0], y[1] - y[0]
    X, Y = np.meshgrid(x, y)
    u = (X + Y)**2
    ux = (u[1:-1, 2:] - u[1:-1, :-2]) / (2*dx)
    uy = (u[2:, 1:-1] - u[:-2, 1:-1]) / (2*dx)
    return np.max(np.abs(ux - uy))

print("Største forskjell:", sjekk_stigning(21, 21))
```
