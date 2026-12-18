### Poissonligningen i én dimensjon

Hver oppgave er uavhengig av de andre. **Sjekk** tester svaret ditt med flere verdier. Bruk `return` for å gi svaret tilbake.

**Oppgave 1–3 · Fyll ut funksjonen**

Behold linjen som begynner med `def`. Bytt ut `pass` med din egen kode. Behold innrykket på fire mellomrom.

#### 1. Indre punkter

Vi fordeler $m$ punkter mellom 0 og 1. Avstanden mellom nabopunktene skal være den samme helt ut til endepunktene 0 og 1. Fullfør `avstand(m)` som returnerer denne avstanden.

```{py-exercise}
#| label: pde-5-avstand
#| caption: Indre punkter
#| task: Vi fordeler m punkter mellom 0 og 1. Avstanden mellom nabopunktene skal være den samme helt ut til endepunktene 0 og 1. Fullfør avstand(m) som returnerer denne avstanden.
#| show-test-hints: true
def avstand(m):
    pass

## TESTS ##
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (0.5)) < 1e-8)(avstand(1)), "Tegn to indre punkter. Hvor mange mellomrom får du?"
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (0.25)) < 1e-8)(avstand(3)), "Sjekk verdien av avstand(3)."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (0.2)) < 1e-8)(avstand(4)), "Sjekk verdien av avstand(4)."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (0.1)) < 1e-8)(avstand(9)), "Sjekk verdien av avstand(9)."

## RIGHT ##
def avstand(m):
    return 1/(m+1)

## WRONG ##
def avstand(m):
    return 1/m
```

#### 2. Tre naboverdier

Du får funksjonsverdiene `v`, `m` og `h` i tre punkter fra venstre mot høyre. Avstanden mellom nabopunktene er `dx`. Fullfør `krumning(v, m, h, dx)` som returnerer et anslag for den andrederiverte i det midterste punktet. Bruk sentral differanse.

```{py-exercise}
#| label: pde-5-krumning
#| caption: Tre naboverdier
#| task: Du får funksjonsverdiene v, m og h i tre punkter fra venstre mot høyre. Avstanden mellom nabopunktene er dx. Fullfør krumning(v, m, h, dx) som returnerer et anslag for den andrederiverte i det midterste punktet. Bruk sentral differanse.
#| show-test-hints: true
def krumning(v, m, h, dx):
    pass

## TESTS ##
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (2)) < 1e-8)(krumning(1, 4, 9, 1)), "Nevneren skal være kvadratet av steglengden."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (-8)) < 1e-8)(krumning(0, 1, 0, 0.5)), "Sjekk verdien av krumning(0, 1, 0, 0.5)."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (0)) < 1e-8)(krumning(3, 3, 3, 2)), "Sjekk verdien av krumning(3, 3, 3, 2)."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (1)) < 1e-8)(krumning(-1, 0, 5, 2)), "Sjekk verdien av krumning(-1, 0, 5, 2)."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (0.25)) < 1e-8)(krumning(0,0,1,2)), "krumning(0,0,1,2) skal gi 0.25."

## RIGHT ##
def krumning(v, m, h, dx):
    return (v-2*m+h)/dx**2

## WRONG ##
def krumning(v, m, h, dx):
    return (v-2*m+h)/dx
```

#### 3. Koeffisienten på hoveddiagonalen

Vi tilnærmer $u_{xx}$ med trepunktsformelen i ligningen $u_{xx}=f$. Avstanden mellom nabopunktene er `dx`. Fullfør `diagonal(dx)` som returnerer tallet vi ganger den midterste funksjonsverdien med i denne formelen.

```{py-exercise}
#| label: pde-5-diagonal
#| caption: Koeffisienten på hoveddiagonalen
#| task: Vi tilnærmer u_{xx} med trepunktsformelen i ligningen u_{xx}=f. Avstanden mellom nabopunktene er dx. Fullfør diagonal(dx) som returnerer tallet vi ganger den midterste funksjonsverdien med i denne formelen.
#| show-test-hints: true
def diagonal(dx):
    pass

## TESTS ##
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (-2)) < 1e-8)(diagonal(1)), "Se på fortegnet til midtleddet i den andrederiverte."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (-8)) < 1e-8)(diagonal(0.5)), "Sjekk verdien av diagonal(0.5)."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (-0.5)) < 1e-8)(diagonal(2)), "Sjekk verdien av diagonal(2)."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (-32)) < 1e-8)(diagonal(0.25)), "Sjekk verdien av diagonal(0.25)."

## RIGHT ##
def diagonal(dx):
    return -2/dx**2

## WRONG ##
def diagonal(dx):
    return 2/dx**2
```

**Oppgave 4–5 · Endre startkoden**

#### 4. Venstre rand

I ligningen $u_{xx}=f$ er `a` den kjente verdien ved venstre endepunkt, og `dx` er avstanden mellom nabopunktene. I første ligning står $a/(\Delta x)^2$ på venstre side og `f` på høyre side. Endre `forste(f, a, dx)` slik at den returnerer høyre side etter at du har flyttet leddet med `a` dit.

```{py-exercise}
#| label: pde-5-forste
#| caption: Venstre rand
#| task: I ligningen u_{xx}=f er a den kjente verdien ved venstre endepunkt, og dx er avstanden mellom nabopunktene. I første ligning står a/(\Delta x)^2 på venstre side og f på høyre side. Endre forste(f, a, dx) slik at den returnerer høyre side etter at du har flyttet leddet med a dit.
#| show-test-hints: true
def forste(f, a, dx):
    return f

## TESTS ##
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (-1)) < 1e-8)(forste(3, 1, 0.5)), "Leddet skifter fortegn når det flyttes til den andre siden."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (1)) < 1e-8)(forste(1, 0, 2)), "Sjekk verdien av forste(1, 0, 2)."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (1)) < 1e-8)(forste(-2, -3, 1)), "Sjekk verdien av forste(-2, -3, 1)."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (-0.25)) < 1e-8)(forste(0,1,2)), "forste(0,1,2) skal gi -0.25."

## RIGHT ##
def forste(f, a, dx):
    return f - a/dx**2

## WRONG ##
def forste(f, a, dx):
    return f
```

#### 5. Ett ukjent punkt

Verdien i midten er $u$, og naboene har verdiene $a$ og $b$. Avstanden til hver nabo er `dx`. Startkoden antar at $f=0$. Endre `midt(a, b, f, dx)` slik at den returnerer verdien av $u$ som løser $a-2u+b=f(\Delta x)^2$.

```{py-exercise}
#| label: pde-5-midt
#| caption: Ett ukjent punkt
#| task: Verdien i midten er u, og naboene har verdiene a og b. Avstanden til hver nabo er dx. Startkoden antar at f=0. Endre midt(a, b, f, dx) slik at den returnerer verdien av u som løser a-2u+b=f(\Delta x)^2.
#| show-test-hints: true
def midt(a, b, f, dx):
    return (a+b)/2

## TESTS ##
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (1)) < 1e-8)(midt(0, 2, 0, 0.5)), "Isoler u. Når f er null, skal du få det gamle svaret."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (1.5)) < 1e-8)(midt(1, 3, 4, 0.5)), "Sjekk verdien av midt(1, 3, 4, 0.5)."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (4)) < 1e-8)(midt(2, 4, -2, 1)), "Sjekk verdien av midt(2, 4, -2, 1)."
assert (lambda resultat: resultat is not None and not isinstance(resultat, bool) and abs(resultat - (0.75)) < 1e-8)(midt(3, -1, 2, 0.5)), "midt(3, -1, 2, 0.5) skal gi 0.75."

## RIGHT ##
def midt(a, b, f, dx):
    return (a+b-f*dx**2)/2

## WRONG ##
def midt(a, b, f, dx):
    return (a+b)/2
```
