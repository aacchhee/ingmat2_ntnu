### Taylorpolynomer og feil

**Bruk vanlig Python uten SymPy.** Finn først uttrykket du trenger. Skriv så beregningen i Python. Hver oppgave er uavhengig av de andre. **Sjekk** tester svaret ditt med flere verdier. Bruk `return` for å gi svaret tilbake.

**Oppgave 1–3 · Fyll ut funksjonen**

Behold linjen som begynner med `def`. Bytt ut `pass` med din egen kode. Behold innrykket på fire mellomrom.

#### 1. Lineær tilnærming til kvadratroten

For $f(x)=\sqrt{x}$ er $f(1)=1$ og $f'(1)=1/2$. Bruk tangentlinjen ved $x=1$ til å anslå $\sqrt{1+h}$. Fullfør `lineaer(h)` slik at den returnerer anslaget. Her er $h$ endringen fra 1. Anta at $h$ er nær 0 og $1+h>0$. Med $h=0{,}1$ får du et anslag for $\sqrt{1{,}1}$.

```{py-exercise}
#| label: felles-4-lineaer
#| caption: Lineær tilnærming til kvadratroten
#| task: Bruk vanlig Python uten SymPy. For f(x)=\sqrt{x} er f(1)=1 og f'(1)=1/2. Bruk tangentlinjen ved x=1 til å anslå \sqrt{1+h}. Fullfør lineaer(h) slik at den returnerer anslaget. Her er h endringen fra 1. Anta at h er nær 0 og 1+h>0. Med h=0{,}1 får du et anslag for \sqrt{1{,}1}.
#| show-test-hints: true
def lineaer(h):
    pass

## TESTS ##
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (1)) < 1e-8)(lineaer(0)), "Gang endringen h med stigningstallet i utviklingspunktet."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (1.05)) < 1e-8)(lineaer(0.1)), "Sjekk verdien av lineaer(0.1)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (0.8)) < 1e-8)(lineaer(-0.4)), "Sjekk verdien av lineaer(-0.4)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (1.25)) < 1e-8)(lineaer(0.5)), "Sjekk verdien av lineaer(0.5)."

## RIGHT ##
def lineaer(h):
    return 1 + h/2

## WRONG ##
def lineaer(h):
    return 1 + h
```

#### 2. Andregradstilnærming til eksponentialfunksjonen

Fullfør `andre(h)`. Returner verdien av Taylorpolynomet av grad 2 for $e^x$ ved $x=h$. Lag polynomet rundt $x=0$, der funksjonen og de to første deriverte har verdien 1. Når $h=0$, skal svaret være 1.

```{py-exercise}
#| label: felles-4-andre
#| caption: Andregradstilnærming til eksponentialfunksjonen
#| task: Bruk vanlig Python uten SymPy. Fullfør andre(h). Returner verdien av Taylorpolynomet av grad 2 for e^x ved x=h. Lag polynomet rundt x=0, der funksjonen og de to første deriverte har verdien 1. Når h=0, skal svaret være 1.
#| show-test-hints: true
def andre(h):
    pass

## TESTS ##
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (1)) < 1e-8)(andre(0)), "Andregradsleddet har en fakultet i nevneren."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (2.5)) < 1e-8)(andre(1)), "Sjekk verdien av andre(1)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (0.5)) < 1e-8)(andre(-1)), "Sjekk verdien av andre(-1)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (1.22)) < 1e-8)(andre(0.2)), "Sjekk verdien av andre(0.2)."

## RIGHT ##
def andre(h):
    return 1 + h + h**2/2

## WRONG ##
def andre(h):
    return 1 + h + h**2
```

#### 3. Absolutt feil

`eksakt` er riktig verdi og `anslag` er en tilnærming. Fullfør `feil(eksakt, anslag)` slik at den returnerer avstanden mellom tallene på tallinjen. Denne avstanden kalles absolutt feil. Bruk gjerne `abs` for absoluttverdi. Både `feil(3, 2)` og `feil(2, 3)` skal gi 1.

```{py-exercise}
#| label: felles-4-feil
#| caption: Absolutt feil
#| task: Bruk vanlig Python uten SymPy. eksakt er riktig verdi og anslag er en tilnærming. Fullfør feil(eksakt, anslag) slik at den returnerer avstanden mellom tallene på tallinjen. Denne avstanden kalles absolutt feil. Bruk gjerne abs for absoluttverdi. Både feil(3, 2) og feil(2, 3) skal gi 1.
#| show-test-hints: true
def feil(eksakt, anslag):
    pass

## TESTS ##
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (1)) < 1e-8)(feil(2, 3)), "Feilen skal være like stor enten anslaget er for høyt eller for lavt."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (1)) < 1e-8)(feil(3, 2)), "Sjekk verdien av feil(3, 2)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (0)) < 1e-8)(feil(0, 0)), "Sjekk verdien av feil(0, 0)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (0.3)) < 1e-8)(feil(-1.5, -1.2)), "Sjekk verdien av feil(-1.5, -1.2)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (2)) < 1e-8)(feil(-1, 1)), "feil(-1, 1) skal gi 2."

## RIGHT ##
def feil(eksakt, anslag):
    return abs(eksakt - anslag)

## WRONG ##
def feil(eksakt, anslag):
    return eksakt - anslag
```

**Oppgave 4–5 · Endre startkoden**

#### 4. Tangentlinjen ved x = 2

Startkoden gir høyden på tangentlinjen til $f(x)=x^2$ ved $a=1$. Endre `taylor(x)` slik at den returnerer høyden ved $x$ på linjen som tangerer grafen i punktet $(2,4)$. For eksempel skal `taylor(2)` gi 4.

```{py-exercise}
#| label: felles-4-taylor
#| caption: Tangentlinjen ved x = 2
#| task: Bruk vanlig Python uten SymPy. Startkoden gir høyden på tangentlinjen til f(x)=x^2 ved a=1. Endre taylor(x) slik at den returnerer høyden ved x på linjen som tangerer grafen i punktet (2,4). For eksempel skal taylor(2) gi 4.
#| show-test-hints: true
def taylor(x):
    a = 1
    return a**2 + 2*a*(x-a)

## TESTS ##
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (4)) < 1e-8)(taylor(2)), "I det nye utviklingspunktet skal linjen treffe grafen."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (8)) < 1e-8)(taylor(3)), "Bruk stigningstallet f'(2) = 4 for hele linjen."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (-4)) < 1e-8)(taylor(0)), "Sjekk verdien av taylor(0)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (2)) < 1e-8)(taylor(1.5)), "Sjekk verdien av taylor(1.5)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (-3.5)) < 1e-8)(taylor(.125)), "taylor(.125) skal gi -3.5."

## RIGHT ##
def taylor(x):
    a = 2
    return a**2 + 2*a*(x-a)

## WRONG ##
def taylor(x):
    a = 1
    return a**2 + 2*a*(x-a)
```

#### 5. Anslag med tangentplanet

I startpunktet er funksjonsverdien 4 og gradienten $(2,-3)^T$. Vi flytter oss `dx` i $x$-retningen og `dy` i $y$-retningen. Startkoden tar bare med den første endringen. Endre `plan(dx, dy)` slik at den returnerer anslaget fra tangentplanet i det nye punktet. Både `dx` og `dy` kan være negative.

```{py-exercise}
#| label: felles-4-plan
#| caption: Anslag med tangentplanet
#| task: Bruk vanlig Python uten SymPy. I startpunktet er funksjonsverdien 4 og gradienten (2,-3)^T. Vi flytter oss dx i x-retningen og dy i y-retningen. Startkoden tar bare med den første endringen. Endre plan(dx, dy) slik at den returnerer anslaget fra tangentplanet i det nye punktet. Både dx og dy kan være negative.
#| show-test-hints: true
def plan(dx, dy):
    return 4 + 2*dx

## TESTS ##
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (1)) < 1e-8)(plan(0, 1)), "Bruk andre komponent av gradienten sammen med dy."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (11)) < 1e-8)(plan(2, -1)), "Sjekk verdien av plan(2, -1)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (4)) < 1e-8)(plan(0, 0)), "Sjekk verdien av plan(0, 0)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (2)) < 1e-8)(plan(-1, 0)), "Sjekk verdien av plan(-1, 0)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (4.5)) < 1e-8)(plan(1, 0.5)), "plan(1, 0.5) skal gi 4.5."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (4.5)) < 1e-8)(plan(.25,0)), "plan(.25,0) skal gi 4.5."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (-2)) < 1e-8)(plan(0, 2)), "plan(0, 2) skal gi -2."

## RIGHT ##
def plan(dx, dy):
    return 4 + 2*dx - 3*dy

## WRONG ##
def plan(dx, dy):
    return 4 + 2*dx
```
