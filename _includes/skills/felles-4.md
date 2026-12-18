### Taylorpolynomer og feil

Hver oppgave kjøres for seg. Bruk `return` for å gi svaret tilbake.

**Oppgave 1–3 · Skriv funksjonen selv**

#### 1. Lineær tilnærming til kvadratroten

For $f(x)=\sqrt{x}$ er $f(1)=1$ og $f'(1)=1/2$. Skriv `lineaer(h)` som returnerer førsteordens Taylor-tilnærming til $f(1+h)$.

```{py-exercise}
#| label: felles-4-lineaer
#| caption: Lineær tilnærming til kvadratroten
#| task: For f(x)=\sqrt{x} er f(1)=1 og f'(1)=1/2. Skriv lineaer(h) som returnerer førsteordens Taylor-tilnærming til f(1+h).
#| show-test-hints: true
# Skriv koden her

## TESTS ##
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (1)) < 1e-8)(lineaer(0)), "Gang endringen h med stigningstallet i utviklingspunktet."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (1.05)) < 1e-8)(lineaer(0.1)), "Gang endringen h med stigningstallet i utviklingspunktet."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (0.8)) < 1e-8)(lineaer(-0.4)), "Gang endringen h med stigningstallet i utviklingspunktet."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (1.25)) < 1e-8)(lineaer(0.5)), "Gang endringen h med stigningstallet i utviklingspunktet."

## RIGHT ##
def lineaer(h):
    return 1 + h/2

## WRONG ##
def lineaer(h):
    return 1 + h
```

#### 2. Andregradstilnærming til eksponentialfunksjonen

Skriv `andre(h)` for Taylorpolynomet av grad 2 til $e^h$ om null. Funksjonen og de to første deriverte er alle 1 i null.

```{py-exercise}
#| label: felles-4-andre
#| caption: Andregradstilnærming til eksponentialfunksjonen
#| task: Skriv andre(h) for Taylorpolynomet av grad 2 til e^h om null. Funksjonen og de to første deriverte er alle 1 i null.
#| show-test-hints: true
# Skriv koden her

## TESTS ##
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (1)) < 1e-8)(andre(0)), "Andregradsleddet har en fakultet i nevneren."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (2.5)) < 1e-8)(andre(1)), "Andregradsleddet har en fakultet i nevneren."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (0.5)) < 1e-8)(andre(-1)), "Andregradsleddet har en fakultet i nevneren."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (1.22)) < 1e-8)(andre(0.2)), "Andregradsleddet har en fakultet i nevneren."

## RIGHT ##
def andre(h):
    return 1 + h + h**2/2

## WRONG ##
def andre(h):
    return 1 + h + h**2
```

#### 3. Absolutt feil

Skriv `feil(eksakt, anslag)` som returnerer den absolutte feilen i et anslag.

```{py-exercise}
#| label: felles-4-feil
#| caption: Absolutt feil
#| task: Skriv feil(eksakt, anslag) som returnerer den absolutte feilen i et anslag.
#| show-test-hints: true
# Skriv koden her

## TESTS ##
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (1)) < 1e-8)(feil(2, 3)), "Feilen skal være like stor enten anslaget er for høyt eller for lavt."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (1)) < 1e-8)(feil(3, 2)), "Feilen skal være like stor enten anslaget er for høyt eller for lavt."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (0)) < 1e-8)(feil(0, 0)), "Feilen skal være like stor enten anslaget er for høyt eller for lavt."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (0.3)) < 1e-8)(feil(-1.5, -1.2)), "Feilen skal være like stor enten anslaget er for høyt eller for lavt."

## RIGHT ##
def feil(eksakt, anslag):
    return abs(eksakt - anslag)

## WRONG ##
def feil(eksakt, anslag):
    return eksakt - anslag
```

**Oppgave 4–5 · Prøv startkoden og endre den**

#### 4. Flytt utviklingspunktet

Koden gir tangentlinjen til $f(x)=x^2$ ved $a=1$. Endre den til tangentlinjen ved $a=2$.

```{py-exercise}
#| label: felles-4-taylor
#| caption: Flytt utviklingspunktet
#| task: Endre funksjonen taylor(x). Koden gir tangentlinjen til f(x)=x^2 ved a=1. Endre den til tangentlinjen ved a=2.
#| show-test-hints: true
def taylor(x):
    a = 1
    return a**2 + 2*a*(x-a)

## TESTS ##
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (4)) < 1e-8)(taylor(2)), "I det nye utviklingspunktet skal linjen treffe grafen."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (8)) < 1e-8)(taylor(3)), "I det nye utviklingspunktet skal linjen treffe grafen."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (-4)) < 1e-8)(taylor(0)), "I det nye utviklingspunktet skal linjen treffe grafen."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (2)) < 1e-8)(taylor(1.5)), "I det nye utviklingspunktet skal linjen treffe grafen."

## RIGHT ##
def taylor(x):
    a = 2
    return a**2 + 2*a*(x-a)

## WRONG ##
def taylor(x):
    a = 1
    return a**2 + 2*a*(x-a)
```

#### 5. Ta med begge retninger

Funksjonsverdien i startpunktet er 4 og gradienten er $(2,-3)$. Koden tar bare med endringen i x. Endre den til å gi hele førsteordens tilnærming.

```{py-exercise}
#| label: felles-4-plan
#| caption: Ta med begge retninger
#| task: Endre funksjonen plan(dx, dy). Funksjonsverdien i startpunktet er 4 og gradienten er (2,-3). Koden tar bare med endringen i x. Endre den til å gi hele førsteordens tilnærming.
#| show-test-hints: true
def plan(dx, dy):
    return 4 + 2*dx

## TESTS ##
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (1)) < 1e-8)(plan(0, 1)), "Bruk andre komponent av gradienten sammen med dy."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (11)) < 1e-8)(plan(2, -1)), "Bruk andre komponent av gradienten sammen med dy."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (4)) < 1e-8)(plan(0, 0)), "Bruk andre komponent av gradienten sammen med dy."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (2)) < 1e-8)(plan(-1, 0)), "Bruk andre komponent av gradienten sammen med dy."

## RIGHT ##
def plan(dx, dy):
    return 4 + 2*dx - 3*dy

## WRONG ##
def plan(dx, dy):
    return 4 + 2*dx
```
