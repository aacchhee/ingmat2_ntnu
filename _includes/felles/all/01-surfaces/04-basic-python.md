### Funksjoner og koordinater

**Bruk vanlig Python uten SymPy.** Finn først uttrykket du trenger. Skriv så beregningen i Python. Hver oppgave er uavhengig av de andre. **Sjekk** tester svaret ditt med flere verdier. Bruk `return` for å gi svaret tilbake.

**Oppgave 1–3 · Fyll ut funksjonen**

Behold linjen som begynner med `def`. Bytt ut `pass` med din egen kode. Behold innrykket på fire mellomrom. I Python skriver du $x^2$ som `x**2`. Du kan returnere et par med `return (a, b)`.

#### 1. Høyden i et punkt

Fullfør `hoyde(x, y)`. Returner høyden $z$ på flaten $z=x^2+2y$ i punktet $(x,y)$. Skriv $2y$ som `2*y`. For eksempel skal `hoyde(2, 3)` returnere 10. Det holder ikke å skrive ut tallet med `print`.

```{py-exercise}
#| label: felles-1-hoyde
#| caption: Høyden i et punkt
#| task: Bruk vanlig Python uten SymPy. Fullfør hoyde(x, y). Returner høyden z på flaten z=x^2+2y i punktet (x,y). Skriv 2y som 2*y. For eksempel skal hoyde(2, 3) returnere 10. Det holder ikke å skrive ut tallet med print.
#| show-test-hints: true
def hoyde(x, y):
    pass

## TESTS ##
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (10)) < 1e-8)(hoyde(2, 3)), "Kvadrer x og ta med hele bidraget fra y."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (11)) < 1e-8)(hoyde(-3, 1)), "Sjekk verdien av hoyde(-3, 1)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (-4)) < 1e-8)(hoyde(0, -2)), "Sjekk verdien av hoyde(0, -2)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (0.25)) < 1e-8)(hoyde(0.5, 0)), "Sjekk verdien av hoyde(0.5, 0)."

## RIGHT ##
def hoyde(x, y):
    return x**2 + 2*y

## WRONG ##
def hoyde(x, y):
    return x**2 + y
```

#### 2. Koordinatene til et punkt på en kurve

På en kurve er $x=t$ og $y=t^2-1$. Fullfør `punkt(t)` slik at funksjonen returnerer koordinatene som et par $(x,y)$, med $x$ først. For eksempel skal `punkt(-2)` gi `(-2, 3)`.

```{py-exercise}
#| label: felles-1-punkt
#| caption: Koordinatene til et punkt på en kurve
#| task: Bruk vanlig Python uten SymPy. På en kurve er x=t og y=t^2-1. Fullfør punkt(t) slik at funksjonen returnerer koordinatene som et par (x,y), med x først. For eksempel skal punkt(-2) gi (-2, 3).
#| show-test-hints: true
def punkt(t):
    pass

## TESTS ##
assert (lambda resultat: (isinstance(resultat, (tuple, list)) or getattr(resultat, "shape", None) == (2,)) and len(resultat) == 2 and all(isinstance(x, __import__("numbers").Real) and not isinstance(x, bool) and abs(x-y) < 1e-8 for x, y in zip(resultat, (0, -1))))(punkt(0)), "Den første koordinaten er parameteren selv."
assert (lambda resultat: (isinstance(resultat, (tuple, list)) or getattr(resultat, "shape", None) == (2,)) and len(resultat) == 2 and all(isinstance(x, __import__("numbers").Real) and not isinstance(x, bool) and abs(x-y) < 1e-8 for x, y in zip(resultat, (-2, 3))))(punkt(-2)), "Sjekk verdien av punkt(-2)."
assert (lambda resultat: (isinstance(resultat, (tuple, list)) or getattr(resultat, "shape", None) == (2,)) and len(resultat) == 2 and all(isinstance(x, __import__("numbers").Real) and not isinstance(x, bool) and abs(x-y) < 1e-8 for x, y in zip(resultat, (1, 0))))(punkt(1)), "Sjekk verdien av punkt(1)."
assert (lambda resultat: (isinstance(resultat, (tuple, list)) or getattr(resultat, "shape", None) == (2,)) and len(resultat) == 2 and all(isinstance(x, __import__("numbers").Real) and not isinstance(x, bool) and abs(x-y) < 1e-8 for x, y in zip(resultat, (0.5, -0.75))))(punkt(0.5)), "Sjekk verdien av punkt(0.5)."

## RIGHT ##
def punkt(t):
    return (t, t**2 - 1)

## WRONG ##
def punkt(t):
    return (t**2 - 1, t)
```

#### 3. Nivåverdien i et punkt

På et kart er høyden i punktet $(x,y)$ gitt ved $f(x,y)=x^2+y^2$. Fullfør `nivaa(x, y)`. Returner nivåverdien i punktet (x, y) som ett tall. For eksempel er nivåverdien i (3, 4) lik 25.

```{py-exercise}
#| label: felles-1-nivaa
#| caption: Nivåverdien i et punkt
#| task: Bruk vanlig Python uten SymPy. På et kart er høyden i punktet (x,y) gitt ved f(x,y)=x^2+y^2. Fullfør nivaa(x, y). Returner nivåverdien i punktet (x, y) som ett tall. For eksempel er nivåverdien i (3, 4) lik 25.
#| show-test-hints: true
def nivaa(x, y):
    pass

## TESTS ##
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (25)) < 1e-8)(nivaa(3, 4)), "Kvadrer koordinatene hver for seg før du legger sammen."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (2)) < 1e-8)(nivaa(-1, 1)), "Sjekk verdien av nivaa(-1, 1)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (0)) < 1e-8)(nivaa(0, 0)), "Sjekk verdien av nivaa(0, 0)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (4.25)) < 1e-8)(nivaa(2, -0.5)), "Sjekk verdien av nivaa(2, -0.5)."

## RIGHT ##
def nivaa(x, y):
    return x*x + y*y

## WRONG ##
def nivaa(x, y):
    return (x+y)**2
```

**Oppgave 4–5 · Endre startkoden**

#### 4. Flytt kurven tre enheter opp

Startkoden gir `(2, 4)` når du kaller `bane(2)`. Endre funksjonen slik at hvert punkt flyttes tre enheter opp uten at x-koordinaten endres. Da skal `bane(2)` gi `(2, 7)`.

```{py-exercise}
#| label: felles-1-bane
#| caption: Flytt kurven tre enheter opp
#| task: Bruk vanlig Python uten SymPy. Startkoden gir (2, 4) når du kaller bane(2). Endre funksjonen slik at hvert punkt flyttes tre enheter opp uten at x-koordinaten endres. Da skal bane(2) gi (2, 7).
#| show-test-hints: true
def bane(t):
    return (t, t**2)

## TESTS ##
assert (lambda resultat: (isinstance(resultat, (tuple, list)) or getattr(resultat, "shape", None) == (2,)) and len(resultat) == 2 and all(isinstance(x, __import__("numbers").Real) and not isinstance(x, bool) and abs(x-y) < 1e-8 for x, y in zip(resultat, (2, 7))))(bane(2)), "bane(2) skal gi (2, 7)."
assert (lambda resultat: (isinstance(resultat, (tuple, list)) or getattr(resultat, "shape", None) == (2,)) and len(resultat) == 2 and all(isinstance(x, __import__("numbers").Real) and not isinstance(x, bool) and abs(x-y) < 1e-8 for x, y in zip(resultat, (0, 3))))(bane(0)), "bane(0) skal gi (0, 3)."
assert (lambda resultat: (isinstance(resultat, (tuple, list)) or getattr(resultat, "shape", None) == (2,)) and len(resultat) == 2 and all(isinstance(x, __import__("numbers").Real) and not isinstance(x, bool) and abs(x-y) < 1e-8 for x, y in zip(resultat, (-1, 4))))(bane(-1)), "bane(-1) skal gi (-1, 4)."
assert (lambda resultat: (isinstance(resultat, (tuple, list)) or getattr(resultat, "shape", None) == (2,)) and len(resultat) == 2 and all(isinstance(x, __import__("numbers").Real) and not isinstance(x, bool) and abs(x-y) < 1e-8 for x, y in zip(resultat, (0.5, 3.25))))(bane(0.5)), "bane(0.5) skal gi (0.5, 3.25)."

## RIGHT ##
def bane(t):
    return (t, t**2 + 3)

## WRONG ##
def bane(t):
    return (t, t**2)
```

#### 5. Velg et nytt snitt

Startkoden gir høyden på flaten $z=x^2+y^2$ når $y=1$. Endre `snitt(x)` slik at den returnerer høyden i punktet $(x,3)$ for hver verdi av $x$. Etter endringen skal `snitt(0)` gi 9.

```{py-exercise}
#| label: felles-1-snitt
#| caption: Velg et nytt snitt
#| task: Bruk vanlig Python uten SymPy. Startkoden gir høyden på flaten z=x^2+y^2 når y=1. Endre snitt(x) slik at den returnerer høyden i punktet (x,3) for hver verdi av x. Etter endringen skal snitt(0) gi 9.
#| show-test-hints: true
def snitt(x):
    y = 1
    return x**2 + y**2

## TESTS ##
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (9)) < 1e-8)(snitt(0)), "Hold y fast på den nye verdien mens x varierer."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (13)) < 1e-8)(snitt(2)), "Sjekk verdien av snitt(2)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (18)) < 1e-8)(snitt(-3)), "Sjekk verdien av snitt(-3)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (9.25)) < 1e-8)(snitt(0.5)), "Sjekk verdien av snitt(0.5)."

## RIGHT ##
def snitt(x):
    y = 3
    return x**2 + y**2

## WRONG ##
def snitt(x):
    y = 1
    return x**2 + y**2
```
