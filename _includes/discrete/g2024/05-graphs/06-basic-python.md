### Eksamenstrening med Python

**Les koden på papir først.** En kø inneholder `["B", "C"]`. Du gjør `ko.pop(0)` og legger så til D med `ko.append("D")`. Skriv køen etter hvert steg. Hva ville `ko.pop()` tatt ut først?

I oppgave 1–3 erstatter du `pass` med kode som gir svaret tilbake med `return`. I 4 og 5 skal du endre en funksjon som allerede kjører. Velg **Sjekk** for å prøve flere tilfeller. Hver oppgave kan løses alene.

#### 1. Grad

`grad(naboer)` · Listen har én oppføring per nabo i en enkel urettet graf. Returner graden.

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

`lengde(sti)` · En ikke-tom liste inneholder nodene på en sti. Returner antallet kanter.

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

`kanter(grader)` · Returner antallet kanter fra en liste med alle gradene i en urettet graf. Bruk `sum` og heltallsdivisjon `//`.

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

`komplement(n, k)` · Startkoden regner også med en forbindelse til noden selv. Returner graden i komplementet til en enkel graf med n noder når opprinnelig grad er k.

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

`nye(naboer, sett)` · Begge argumentene er mengder. Startkoden teller gamle naboer. Endre den til å telle naboene som ikke er i mengden sett.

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

Hvilke enkle, sammenhengende grafer er trær? Bruk mus eller velg et kort med mellomrom, flytt det med piltastene og slipp med mellomrom.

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

**Startkoden har én feil.** BFS skal behandle den eldste noden i køen først. Programmet tar den sist ankomne. Rett én linje og prøv et nytt eksempel. Denne oppgaven gir ikke poeng.

```{.pyodide-python}
#| label: discrete-graphs-debug
#| task: "BFS skal behandle den eldste noden i køen først. Programmet tar den sist ankomne. Veiled studenten uten å vise rettingen."
#| feedback-policy: python-debugging
# Feilsøking. Startkoden har én feil.
ko = ["B", "C", "D"]
print(ko.pop())
```
