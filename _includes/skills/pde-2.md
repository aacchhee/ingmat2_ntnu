### Rutenett og differanser

Hver oppgave kjøres for seg. Bruk `return` for å gi svaret tilbake.

**Oppgave 1–3 · Skriv funksjonen selv**

#### 1. Steglengde

Skriv `steg(a, b, n)` som gir avstanden mellom nabopunkter når intervallet fra $a$ til $b$ deles i $n$ like delintervaller. $n$ er positiv.

```{py-exercise}
#| label: pde-2-steg
#| caption: Steglengde
#| task: Skriv steg(a, b, n) som gir avstanden mellom nabopunkter når intervallet fra a til b deles i n like delintervaller. n er positiv.
#| show-test-hints: true
# Skriv koden her

## TESTS ##
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (0.25)) < 1e-8)(steg(0, 1, 4)), "Her teller n mellomrommene, ikke punktene."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (2)) < 1e-8)(steg(-2, 4, 3)), "Her teller n mellomrommene, ikke punktene."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (5)) < 1e-8)(steg(2, 7, 1)), "Her teller n mellomrommene, ikke punktene."

## RIGHT ##
def steg(a, b, n):
    return (b-a)/n

## WRONG ##
def steg(a, b, n):
    return (b-a)/(n+1)
```

#### 2. Forlengs differanse

Skriv `frem(f0, f1, h)` for differansekvotienten forover når `f0` er verdien ved $x$ og `f1` er verdien ved $x+h$. Bruk $h>0$.

```{py-exercise}
#| label: pde-2-frem
#| caption: Forlengs differanse
#| task: Skriv frem(f0, f1, h) for differansekvotienten forover når f0 er verdien ved x og f1 er verdien ved x+h. Bruk h>0.
#| show-test-hints: true
# Skriv koden her

## TESTS ##
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (4)) < 1e-8)(frem(1, 3, 0.5)), "Hele verdiendringen skal deles på avstanden."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (-1)) < 1e-8)(frem(3, 1, 2)), "Hele verdiendringen skal deles på avstanden."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (0)) < 1e-8)(frem(2, 2, 0.1)), "Hele verdiendringen skal deles på avstanden."

## RIGHT ##
def frem(f0, f1, h):
    return (f1-f0)/h

## WRONG ##
def frem(f0, f1, h):
    return f1-f0
```

#### 3. Hent en verdi fra rutenettet

En flate er lagret som en liste av rader. Skriv `verdi(z, i, j)` som henter verdien i rad `i`, kolonne `j`. Begge indeksene starter på null.

```{py-exercise}
#| label: pde-2-verdi
#| caption: Hent en verdi fra rutenettet
#| task: En flate er lagret som en liste av rader. Skriv verdi(z, i, j) som henter verdien i rad i, kolonne j. Begge indeksene starter på null.
#| show-test-hints: true
# Skriv koden her

## TESTS ##
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (2)) < 1e-8)(verdi([[1, 2], [3, 4]], 0, 1)), "Velg først raden og deretter kolonnen."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (3)) < 1e-8)(verdi([[1, 2], [3, 4]], 1, 0)), "Velg først raden og deretter kolonnen."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (2)) < 1e-8)(verdi([[0, 1, 3], [4, 2, 7]], 1, 1)), "Velg først raden og deretter kolonnen."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (9)) < 1e-8)(verdi([[9, 5], [2, 1]], 0, 0)), "Velg først raden og deretter kolonnen."

## RIGHT ##
def verdi(z, i, j):
    return z[i][j]

## WRONG ##
def verdi(z, i, j):
    return z[j][i]
```

**Oppgave 4–5 · Prøv startkoden og endre den**

#### 4. Bruk begge naboene

Endre differansen forover til en sentral differanse i midtpunktet. Hver nabo ligger i avstand $h>0$ fra midten.

```{py-exercise}
#| label: pde-2-sentral
#| caption: Bruk begge naboene
#| task: Endre funksjonen sentral(venstre, midt, hoyre, h). Endre differansen forover til en sentral differanse i midtpunktet. Hver nabo ligger i avstand h>0 fra midten.
#| show-test-hints: true
def sentral(venstre, midt, hoyre, h):
    return (hoyre-midt)/h

## TESTS ##
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (4)) < 1e-8)(sentral(1, 4, 9, 1)), "Avstanden fra venstre til høyre er to steg."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (-3)) < 1e-8)(sentral(4, 2, 1, 0.5)), "Avstanden fra venstre til høyre er to steg."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (0)) < 1e-8)(sentral(2, 5, 2, 2)), "Avstanden fra venstre til høyre er to steg."

## RIGHT ##
def sentral(venstre, midt, hoyre, h):
    return (hoyre-venstre)/(2*h)

## WRONG ##
def sentral(venstre, midt, hoyre, h):
    return (hoyre-midt)/h
```

#### 5. Bytt retning

Koden bruker en forlengs differanse i x for funksjonen `f`. Endre den til å tilnærme den partiellderiverte i y. Bruk $h>0$.

```{py-exercise}
#| label: pde-2-partiell
#| caption: Bytt retning
#| task: Endre funksjonen partiell(f, x, y, h). Koden bruker en forlengs differanse i x for funksjonen f. Endre den til å tilnærme den partiellderiverte i y. Bruk h>0.
#| show-test-hints: true
def partiell(f, x, y, h):
    return (f(x+h, y) - f(x, y))/h

## TESTS ##
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (3)) < 1e-8)(partiell(lambda x,y: x+3*y, 1, 2, 0.5)), "Flytt punktet langs y-aksen og behold x."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (-2)) < 1e-8)(partiell(lambda x,y: x*y, -2, 1, 0.25)), "Flytt punktet langs y-aksen og behold x."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (5)) < 1e-8)(partiell(lambda x,y: y*y, 1, 2, 1)), "Flytt punktet langs y-aksen og behold x."

## RIGHT ##
def partiell(f, x, y, h):
    return (f(x, y+h) - f(x, y))/h

## WRONG ##
def partiell(f, x, y, h):
    return (f(x+h, y) - f(x, y))/h
```
