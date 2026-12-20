I oppgave 1–3 erstatter du `pass` med din egen kode. Bruk `return` for å gi svaret tilbake. I oppgave 4 og 5 endrer du startkoden. Hver oppgave kjøres for seg. I [oppgave 6](#feilsoking) skal du finne og rette en feil i et program.

#### 1. Lengden på høyre spenn

Ei bru er `bredde` meter lang. Pilaren står `x` meter fra venstre ende. Fullfør `hoyre(bredde, x)` slik at du får lengden i meter fra pilaren til høyre ende.

```{py-exercise}
#| label: opti-g-search-hoyre
#| caption: Lengden på høyre spenn
#| task: Fullfør hoyre(bredde, x). Brua er bredde meter lang. Pilaren står x meter fra venstre ende. Returner avstanden fra pilaren til høyre ende.
#| show-test-hints: true
def hoyre(bredde, x):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (18)) < 1e-8)(hoyre(30, 12)), "De to spennene skal til sammen måle 30 meter."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (30)) < 1e-8)(hoyre(42, 12)), "Bruk bredden som kommer inn i funksjonen."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (4.5)) < 1e-8)(hoyre(20, 15.5)), "Lengden kan inneholde en halv meter."

## RIGHT ##
def hoyre(bredde, x):
    return bredde - x

## WRONG ##
def hoyre(bredde, x):
    return x
```

#### 2. Antall forsøk

Et rektangulært gitter har `nx` ulike $x$-verdier og `ny` ulike $y$-verdier. Fullfør `antall(nx, ny)` slik at den returnerer antall punkt vi undersøker.

```{py-exercise}
#| label: opti-g-search-antall
#| caption: Antall forsøk
#| task: Fullfør antall(nx, ny). Vi prøver alle kombinasjoner av nx ulike x-verdier og ny ulike y-verdier. Returner antall punkt.
#| show-test-hints: true
def antall(nx, ny):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (16)) < 1e-8)(antall(4, 4)), "Fire rader har fire punkt hver."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (15)) < 1e-8)(antall(3, 5)), "Et gitter kan ha ulikt antall punkt langs aksene."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (7)) < 1e-8)(antall(1, 7)), "Én x-verdi gir én hel kolonne."

## RIGHT ##
def antall(nx, ny):
    return nx * ny

## WRONG ##
def antall(nx, ny):
    return nx + ny
```

#### 3. Et nytt punkt i skålen

Den laveste verdien vi har sett, er `best`. Vi prøver nå $(x,y)$ i skålen $f(x,y)=x^2+y^2$. Fullfør `oppdater(best, x, y)` slik at den returnerer den laveste verdien vi har sett etter forsøket.

```{py-exercise}
#| label: opti-g-search-oppdater
#| caption: Et nytt punkt i skålen
#| task: Fullfør oppdater(best, x, y). Sammenlign best med x**2 + y**2. Returner den minste av de to verdiene.
#| show-test-hints: true
def oppdater(best, x, y):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (5)) < 1e-8)(oppdater(8, -2, 1)), "Kvadrer begge koordinatene før du legger sammen."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (3)) < 1e-8)(oppdater(3, 2, 2)), "Behold den gamle verdien når det nye punktet ligger høyere."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (0.5)) < 1e-8)(oppdater(2, 0.5, 0.5)), "Legg sammen kvadratene uten å ta kvadratroten."

## RIGHT ##
def oppdater(best, x, y):
    return min(best, x**2 + y**2)

## WRONG ##
def oppdater(best, x, y):
    return x**2 + y**2
```

#### 4. Finn plasseringen

Vi har to mulige plasseringer `x1` og `x2` med kostnader `k1` og `k2`. Rett `velg` slik at du får **plasseringen** med lavest kostnad. Velg den første hvis kostnadene er like.

```{py-exercise}
#| label: opti-g-search-velg
#| caption: Finn plasseringen
#| task: Rett velg(x1, k1, x2, k2). Returner plasseringen med lavest kostnad. Velg den første ved lik kostnad.
#| show-test-hints: true
def velg(x1, k1, x2, k2):
    if k1 <= k2:
        return k1
    return k2

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (8)) < 1e-8)(velg(8, 150, 9, 180)), "Når første tilbud er billigst, skal du gi tilbake x1."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (12)) < 1e-8)(velg(8, 180, 12, 145)), "Hvilken plassering hører sammen med k2?"
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (14)) < 1e-8)(velg(14, 160, 16, 160)), "Behold det første punktet ved lik kostnad."

## RIGHT ##
def velg(x1, k1, x2, k2):
    if k1 <= k2:
        return x1
    return x2

## WRONG ##
def velg(x1, k1, x2, k2):
    return min(k1, k2)
```

#### 5. Flytt bunnen

Startkoden har bunnen i $(0,0)$. Endre `skal(x, y)` slik at funksjonen blir $f(x,y)=(x-1)^2+(y-2)^2+4$.

```{py-exercise}
#| label: opti-g-search-skal
#| caption: Flytt bunnen
#| task: Endre skal(x, y) slik at den returnerer (x-1)**2 + (y-2)**2 + 4.
#| show-test-hints: true
def skal(x, y):
    return x**2 + y**2

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (4)) < 1e-8)(skal(1, 2)), "I bunnen er begge kvadratene null. Husk høyden 4."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (8)) < 1e-8)(skal(-1, 2)), "Hele forskjellen mellom x og 1 skal kvadreres."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (13)) < 1e-8)(skal(1, 5)), "Ved x lik 1 er det bare høyden og y-leddet som bidrar."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (6)) < 1e-8)(skal(2, 3)), "Begge koordinatene er én enhet fra bunnen. Kvadrer hver forskjell for seg."

## RIGHT ##
def skal(x, y):
    return (x-1)**2 + (y-2)**2 + 4

## WRONG ##
def skal(x, y):
    return (x-1)**2 + (y-2)**2
```

### 6. Feilsøking – Lavere enn bunnen av skålen {#feilsoking}

**Startkoden har én feil.** Bruk **Kjør** for å prøve programmet. Denne oppgaven gir ikke poeng.

Vi bruker gittersøket fra fane 1.3 på skålen fra oppgave 5, $f(x,y)=(x-1)^2+(y-2)^2+4$. Bunnen ligger i $(1,2)$ og har høyden 4. Ingen punkter i skålen ligger lavere. Med fem verdier fra $-1$ til $3$ på hver akse er bunnen med i gitteret. Programmet skal derfor finne høyden 4, men skriver ut 0. Finn ut hvorfor søket svarer med en høyde som ingen av punktene i gitteret har. Kjør også med `n = 4`. Da ligger bunnen mellom gitterpunktene, og svaret skal bli større enn 4.

```{pyodide-python}
#| label: debug-opti-g-search
#| task: "Vi bruker gittersøket fra fane 1.3 på skålen fra oppgave 5, $f(x,y)=(x-1)^2+(y-2)^2+4$. Bunnen ligger i $(1,2)$ og har høyden 4. Ingen punkter i skålen ligger lavere. Med fem verdier fra $-1$ til $3$ på hver akse er bunnen med i gitteret. Programmet skal derfor finne høyden 4, men skriver ut 0. Finn ut hvorfor søket svarer med en høyde som ingen av punktene i gitteret har. Kjør også med `n = 4`. Da ligger bunnen mellom gitterpunktene, og svaret skal bli større enn 4. Hjelp studenten med å undersøke feilen uten å gi den rettede koden."
#| feedback-policy: basic-python
# Feilsøking. Startkoden har én feil.
import numpy as np

def flyttet_skal(x, y):
    return (x-1)**2 + (y-2)**2 + 4

n = 5
akse = np.linspace(-1, 3, n)
best = 0
for x in akse:
    for y in akse:
        best = min(best, flyttet_skal(x, y))
print("Minste verdi:", best)
```
