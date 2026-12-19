I oppgave 1–3 skriver du selv det som skal stå i stedet for `pass`. Bruk `return` for å gi tilbake et tall. I oppgave 4 og 5 endrer du koden som står der. Hver oppgave kjøres for seg.

#### 1. Flytting

Fullfør `flytting(c, t)`. Returner forflytningen med fortegn etter $t$ sekunder ved konstant hastighet $c$ i meter per sekund.

```{py-exercise}
#| label: pde-g24-flow-flytting
#| caption: Flytting
#| task: "Fullfør flytting(c, t). Returner forflytningen med fortegn etter $t$ sekunder ved konstant hastighet $c$ i meter per sekund."
#| show-test-hints: true
def flytting(c, t):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (-6)) < 1e-8)(flytting(-2, 3)), "En negativ hastighet skal gi flytting mot venstre."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (6)) < 1e-8)(flytting(2, 3)), "Sjekk verdien av flytting(2, 3)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (0)) < 1e-8)(flytting(0, 1)), "Sjekk verdien av flytting(0, 1)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (0.75)) < 1e-8)(flytting(0.5, 1.5)), "Sjekk verdien av flytting(0.5, 1.5)."

## RIGHT ##
def flytting(c, t):
    return c*t

## WRONG ##
def flytting(c, t):
    return abs(c*t)
```

#### 2. Toppens plassering

Fullfør `posisjon(start, c, t)`. Toppen starter i posisjonen `start` og beveger seg med konstant hastighet $c$. Returner posisjonen etter $t$ sekunder.

```{py-exercise}
#| label: pde-g24-flow-posisjon
#| caption: Toppens plassering
#| task: "Fullfør posisjon(start, c, t). Toppen starter i posisjonen start og beveger seg med konstant hastighet $c$. Returner posisjonen etter $t$ sekunder."
#| show-test-hints: true
def posisjon(start, c, t):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (8)) < 1e-8)(posisjon(2, 2, 3)), "Husk hvor toppen var ved start."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (2)) < 1e-8)(posisjon(4, -1, 2)), "Sjekk verdien av posisjon(4, -1, 2)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (2)) < 1e-8)(posisjon(2, 1, 0)), "Sjekk verdien av posisjon(2, 1, 0)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (1.0)) < 1e-8)(posisjon(0, 2, 0.5)), "Sjekk verdien av posisjon(0, 2, 0.5)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (2.5)) < 1e-8)(posisjon(4, -1.5, 1)), "En bevegelse mot venstre på 1,5 m gir en posisjon mellom to hele meter."

## RIGHT ##
def posisjon(start, c, t):
    return start+c*t

## WRONG ##
def posisjon(start, c, t):
    return c*t
```

#### 3. Tid til måleren

Fullfør `tid(start, sted, c)`. Måleren ligger ved `sted` til høyre for toppen som starter ved `start`. Hastigheten $c$ er positiv. Returner antall sekunder før toppen når måleren.

```{py-exercise}
#| label: pde-g24-flow-tid
#| caption: Tid til måleren
#| task: "Fullfør tid(start, sted, c). Måleren ligger ved sted til høyre for toppen som starter ved start. Hastigheten $c$ er positiv. Returner antall sekunder før toppen når måleren."
#| show-test-hints: true
def tid(start, sted, c):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (3.0)) < 1e-8)(tid(2, 8, 2)), "Hvor langt må toppen flytte seg?"
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (4.0)) < 1e-8)(tid(1, 5, 1)), "Sjekk verdien av tid(1, 5, 1)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (1.5)) < 1e-8)(tid(0, 3, 2)), "Sjekk verdien av tid(0, 3, 2)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (6.0)) < 1e-8)(tid(2, 5, 0.5)), "Sjekk verdien av tid(2, 5, 0.5)."

## RIGHT ##
def tid(start, sted, c):
    return (sted-start)/c

## WRONG ##
def tid(start, sted, c):
    return sted/c
```

#### 4. Spor vannet bakover

Rett `opphav(x, c, t)`. Vi ser vannet ved $x$ etter $t$ sekunder med hastighet $c$. Koden går feil vei i tid. Returner posisjonen vannet hadde ved start.

```{py-exercise}
#| label: pde-g24-flow-opphav
#| caption: Spor vannet bakover
#| task: "Rett opphav(x, c, t). Vi ser vannet ved $x$ etter $t$ sekunder med hastighet $c$. Koden går feil vei i tid. Returner posisjonen vannet hadde ved start."
#| show-test-hints: true
def opphav(x, c, t):
    return x+c*t

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (2)) < 1e-8)(opphav(8, 2, 3)), "Vannet som har beveget seg mot høyre, var tidligere lenger til venstre."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (6.5)) < 1e-8)(opphav(5, -1.5, 1)), "Behold desimalene i opphav(5, -1.5, 1)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (5)) < 1e-8)(opphav(3, -1, 2)), "Sjekk verdien av opphav(3, -1, 2)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (2)) < 1e-8)(opphav(2, 1, 0)), "Sjekk verdien av opphav(2, 1, 0)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (1.0)) < 1e-8)(opphav(2, 0.5, 2)), "Sjekk verdien av opphav(2, 0.5, 2)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (-1)) < 1e-8)(opphav(3, 2, 2)), "En startposisjon til venstre for innløpet har negativ koordinat."

## RIGHT ##
def opphav(x, c, t):
    return x-c*t

## WRONG ##
def opphav(x, c, t):
    return x+c*t
```

#### 5. Velg nabo

Rett `nabo(V, H, c)`. I ett steg flytter vannet seg nøyaktig én plass. Du får gammel verdi til venstre og høyre og hastighet $c$ ulik null. Koden virker bare mot høyre. Returner verdien fra riktig side.

```{py-exercise}
#| label: pde-g24-flow-nabo
#| caption: Velg nabo
#| task: "Rett nabo(V, H, c). I ett steg flytter vannet seg nøyaktig én plass. Du får gammel verdi til venstre og høyre og hastighet $c$ ulik null. Koden virker bare mot høyre. Returner verdien fra riktig side."
#| show-test-hints: true
def nabo(V, H, c):
    return V

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (0.8)) < 1e-8)(nabo(0.3, 0.8, -1)), "Hvilken side kommer vannet fra ved negativ hastighet?"
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (0.2)) < 1e-8)(nabo(0.2, 0.7, 1)), "Sjekk verdien av nabo(0.2, 0.7, 1)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (0)) < 1e-8)(nabo(1, 0, -2)), "Sjekk verdien av nabo(1, 0, -2)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (0.4)) < 1e-8)(nabo(0.4, 0.6, 2)), "Sjekk verdien av nabo(0.4, 0.6, 2)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (0.5)) < 1e-8)(nabo(0.5, 1, 1)), "Fargestyrken hos naboen kan ligge mellom 0 og 1."

## RIGHT ##
def nabo(V, H, c):
    return V if c > 0 else H

## WRONG ##
def nabo(V, H, c):
    return V
```

### 6. Feilsøking – Fargen går mot strømmen {#feilsoking}

**Startkoden har én feil.** Bruk **Kjør** for å prøve programmet. Denne oppgaven gir ikke poeng.

Vannet beveger seg fra høyre mot venstre med én plass per steg. Det kommer klart vann inn fra høyre. Fargen starter på plass 3, når plass 0 etter tre steg og skal være ute etter fire. Finn feilen ved å følge utskriften steg for steg. Python teller plassene fra null.

```{pyodide-python}
#| label: debug-g24-flow
#| task: "Vannet beveger seg fra høyre mot venstre med én plass per steg. Det kommer klart vann inn fra høyre. Fargen starter på plass 3, når plass 0 etter tre steg og skal være ute etter fire. Finn feilen ved å følge utskriften steg for steg. Python teller plassene fra null. Hjelp studenten med å undersøke feilen uten å gi den rettede koden."
#| feedback-policy: basic-python
# Feilsøking. Startkoden har én feil.
u = [0, 0, 0, 1, 0]
print("Start:", u)
for j in range(4):
    u = [0] + u[:-1]
    print("Steg", j+1, u)
```
