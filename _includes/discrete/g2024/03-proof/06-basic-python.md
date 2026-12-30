### Eksamenstrening med Python

**Les koden på papir først.** La `rader = [[1, 0], [0, 1]]`. Følg `all(any(r) for r in rader)` innenfra. Bytt plass på `all` og `any`. Leter du da etter en hel rad eller en hel kolonne med enere?

I oppgave 1–3 erstatter du `pass` med kode som gir svaret tilbake med `return`. I 4 og 5 skal du endre en funksjon som allerede kjører. Velg **Sjekk** for å prøve flere tilfeller. Hver oppgave kan løses alene.

#### 1. Et predikat

`partall(n)` · Returner True når heltallet n er partall og False ellers. `n % 2` gir resten ved divisjon med 2.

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

`klare(rad)` · Bruk `all` til å avgjøre om alle verdier i listen rad er sanne. Returner en boolsk verdi.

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

`ledig(rad)` · Hver boolsk verdi er sann for en ledig time. Bruk `any` og returner om minst én time er ledig.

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

`mangler(rad)` · Startkoden tester om ingen er klare. Endre den til å avgjøre om minst én verdi i en liste av boolske verdier er usann.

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

`dekket(tabell)` · Hver rad er en liste av boolske verdier. Koden leter etter en helt sann rad. Endre den til å sjekke om hver rad har minst én sann verdi.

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

La $x$ og $y$ ligge i $\{1,2\}$. Sorter påstandene. Bruk mus eller velg et kort med mellomrom, flytt det med piltastene og slipp med mellomrom.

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

**Startkoden har én feil.** Påstanden skal kontrolleres for hele tallmengden fra 1 til og med 5. Programmet overser et moteksempel. Rett én linje og prøv et nytt eksempel. Denne oppgaven gir ikke poeng.

```{.pyodide-python}
#| label: discrete-proof-debug
#| task: "Påstanden skal kontrolleres for hele tallmengden fra 1 til og med 5. Programmet overser et moteksempel. Veiled studenten uten å vise rettingen."
#| feedback-policy: python-debugging
# Feilsøking. Startkoden har én feil.
tall = range(1, 5)
print(all(x < 5 for x in tall))
```
