### Rutenett og differanser

Hver oppgave er uavhengig av de andre. **Sjekk** tester svaret ditt med flere verdier. Bruk `return` for å gi svaret tilbake.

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
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (0.25)) < 1e-8)(steg(0, 1, 4)), "Her teller n mellomrommene, ikke punktene."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (2)) < 1e-8)(steg(-2, 4, 3)), "Sjekk verdien av steg(-2, 4, 3)."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (5)) < 1e-8)(steg(2, 7, 1)), "Sjekk verdien av steg(2, 7, 1)."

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
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (4)) < 1e-8)(frem(1, 3, 0.5)), "Hele verdiendringen skal deles på avstanden."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (-1)) < 1e-8)(frem(3, 1, 2)), "Sjekk verdien av frem(3, 1, 2)."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (0)) < 1e-8)(frem(2, 2, 0.1)), "Sjekk verdien av frem(2, 2, 0.1)."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (0.5)) < 1e-8)(frem(0,1,2)), "frem(0,1,2) skal gi 0.5."

## RIGHT ##
def frem(f0, f1, h):
    return (f1-f0)/h

## WRONG ##
def frem(f0, f1, h):
    return f1-f0
```

#### 3. Hent en verdi fra rutenettet

En flate er lagret som en liste av rader. Bruk to sett med hakeparenteser, ett for raden og ett for kolonnen. Fullfør `verdi(z, i, j)` som henter verdien i rad `i`, kolonne `j`. Begge indeksene starter på null.

```{py-exercise}
#| label: pde-2-verdi
#| caption: Hent en verdi fra rutenettet
#| task: En flate er lagret som en liste av rader. Bruk to sett med hakeparenteser, ett for raden og ett for kolonnen. Fullfør verdi(z, i, j) som henter verdien i rad i, kolonne j. Begge indeksene starter på null.
#| show-test-hints: true
def verdi(z, i, j):
    pass

## TESTS ##
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (2)) < 1e-8)(verdi([[1, 2], [3, 4]], 0, 1)), "Velg først raden og deretter kolonnen."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (3)) < 1e-8)(verdi([[1, 2], [3, 4]], 1, 0)), "Sjekk verdien av verdi([[1, 2], [3, 4]], 1, 0)."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (2)) < 1e-8)(verdi([[0, 1, 3], [4, 2, 7]], 1, 1)), "Sjekk verdien av verdi([[0, 1, 3], [4, 2, 7]], 1, 1)."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (9)) < 1e-8)(verdi([[9, 5], [2, 1]], 0, 0)), "Sjekk verdien av verdi([[9, 5], [2, 1]], 0, 0)."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (0.5)) < 1e-8)(verdi([[.5]],0,0)), "verdi([[.5]],0,0) skal gi 0.5."

## RIGHT ##
def verdi(z, i, j):
    return z[i][j]

## WRONG ##
def verdi(z, i, j):
    return z[j][i]
```

**Oppgave 4–5 · Endre startkoden**

#### 4. Bruk begge naboene

Startkoden anslår den deriverte ved $x$ med verdiene ved $x$ og $x+h$. Endre `sentral` slik at den i stedet bruker verdiene `venstre` ved $x-h$ og `hoyre` ved $x+h$. Returner stigningstallet til linjen gjennom disse punktene. Her er $h>0$.

```{py-exercise}
#| label: pde-2-sentral
#| caption: Bruk begge naboene
#| task: Startkoden anslår den deriverte ved x med verdiene ved x og x+h. Endre sentral slik at den i stedet bruker verdiene venstre ved x-h og hoyre ved x+h. Returner stigningstallet til linjen gjennom disse punktene. Her er h>0.
#| show-test-hints: true
def sentral(venstre, midt, hoyre, h):
    return (hoyre-midt)/h

## TESTS ##
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (4)) < 1e-8)(sentral(1, 4, 9, 1)), "Avstanden fra venstre til høyre er to steg."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (-3)) < 1e-8)(sentral(4, 2, 1, 0.5)), "Sjekk verdien av sentral(4, 2, 1, 0.5)."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (0)) < 1e-8)(sentral(2, 5, 2, 2)), "Sjekk verdien av sentral(2, 5, 2, 2)."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (0.5)) < 1e-8)(sentral(0,0,1,1)), "sentral(0,0,1,1) skal gi 0.5."

## RIGHT ##
def sentral(venstre, midt, hoyre, h):
    return (hoyre-venstre)/(2*h)

## WRONG ##
def sentral(venstre, midt, hoyre, h):
    return (hoyre-midt)/h
```

#### 5. Den deriverte i y-retningen

Startkoden anslår den deriverte i $x$-retningen. Endre `partiell(f, x, y, h)` slik at den anslår den deriverte i $y$-retningen i punktet $(x,y)$. Bruk en forlengs differanse med verdiene av `f` i $(x,y)$ og $(x,y+h)$, der $h>0$.

```{py-exercise}
#| label: pde-2-partiell
#| caption: Den deriverte i y-retningen
#| task: Startkoden anslår den deriverte i x-retningen. Endre partiell(f, x, y, h) slik at den anslår den deriverte i y-retningen i punktet (x,y). Bruk en forlengs differanse med verdiene av f i (x,y) og (x,y+h), der h>0.
#| show-test-hints: true
def partiell(f, x, y, h):
    return (f(x+h, y) - f(x, y))/h

## TESTS ##
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (3)) < 1e-8)(partiell(lambda x,y: x+3*y, 1, 2, 0.5)), "Flytt punktet langs y-aksen og behold x."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (-2)) < 1e-8)(partiell(lambda x,y: x*y, -2, 1, 0.25)), "For f(x, y) = x*y blir stigningstallet i y lik x."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (5)) < 1e-8)(partiell(lambda x,y: y*y, 1, 2, 1)), "For f(x, y) = y**2 og y = 2 skal et steg på 1 gi 5."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (0.5)) < 1e-8)(partiell(lambda x,y: y/2,0,0,1)), "For f(x, y) = y/2 er stigningstallet 0.5."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (4.5)) < 1e-8)(partiell(lambda x,y: y*y, 1, 2, 0.5)), "For f(x, y) = y**2 og y = 2 skal et steg på 0.5 gi 4.5."

## RIGHT ##
def partiell(f, x, y, h):
    return (f(x, y+h) - f(x, y))/h

## WRONG ##
def partiell(f, x, y, h):
    return (f(x+h, y) - f(x, y))/h
```
