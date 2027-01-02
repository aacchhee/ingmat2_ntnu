### Eksamenstrening med Python

I Python betyr `True` sant og `False` usant. Vi bruker `not` for «ikke», `or` for «eller» og `and` for «og». Før du skriver kode, prøv med `p = True` og `q = False` på papir. Hva får du for `(not p) or q` og `not (p or q)`? Prøv så å endre bare `q`. Hvorfor har det noe å si hvor parentesen står?

I oppgave 1–3 erstatter du `pass` med kode som gir svaret tilbake med `return`. I 4 og 5 endrer du en funksjon som allerede kjører. Finn gjerne et tilfelle der den gir feil svar før du retter den. Velg **Sjekk** for å prøve flere tilfeller.

#### 1. To signaturer

Ada og Bo skal signere en avtale. `p` er `True` hvis Ada har signert, og `q` er `True` hvis Bo har signert. Fullfør `signert(p, q)`. Den skal gi `True` når begge har signert, ellers `False`.

`signert(True, False)` skal gi `False`.

```{.py-exercise}
#| label: discrete-logic-both
#| caption: To signaturer
#| task: "signert(p, q). Returner True når begge de boolske verdiene er sanne, ellers False."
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

«Hvis jeg henter bilen, fyller jeg tanken.» La `p` fortelle om jeg henter bilen og `q` om jeg fyller tanken. Fullfør `folger(p, q)`. Den skal gi `False` når jeg bryter løftet $p\to q$, ellers `True`. Hva lover jeg hvis jeg lar bilen stå?

`folger(True, False)` skal gi `False`.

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

En lampe har to brytere. `p` er `True` når den første er på, og `q` er `True` når den andre er på. Fullfør `en_av(p, q)`. Den skal gi `True` når nøyaktig én av bryterne er på, ellers `False`.

`en_av(True, True)` skal gi `False`.

```{.py-exercise}
#| label: discrete-logic-xor
#| caption: Nøyaktig én
#| task: "en_av(p, q). Returner True når nøyaktig én av de boolske verdiene er sann, ellers False."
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

To sensorer kan varsle hver for seg. Et aktivt varsel har verdien `True`. Nå gir `stille(p, q)` verdien `True` så snart én av sensorene er taus. Endre funksjonen slik at den gir `True` bare når begge er tause.

`stille(True, False)` skal gi `False`, men gir nå `True`.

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

Vi skriver `1` for `True` og `0` for `False` i rekkefølgen `p, q, r`. Nå kjenner `treff101(p, q, r)` igjen `111`. Endre funksjonen slik at den gir `True` bare for `101`. Da er den første og den siste verdien sanne, og den midterste er usann.

`treff101(True, False, True)` skal gi `True`, men gir nå `False`.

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

På kortene står $\neg$, $\lor$ og $\land$ for `not`, `or` og `and`. En pil $p\to q$ leses «hvis $p$, så $q$» og svikter bare når $p$ er sann og $q$ er usann. En dobbeltpil $\leftrightarrow$ krever at begge sider har samme sannhetsverdi.

En tautologi er sann for alle mulige verdier av $p$ og $q$. For å legge et kort i «Kan være usann» holder det å finne én rad som gir `0`. Bruk mus eller velg et kort med mellomrom, flytt det med piltastene og slipp med mellomrom.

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

En lampe skal lyse når signalene `p` og `q` er like, og være slukket ellers. Nå er den slukket når begge er av. Forutsi hva koden skriver ut. Rett én linje og prøv alle fire kombinasjonene. Hvilke to skal gi lys? Denne oppgaven gir ikke poeng.

```{.pyodide-python}
#| label: discrete-logic-debug
#| task: "En lampe skal lyse bare når signalene er like. Den lyser ikke når begge er av. Veiled studenten uten å vise rettingen."
#| feedback-policy: python-debugging
# Feilsøking. Startkoden har én feil.
p, q = False, False
print(p and q)
```
