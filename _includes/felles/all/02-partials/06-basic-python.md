### Deriverte og gradient

**Bruk vanlig Python uten SymPy.** Finn først uttrykket du trenger. Skriv så beregningen i Python. Hver oppgave er uavhengig av de andre. **Sjekk** tester svaret ditt med flere verdier. Bruk `return` for å gi svaret tilbake.

**Oppgave 1–3 · Fyll ut funksjonen**

Behold linjen som begynner med `def`. Bytt ut `pass` med din egen kode. Behold innrykket på fire mellomrom.

#### 1. Partiell derivert

La $f(x,y)=x^2+3xy$. Finn den deriverte med hensyn på $x$ mens du holder $y$ fast. Fullfør `fx(x, y)` slik at den returnerer verdien av denne deriverte i punktet $(x,y)$.

```{py-exercise}
#| label: felles-2-fx
#| caption: Partiell derivert
#| task: Bruk vanlig Python uten SymPy. La f(x,y)=x^2+3xy. Finn den deriverte med hensyn på x mens du holder y fast. Fullfør fx(x, y) slik at den returnerer verdien av denne deriverte i punktet (x,y).
#| show-test-hints: true
def fx(x, y):
    pass

## TESTS ##
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (8)) < 1e-8)(fx(1, 2)), "Hold y konstant når du deriverer med hensyn på x."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (-4)) < 1e-8)(fx(-2, 0)), "Sjekk verdien av fx(-2, 0)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (-3)) < 1e-8)(fx(0, -1)), "Sjekk verdien av fx(0, -1)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (4)) < 1e-8)(fx(0.5, 1)), "Sjekk verdien av fx(0.5, 1)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (0.5)) < 1e-8)(fx(.25,0)), "fx(.25,0) skal gi 0.5."

## RIGHT ##
def fx(x, y):
    return 2*x + 3*y

## WRONG ##
def fx(x, y):
    return 2*x + 3*x
```

#### 2. Gradienten i et punkt

La $f(x,y)=x^2+2y^2$. Fullfør `gradient(x, y)`. Returner gradienten i punktet $(x,y)$ som et par. Ta den deriverte med hensyn på $x$ først og den med hensyn på $y$ som nummer to.

```{py-exercise}
#| label: felles-2-gradient
#| caption: Gradienten i et punkt
#| task: Bruk vanlig Python uten SymPy. La f(x,y)=x^2+2y^2. Fullfør gradient(x, y). Returner gradienten i punktet (x,y) som et par. Ta den deriverte med hensyn på x først og den med hensyn på y som nummer to.
#| show-test-hints: true
def gradient(x, y):
    pass

## TESTS ##
assert (lambda resultat: (isinstance(resultat, (tuple, list)) or getattr(resultat, "shape", None) == (2,)) and len(resultat) == 2 and all(isinstance(x, __import__("numbers").Real) and not isinstance(x, bool) and abs(x-y) < 1e-8 for x, y in zip(resultat, (2, 8))))(gradient(1, 2)), "Husk faktoren foran y i andre potens."
assert (lambda resultat: (isinstance(resultat, (tuple, list)) or getattr(resultat, "shape", None) == (2,)) and len(resultat) == 2 and all(isinstance(x, __import__("numbers").Real) and not isinstance(x, bool) and abs(x-y) < 1e-8 for x, y in zip(resultat, (-4, 0))))(gradient(-2, 0)), "På x-aksen er den andre komponenten null. Sjekk den første ved x = −2."
assert (lambda resultat: (isinstance(resultat, (tuple, list)) or getattr(resultat, "shape", None) == (2,)) and len(resultat) == 2 and all(isinstance(x, __import__("numbers").Real) and not isinstance(x, bool) and abs(x-y) < 1e-8 for x, y in zip(resultat, (0, -4))))(gradient(0, -1)), "På y-aksen er den første komponenten null. Sjekk den andre ved y = −1."
assert (lambda resultat: (isinstance(resultat, (tuple, list)) or getattr(resultat, "shape", None) == (2,)) and len(resultat) == 2 and all(isinstance(x, __import__("numbers").Real) and not isinstance(x, bool) and abs(x-y) < 1e-8 for x, y in zip(resultat, (0.5, 0.5))))(gradient(0.25, 0.125)), "gradient(0.25, 0.125) skal gi (0.5, 0.5)."

## RIGHT ##
def gradient(x, y):
    return (2*x, 4*y)

## WRONG ##
def gradient(x, y):
    return (2*x, 2*y)
```

#### 3. Stigning i en retning

I et punkt kjenner du gradienten `(gx, gy)`. Retningen du skal gå i, er gitt ved vektoren `(nx, ny)` med lengde 1. Fullfør `stigning(gx, gy, nx, ny)`. Returner stigningen i denne retningen, altså skalarproduktet av de to vektorene.

```{py-exercise}
#| label: felles-2-stigning
#| caption: Stigning i en retning
#| task: Bruk vanlig Python uten SymPy. I et punkt kjenner du gradienten (gx, gy). Retningen du skal gå i, er gitt ved vektoren (nx, ny) med lengde 1. Fullfør stigning(gx, gy, nx, ny). Returner stigningen i denne retningen, altså skalarproduktet av de to vektorene.
#| show-test-hints: true
def stigning(gx, gy, nx, ny):
    pass

## TESTS ##
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (2)) < 1e-8)(stigning(2, 5, 1, 0)), "Gang sammen komponenter langs samme akse."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (-5)) < 1e-8)(stigning(2, 5, 0, -1)), "Sjekk verdien av stigning(2, 5, 0, -1)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (5)) < 1e-8)(stigning(3, 4, 0.6, 0.8)), "Sjekk verdien av stigning(3, 4, 0.6, 0.8)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (2)) < 1e-8)(stigning(-2, 1, -1, 0)), "Sjekk verdien av stigning(-2, 1, -1, 0)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (0.5)) < 1e-8)(stigning(.5,0,1,0)), "stigning(.5,0,1,0) skal gi 0.5."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (2)) < 1e-8)(stigning(2, 1, 0.6, 0.8)), "stigning(2, 1, 0.6, 0.8) skal gi 2."

## RIGHT ##
def stigning(gx, gy, nx, ny):
    return gx*nx + gy*ny

## WRONG ##
def stigning(gx, gy, nx, ny):
    return gx*ny + gy*nx
```

**Oppgave 4–5 · Endre startkoden**

#### 4. Den deriverte langs en ny kurve

Vi følger en kurve på flaten $z=xy$. Startkoden bruker $x=t$ og $y=t$. Endre `langs(t)` til å bruke $x=t$ og $y=t^2$. Husk å endre både $y$ og den deriverte av $y$ med hensyn på $t$. Returner den deriverte av $z$ med hensyn på $t$. I koden er `dx` og `dy` de deriverte av $x$ og $y$ med hensyn på $t$. Du kan også sette inn uttrykkene for $x$ og $y$ først og så derivere med hensyn på $t$.

```{py-exercise}
#| label: felles-2-langs
#| caption: Den deriverte langs en ny kurve
#| task: Bruk vanlig Python uten SymPy. Vi følger en kurve på flaten z=xy. Startkoden bruker x=t og y=t. Endre langs(t) til å bruke x=t og y=t^2. Husk å endre både y og den deriverte av y med hensyn på t. Returner den deriverte av z med hensyn på t. I koden er dx og dy de deriverte av x og y med hensyn på t. Du kan også sette inn uttrykkene for x og y først og så derivere med hensyn på t.
#| show-test-hints: true
def langs(t):
    x = t
    y = t
    dx = 1
    dy = 1
    return y*dx + x*dy

## TESTS ##
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (3)) < 1e-8)(langs(1)), "Når y endres, må du endre både y og dy."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (12)) < 1e-8)(langs(-2)), "Sjekk verdien av langs(-2)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (0)) < 1e-8)(langs(0)), "Sjekk verdien av langs(0)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (0.75)) < 1e-8)(langs(0.5)), "Sjekk verdien av langs(0.5)."

## RIGHT ##
def langs(t):
    x = t
    y = t**2
    dx = 1
    dy = 2*t
    return y*dx + x*dy

## WRONG ##
def langs(t):
    x = t
    y = t**2
    dx = 1
    dy = 1
    return y*dx + x*dy
```

#### 5. Deriver én gang til

For $f(x,y)=x^3+xy$ gir startkoden den førstederiverte med hensyn på $x$. Endre `derivert(x, y)` slik at den returnerer den andrederiverte med hensyn på $x$ i punktet $(x,y)$. Hold $y$ fast begge gangene du deriverer. Behold begge argumentene selv om ett av dem faller bort når du deriverer.

```{py-exercise}
#| label: felles-2-derivert
#| caption: Deriver én gang til
#| task: Bruk vanlig Python uten SymPy. For f(x,y)=x^3+xy gir startkoden den førstederiverte med hensyn på x. Endre derivert(x, y) slik at den returnerer den andrederiverte med hensyn på x i punktet (x,y). Hold y fast begge gangene du deriverer. Behold begge argumentene selv om ett av dem faller bort når du deriverer.
#| show-test-hints: true
def derivert(x, y):
    return 3*x**2 + y

## TESTS ##
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (6)) < 1e-8)(derivert(1, 3)), "Deriver uttrykket i startkoden én gang til med hensyn på x."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (0)) < 1e-8)(derivert(0, 2)), "Sjekk verdien av derivert(0, 2)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (-12)) < 1e-8)(derivert(-2, 4)), "Sjekk verdien av derivert(-2, 4)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (3)) < 1e-8)(derivert(0.5, 0)), "Sjekk verdien av derivert(0.5, 0)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (1.5)) < 1e-8)(derivert(.25,0)), "derivert(.25,0) skal gi 1.5."

## RIGHT ##
def derivert(x, y):
    return 6*x

## WRONG ##
def derivert(x, y):
    return 3*x**2 + y
```
