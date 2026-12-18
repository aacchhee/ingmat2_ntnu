### Funksjoner og koordinater

Hver oppgave kjøres for seg. Bruk `return` for å gi svaret tilbake.

**Oppgave 1–3 · Skriv funksjonen selv**

#### 1. Høyden i et punkt

Skriv `hoyde(x, y)` for flaten $z=x^2+2y$. Returner høyden i punktet $(x,y)$.

```{py-exercise}
#| label: felles-1-hoyde
#| caption: Høyden i et punkt
#| task: Skriv funksjonen hoyde(x, y) for flaten z=x^2+2y. Returner høyden i punktet (x,y).
#| show-test-hints: true
# Skriv koden her

## TESTS ##
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (10)) < 1e-8)(hoyde(2, 3)), "Kvadrer x og ta med hele bidraget fra y."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (11)) < 1e-8)(hoyde(-3, 1)), "Kvadrer x og ta med hele bidraget fra y."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (-4)) < 1e-8)(hoyde(0, -2)), "Kvadrer x og ta med hele bidraget fra y."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (0.25)) < 1e-8)(hoyde(0.5, 0)), "Kvadrer x og ta med hele bidraget fra y."

## RIGHT ##
def hoyde(x, y):
    return x**2 + 2*y

## WRONG ##
def hoyde(x, y):
    return x**2 + y
```

#### 2. Koordinatene til et punkt på en kurve

En kurve er gitt ved $x=t$ og $y=t^2-1$. Skriv `punkt(t)` som returnerer begge koordinatene i rekkefølgen $x,y$, som et par.

```{py-exercise}
#| label: felles-1-punkt
#| caption: Koordinatene til et punkt på en kurve
#| task: En kurve er gitt ved x=t og y=t^2-1. Skriv punkt(t) som returnerer begge koordinatene i rekkefølgen x,y, som et par.
#| show-test-hints: true
# Skriv koden her

## TESTS ##
assert (lambda resultat: len(resultat) == 2 and all(not isinstance(x, bool) and abs(x-y) < 1e-8 for x, y in zip(resultat, (0, -1))))(punkt(0)), "Den første koordinaten er parameteren selv."
assert (lambda resultat: len(resultat) == 2 and all(not isinstance(x, bool) and abs(x-y) < 1e-8 for x, y in zip(resultat, (-2, 3))))(punkt(-2)), "Den første koordinaten er parameteren selv."
assert (lambda resultat: len(resultat) == 2 and all(not isinstance(x, bool) and abs(x-y) < 1e-8 for x, y in zip(resultat, (1, 0))))(punkt(1)), "Den første koordinaten er parameteren selv."
assert (lambda resultat: len(resultat) == 2 and all(not isinstance(x, bool) and abs(x-y) < 1e-8 for x, y in zip(resultat, (0.5, -0.75))))(punkt(0.5)), "Den første koordinaten er parameteren selv."

## RIGHT ##
def punkt(t):
    return (t, t**2 - 1)

## WRONG ##
def punkt(t):
    return (t**2 - 1, t)
```

#### 3. Nivåkurven gjennom et punkt

Et kart viser $f(x,y)=x^2+y^2$. Skriv `nivaa(x, y)` som returnerer nivåverdien til kurven som går gjennom punktet.

```{py-exercise}
#| label: felles-1-nivaa
#| caption: Nivåkurven gjennom et punkt
#| task: Et kart viser f(x,y)=x^2+y^2. Skriv nivaa(x, y) som returnerer nivåverdien til kurven som går gjennom punktet.
#| show-test-hints: true
# Skriv koden her

## TESTS ##
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (25)) < 1e-8)(nivaa(3, 4)), "Kvadrer koordinatene hver for seg før du legger sammen."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (2)) < 1e-8)(nivaa(-1, 1)), "Kvadrer koordinatene hver for seg før du legger sammen."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (0)) < 1e-8)(nivaa(0, 0)), "Kvadrer koordinatene hver for seg før du legger sammen."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (4.25)) < 1e-8)(nivaa(2, -0.5)), "Kvadrer koordinatene hver for seg før du legger sammen."

## RIGHT ##
def nivaa(x, y):
    return x*x + y*y

## WRONG ##
def nivaa(x, y):
    return (x+y)**2
```

**Oppgave 4–5 · Prøv startkoden og endre den**

#### 4. Flytt kurven

Kjør `print(bane(2))` for å se et punkt på kurven. Endre så funksjonen slik at hele kurven flyttes tre enheter opp. Behold x-koordinaten.

```{py-exercise}
#| label: felles-1-bane
#| caption: Flytt kurven
#| task: Endre funksjonen bane(t). Kjør print(bane(2)) for å se et punkt på kurven. Endre så funksjonen slik at hele kurven flyttes tre enheter opp. Behold x-koordinaten.
#| show-test-hints: true
def bane(t):
    return (t, t**2)

## TESTS ##
assert (lambda resultat: len(resultat) == 2 and all(not isinstance(x, bool) and abs(x-y) < 1e-8 for x, y in zip(resultat, (2, 7))))(bane(2)), "Flytt bare den andre koordinaten. Prøv også t = 0."
assert (lambda resultat: len(resultat) == 2 and all(not isinstance(x, bool) and abs(x-y) < 1e-8 for x, y in zip(resultat, (0, 3))))(bane(0)), "Flytt bare den andre koordinaten. Prøv også t = 0."
assert (lambda resultat: len(resultat) == 2 and all(not isinstance(x, bool) and abs(x-y) < 1e-8 for x, y in zip(resultat, (-1, 4))))(bane(-1)), "Flytt bare den andre koordinaten. Prøv også t = 0."

## RIGHT ##
def bane(t):
    return (t, t**2 + 3)

## WRONG ##
def bane(t):
    return (t, t**2)
```

#### 5. Velg et nytt snitt

Koden gir høyden på $z=x^2+y^2$ langs $y=1$. Endre den til snittet langs $y=3$.

```{py-exercise}
#| label: felles-1-snitt
#| caption: Velg et nytt snitt
#| task: Endre funksjonen snitt(x). Koden gir høyden på z=x^2+y^2 langs y=1. Endre den til snittet langs y=3.
#| show-test-hints: true
def snitt(x):
    y = 1
    return x**2 + y**2

## TESTS ##
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (9)) < 1e-8)(snitt(0)), "Hold y fast på den nye verdien mens x varierer."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (13)) < 1e-8)(snitt(2)), "Hold y fast på den nye verdien mens x varierer."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (18)) < 1e-8)(snitt(-3)), "Hold y fast på den nye verdien mens x varierer."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (9.25)) < 1e-8)(snitt(0.5)), "Hold y fast på den nye verdien mens x varierer."

## RIGHT ##
def snitt(x):
    y = 3
    return x**2 + y**2

## WRONG ##
def snitt(x):
    y = 1
    return x**2 + y**2
```
