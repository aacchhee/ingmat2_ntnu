### Poissonligningen i én dimensjon

Hver oppgave kjøres for seg. Bruk `return` for å gi svaret tilbake.

**Oppgave 1–3 · Skriv funksjonen selv**

#### 1. Indre punkter

Skriv `avstand(m)` som gir steglengden på intervallet fra 0 til 1 med $m$ jevnt fordelte indre punkter og begge endepunktene.

```{py-exercise}
#| label: pde-5-avstand
#| caption: Indre punkter
#| task: Skriv avstand(m) som gir steglengden på intervallet fra 0 til 1 med m jevnt fordelte indre punkter og begge endepunktene.
#| show-test-hints: true
# Skriv koden her

## TESTS ##
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (0.5)) < 1e-8)(avstand(1)), "Tegn to indre punkter. Hvor mange mellomrom får du?"
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (0.25)) < 1e-8)(avstand(3)), "Tegn to indre punkter. Hvor mange mellomrom får du?"
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (0.2)) < 1e-8)(avstand(4)), "Tegn to indre punkter. Hvor mange mellomrom får du?"
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (0.1)) < 1e-8)(avstand(9)), "Tegn to indre punkter. Hvor mange mellomrom får du?"

## RIGHT ##
def avstand(m):
    return 1/(m+1)

## WRONG ##
def avstand(m):
    return 1/m
```

#### 2. Tre naboverdier

Skriv `krumning(v, m, h, dx)` som tilnærmer den andrederiverte i midten ved hjelp av venstre, midtre og høyre verdi. Bruk sentral differanse med avstand `dx` mellom punktene.

```{py-exercise}
#| label: pde-5-krumning
#| caption: Tre naboverdier
#| task: Skriv krumning(v, m, h, dx) som tilnærmer den andrederiverte i midten ved hjelp av venstre, midtre og høyre verdi. Bruk sentral differanse med avstand dx mellom punktene.
#| show-test-hints: true
# Skriv koden her

## TESTS ##
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (2)) < 1e-8)(krumning(1, 4, 9, 1)), "Nevneren skal være kvadratet av steglengden."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (-8)) < 1e-8)(krumning(0, 1, 0, 0.5)), "Nevneren skal være kvadratet av steglengden."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (0)) < 1e-8)(krumning(3, 3, 3, 2)), "Nevneren skal være kvadratet av steglengden."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (1)) < 1e-8)(krumning(-1, 0, 5, 2)), "Nevneren skal være kvadratet av steglengden."

## RIGHT ##
def krumning(v, m, h, dx):
    return (v-2*m+h)/dx**2

## WRONG ##
def krumning(v, m, h, dx):
    return (v-2*m+h)/dx
```

#### 3. Koeffisienten på hoveddiagonalen

For $u_{xx}=f$ bruker vi trepunktsformelen. Skriv `diagonal(dx)` som returnerer koeffisienten foran den midtre verdien når steglengden er `dx`.

```{py-exercise}
#| label: pde-5-diagonal
#| caption: Koeffisienten på hoveddiagonalen
#| task: For u_{xx}=f bruker vi trepunktsformelen. Skriv diagonal(dx) som returnerer koeffisienten foran den midtre verdien når steglengden er dx.
#| show-test-hints: true
# Skriv koden her

## TESTS ##
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (-2)) < 1e-8)(diagonal(1)), "Se på fortegnet til midtleddet i den andrederiverte."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (-8)) < 1e-8)(diagonal(0.5)), "Se på fortegnet til midtleddet i den andrederiverte."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (-0.5)) < 1e-8)(diagonal(2)), "Se på fortegnet til midtleddet i den andrederiverte."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (-32)) < 1e-8)(diagonal(0.25)), "Se på fortegnet til midtleddet i den andrederiverte."

## RIGHT ##
def diagonal(dx):
    return -2/dx**2

## WRONG ##
def diagonal(dx):
    return 2/dx**2
```

**Oppgave 4–5 · Prøv startkoden og endre den**

#### 4. Venstre rand

Koden antar at venstre randverdi er null. Endre den for $u_{xx}=f$ slik at den kjente verdien $a$ flyttes til høyre side i første ligning. Bidraget på venstre side er $a/(\Delta x)^2$.

```{py-exercise}
#| label: pde-5-forste
#| caption: Venstre rand
#| task: Endre funksjonen forste(f, a, dx). Koden antar at venstre randverdi er null. Endre den for u_{xx}=f slik at den kjente verdien a flyttes til høyre side i første ligning. Bidraget på venstre side er a/(\Delta x)^2.
#| show-test-hints: true
def forste(f, a, dx):
    return f

## TESTS ##
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (-1)) < 1e-8)(forste(3, 1, 0.5)), "Leddet skifter fortegn når det flyttes til den andre siden."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (1)) < 1e-8)(forste(1, 0, 2)), "Leddet skifter fortegn når det flyttes til den andre siden."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (1)) < 1e-8)(forste(-2, -3, 1)), "Leddet skifter fortegn når det flyttes til den andre siden."

## RIGHT ##
def forste(f, a, dx):
    return f - a/dx**2

## WRONG ##
def forste(f, a, dx):
    return f
```

#### 5. Ett ukjent punkt

Koden løser problemet uten kildeledd. Endre den slik at den returnerer $u$ som oppfyller $a-2u+b=f(\Delta x)^2$.

```{py-exercise}
#| label: pde-5-midt
#| caption: Ett ukjent punkt
#| task: Endre funksjonen midt(a, b, f, dx). Koden løser problemet uten kildeledd. Endre den slik at den returnerer u som oppfyller a-2u+b=f(\Delta x)^2.
#| show-test-hints: true
def midt(a, b, f, dx):
    return (a+b)/2

## TESTS ##
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (1)) < 1e-8)(midt(0, 2, 0, 0.5)), "Isoler u. Når f er null, skal du få det gamle svaret."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (1.5)) < 1e-8)(midt(1, 3, 4, 0.5)), "Isoler u. Når f er null, skal du få det gamle svaret."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (4)) < 1e-8)(midt(2, 4, -2, 1)), "Isoler u. Når f er null, skal du få det gamle svaret."

## RIGHT ##
def midt(a, b, f, dx):
    return (a+b-f*dx**2)/2

## WRONG ##
def midt(a, b, f, dx):
    return (a+b)/2
```
