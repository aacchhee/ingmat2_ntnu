### Eksamenstrening med Python

Tenk deg et kart der rommene er noder og dørene er kanter. Rom som deler en dør, er naboer. Vi kan skrive en vei som en liste av noder, for eksempel `["A", "B", "C"]`. Hvor mange noder har du skrevet ned? Hvor mange steg har du gått? Prøv også med en liste som bare inneholder startnoden.

I oppgave 1–3 erstatter du `pass` med kode som gir svaret tilbake med `return`. I 4 og 5 endrer du en funksjon som allerede kjører. Velg **Sjekk** når du vil prøve flere tilfeller.

#### 1. Grad

I en enkel urettet graf har vi skrevet opp hver nabo til en node én gang i listen `naboer`. Fullfør `grad(naboer)`. Den skal gi graden til noden, som er antall kanter den har.

`grad([2, 4])` skal gi `2`.

```{.py-exercise}
#| label: discrete-graphs-degree
#| caption: Grad
#| task: "grad(naboer). Listen har én oppføring per nabo i en enkel urettet graf. Returner graden."
def grad(naboer):
    pass

## TESTS ##
check(grad([2, 4]), 2, 'Tell bare naboene.')
check(grad([]), 0, 'En isolert node har ingen kanter.')
check(grad([0]), 1, 'Null kan være et nodenavn.')

## RIGHT ##
def grad(naboer):
    return len(naboer)

## WRONG ##
def grad(naboer):
    return len(naboer) + 1
```

#### 2. Lengde

I `sti` står nodene i den rekkefølgen vi besøker dem. Listen inneholder minst én node. Fullfør `lengde(sti)`. Den skal gi antall kanter vi går langs fra første til siste node.

`lengde([0, 1, 3, 4])` skal gi `3`.

```{.py-exercise}
#| label: discrete-graphs-length
#| caption: Lengde
#| task: "lengde(sti). En ikke-tom liste inneholder nodene på en sti. Returner antallet kanter."
def lengde(sti):
    pass

## TESTS ##
check(lengde([1]), 0, 'Det er ingen steg ennå.')
check(lengde([3, 4]), 1, 'To noder gir én overgang.')
check(lengde([0, 1, 3, 4]), 3, 'Tell overgangene.')

## RIGHT ##
def lengde(sti):
    return len(sti) - 1

## WRONG ##
def lengde(sti):
    return len(sti)
```

#### 3. Håndtrykkslemmaet

Listen `grader` inneholder graden til hver node i en urettet graf. Hver kant bidrar med to til summen av gradene. Fullfør `kanter(grader)`. Den skal gi antall kanter som et heltall. Bruk `sum` og heltallsdivisjon `//`.

`kanter([2, 2, 2])` skal gi `3`.

```{.py-exercise}
#| label: discrete-graphs-sum
#| caption: Håndtrykkslemmaet
#| task: "kanter(grader). Returner antallet kanter fra en liste med alle gradene i en urettet graf. Bruk sum og heltallsdivisjon //."
def kanter(grader):
    pass

## TESTS ##
check(kanter([2, 2, 2]), 3, 'Hver kant bidrar to ganger.')
check(kanter([1, 1, 2]), 2, 'Tell kantender først.')
check(kanter([0]), 0, 'Ingen kantender.')

## RIGHT ##
def kanter(grader):
    return sum(grader) // 2

## WRONG ##
def kanter(grader):
    return sum(grader)
```

#### 4. Graden i komplementet

En enkel urettet graf har `n` noder. En bestemt node har `k` naboer. I komplementet skal den kobles til alle de andre nodene den manglet forbindelse til. Nå regner `komplement(n, k)` også med noden selv. Endre funksjonen slik at du får riktig grad i komplementet.

`komplement(5, 2)` skal gi `2`, men gir nå `3`.

```{.py-exercise}
#| label: discrete-graphs-missing
#| caption: Graden i komplementet
#| task: "komplement(n, k). Startkoden regner også med en forbindelse til noden selv. Returner graden i komplementet til en enkel graf med n noder når opprinnelig grad er k."
def komplement(n, k):
    return n - k

## TESTS ##
check(komplement(5, 2), 2, 'Hvor mange andre noder finnes?')
check(komplement(1, 0), 0, 'Ingen løkker.')
check(komplement(6, 5), 0, 'Alle mulige naboer er brukt.')

## RIGHT ##
def komplement(n, k):
    return n - 1 - k

## WRONG ##
def komplement(n, k):
    return n - k
```

#### 5. Neste nivå

I et breddesøk er `naboer` mengden av naboer til den noden vi undersøker. Mengden `sett` inneholder alle som allerede er oppdaget. Nå teller `nye(naboer, sett)` naboene vi har sett før. Endre den slik at den teller dem vi oppdager for første gang.

`nye({1, 2, 3}, {2})` skal gi `2`, men gir nå `1`.

```{.py-exercise}
#| label: discrete-graphs-frontier
#| caption: Neste nivå
#| task: "nye(naboer, sett). Begge argumentene er mengder. Startkoden teller gamle naboer. Endre den til å telle naboene som ikke er i mengden sett."
def nye(naboer, sett):
    return len(naboer & sett)

## TESTS ##
check(nye({1, 2, 3}, {2}), 2, 'Utelat oppdagede noder.')
check(nye({1}, {1, 2}), 0, 'Ikke ta med gamle noder.')
check(nye({3}, set()), 1, 'Alt er nytt.')

## RIGHT ##
def nye(naboer, sett):
    return len(naboer - sett)

## WRONG ##
def nye(naboer, sett):
    return len(naboer & sett)
```

#### 6. Sorter tilfellene

Alle grafene på kortene er enkle, urettede og sammenhengende. Et tre har ingen sykler, altså ingen runde der du bare gjentar startnoden og aldri bruker samme kant to ganger. I en stjerne er hvert blad koblet bare til midtnoden. I en komplett graf er alle ulike noder naboer. Hvilke av grafene er trær? Bruk mus eller velg et kort med mellomrom, flytt det med piltastene og slipp med mellomrom.

```{.math-exercise}
#| label: discrete-graphs-sort
#| partial-credit: true
#| tests: |
#|   - name: riktig inndeling
#|     answers: {valg: {"Tre": [a, c, e], "Inneholder sykel": [b, d, f]}}
#|     expect: correct
#|   - name: ett feilplassert kort
#|     answers: {valg: {"Tre": [a, c], "Inneholder sykel": [b, d, f, e]}}
#|     expect: partial
#|   - name: motsatt inndeling
#|     answers: {valg: {"Tre": [b, d, f], "Inneholder sykel": [a, c, e]}}
#|     expect: wrong
Legg hvert kort i riktig kolonne.

::: {.parsons #valg columns="Tre|Inneholder sykel"}
- a: En sti med fire noder
- b: En trekant
- c: En stjerne med fem blader
- d: En firkant med fire kanter
- e: Én isolert node alene
- f: Den komplette grafen på fire noder
:::
#| answer: {"Tre": [a, c, e], "Inneholder sykel": [b, d, f]}
```

### 7. Feilsøking {#debugging}

I et bredde-først-søk skal den som har ventet lengst, behandles først. B kom inn i køen før C og D. Hvilken node tror du koden tar ut? Rett én linje og prøv med en ny kø. Denne oppgaven gir ikke poeng.

```{.pyodide-python}
#| label: discrete-graphs-debug
#| task: "BFS skal behandle den eldste noden i køen først. Programmet tar den sist ankomne. Veiled studenten uten å vise rettingen."
#| feedback-policy: python-debugging
# Feilsøking. Startkoden har én feil.
ko = ["B", "C", "D"]
print(ko.pop())
```
