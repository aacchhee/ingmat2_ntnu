### Rutenett i to dimensjoner

Hver oppgave kjøres for seg. Bruk `return` for å gi svaret tilbake.

**Oppgave 1–3 · Skriv funksjonen selv**

#### 1. Hvor mange ukjente?

Skriv `antall(m, n)` som gir antall ukjente når vi har $m$ rader med $n$ indre punkter i hver rad.

```{py-exercise}
#| label: pde-7-antall
#| caption: Hvor mange ukjente?
#| task: Skriv antall(m, n) som gir antall ukjente når vi har m rader med n indre punkter i hver rad.
#| show-test-hints: true
# Skriv koden her

## TESTS ##
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (8)) < 1e-8)(antall(2, 4)), "Hver rad bidrar med like mange ukjente."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (9)) < 1e-8)(antall(3, 3)), "Hver rad bidrar med like mange ukjente."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (5)) < 1e-8)(antall(1, 5)), "Hver rad bidrar med like mange ukjente."

## RIGHT ##
def antall(m, n):
    return m*n

## WRONG ##
def antall(m, n):
    return m+n
```

#### 2. Fra rute til vektor

Vi lagrer radene etter hverandre. Skriv `indeks(i, j, n)` som returnerer posisjonen til rad `i`, kolonne `j` når hver rad har `n` verdier. Alle indekser starter på null.

```{py-exercise}
#| label: pde-7-indeks
#| caption: Fra rute til vektor
#| task: Vi lagrer radene etter hverandre. Skriv indeks(i, j, n) som returnerer posisjonen til rad i, kolonne j når hver rad har n verdier. Alle indekser starter på null.
#| show-test-hints: true
# Skriv koden her

## TESTS ##
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (0)) < 1e-8)(indeks(0, 0, 4)), "Tell først alle verdiene i radene før rad i."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (3)) < 1e-8)(indeks(0, 3, 4)), "Tell først alle verdiene i radene før rad i."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (6)) < 1e-8)(indeks(1, 2, 4)), "Tell først alle verdiene i radene før rad i."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (7)) < 1e-8)(indeks(3, 1, 2)), "Tell først alle verdiene i radene før rad i."

## RIGHT ##
def indeks(i, j, n):
    return i*n + j

## WRONG ##
def indeks(i, j, n):
    return j*n + i
```

#### 3. Naboene rundt et punkt

I fempunktsformelen trenger vi summen av de fire nærmeste naboverdiene. Skriv `naboer(v, h, opp, ned)` som returnerer denne summen.

```{py-exercise}
#| label: pde-7-naboer
#| caption: Naboene rundt et punkt
#| task: I fempunktsformelen trenger vi summen av de fire nærmeste naboverdiene. Skriv naboer(v, h, opp, ned) som returnerer denne summen.
#| show-test-hints: true
# Skriv koden her

## TESTS ##
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (10)) < 1e-8)(naboer(1, 2, 3, 4)), "Ta med én verdi fra hver retning uten å dele på fire."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (2)) < 1e-8)(naboer(1, -1, 4, -2)), "Ta med én verdi fra hver retning uten å dele på fire."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (0)) < 1e-8)(naboer(0, 0, 0, 0)), "Ta med én verdi fra hver retning uten å dele på fire."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (8)) < 1e-8)(naboer(2, 2, 2, 2)), "Ta med én verdi fra hver retning uten å dele på fire."

## RIGHT ##
def naboer(v, h, opp, ned):
    return v+h+opp+ned

## WRONG ##
def naboer(v, h, opp, ned):
    return (v+h+opp+ned)/4
```

**Oppgave 4–5 · Prøv startkoden og endre den**

#### 4. Fra tre til fem punkter

Koden tilnærmer den andrederiverte i x med romsteg 1. Legg til den andrederiverte i y med samme romsteg for å få Laplace-operatoren.

```{py-exercise}
#| label: pde-7-laplace
#| caption: Fra tre til fem punkter
#| task: Endre funksjonen laplace(v, m, h, opp, ned). Koden tilnærmer den andrederiverte i x med romsteg 1. Legg til den andrederiverte i y med samme romsteg for å få Laplace-operatoren.
#| show-test-hints: true
def laplace(v, m, h, opp, ned):
    return v-2*m+h

## TESTS ##
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (5)) < 1e-8)(laplace(1, 2, 3, 4, 5)), "Midtpunktet bidrar i begge retningene."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (-4)) < 1e-8)(laplace(0, 1, 0, 0, 0)), "Midtpunktet bidrar i begge retningene."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (0)) < 1e-8)(laplace(2, 2, 2, 2, 2)), "Midtpunktet bidrar i begge retningene."

## RIGHT ##
def laplace(v, m, h, opp, ned):
    return v-2*m+h + opp-2*m+ned

## WRONG ##
def laplace(v, m, h, opp, ned):
    return v-2*m+h
```

#### 5. Vis feilens størrelse

De to flatene er lister av rader med samme størrelse. Koden beregner differansen i ett punkt. Endre den slik at den returnerer absolutt feil i dette punktet.

```{py-exercise}
#| label: pde-7-punktfeil
#| caption: Vis feilens størrelse
#| task: Endre funksjonen punktfeil(u, fasit, i, j). De to flatene er lister av rader med samme størrelse. Koden beregner differansen i ett punkt. Endre den slik at den returnerer absolutt feil i dette punktet.
#| show-test-hints: true
def punktfeil(u, fasit, i, j):
    d = u[i][j] - fasit[i][j]
    return d

## TESTS ##
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (3)) < 1e-8)(punktfeil([[1, 2], [3, 4]], [[1, 5], [1, 3]], 0, 1)), "En feilflate for absolutt feil skal aldri ligge under null."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (2)) < 1e-8)(punktfeil([[1, 2], [3, 4]], [[1, 5], [1, 3]], 1, 0)), "En feilflate for absolutt feil skal aldri ligge under null."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (0)) < 1e-8)(punktfeil([[1]], [[1]], 0, 0)), "En feilflate for absolutt feil skal aldri ligge under null."

## RIGHT ##
def punktfeil(u, fasit, i, j):
    d = u[i][j] - fasit[i][j]
    return abs(d)

## WRONG ##
def punktfeil(u, fasit, i, j):
    d = u[i][j] - fasit[i][j]
    return d
```
