I oppgave 1–3 erstatter du `pass` med egen kode. Bruk `return` for å gi tilbake svaret. I oppgave 4 og 5 endrer du startkoden. Hver oppgave kjøres for seg. I [oppgave 6](#feilsoking) skal du finne og rette en feil i et program.

#### 1. Inntekt fra glass

Fullfør `inntekt(x, y)`. Returner inntekten i kroner fra $x$ kasser ølglass til 25 kr per kasse og $y$ kasser champagneglass til 20 kr per kasse.

```{py-exercise}
#| label: opti-g-linear-inntekt
#| caption: Inntekt fra glass
#| task: "Fullfør inntekt(x, y). Returner inntekten i kroner fra x kasser ølglass til 25 kr per kasse og y kasser champagneglass til 20 kr per kasse."
#| show-test-hints: true
def inntekt(x, y):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (25)) < 1e-8)(inntekt(1, 0)), "Den første kassetypen gir 25 kr per kasse."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (40)) < 1e-8)(inntekt(0, 2)), "Ta med inntekten fra begge kassene med champagneglass."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (2625)) < 1e-8)(inntekt(45, 75)), "Legg sammen inntektene fra de to typene."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (32.5)) < 1e-8)(inntekt(0.5, 1)), "Også deler av en kasse gir inntekt."

## RIGHT ##
def inntekt(x, y):
    return 25*x + 20*y

## WRONG ##
def inntekt(x, y):
    return 20*x + 25*y
```

#### 2. Plast igjen

Fullfør `plast_igjen(x, y, lager)`. En kasse ølglass krever 20 kg og en kasse champagneglass 12 kg. Returner antall kg igjen av `lager` etter $x$ og $y$ kasser. Bruk et negativt tall hvis det mangler plast.

```{py-exercise}
#| label: opti-g-linear-plast
#| caption: Plast igjen
#| task: "Fullfør plast_igjen(x, y, lager). En kasse ølglass krever 20 kg og en kasse champagneglass 12 kg. Returner antall kg igjen av lager etter x og y kasser. Bruk et negativt tall hvis det mangler plast."
#| show-test-hints: true
def plast_igjen(x, y, lager):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (30)) < 1e-8)(plast_igjen(0, 0, 30)), "Uten produksjon har du hele lageret igjen."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (5.5)) < 1e-8)(plast_igjen(1, 1, 37.5)), "Ikke rund av materialmengden som er igjen."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (6)) < 1e-8)(plast_igjen(1, 2, 50)), "Trekk fra plasten til begge typer glass."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (0)) < 1e-8)(plast_igjen(45, 75, 1800)), "Planen med 45 og 75 kasser bruker opp plasten."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (-120)) < 1e-8)(plast_igjen(60, 60, 1800)), "Når du bruker for mye, skal slakken være negativ."

## RIGHT ##
def plast_igjen(x, y, lager):
    return lager - 20*x - 12*y

## WRONG ##
def plast_igjen(x, y, lager):
    return lager - 20*x + 12*y
```

#### 3. Er planen tillatt?

Fullfør `tillatt(x, y)`. Returner `True` hvis begge mengdene er minst null, summen er høyst 120 og $20x+12y\le 1800$. Returner ellers `False`. Du kan koble krav med `and`.

```{py-exercise}
#| label: opti-g-linear-tillatt
#| caption: Er planen tillatt?
#| task: "Fullfør tillatt(x, y). Returner True hvis x og y er minst null, summen er høyst 120 og 20*x + 12*y er høyst 1800. Returner ellers False. Du kan koble krav med and."
#| show-test-hints: true
def tillatt(x, y):
    pass

## TESTS ##
assert (lambda v: (isinstance(v, bool) or (getattr(v, "ndim", None) == 0 and getattr(v.dtype, "kind", None) == "b" and not hasattr(v, "__len__"))) and bool(v) is True)(tillatt(45, 75)), "Det er lov å bruke akkurat hele kapasiteten."
assert (lambda v: (isinstance(v, bool) or (getattr(v, "ndim", None) == 0 and getattr(v.dtype, "kind", None) == "b" and not hasattr(v, "__len__"))) and bool(v) is False)(tillatt(60, 60)), "Undersøk også plastforbruket."
assert (lambda v: (isinstance(v, bool) or (getattr(v, "ndim", None) == 0 and getattr(v.dtype, "kind", None) == "b" and not hasattr(v, "__len__"))) and bool(v) is False)(tillatt(0, 121)), "Det er plass til høyst 120 kasser."
assert (lambda v: (isinstance(v, bool) or (getattr(v, "ndim", None) == 0 and getattr(v.dtype, "kind", None) == "b" and not hasattr(v, "__len__"))) and bool(v) is False)(tillatt(-1, 5)), "Sjekk nedre grense for x."
assert (lambda v: (isinstance(v, bool) or (getattr(v, "ndim", None) == 0 and getattr(v.dtype, "kind", None) == "b" and not hasattr(v, "__len__"))) and bool(v) is False)(tillatt(2, -1)), "Sjekk nedre grense for y."
assert (lambda v: (isinstance(v, bool) or (getattr(v, "ndim", None) == 0 and getattr(v.dtype, "kind", None) == "b" and not hasattr(v, "__len__"))) and bool(v) is True)(tillatt(0, 0)), "Det er lov å la produksjonen stå."
assert (lambda v: (isinstance(v, bool) or (getattr(v, "ndim", None) == 0 and getattr(v.dtype, "kind", None) == "b" and not hasattr(v, "__len__"))) and bool(v) is True)(tillatt(1, 1)), "En plan kan bruke mindre enn begge de tilgjengelige ressursene."
assert (lambda v: (isinstance(v, bool) or (getattr(v, "ndim", None) == 0 and getattr(v.dtype, "kind", None) == "b" and not hasattr(v, "__len__"))) and bool(v) is False)(tillatt(45.5, 74.5)), "Sjekk plastforbruket også når kassene er delvis fylt."

## RIGHT ##
def tillatt(x, y):
    return x >= 0 and y >= 0 and x + y <= 120 and 20*x + 12*y <= 1800

## WRONG ##
def tillatt(x, y):
    return x >= 0 and y >= 0 and x + y <= 120
```

#### 4. Fra maksimum til minimum

Vi vil maksimere $ax+by$. Startkoden gir paret `(a, b)`. Endre `maal(a, b)` så den returnerer koeffisientene som `linprog` trenger for å minimere det motsatte uttrykket. Gi dem i rekkefølgen $x,y$, som en liste eller en tuppel.

```{py-exercise}
#| label: opti-g-linear-maal
#| caption: Fra maksimum til minimum
#| task: "Vi vil maksimere a*x + b*y. Startkoden gir paret (a, b). Endre maal(a, b) så den returnerer koeffisientene som linprog trenger for å minimere det motsatte uttrykket. Gi dem i rekkefølgen x, y, som en liste eller en tuppel."
#| show-test-hints: true
def maal(a, b):
    return (a, b)

## TESTS ##
assert (lambda p: (isinstance(p, (list, tuple)) or getattr(p, "ndim", None) == 1) and len(p) == 2 and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) for v in p) and tuple(p) == (-25, -20))(maal(25, 20)), "Begge leddene skal skifte fortegn."
assert (lambda p: (isinstance(p, (list, tuple)) or getattr(p, "ndim", None) == 1) and len(p) == 2 and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) for v in p) and tuple(p) == (1, 3))(maal(-1, -3)), "Hva skjer når du tar minus foran et negativt tall?"
assert (lambda p: (isinstance(p, (list, tuple)) or getattr(p, "ndim", None) == 1) and len(p) == 2 and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) for v in p) and tuple(p) == (-2, 4))(maal(2, -4)), "Behold rekkefølgen x, y."
assert (lambda p: (isinstance(p, (list, tuple)) or getattr(p, "ndim", None) == 1) and len(p) == 2 and all(isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) for v in p) and tuple(p) == (0, -5))(maal(0, 5)), "En koeffisient på null forblir null."

## RIGHT ##
def maal(a, b):
    return (-a, -b)

## WRONG ##
def maal(a, b):
    return (-a, b)
```

#### 5. To grenser for samme produkt

Fabrikken har 120 plasser og 1800 kg plast. Startkoden gir antall ledige plasser etter $x$ kasser ølglass. Endre `flest(x)` så den returnerer størst mulig antall kasser champagneglass. Husk at hver kasse ølglass bruker 20 kg plast og hver kasse champagneglass 12 kg. Anta $0\le x\le 90$. Deler av kasser er tillatt. Bruk gjerne `min`.

```{py-exercise}
#| label: opti-g-linear-flest
#| caption: To grenser for samme produkt
#| task: "Fabrikken har 120 plasser og 1800 kg plast. Endre flest(x) fra å gi ledige plasser til å gi størst mulig antall kasser champagneglass etter x kasser ølglass. Hver kasse ølglass bruker 20 kg og hver kasse champagneglass 12 kg. Anta 0 <= x <= 90. Deler av kasser er tillatt. Bruk gjerne min."
#| show-test-hints: true
def flest(x):
    return 120 - x

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (120)) < 1e-8)(flest(0)), "Når det er nok plast, setter plassen grensen."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (75)) < 1e-8)(flest(45)), "Her møtes de to grensene."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (200/12)) < 1e-8)(flest(80)), "Ved 80 kasser ølglass er det 200 kg plast igjen. Deler av kasser er tillatt."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (0)) < 1e-8)(flest(90)), "Ved 90 kasser ølglass er all plasten brukt opp."

## RIGHT ##
def flest(x):
    return min(120 - x, (1800 - 20*x)/12)

## WRONG ##
def flest(x):
    return 120 - x
```

### 6. Feilsøking – En plan som bruker for mye plast {#feilsoking}

**Startkoden har én feil.** Bruk **Kjør** for å prøve programmet. Denne oppgaven gir ikke poeng.

Programmet skal løse modellen for glassfabrikken fra fane 6.1 med `linprog`. Den beste planen er 45 kasser ølglass og 75 kasser champagneglass. Den gir 2625 kr og bruker opp både plassene og plasten. Programmet foreslår en plan med høyere inntekt, men den siste linjen i utskriften viser at det mangler plast. Finn ut hvorfor løseren godtar denne planen. Kjør også med 1808 kg plast. Da skal inntekten øke med 5 kr.

```{pyodide-python}
#| label: debug-opti-g-linear
#| task: "Programmet skal løse modellen for glassfabrikken fra fane 6.1 med linprog. Den beste planen er 45 kasser ølglass og 75 kasser champagneglass. Den gir 2625 kr og bruker opp både plassene og plasten. Programmet foreslår en plan med høyere inntekt, men den siste linjen i utskriften viser at det mangler plast. Finn ut hvorfor løseren godtar denne planen. Kjør også med 1808 kg plast. Da skal inntekten øke med 5 kr. Hjelp studenten med å undersøke feilen uten å gi den rettede koden."
#| feedback-policy: basic-python
# Feilsøking. Startkoden har én feil.
from scipy.optimize import linprog

plast_kg = 1800
losning = linprog([-25, -20],
                  A_ub=[[1, 20], [1, 12]],
                  b_ub=[120, plast_kg],
                  bounds=(0, None), method="highs-ipm")

if losning.success:
    x, y = losning.x
    print("Kasser med ølglass og champagneglass", round(x), round(y))
    print("Største inntekt i kr", round(-losning.fun))
    print("Ledige plasser", round(120 - (x + y)))
    print("Plast igjen i kg", round(plast_kg - (20*x + 12*y)))
else:
    print(losning.message)
```
