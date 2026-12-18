### Rutenett i to dimensjoner

Hver oppgave er uavhengig av de andre. **Sjekk** tester svaret ditt med flere verdier. Bruk `return` for å gi svaret tilbake.

**Oppgave 1–3 · Fyll ut funksjonen**

Behold linjen som begynner med `def`. Bytt ut `pass` med din egen kode. Behold innrykket på fire mellomrom.

#### 1. Hvor mange ukjente?

Fullfør `antall(m, n)` som gir antall ukjente når vi har $m$ rader med $n$ indre punkter i hver rad.

```{py-exercise}
#| label: pde-7-antall
#| caption: Hvor mange ukjente?
#| task: Fullfør antall(m, n) som gir antall ukjente når vi har m rader med n indre punkter i hver rad.
#| show-test-hints: true
def antall(m, n):
    pass

## TESTS ##
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (8)) < 1e-8)(antall(2, 4)), "Hver rad bidrar med like mange ukjente."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (9)) < 1e-8)(antall(3, 3)), "Sjekk verdien av antall(3, 3)."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (5)) < 1e-8)(antall(1, 5)), "Sjekk verdien av antall(1, 5)."

## RIGHT ##
def antall(m, n):
    return m*n

## WRONG ##
def antall(m, n):
    return m+n
```

#### 2. Fra rute til vektor

Vi lagrer én rad om gangen, fra venstre mot høyre. Fullfør `indeks(i, j, n)` som returnerer posisjonen til rad `i`, kolonne `j` når hver rad har `n` verdier. Alle indekser starter på null. Returner et heltall.

```{py-exercise}
#| label: pde-7-indeks
#| caption: Fra rute til vektor
#| task: Vi lagrer én rad om gangen, fra venstre mot høyre. Fullfør indeks(i, j, n) som returnerer posisjonen til rad i, kolonne j når hver rad har n verdier. Alle indekser starter på null. Returner et heltall.
#| show-test-hints: true
def indeks(i, j, n):
    pass

## TESTS ##
assert (lambda resultat: type(resultat) is int and abs(resultat - (0)) < 1e-8)(indeks(0, 0, 4)), "Tell først alle verdiene i radene før rad i."
assert (lambda resultat: type(resultat) is int and abs(resultat - (3)) < 1e-8)(indeks(0, 3, 4)), "Sjekk verdien av indeks(0, 3, 4)."
assert (lambda resultat: type(resultat) is int and abs(resultat - (6)) < 1e-8)(indeks(1, 2, 4)), "Sjekk verdien av indeks(1, 2, 4)."
assert (lambda resultat: type(resultat) is int and abs(resultat - (7)) < 1e-8)(indeks(3, 1, 2)), "Sjekk verdien av indeks(3, 1, 2)."

## RIGHT ##
def indeks(i, j, n):
    return i*n + j

## WRONG ##
def indeks(i, j, n):
    return j*n + i
```

#### 3. Naboene rundt et punkt

I fempunktsformelen trenger vi summen av de fire nærmeste naboverdiene. Fullfør `naboer(v, h, opp, ned)` som returnerer denne summen.

```{py-exercise}
#| label: pde-7-naboer
#| caption: Naboene rundt et punkt
#| task: I fempunktsformelen trenger vi summen av de fire nærmeste naboverdiene. Fullfør naboer(v, h, opp, ned) som returnerer denne summen.
#| show-test-hints: true
def naboer(v, h, opp, ned):
    pass

## TESTS ##
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (10)) < 1e-8)(naboer(1, 2, 3, 4)), "Ta med én verdi fra hver retning uten å dele på fire."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (2)) < 1e-8)(naboer(1, -1, 4, -2)), "Sjekk verdien av naboer(1, -1, 4, -2)."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (0)) < 1e-8)(naboer(0, 0, 0, 0)), "Sjekk verdien av naboer(0, 0, 0, 0)."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (8)) < 1e-8)(naboer(2, 2, 2, 2)), "Sjekk verdien av naboer(2, 2, 2, 2)."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (0.5)) < 1e-8)(naboer(.5,0,0,0)), "naboer(.5,0,0,0) skal gi 0.5."

## RIGHT ##
def naboer(v, h, opp, ned):
    return v+h+opp+ned

## WRONG ##
def naboer(v, h, opp, ned):
    return (v+h+opp+ned)/4
```

**Oppgave 4–5 · Endre startkoden**

#### 4. Fra tre til fem punkter

Startkoden anslår den andrederiverte i $x$-retningen i det midterste punktet. Endre `laplace(v, m, h, opp, ned)` slik at den returnerer summen av de andrederiverte i $x$- og $y$-retningen. Alle fire naboene ligger én enhet fra midtpunktet.

```{py-exercise}
#| label: pde-7-laplace
#| caption: Fra tre til fem punkter
#| task: Startkoden anslår den andrederiverte i x-retningen i det midterste punktet. Endre laplace(v, m, h, opp, ned) slik at den returnerer summen av de andrederiverte i x- og y-retningen. Alle fire naboene ligger én enhet fra midtpunktet.
#| show-test-hints: true
def laplace(v, m, h, opp, ned):
    return v-2*m+h

## TESTS ##
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (5)) < 1e-8)(laplace(1, 2, 3, 4, 5)), "Midtpunktet bidrar i begge retningene."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (-4)) < 1e-8)(laplace(0, 1, 0, 0, 0)), "Sjekk verdien av laplace(0, 1, 0, 0, 0)."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (0)) < 1e-8)(laplace(2, 2, 2, 2, 2)), "Sjekk verdien av laplace(2, 2, 2, 2, 2)."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (0.5)) < 1e-8)(laplace(.5,0,0,0,0)), "laplace(.5,0,0,0,0) skal gi 0.5."

## RIGHT ##
def laplace(v, m, h, opp, ned):
    return v-2*m+h + opp-2*m+ned

## WRONG ##
def laplace(v, m, h, opp, ned):
    return v-2*m+h
```

#### 5. Vis feilens størrelse

`u` og `fasit` er lister av rader med like mange verdier. Endre `punktfeil(u, fasit, i, j)` slik at den returnerer den absolutte forskjellen mellom verdiene i rad `i`, kolonne `j`. Både rader og kolonner telles fra 0.

```{py-exercise}
#| label: pde-7-punktfeil
#| caption: Vis feilens størrelse
#| task: u og fasit er lister av rader med like mange verdier. Endre punktfeil(u, fasit, i, j) slik at den returnerer den absolutte forskjellen mellom verdiene i rad i, kolonne j. Både rader og kolonner telles fra 0.
#| show-test-hints: true
def punktfeil(u, fasit, i, j):
    d = u[i][j] - fasit[i][j]
    return d

## TESTS ##
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (3)) < 1e-8)(punktfeil([[1, 2], [3, 4]], [[1, 5], [1, 3]], 0, 1)), "En feilflate for absolutt feil skal aldri ligge under null."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (2)) < 1e-8)(punktfeil([[1, 2], [3, 4]], [[1, 5], [1, 3]], 1, 0)), "Sjekk verdien av punktfeil([[1, 2], [3, 4]], [[1, 5], [1, 3]], 1, 0)."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (0)) < 1e-8)(punktfeil([[1]], [[1]], 0, 0)), "Sjekk verdien av punktfeil([[1]], [[1]], 0, 0)."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (1.0)) < 1e-8)(punktfeil([[-0.75]], [[0.25]], 0, 0)), "punktfeil([[-0.75]], [[0.25]], 0, 0) skal gi 1.0."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (0.5)) < 1e-8)(punktfeil([[.5]],[[0]],0,0)), "punktfeil([[.5]],[[0]],0,0) skal gi 0.5."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (2)) < 1e-8)(punktfeil([[1, 4], [0, 3]], [[5, 9], [3, 1]], 1, 1)), "punktfeil([[1, 4], [0, 3]], [[5, 9], [3, 1]], 1, 1) skal gi 2."

## RIGHT ##
def punktfeil(u, fasit, i, j):
    d = u[i][j] - fasit[i][j]
    return abs(d)

## WRONG ##
def punktfeil(u, fasit, i, j):
    d = u[i][j] - fasit[i][j]
    return d
```
