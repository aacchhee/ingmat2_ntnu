### Eksamenstrening med Python

I Python kan vi samle ulike tall i en mengde med krøllparenteser. La `A = {1, 3}` og `B = {3, 5}`. Hvilke tall får du hvis du tar med dem som er i begge mengdene (`A & B`)? Hva får du hvis du tar med dem som er i nøyaktig én (`A ^ B`)? Prøv å endre ett tall slik at snittet blir tomt.

I oppgave 1–3 erstatter du `pass` med kode som gir svaret tilbake med `return`. I 4 og 5 endrer du en funksjon som allerede kjører. Velg **Sjekk** når du vil prøve flere tilfeller.

#### 1. Med på listen

`A` er mengden av platenumre som besto en prøve. Fullfør `medlem(x, A)`. Den skal gi `True` når nummeret `x` er med i `A`, ellers `False`. Bruk `in`.

`medlem(2, {1, 2})` skal gi `True`.

```{.py-exercise}
#| label: discrete-sets-member
#| caption: Med på listen
#| task: "medlem(x, A). Returner True når tallet x ligger i mengden A og False ellers. Bruk in."
def medlem(x, A):
    pass

## TESTS ##
check(medlem(2, {1, 2}), True, 'Se etter 2 i mengden.')
check(medlem(5, {1, 2}), False, '5 mangler.')
check(medlem(0, set()), False, 'En tom mengde har ingen elementer.')

## RIGHT ##
def medlem(x, A):
    return x in A

## WRONG ##
def medlem(x, A):
    return x not in A
```

#### 2. Begge prøver

`A` og `B` er numrene på platene som besto hver sin prøve. Fullfør `begge(A, B)`. Den skal gi antall plater som besto begge prøvene. Bruk `len` til å telle elementene i snittet.

`begge({2, 3}, {3, 4})` skal gi `1`.

```{.py-exercise}
#| label: discrete-sets-count
#| caption: Begge prøver
#| task: "begge(A, B). Returner antallet elementer i snittet av mengdene A og B. Bruk len."
def begge(A, B):
    pass

## TESTS ##
check(begge({2, 3}, {3, 4}), 1, 'Tell bare felles elementer.')
check(begge({0}, {1}), 0, 'Snittet kan være tomt.')
check(begge({1, 2}, {2, 1}), 2, 'Rekkefølgen spiller ingen rolle.')

## RIGHT ##
def begge(A, B):
    return len(A & B)

## WRONG ##
def begge(A, B):
    return len(A | B)
```

#### 3. Tell parene i et kartesisk produkt

Du velger ett element fra `A` og deretter ett fra `B`. Alle kombinasjoner er tillatt. Skriv først opp parene for `A = {1, 2}` og `B = {2, 3}` på papir. Fullfør så `parantall(A, B)`. Den skal gi antall ordnede par i det kartesiske produktet $A\times B$. Hva skjer hvis en av mengdene er tom?

`parantall({1, 2}, {3, 4, 5})` skal gi `6`.

```{.py-exercise}
#| label: discrete-sets-pairs
#| caption: Ordnede par
#| task: "parantall(A, B). Returner antallet ordnede par i det kartesiske produktet av to endelige mengder A og B."
def parantall(A, B):
    pass

## TESTS ##
check(parantall({1, 2}, {3, 4, 5}), 6, 'Hvor mange valg har du for hvert førstevalg?')
check(parantall(set(), {1}), 0, 'Kan du lage et par uten førstevalg?')
check(parantall({3}, {3}), 1, 'Samme verdi kan stå begge steder.')

## RIGHT ##
def parantall(A, B):
    return len(A) * len(B)

## WRONG ##
def parantall(A, B):
    return len(A) + len(B)
```

#### 4. Endre fra ensidig til samlet avvik

To personer har registrert numre i hver sin mengde, `A` og `B`. Nå teller `avvik(A, B)` bare numrene i `A` som mangler i `B`. Endre funksjonen slik at den teller alle numrene som finnes i nøyaktig én av mengdene.

`avvik({1, 3}, {2, 3})` skal gi `2`, men gir nå `1`.

```{.py-exercise}
#| label: discrete-sets-deviations
#| caption: Endre fra ensidig til samlet avvik
#| task: "avvik(A, B). Koden teller bare elementene i A som mangler i B. Endre den til å telle alle elementene som tilhører nøyaktig én av mengdene."
def avvik(A, B):
    return len(A - B)

## TESTS ##
check(avvik({1}, {1, 2}), 1, 'Se også etter det som bare er i B.')
check(avvik({1, 3}, {2, 3}), 2, '3 er felles.')
check(avvik({1}, {1}), 0, 'Like mengder gir ingen avvik.')

## RIGHT ##
def avvik(A, B):
    return len(A ^ B)

## WRONG ##
def avvik(A, B):
    return len(A - B)
```

#### 5. Les riktig plass

I en tuppel med tre biter, for eksempel `(1, 0, 0)`, forteller siste bit om platen har en sprekk. Nå henter `siste(kode)` den første biten. Endre funksjonen slik at den gir den siste biten. Husk at Python teller plassene fra 0.

`siste((1, 1, 0))` skal gi `0`, men gir nå `1`.

```{.py-exercise}
#| label: discrete-sets-bit
#| caption: Les riktig plass
#| task: "siste(kode). Funksjonen leser første bit i en tuppel med tre biter. Returner siste bit i stedet. Python teller fra 0."
def siste(kode):
    return kode[0]

## TESTS ##
check(siste((0, 0, 1)), 1, 'Siste bit er på indeks 2.')
check(siste((1, 1, 0)), 0, 'Kontroller hvilken ende du leser.')
check(siste((1, 0, 1)), 1, 'Les ett element.')

## RIGHT ##
def siste(kode):
    return kode[2]

## WRONG ##
def siste(kode):
    return kode[0]
```

#### 6. Sorter tilfellene

Hvert kort viser et utvalg av tallene i $U=\{1,2,3\}$, altså en delmengde. Kortet med $\varnothing$ har ingen tall. Hvilke av dem inneholder 2? Bruk mus eller velg et kort med mellomrom, flytt det med piltastene og slipp med mellomrom.

```{.math-exercise}
#| label: discrete-sets-sort
#| partial-credit: true
#| tests: |
#|   - name: riktig inndeling
#|     answers: {valg: {"Med 2": [a, c, e], "Uten 2": [b, d, f]}}
#|     expect: correct
#|   - name: ett feilplassert kort
#|     answers: {valg: {"Med 2": [a, c], "Uten 2": [b, d, f, e]}}
#|     expect: partial
#|   - name: motsatt inndeling
#|     answers: {valg: {"Med 2": [b, d, f], "Uten 2": [a, c, e]}}
#|     expect: wrong
Legg hvert kort i riktig kolonne.

::: {.parsons #valg columns="Med 2|Uten 2"}
- a: $\{2\}$
- b: $\varnothing$
- c: $\{1,2\}$
- d: $\{3\}$
- e: $\{1,2,3\}$
- f: $\{1,3\}$
:::
#| answer: {"Med 2": [a, c, e], "Uten 2": [b, d, f]}
```

### 7. Feilsøking {#debugging}

Vi vil telle hvor mange ulike plater som er registrert. Noen har lest av samme nummer to ganger. Hvilket tall venter du at programmet skal skrive ut, og hvilket tall skulle det ha vist? Rett én linje og sjekk at enda en gjentakelse ikke endrer svaret. Denne oppgaven gir ikke poeng.

```{.pyodide-python}
#| label: discrete-sets-debug
#| task: "Vi vil telle ulike numre. Utskriften endres når samme nummer leses to ganger. Veiled studenten uten å vise rettingen."
#| feedback-policy: python-debugging
# Feilsøking. Startkoden har én feil.
numre = [4, 6, 4]
print(len(numre))
```
