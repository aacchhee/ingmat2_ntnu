### Eksamenstrening med Python

Når vi deler heltallet `a` på et positivt heltall `n`, gir `a // n` heltallskvotienten og `a % n` resten. Ganger vi kvotienten med `n` og legger til resten, får vi `a` tilbake. Prøv på papir med `a = 17` og `n = 5`. Hva må du endre i regnestykket når `a = -17` og resten fortsatt skal være mellom 0 og 4?

I oppgave 1–3 erstatter du `pass` med kode som gir svaret tilbake med `return`. I 4 og 5 endrer du en funksjon som allerede kjører. Velg **Sjekk** når du vil prøve flere tilfeller.

#### 1. Finn resten

La `rest(a, n)` gi resten når heltallet `a` deles på det positive heltallet `n`. Svaret skal ligge fra 0 til og med `n - 1`, også når `a` er negativt.

```{.py-exercise}
#| label: discrete-periods-mod
#| caption: Finn resten
#| task: "rest(a, n). Returner den minste ikke-negative resten når heltallet a deles på et positivt heltall n."
def rest(a, n):
    pass

## TESTS ##
check(rest(19, 6), 1, 'Skill kvotient fra rest.')
check(rest(-1, 7), 6, 'Resten må være ikke-negativ.')
check(rest(12, 4), 0, 'Tallet går opp.')

## RIGHT ##
def rest(a, n):
    return a % n

## WRONG ##
def rest(a, n):
    return a // n
```

#### 2. Delelighet

Vi sier at `d` deler `a` hvis divisjonen går opp uten rest. Skriv `deler(d, a)` slik at du får `True` i dette tilfellet og `False` ellers. Her er `d` et positivt heltall, mens `a` kan være et hvilket som helst heltall.

```{.py-exercise}
#| label: discrete-periods-divides
#| caption: Delelighet
#| task: "deler(d, a). Returner True akkurat når det positive heltallet d deler heltallet a."
def deler(d, a):
    pass

## TESTS ##
check(deler(3, 9), True, 'Hvilket tall skal stå først?')
check(deler(4, 2), False, 'Fire deler ikke to.')
check(deler(5, -10), True, 'Et negativt multiplum teller også.')

## RIGHT ##
def deler(d, a):
    return a % d == 0

## WRONG ##
def deler(d, a):
    return d % a == 0
```

#### 3. Etter k steg

Et minne har `n` felt med numre fra 0 til `n - 1`. Etter siste felt kommer 0 igjen. Pekeren starter i felt `s` og flytter seg `a` felt per steg. La `felt(s, a, k, n)` gi nummeret på feltet etter `k` steg. Hvor er du når `k` er 0?

```{.py-exercise}
#| label: discrete-periods-location
#| caption: Etter k steg
#| task: "felt(s, a, k, n). Feltene går fra 0 til n minus én. Returner feltet etter k steg med fast lengde a fra s."
def felt(s, a, k, n):
    pass

## TESTS ##
check(felt(4, 3, 2, 9), 1, 'Startfeltet må regnes med før du tar resten.')
check(felt(2, 7, 0, 8), 2, 'Ingen steg betyr startfeltet.')
check(felt(1, 2, 4, 9), 0, 'Felt null er tillatt.')

## RIGHT ##
def felt(s, a, k, n):
    return (s + a*k) % n

## WRONG ##
def felt(s, a, k, n):
    return s + (a*k) % n
```

#### 4. Antall ulike felt

I et minne med `n` felt flytter vi pekeren `a` felt om gangen og fortsetter fra 0 etter siste felt. Begge tall er positive heltall. Foreløpig gir `periode(n, a)` det største heltallet som deler både `n` og `a`, kalt største felles divisor. Endre funksjonen slik at den gir antall steg til første retur, $n/\gcd(n,a)$. Bruk `//` for å få et heltall.

```{.py-exercise}
#| label: discrete-periods-period
#| caption: Antall ulike felt
#| task: "periode(n, a). For positive heltall n og a gir koden felles divisor. Endre den til å returnere perioden ved steg a i n felt. // gir heltallskvotienten."
from math import gcd

def periode(n, a):
    return gcd(n, a)

## TESTS ##
check(periode(15, 6), 5, 'Hvor mange grupper har du?')
check(periode(7, 3), 7, 'Relativt primiske tall gir alle feltene.')
check(periode(8, 8), 1, 'Vi kommer straks tilbake.')

## RIGHT ##
from math import gcd

def periode(n, a):
    return n // gcd(n, a)

## WRONG ##
from math import gcd

def periode(n, a):
    return gcd(n, a)
```

#### 5. Overlapp

To jobber starter ved minuttene `a` og `b` og varer begge i `tid` minutter, der `tid` er positiv. Nå sjekker `kollisjon(a, b, tid)` bare om de starter samtidig. La den gi `True` akkurat når jobbene overlapper. Én jobb kan starte idet den andre slutter. `abs` gir absoluttverdien.

```{.py-exercise}
#| label: discrete-periods-interval
#| caption: Overlapp
#| task: "kollisjon(a, b, tid). Startene er a og b. Begge varer like lenge med positiv varighet tid. Endre testen for samtidig start til en test for overlapp. Berøring er lov. abs gir absoluttverdien."
def kollisjon(a, b, tid):
    return a == b

## TESTS ##
check(kollisjon(3, 4, 2), True, 'Ett minutt kan gi konflikt.')
check(kollisjon(5, 3, 2), False, 'Berøring er tillatt.')
check(kollisjon(6, 5, 2), True, 'Begge rekkefølger må virke.')
check(kollisjon(2, 2, 1), True, 'Samtidig start gir konflikt.')

## RIGHT ##
def kollisjon(a, b, tid):
    return abs(a - b) < tid

## WRONG ##
def kollisjon(a, b, tid):
    return a == b
```

#### 6. Sorter tilfellene

En peker starter i felt 0 og går en fast steglengde rundt i en ring med 15 felt. For hvilke steglengder besøker den alle feltene før den er tilbake? Bruk mus eller velg et kort med mellomrom, flytt det med piltastene og slipp med mellomrom.

```{.math-exercise}
#| label: discrete-periods-sort
#| partial-credit: true
#| tests: |
#|   - name: riktig inndeling
#|     answers: {valg: {"Alle felt": [a, c, e], "Bare noen felt": [b, d, f]}}
#|     expect: correct
#|   - name: ett feilplassert kort
#|     answers: {valg: {"Alle felt": [a, c], "Bare noen felt": [b, d, f, e]}}
#|     expect: partial
#|   - name: motsatt inndeling
#|     answers: {valg: {"Alle felt": [b, d, f], "Bare noen felt": [a, c, e]}}
#|     expect: wrong
Legg hvert kort i riktig kolonne.

::: {.parsons #valg columns="Alle felt|Bare noen felt"}
- a: Steg på 2 felt
- b: Steg på 3 felt
- c: Steg på 4 felt
- d: Steg på 5 felt
- e: Steg på 7 felt
- f: Steg på 9 felt
:::
#| answer: {"Alle felt": [a, c, e], "Bare noen felt": [b, d, f]}
```

### 7. Feilsøking {#debugging}

Vi vil finne det minste positive tallet som er delelig med både 6 og 8. Skriv opp noen multipler av hvert tall ved å gange med 1, 2, 3 og så videre. Funksjonen `gcd` som koden henter fra `math`, gir største felles divisor. Hvorfor hopper programmet over det første felles treffet? Rett én linje og prøv med to andre positive heltall. Denne oppgaven gir ikke poeng.

```{.pyodide-python}
#| label: discrete-periods-debug
#| task: "Programmet skal gi minste felles multiplum av to positive tall. For 6 og 8 hopper det over det første felles treffet. Veiled studenten uten å vise rettingen."
#| feedback-policy: python-debugging
# Feilsøking. Startkoden har én feil.
from math import gcd
a, b = 6, 8
print(a * b)
```
