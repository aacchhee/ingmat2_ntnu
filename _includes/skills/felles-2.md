### Deriverte og gradient

Hver oppgave kjøres for seg. Bruk `return` for å gi svaret tilbake.

**Oppgave 1–3 · Skriv funksjonen selv**

#### 1. Partiell derivert

La $f(x,y)=x^2+3xy$. Skriv `fx(x, y)` som returnerer den partiellderiverte med hensyn på $x$ i punktet.

```{py-exercise}
#| label: felles-2-fx
#| caption: Partiell derivert
#| task: La f(x,y)=x^2+3xy. Skriv fx(x, y) som returnerer den partiellderiverte med hensyn på x i punktet.
#| show-test-hints: true
# Skriv koden her

## TESTS ##
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (8)) < 1e-8)(fx(1, 2)), "Hold y konstant når du deriverer med hensyn på x."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (-4)) < 1e-8)(fx(-2, 0)), "Hold y konstant når du deriverer med hensyn på x."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (-3)) < 1e-8)(fx(0, -1)), "Hold y konstant når du deriverer med hensyn på x."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (4)) < 1e-8)(fx(0.5, 1)), "Hold y konstant når du deriverer med hensyn på x."

## RIGHT ##
def fx(x, y):
    return 2*x + 3*y

## WRONG ##
def fx(x, y):
    return 2*x + 3*x
```

#### 2. Begge komponentene

Skriv `gradient(x, y)` som returnerer gradienten til $f(x,y)=x^2+2y^2$ som et par i rekkefølgen $f_x,f_y$.

```{py-exercise}
#| label: felles-2-gradient
#| caption: Begge komponentene
#| task: Skriv gradient(x, y) som returnerer gradienten til f(x,y)=x^2+2y^2 som et par i rekkefølgen f_x,f_y.
#| show-test-hints: true
# Skriv koden her

## TESTS ##
assert (lambda resultat: len(resultat) == 2 and all(not isinstance(x, bool) and abs(x-y) < 1e-8 for x, y in zip(resultat, (2, 8))))(gradient(1, 2)), "Husk faktoren foran y i andre potens."
assert (lambda resultat: len(resultat) == 2 and all(not isinstance(x, bool) and abs(x-y) < 1e-8 for x, y in zip(resultat, (-4, 0))))(gradient(-2, 0)), "Husk faktoren foran y i andre potens."
assert (lambda resultat: len(resultat) == 2 and all(not isinstance(x, bool) and abs(x-y) < 1e-8 for x, y in zip(resultat, (0, -4))))(gradient(0, -1)), "Husk faktoren foran y i andre potens."

## RIGHT ##
def gradient(x, y):
    return (2*x, 4*y)

## WRONG ##
def gradient(x, y):
    return (2*x, 2*y)
```

#### 3. Stigning i en retning

Skriv `stigning(gx, gy, nx, ny)`. Returner skalarproduktet av gradienten $(g_x,g_y)$ og enhetsvektoren $(n_x,n_y)$.

```{py-exercise}
#| label: felles-2-stigning
#| caption: Stigning i en retning
#| task: Skriv stigning(gx, gy, nx, ny). Returner skalarproduktet av gradienten (g_x,g_y) og enhetsvektoren (n_x,n_y).
#| show-test-hints: true
# Skriv koden her

## TESTS ##
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (2)) < 1e-8)(stigning(2, 5, 1, 0)), "Gang sammen komponenter langs samme akse."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (-5)) < 1e-8)(stigning(2, 5, 0, -1)), "Gang sammen komponenter langs samme akse."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (5)) < 1e-8)(stigning(3, 4, 0.6, 0.8)), "Gang sammen komponenter langs samme akse."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (2)) < 1e-8)(stigning(-2, 1, -1, 0)), "Gang sammen komponenter langs samme akse."

## RIGHT ##
def stigning(gx, gy, nx, ny):
    return gx*nx + gy*ny

## WRONG ##
def stigning(gx, gy, nx, ny):
    return gx*ny + gy*nx
```

**Oppgave 4–5 · Prøv startkoden og endre den**

#### 4. Bytt bane

Koden bruker kjerneregelen for $f(x,y)=xy$ langs $x=t$, $y=t$. Endre banen til $x=t$, $y=t^2$ og returner fortsatt den deriverte med hensyn på $t$.

```{py-exercise}
#| label: felles-2-langs
#| caption: Bytt bane
#| task: Endre funksjonen langs(t). Koden bruker kjerneregelen for f(x,y)=xy langs x=t, y=t. Endre banen til x=t, y=t^2 og returner fortsatt den deriverte med hensyn på t.
#| show-test-hints: true
def langs(t):
    x, y = t, t
    dx, dy = 1, 1
    return y*dx + x*dy

## TESTS ##
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (3)) < 1e-8)(langs(1)), "Når y endres, må du endre både y og dy."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (12)) < 1e-8)(langs(-2)), "Når y endres, må du endre både y og dy."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (0)) < 1e-8)(langs(0)), "Når y endres, må du endre både y og dy."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (0.75)) < 1e-8)(langs(0.5)), "Når y endres, må du endre både y og dy."

## RIGHT ##
def langs(t):
    x, y = t, t**2
    dx, dy = 1, 2*t
    return y*dx + x*dy

## WRONG ##
def langs(t):
    x, y = t, t
    dx, dy = 1, 1
    return y*dx + x*dy
```

#### 5. Deriver én gang til

Funksjonen returnerer $f_x$ for $f(x,y)=x^3+xy$. Endre den slik at den gir $f_{xx}$.

```{py-exercise}
#| label: felles-2-derivert
#| caption: Deriver én gang til
#| task: Endre funksjonen derivert(x, y). Funksjonen returnerer f_x for f(x,y)=x^3+xy. Endre den slik at den gir f_{xx}.
#| show-test-hints: true
def derivert(x, y):
    return 3*x**2 + y

## TESTS ##
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (6)) < 1e-8)(derivert(1, 3)), "Deriver uttrykket i startkoden én gang til med hensyn på x."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (0)) < 1e-8)(derivert(0, 2)), "Deriver uttrykket i startkoden én gang til med hensyn på x."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (-12)) < 1e-8)(derivert(-2, 4)), "Deriver uttrykket i startkoden én gang til med hensyn på x."
assert (lambda resultat: not isinstance(resultat, bool) and abs(resultat - (3)) < 1e-8)(derivert(0.5, 0)), "Deriver uttrykket i startkoden én gang til med hensyn på x."

## RIGHT ##
def derivert(x, y):
    return 6*x

## WRONG ##
def derivert(x, y):
    return 3*x**2 + y
```
