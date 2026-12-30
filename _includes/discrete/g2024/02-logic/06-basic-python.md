### Eksamenstrening med Python

**Les koden på papir først.** Sett `p = True` og `q = False`. Regn ut `(not p) or q` og `not (p or q)`. Finn deretter en rad der uttrykkene gir ulike svar.

I oppgave 1–3 erstatter du `pass` med kode som gir svaret tilbake med `return`. I 4 og 5 skal du endre en funksjon som allerede kjører. Velg **Sjekk** for å prøve flere tilfeller. Hver oppgave kan løses alene.

#### 1. To signaturer

`signert(p, q)` · Returner True akkurat når begge de boolske verdiene er sanne.

```{.py-exercise}
#| label: discrete-logic-both
#| caption: To signaturer
#| task: "signert(p, q). Returner True akkurat når begge de boolske verdiene er sanne."
def signert(p, q):
    pass

## TESTS ##
check(signert(True, False), False, 'Mangler den andre signaturen?')
check(signert(False, True), False, 'Den første må også være med.')
check(signert(True, True), True, 'Begge har signert.')
check(signert(False, False), False, 'Ingen har signert.')

## RIGHT ##
def signert(p, q):
    return p and q

## WRONG ##
def signert(p, q):
    return p or q
```

#### 2. Et løfte

`folger(p, q)` · Returner sannhetsverdien til implikasjonen fra p til q for boolske inndata.

```{.py-exercise}
#| label: discrete-logic-imply
#| caption: Et løfte
#| task: "folger(p, q). Returner sannhetsverdien til implikasjonen fra p til q for boolske inndata."
def folger(p, q):
    pass

## TESTS ##
check(folger(False, False), True, 'Kan et usant premiss bryte løftet?')
check(folger(True, False), False, 'Her er premisset sant og konklusjonen usann.')
check(folger(False, True), True, 'Undersøk et usant premiss.')
check(folger(True, True), True, 'Her er løftet oppfylt.')

## RIGHT ##
def folger(p, q):
    return (not p) or q

## WRONG ##
def folger(p, q):
    return p and q
```

#### 3. Nøyaktig én

`en_av(p, q)` · Returner True akkurat når én av de boolske verdiene er sann.

```{.py-exercise}
#| label: discrete-logic-xor
#| caption: Nøyaktig én
#| task: "en_av(p, q). Returner True akkurat når én av de boolske verdiene er sann."
def en_av(p, q):
    pass

## TESTS ##
check(en_av(True, True), False, 'Begge teller ikke som én.')
check(en_av(False, True), True, 'Den andre er sann.')
check(en_av(True, False), True, 'Den første er sann.')
check(en_av(False, False), False, 'Ingen er sanne.')

## RIGHT ##
def en_av(p, q):
    return p != q

## WRONG ##
def en_av(p, q):
    return p or q
```

#### 4. Ingen varsler

`stille(p, q)` · Startkoden sjekker om minst ett varsel mangler. Endre den slik at den gir True bare når begge varslene er av.

```{.py-exercise}
#| label: discrete-logic-neither
#| caption: Ingen varsler
#| task: "stille(p, q). Startkoden sjekker om minst ett varsel mangler. Endre den slik at den gir True bare når begge varslene er av."
def stille(p, q):
    return not (p and q)

## TESTS ##
check(stille(False, False), True, 'Begge er av.')
check(stille(False, True), False, 'Q varsler.')
check(stille(True, False), False, 'P varsler.')
check(stille(True, True), False, 'Begge varsler.')

## RIGHT ##
def stille(p, q):
    return not (p or q)

## WRONG ##
def stille(p, q):
    return not (p and q)
```

#### 5. Én bestemt rad

`treff101(p, q, r)` · Startkoden kjenner igjen 111. Endre den til å gi True bare på raden 101. Inndata er boolske.

```{.py-exercise}
#| label: discrete-logic-term
#| caption: Én bestemt rad
#| task: "treff101(p, q, r). Startkoden kjenner igjen 111. Endre den til å gi True bare på raden 101. Inndata er boolske."
def treff101(p, q, r):
    return p and q and r

## TESTS ##
check(treff101(True, False, True), True, 'Sjekk midterste bit.')
check(treff101(True, True, True), False, 'Den gamle raden skal bort.')
check(treff101(False, False, True), False, 'Første bit må stemme.')
check(treff101(True, False, False), False, 'Siste bit må stemme.')
check(treff101(False, False, False), False, 'Sjekk 000.')
check(treff101(False, True, False), False, 'Sjekk 010.')
check(treff101(False, True, True), False, 'Sjekk 011.')
check(treff101(True, True, False), False, 'Sjekk 110.')

## RIGHT ##
def treff101(p, q, r):
    return p and not q and r

## WRONG ##
def treff101(p, q, r):
    return p and q and r
```

#### 6. Sorter tilfellene

Sorter formlene etter om de er sanne på alle rader. Bruk mus eller velg et kort med mellomrom, flytt det med piltastene og slipp med mellomrom.

```{.math-exercise}
#| label: discrete-logic-sort
#| partial-credit: true
#| tests: |
#|   - name: riktig inndeling
#|     answers: {valg: {"Tautologi": [a, c, e], "Kan være usann": [b, d, f]}}
#|     expect: correct
#|   - name: ett feilplassert kort
#|     answers: {valg: {"Tautologi": [a, c], "Kan være usann": [b, d, f, e]}}
#|     expect: partial
#|   - name: motsatt inndeling
#|     answers: {valg: {"Tautologi": [b, d, f], "Kan være usann": [a, c, e]}}
#|     expect: wrong
Legg hvert kort i riktig kolonne.

::: {.parsons #valg columns="Tautologi|Kan være usann"}
- a: $p\lor\neg p$
- b: $p\land q$
- c: $p\to p$
- d: $p\to q$
- e: $(p\land q)\to p$
- f: $p\leftrightarrow\neg p$
:::
#| answer: {"Tautologi": [a, c, e], "Kan være usann": [b, d, f]}
```

### 7. Feilsøking {#debugging}

**Startkoden har én feil.** En lampe skal lyse bare når signalene er like. Den lyser ikke når begge er av. Rett én linje og prøv et nytt eksempel. Denne oppgaven gir ikke poeng.

```{.pyodide-python}
#| label: discrete-logic-debug
#| task: "En lampe skal lyse bare når signalene er like. Den lyser ikke når begge er av. Veiled studenten uten å vise rettingen."
#| feedback-policy: python-debugging
# Feilsøking. Startkoden har én feil.
p, q = False, False
print(p and q)
```
