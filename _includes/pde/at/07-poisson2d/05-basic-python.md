### Rutenett i to dimensjoner

De fem første oppgavene er uavhengige av hverandre. Bruk `return` for å gi svaret tilbake. **Sjekk** tester svaret ditt med flere verdier. I [oppgave 6](#feilsoking) skal du finne og rette en feil i et program.

**Oppgave 1–3 · Fyll ut funksjonen**

Behold linjen som begynner med `def`. Bytt ut `pass` med din egen kode. Behold innrykket på fire mellomrom.

#### 1. Hvor mange ukjente?

Fullfør `antall(m, n)` som gir antall ukjente når vi har $m$ rader med $n$ indre punkter i hver rad. Tell bare de indre radene og kolonnene. Randverdiene er kjent.

```{py-exercise}
#| label: pde-7-antall
#| caption: Hvor mange ukjente?
#| task: Fullfør antall(m, n) som gir antall ukjente når vi har m rader med n indre punkter i hver rad. Tell bare de indre radene og kolonnene. Randverdiene er kjent.
#| show-test-hints: true
def antall(m, n):
    pass

## TESTS ##
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (8)) < 1e-8)(antall(2, 4)), "Hver rad bidrar med like mange ukjente."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (9)) < 1e-8)(antall(3, 3)), "Sjekk verdien av antall(3, 3)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (5)) < 1e-8)(antall(1, 5)), "Sjekk verdien av antall(1, 5)."

## RIGHT ##
def antall(m, n):
    return m*n

## WRONG ##
def antall(m, n):
    return m+n
```

#### 2. Fra rute til vektor

Vi lagrer én rad om gangen, fra venstre mot høyre. Fullfør `indeks(i, j, n)` som returnerer posisjonen til rad `i`, kolonne `j` når hver rad har `n` verdier. Alle indekser starter på null. Returner et heltall. Med tre kolonner har første rad posisjonene 0, 1 og 2 og neste rad posisjonene 3, 4 og 5.

```{py-exercise}
#| label: pde-7-indeks
#| caption: Fra rute til vektor
#| task: Vi lagrer én rad om gangen, fra venstre mot høyre. Fullfør indeks(i, j, n) som returnerer posisjonen til rad i, kolonne j når hver rad har n verdier. Alle indekser starter på null. Returner et heltall. Med tre kolonner har første rad posisjonene 0, 1 og 2 og neste rad posisjonene 3, 4 og 5.
#| show-test-hints: true
def indeks(i, j, n):
    pass

## TESTS ##
assert (lambda resultat: isinstance(resultat, __import__("numbers").Integral) and not isinstance(resultat, bool) and resultat == 0)(indeks(0, 0, 4)), "Tell først alle verdiene i radene før rad i."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Integral) and not isinstance(resultat, bool) and resultat == 3)(indeks(0, 3, 4)), "Sjekk verdien av indeks(0, 3, 4)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Integral) and not isinstance(resultat, bool) and resultat == 6)(indeks(1, 2, 4)), "Sjekk verdien av indeks(1, 2, 4)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Integral) and not isinstance(resultat, bool) and resultat == 7)(indeks(3, 1, 2)), "Sjekk verdien av indeks(3, 1, 2)."

## RIGHT ##
def indeks(i, j, n):
    return i*n + j

## WRONG ##
def indeks(i, j, n):
    return j*n + i
```

#### 3. Naboene rundt et punkt

Når steglengden er den samme i begge retninger, trenger vi i fempunktsformelen summen av de fire nærmeste naboverdiene. Fullfør `naboer(v, h, opp, ned)` som returnerer denne summen.

```{py-exercise}
#| label: pde-7-naboer
#| caption: Naboene rundt et punkt
#| task: Når steglengden er den samme i begge retninger, trenger vi i fempunktsformelen summen av de fire nærmeste naboverdiene. Fullfør naboer(v, h, opp, ned) som returnerer denne summen.
#| show-test-hints: true
def naboer(v, h, opp, ned):
    pass

## TESTS ##
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (10)) < 1e-8)(naboer(1, 2, 3, 4)), "Ta med én verdi fra hver retning uten å dele på fire."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (2)) < 1e-8)(naboer(1, -1, 4, -2)), "Sjekk verdien av naboer(1, -1, 4, -2)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (0)) < 1e-8)(naboer(0, 0, 0, 0)), "Sjekk verdien av naboer(0, 0, 0, 0)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (8)) < 1e-8)(naboer(2, 2, 2, 2)), "Sjekk verdien av naboer(2, 2, 2, 2)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (0.5)) < 1e-8)(naboer(.5,0,0,0)), "naboer(.5,0,0,0) skal gi 0.5."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (-2)) < 1e-8)(naboer(-2, -1, 0, 1)), "naboer(-2, -1, 0, 1) skal gi -2."

## RIGHT ##
def naboer(v, h, opp, ned):
    return v+h+opp+ned

## WRONG ##
def naboer(v, h, opp, ned):
    return (v+h+opp+ned)/4
```

**Oppgave 4–5 · Endre startkoden**

#### 4. Fra tre til fem punkter

Startkoden anslår den andrederiverte i $x$-retningen i det midterste punktet. Endre `laplace(v, m, h, opp, ned)` slik at den returnerer summen av de andrederiverte i $x$- og $y$-retningen. Alle fire naboene ligger én enhet fra midtpunktet. Her er `m` verdien i midten, `v` verdien til venstre og `h` verdien til høyre.

```{py-exercise}
#| label: pde-7-laplace
#| caption: Fra tre til fem punkter
#| task: Startkoden anslår den andrederiverte i x-retningen i det midterste punktet. Endre laplace(v, m, h, opp, ned) slik at den returnerer summen av de andrederiverte i x- og y-retningen. Alle fire naboene ligger én enhet fra midtpunktet. Her er m verdien i midten, v verdien til venstre og h verdien til høyre.
#| show-test-hints: true
def laplace(v, m, h, opp, ned):
    return v-2*m+h

## TESTS ##
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (5)) < 1e-8)(laplace(1, 2, 3, 4, 5)), "Midtpunktet bidrar i begge retningene."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (-4)) < 1e-8)(laplace(0, 1, 0, 0, 0)), "Sjekk verdien av laplace(0, 1, 0, 0, 0)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (0)) < 1e-8)(laplace(2, 2, 2, 2, 2)), "Sjekk verdien av laplace(2, 2, 2, 2, 2)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (0.5)) < 1e-8)(laplace(.5,0,0,0,0)), "laplace(.5,0,0,0,0) skal gi 0.5."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (1)) < 1e-8)(laplace(0, 2, 1, 3, 5)), "laplace(0, 2, 1, 3, 5) skal gi 1."

## RIGHT ##
def laplace(v, m, h, opp, ned):
    return v-2*m+h + opp-2*m+ned

## WRONG ##
def laplace(v, m, h, opp, ned):
    return v-2*m+h
```

#### 5. Vis feilens størrelse

`u` og `fasit` er lister av rader med like mange verdier. Endre `punktfeil(u, fasit, i, j)` slik at den returnerer den absolutte forskjellen mellom verdiene i rad `i`, kolonne `j`. Både rader og kolonner telles fra 0. Du kan bruke `abs` for å finne absoluttverdien.

```{py-exercise}
#| label: pde-7-punktfeil
#| caption: Vis feilens størrelse
#| task: u og fasit er lister av rader med like mange verdier. Endre punktfeil(u, fasit, i, j) slik at den returnerer den absolutte forskjellen mellom verdiene i rad i, kolonne j. Både rader og kolonner telles fra 0. Du kan bruke abs for å finne absoluttverdien.
#| show-test-hints: true
def punktfeil(u, fasit, i, j):
    d = u[i][j] - fasit[i][j]
    return d

## TESTS ##
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (3)) < 1e-8)(punktfeil([[1, 2], [3, 4]], [[1, 5], [1, 3]], 0, 1)), "En feilflate for absolutt feil skal aldri ligge under null."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (2)) < 1e-8)(punktfeil([[1, 2], [3, 4]], [[1, 5], [1, 3]], 1, 0)), "Sjekk verdien av punktfeil([[1, 2], [3, 4]], [[1, 5], [1, 3]], 1, 0)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (0)) < 1e-8)(punktfeil([[1]], [[1]], 0, 0)), "Sjekk verdien av punktfeil([[1]], [[1]], 0, 0)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (1.0)) < 1e-8)(punktfeil([[-0.75]], [[0.25]], 0, 0)), "punktfeil([[-0.75]], [[0.25]], 0, 0) skal gi 1.0."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (0.5)) < 1e-8)(punktfeil([[.5]],[[0]],0,0)), "punktfeil([[.5]],[[0]],0,0) skal gi 0.5."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (2)) < 1e-8)(punktfeil([[1, 4], [0, 3]], [[5, 9], [3, 1]], 1, 1)), "punktfeil([[1, 4], [0, 3]], [[5, 9], [3, 1]], 1, 1) skal gi 2."

## RIGHT ##
def punktfeil(u, fasit, i, j):
    d = u[i][j] - fasit[i][j]
    return abs(d)

## WRONG ##
def punktfeil(u, fasit, i, j):
    d = u[i][j] - fasit[i][j]
    return d
```

### 6. Feilsøking – når rutene er avlange {#feilsoking}

**Startkoden inneholder én feil.** Bruk **Kjør** for å undersøke hva som skjer. Du kan endre og kjøre koden så mange ganger du vil.

Vi løser $u_{xx}+u_{yy}=0$ på enhetskvadratet. Langs alle kantene bruker vi verdiene fra $u(x,y)=x^2-y^2$. Denne funksjonen løser også ligningen inne i kvadratet.

Som i [7.1](#pde-10-1) kommer $x$ først, så `u[i, j]` er verdien i punktet $(x_i,y_j)$. Finn naboen over `u[1, 1]` i $xy$-planet før du kjører koden. Hvilken indeks øker? Når vi bruker 10 intervaller langs $x$ og 5 langs $y$, hvilken nabo ligger nærmest, den over eller den til høyre?

Programmet erstatter hvert indre tall med et gjennomsnitt av naboene mange ganger. Kjør først med 10 intervaller i begge retninger. Bytt så til 10 i $x$-retningen og 5 i $y$-retningen. Finn hvorfor feilen blir større, og rett vektene i gjennomsnittet. Etter 500 runder skal feilen være under $10^{-8}$ i begge tilfeller.

```{pyodide-python}
#| label: debug-pde-7
#| task: Undersøk hvorfor rutenett med ulike steglengder påvirker feilen. Bruk oppgaveteksten og elevens nåværende kode. Gi et hint uten å skrive rettingen. Hvis feilen allerede er rettet, bekreft det og foreslå en kontroll.
#| feedback-policy: basic-python
# Feilsøking 7. Startkoden har én feil.
def feil_rutenett(nx, ny):
    import numpy as np

    x = np.linspace(0, 1, nx + 1)
    y = np.linspace(0, 1, ny + 1)
    # Første indeks følger x, andre indeks følger y.
    X, Y = np.meshgrid(x, y, indexing="ij")
    fasit = X**2 - Y**2
    u = fasit.copy()
    u[1:-1, 1:-1] = 0
    vx = 1 / (x[1] - x[0])**2
    vy = vx
    for steg in range(500):
        vannrett = u[:-2, 1:-1] + u[2:, 1:-1]
        loddrett = u[1:-1, :-2] + u[1:-1, 2:]
        u[1:-1, 1:-1] = (vx*vannrett + vy*loddrett) / (2*(vx + vy))
    return np.max(np.abs(u - fasit))

print("Største feil:", feil_rutenett(10, 10))
```
