### Eksamenstrening med Python

Tenk på en rad med svar, for eksempel `[False, True]`. Her betyr `False` nei og `True` ja. `any` spør om du finner minst ett ja. `all` spør om alle svar er ja. Hva får du for denne raden? Prøv også å tenke gjennom en tom rad. Der finnes det verken et ja som kan gi utslag på `any`, eller et nei som kan bryte kravet i `all`.

I oppgave 1–3 erstatter du `pass` med kode som gir svaret tilbake med `return`. I 4 og 5 endrer du en funksjon som allerede kjører. Velg **Sjekk** når du vil prøve flere tilfeller.

#### 1. Et predikat

Et predikat gir et ja- eller nei-svar når du setter inn en verdi. Fullfør `partall(n)`. Den skal gi `True` når heltallet `n` er et partall, og `False` når det er et oddetall. `n % 2` gir resten når du deler på 2.

`partall(7)` skal gi `False`.

```{.py-exercise}
#| label: discrete-proof-even
#| caption: Et predikat
#| task: "partall(n). Returner True når heltallet n er partall og False ellers. n % 2 gir resten ved divisjon med 2."
def partall(n):
    pass

## TESTS ##
check(partall(0), True, 'Også null er delelig med 2.')
check(partall(-4), True, 'Ta med negative tall.')
check(partall(7), False, 'Undersøk resten.')

## RIGHT ##
def partall(n):
    return n % 2 == 0

## WRONG ##
def partall(n):
    return n % 2 == 1
```

#### 2. Alle må være klare

Hver maskin melder `True` hvis den er klar, ellers `False`. Listen `rad` har én verdi for hver maskin. Fullfør `klare(rad)`. Den skal gi `True` når alle maskinene er klare, ellers `False`. Bruk `all`. Hva skjer hvis listen er tom?

`klare([True, False])` skal gi `False`.

```{.py-exercise}
#| label: discrete-proof-forall
#| caption: Alle må være klare
#| task: "klare(rad). Bruk all til å avgjøre om alle verdier i listen rad er sanne. Returner en boolsk verdi."
def klare(rad):
    pass

## TESTS ##
check(klare([True, False]), False, 'Ett moteksempel er nok.')
check(klare([True, True]), True, 'Begge er sanne.')
check(klare([]), True, 'En tom liste har ingen moteksempler.')

## RIGHT ##
def klare(rad):
    return all(rad)

## WRONG ##
def klare(rad):
    return any(rad)
```

#### 3. En ledig time

I en kalender betyr `True` at en time er ledig og `False` at den er opptatt. Listen `rad` har én verdi for hver time. Fullfør `ledig(rad)`. Den skal gi `True` når minst én time er ledig, ellers `False`. Bruk `any`.

`ledig([False, True])` skal gi `True`.

```{.py-exercise}
#| label: discrete-proof-exists
#| caption: En ledig time
#| task: "ledig(rad). Hver boolsk verdi er sann for en ledig time. Bruk any og returner om minst én time er ledig."
def ledig(rad):
    pass

## TESTS ##
check(ledig([False, True]), True, 'Én ledig er nok.')
check(ledig([False]), False, 'Det finnes ingen ledig time.')
check(ledig([]), False, 'Ingen oppføringer gir ingen vitner.')

## RIGHT ##
def ledig(rad):
    return any(rad)

## WRONG ##
def ledig(rad):
    return all(rad)
```

#### 4. Ikke alle

Hver verdi i `rad` er `True` for en klar maskin og `False` for en som ikke er klar. Nå sjekker `mangler(rad)` om ingen er klare. Endre den slik at den gir `True` når minst én maskin ikke er klar.

`mangler([False, True])` skal gi `True`, men gir nå `False`.

```{.py-exercise}
#| label: discrete-proof-negation
#| caption: Ikke alle
#| task: "mangler(rad). Startkoden tester om ingen er klare. Endre den til å avgjøre om minst én verdi i en liste av boolske verdier er usann."
def mangler(rad):
    return not any(rad)

## TESTS ##
check(mangler([False, True]), True, 'Skill mellom ingen og ikke alle.')
check(mangler([True]), False, 'Alle er klare.')
check(mangler([]), False, 'Finnes det en usann verdi?')

## RIGHT ##
def mangler(rad):
    return not all(rad)

## WRONG ##
def mangler(rad):
    return not any(rad)
```

#### 5. Valg for hver rad

`tabell` er en liste av lister. Hver indre liste er en rad som viser hvilke programmer som kan lese én fil. `True` betyr at programmet kan lese filen. Nå ser `dekket(tabell)` etter en rad med bare `True`. Endre den slik at den gir `True` når hver rad har minst én `True`, ellers `False`. Tenk også gjennom forskjellen på en tom tabell og en tabell med én tom rad.

`dekket([[True, False], [False, True]])` skal gi `True`, men gir nå `False`.

```{.py-exercise}
#| label: discrete-proof-nested
#| caption: Valg for hver rad
#| task: "dekket(tabell). Hver rad er en liste av boolske verdier. Koden leter etter en helt sann rad. Endre den til å sjekke om hver rad har minst én sann verdi."
def dekket(tabell):
    return any(all(rad) for rad in tabell)

## TESTS ##
check(dekket([[True, False], [False, True]]), True, 'Ulike kolonner kan gi vitner.')
check(dekket([[True, True], [False, False]]), False, 'Undersøk også andre rad.')
check(dekket([[True], [True]]), True, 'Hver rad har et vitne.')
check(dekket([[]]), False, 'En tom rad har ingen vitner.')
check(dekket([]), True, 'Ingen rader bryter kravet.')

## RIGHT ##
def dekket(tabell):
    return all(any(rad) for rad in tabell)

## WRONG ##
def dekket(tabell):
    return any(all(rad) for rad in tabell)
```

#### 6. Sorter tilfellene

Både $x$ og $y$ kan være 1 eller 2. Les fra venstre mot høyre, med $\forall$ for «for alle» og $\exists$ for «det finnes minst én». Velger du $y$ én gang eller på nytt for hvert $x$? Bruk mus eller velg et kort med mellomrom, flytt det med piltastene og slipp med mellomrom.

```{.math-exercise}
#| label: discrete-proof-sort
#| partial-credit: true
#| tests: |
#|   - name: riktig inndeling
#|     answers: {valg: {"Sann": [a, c, e], "Usann": [b, d, f]}}
#|     expect: correct
#|   - name: ett feilplassert kort
#|     answers: {valg: {"Sann": [a, c], "Usann": [b, d, f, e]}}
#|     expect: partial
#|   - name: motsatt inndeling
#|     answers: {valg: {"Sann": [b, d, f], "Usann": [a, c, e]}}
#|     expect: wrong
Legg hvert kort i riktig kolonne.

::: {.parsons #valg columns="Sann|Usann"}
- a: $\forall x\,\exists y:\ x=y$
- b: $\exists y\,\forall x:\ x=y$
- c: $\exists x:\ x>1$
- d: $\forall x:\ x>1$
- e: $\exists y\,\forall x:\ x\le y$
- f: $\exists x:\ x<1$
:::
#| answer: {"Sann": [a, c, e], "Usann": [b, d, f]}
```

### 7. Feilsøking {#debugging}

«Alle heltall fra og med 1 til og med 5 er mindre enn 5.» Hvilket tall gir et moteksempel? Programmet overser det. Forutsi utskriften og rett én linje slik at hele området blir med. Prøv så med en annen øvre grense. Denne oppgaven gir ikke poeng.

```{.pyodide-python}
#| label: discrete-proof-debug
#| task: "Påstanden skal kontrolleres for hele tallmengden fra 1 til og med 5. Programmet overser et moteksempel. Veiled studenten uten å vise rettingen."
#| feedback-policy: python-debugging
# Feilsøking. Startkoden har én feil.
tall = range(1, 5)
print(all(x < 5 for x in tall))
```
