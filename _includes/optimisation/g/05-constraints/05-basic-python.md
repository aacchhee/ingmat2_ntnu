I oppgave 1–3 skriver du selv det som skal stå i stedet for `pass`. Bruk `return` for å gi tilbake et tall. I oppgave 4 og 5 endrer du koden som står der. Hver oppgave kjøres for seg. I [oppgave 6](#feilsoking) skal du finne og rette en feil i et program.

#### 1. Et punkt på veien

Fullfør `vei(x)`. Punktet $(x,y)$ ligger på veien $x+y=2$. Returner den tilhørende verdien av $y$.

```{py-exercise}
#| label: opti-g-constraints-vei-oppgave
#| caption: Et punkt på veien
#| task: "Fullfør vei(x). Punktet $(x,y)$ ligger på veien $x+y=2$. Returner den tilhørende verdien av $y$."
#| show-test-hints: true
def vei(x):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (2)) < 1e-8)(vei(0)), "Sjekk at summen av koordinatene er 2."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (1)) < 1e-8)(vei(1)), "Sjekk verdien av vei(1)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (4)) < 1e-8)(vei(-2)), "Sjekk verdien av vei(-2)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (-0.5)) < 1e-8)(vei(2.5)), "Sjekk verdien av vei(2.5)."

## RIGHT ##
def vei(x):
    return 2-x

## WRONG ##
def vei(x):
    return x-2
```

#### 2. Kvadrert avstand

Fullfør `avstand2(x, y)`. Returner kvadratet av avstanden fra punktet $(x,y)$ til origo.

```{py-exercise}
#| label: opti-g-constraints-avstand2
#| caption: Kvadrert avstand
#| task: "Fullfør avstand2(x, y). Returner kvadratet av avstanden fra punktet $(x,y)$ til origo."
#| show-test-hints: true
def avstand2(x, y):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (25)) < 1e-8)(avstand2(3, 4)), "Punktet (3, 4) ligger 5 enheter fra origo. Her blir du spurt om kvadratet."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (0)) < 1e-8)(avstand2(0, 0)), "Sjekk verdien av avstand2(0, 0)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (8)) < 1e-8)(avstand2(-2, 2)), "Sjekk verdien av avstand2(-2, 2)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (2.25)) < 1e-8)(avstand2(1.5, 0)), "Sjekk verdien av avstand2(1.5, 0)."

## RIGHT ##
def avstand2(x, y):
    return x**2+y**2

## WRONG ##
def avstand2(x, y):
    return (x+y)**2
```

#### 3. Kravet på sirkelen

Fullfør `krav(x, y)`. For enhetssirkelen er kravet $g(x,y)=0$ med $g(x,y)=x^2+y^2-1$. Returner verdien av $g$ i punktet $(x,y)$.

```{py-exercise}
#| label: opti-g-constraints-krav
#| caption: Kravet på sirkelen
#| task: "Fullfør krav(x, y). For enhetssirkelen er kravet $g(x,y)=0$ med $g(x,y)=x^2+y^2-1$. Returner verdien av $g$ i punktet $(x,y)$."
#| show-test-hints: true
def krav(x, y):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (0)) < 1e-8)(krav(1, 0)), "Hva skal du få for et punkt som ligger akkurat på sirkelen?"
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (-1)) < 1e-8)(krav(0, 0)), "Sjekk verdien av krav(0, 0)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (12)) < 1e-8)(krav(-2, 3)), "Sjekk verdien av krav(-2, 3)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (0.0)) < 1e-8)(krav(0.6, 0.8)), "Sjekk verdien av krav(0.6, 0.8)."

## RIGHT ##
def krav(x, y):
    return x**2+y**2-1

## WRONG ##
def krav(x, y):
    return x**2+y**2
```

#### 4. Ny plassering av hytta

Rett `hytte(x, y)`. Koden gir kvadrert avstand fra $(x,y)$ til origo. Flytt hytta til $(1,2)$ og returner kvadrert avstand fra punktet til hytta.

```{py-exercise}
#| label: opti-g-constraints-hytte
#| caption: Ny plassering av hytta
#| task: "Rett hytte(x, y). Koden gir kvadrert avstand fra $(x,y)$ til origo. Flytt hytta til $(1,2)$ og returner kvadrert avstand fra punktet til hytta."
#| show-test-hints: true
def hytte(x, y):
    return x**2+y**2

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (0)) < 1e-8)(hytte(1, 2)), "Hvilket punkt har nå avstand null til hytta?"
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (5)) < 1e-8)(hytte(0, 0)), "Sjekk verdien av hytte(0, 0)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (5)) < 1e-8)(hytte(-1, 3)), "Sjekk verdien av hytte(-1, 3)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (3.25)) < 1e-8)(hytte(2.5, 1)), "Sjekk verdien av hytte(2.5, 1)."

## RIGHT ##
def hytte(x, y):
    return (x-1)**2+(y-2)**2

## WRONG ##
def hytte(x, y):
    return x**2+y**2
```

#### 5. Et aktivt krav

Rett `slakk(x, y)`. For kravet $x^2+y^2$ mindre enn eller lik 1 skal du returnere 1 minus kvadrert radius. Koden har motsatt fortegn.

```{py-exercise}
#| label: opti-g-constraints-slakk
#| caption: Et aktivt krav
#| task: "Rett slakk(x, y). For kravet $x^2+y^2$ mindre enn eller lik 1 skal du returnere 1 minus kvadrert radius. Koden har motsatt fortegn."
#| show-test-hints: true
def slakk(x, y):
    return x**2+y**2-1

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (1)) < 1e-8)(slakk(0, 0)), "I sentrum skal hele differansen opp til grensen være igjen."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (0)) < 1e-8)(slakk(1, 0)), "Sjekk verdien av slakk(1, 0)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (-3)) < 1e-8)(slakk(0, 2)), "Sjekk verdien av slakk(0, 2)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (0.5)) < 1e-8)(slakk(-0.5, 0.5)), "Sjekk verdien av slakk(-0.5, 0.5)."

## RIGHT ##
def slakk(x, y):
    return 1-x**2-y**2

## WRONG ##
def slakk(x, y):
    return x**2+y**2-1
```

### 6. Feilsøking – En vei uten nærmeste punkt {#feilsoking}

**Startkoden har én feil.** Bruk **Kjør** for å prøve programmet. Denne oppgaven gir ikke poeng.

Hytta ligger i origo og veien er $x+y=c$ med $c=2$, som i fane 5.1. Programmet går langs veien fra $(0,2)$ mot $(3,-1)$. I hvert punkt regner programmet ut hvor raskt kvadratet av avstanden til hytta endrer seg langs veien. Denne raten er skalarproduktet av gradienten $(2x,2y)^T$ og en tangentvektor $(v_x,v_y)^T$ til veien. Før det nærmeste punktet $(1,1)$ skal raten være negativ. I punktet skal den være null, og etterpå skal den være positiv. Programmet viser samme rate i alle punktene. Finn ut hvorfor, og rett programmet. Kjør også med $c=4$. Da skal raten være null i $(2,2)$.

```{pyodide-python}
#| label: debug-opti-g-constraints
#| task: "Hytta ligger i origo og veien er $x+y=c$ med $c=2$, som i fane 5.1. Programmet går langs veien fra $(0,2)$ mot $(3,-1)$. I hvert punkt regner programmet ut hvor raskt kvadratet av avstanden til hytta endrer seg langs veien. Denne raten er skalarproduktet av gradienten $(2x,2y)^T$ og en tangentvektor $(v_x,v_y)^T$ til veien. Før det nærmeste punktet $(1,1)$ skal raten være negativ. I punktet skal den være null, og etterpå skal den være positiv. Programmet viser samme rate i alle punktene. Finn ut hvorfor, og rett programmet. Kjør også med $c=4$. Da skal raten være null i $(2,2)$. Hjelp studenten med å undersøke feilen uten å gi den rettede koden."
#| feedback-policy: basic-python
# Feilsøking. Startkoden har én feil.
c = 2
vx, vy = 1, 1
for x in [0, 1, 2, 3]:
    y = c - x
    fx, fy = 2*x, 2*y
    rate = fx*vx + fy*vy
    print("Punkt", x, y, "  Endringsrate", rate)
```
