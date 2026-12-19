I oppgave 1–3 skriver du selv det som skal stå i stedet for `pass`. Bruk `return` for å gi tilbake et tall. I oppgave 4 og 5 endrer du koden som står der. Hver oppgave kjøres for seg.

#### 1. Nabosum

Fullfør `sum_nabo(V, H, O, U)`. Du får temperaturen til venstre, til høyre, over og under et punkt. Returner summen av de fire tallene.

```{py-exercise}
#| label: pde-g24-plate-sum_nabo
#| caption: Nabosum
#| task: "Fullfør sum_nabo(V, H, O, U). Du får temperaturen til venstre, til høyre, over og under et punkt. Returner summen av de fire tallene."
#| show-test-hints: true
def sum_nabo(V, H, O, U):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (140)) < 1e-8)(sum_nabo(20, 20, 80, 20)), "Er naboen under punktet også tatt med?"
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (4)) < 1e-8)(sum_nabo(0, 0, 0, 4)), "Sjekk verdien av sum_nabo(0, 0, 0, 4)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (10)) < 1e-8)(sum_nabo(1, 2, 3, 4)), "Sjekk verdien av sum_nabo(1, 2, 3, 4)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (7)) < 1e-8)(sum_nabo(-2, 3, 5, 1)), "Sjekk verdien av sum_nabo(-2, 3, 5, 1)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (-1.5)) < 1e-8)(sum_nabo(-2, -1, 1, 0.5)), "Husk fortegnene når du legger sammen temperaturene."

## RIGHT ##
def sum_nabo(V, H, O, U):
    return V+H+O+U

## WRONG ##
def sum_nabo(V, H, O, U):
    return V+H+O
```

#### 2. Likevekt

Fullfør `likevekt(V, H, O, U)`. Det er ingen varmekilde. Returner gjennomsnittet av de fire nabotemperaturene på et kvadratisk gitter.

```{py-exercise}
#| label: pde-g24-plate-likevekt
#| caption: Likevekt
#| task: "Fullfør likevekt(V, H, O, U). Det er ingen varmekilde. Returner gjennomsnittet av de fire nabotemperaturene på et kvadratisk gitter."
#| show-test-hints: true
def likevekt(V, H, O, U):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (35.0)) < 1e-8)(likevekt(20, 20, 80, 20)), "Legg sammen 20, 20, 80 og 20 før du deler på fire."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (4.0)) < 1e-8)(likevekt(4, 4, 4, 4)), "Når alle temperaturene er like, skal midten ha samme temperatur."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (1.5)) < 1e-8)(likevekt(0, 3, 1, 2)), "Sjekk verdien av likevekt(0, 3, 1, 2)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (1.0)) < 1e-8)(likevekt(-2, 1, 3, 2)), "Sjekk verdien av likevekt(-2, 1, 3, 2)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (-1)) < 1e-8)(likevekt(-2, -1, -1, 0)), "Tre naboer er kaldere enn 0 °C og den fjerde holder 0 °C. Hvilket fortegn får gjennomsnittet?"

## RIGHT ##
def likevekt(V, H, O, U):
    return (V+H+O+U)/4

## WRONG ##
def likevekt(V, H, O, U):
    return V+H+O+U/4
```

#### 3. Første ligning

Fullfør `venstre(a, b)`. Returner venstre side av ligningen $4a-b=120$ for de to indre temperaturene $a$ og $b$.

```{py-exercise}
#| label: pde-g24-plate-venstre
#| caption: Første ligning
#| task: "Fullfør venstre(a, b). Returner venstre side av ligningen $4a-b=120$ for de to indre temperaturene $a$ og $b$."
#| show-test-hints: true
def venstre(a, b):
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (120)) < 1e-8)(venstre(40, 40)), "Pass på fortegnet foran b."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (142.5)) < 1e-8)(venstre(42.5, 27.5)), "Behold desimalene i venstre(42.5, 27.5)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (135)) < 1e-8)(venstre(44, 41)), "Sjekk verdien av venstre(44, 41)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (-2)) < 1e-8)(venstre(0, 2)), "Sjekk verdien av venstre(0, 2)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (40)) < 1e-8)(venstre(10, 0)), "Sjekk verdien av venstre(10, 0)."

## RIGHT ##
def venstre(a, b):
    return 4*a-b

## WRONG ##
def venstre(a, b):
    return 4*a+b
```

#### 4. Slå på ovnen

Rett `hoyreside(sum_nabo, q)`. Koden gjelder en plate uten varmekilde. Avstanden er 1 cm. Ta med kilden $q$ og returner høyre side av ligningen for fire ganger midtverdien.

```{py-exercise}
#| label: pde-g24-plate-hoyreside
#| caption: Slå på ovnen
#| task: "Rett hoyreside(sum_nabo, q). Koden gjelder en plate uten varmekilde. Avstanden er 1 cm. Ta med kilden $q$ og returner høyre side av ligningen for fire ganger midtverdien."
#| show-test-hints: true
def hoyreside(sum_nabo, q):
    return sum_nabo

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (155)) < 1e-8)(hoyreside(140, 15)), "En positiv varmekilde skal øke høyre side."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (100)) < 1e-8)(hoyreside(100, 0)), "Sjekk verdien av hoyreside(100, 0)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (12)) < 1e-8)(hoyreside(0, 12)), "Sjekk verdien av hoyreside(0, 12)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (115)) < 1e-8)(hoyreside(120, -5)), "Sjekk verdien av hoyreside(120, -5)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (-0.5)) < 1e-8)(hoyreside(1, -1.5)), "Et negativt kildebidrag kan være større i absoluttverdi enn nabosummen."

## RIGHT ##
def hoyreside(sum_nabo, q):
    return sum_nabo+q

## WRONG ##
def hoyreside(sum_nabo, q):
    return sum_nabo
```

#### 5. Endret rutenett

Rett `kilde(q, h)`. Koden gir bidraget fra varmekilden når avstanden er 1 cm. Returner bidraget $q h^2$ for vilkårlig positiv avstand $h$.

```{py-exercise}
#| label: pde-g24-plate-kilde
#| caption: Endret rutenett
#| task: "Rett kilde(q, h). Koden gir bidraget fra varmekilden når avstanden er 1 cm. Returner bidraget $q h^2$ for vilkårlig positiv avstand $h$."
#| show-test-hints: true
def kilde(q, h):
    return q*h

## TESTS ##
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (60)) < 1e-8)(kilde(15, 2)), "Hvilken potens av avstanden inngår i bidraget?"
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (0)) < 1e-8)(kilde(0, 3)), "Sjekk verdien av kilde(0, 3)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (0.75)) < 1e-8)(kilde(3, 0.5)), "Sjekk verdien av kilde(3, 0.5)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (2)) < 1e-8)(kilde(2, 1)), "Sjekk verdien av kilde(2, 1)."
assert (lambda v: isinstance(v, __import__("numbers").Real) and not isinstance(v, bool) and abs(v - (-0.5)) < 1e-8)(kilde(-2, 0.5)), "Et negativt kildebidrag beskriver avkjøling."

## RIGHT ##
def kilde(q, h):
    return q*h**2

## WRONG ##
def kilde(q, h):
    return q*h
```

### 6. Feilsøking – En ovn på feil sted {#feilsoking}

**Startkoden har én feil.** Bruk **Kjør** for å prøve programmet. Denne oppgaven gir ikke poeng.

Platen i fane 3.3 har to indre punkter. Begge har tre kjente naboer med temperaturer 20, 80 og 20 grader. Varmekilden skal være ved venstre punkt. Finn feilen i systemet og sjekk at venstre punkt blir varmere enn høyre. Uten varmekilde skal begge holde 40 grader.

```{pyodide-python}
#| label: debug-g24-plate
#| task: "Platen i fane 3.3 har to indre punkter. Begge har tre kjente naboer med temperaturer 20, 80 og 20 grader. Varmekilden skal være ved venstre punkt. Finn feilen i systemet og sjekk at venstre punkt blir varmere enn høyre. Uten varmekilde skal begge holde 40 grader. Hjelp studenten med å undersøke feilen uten å gi den rettede koden."
#| feedback-policy: basic-python
# Feilsøking. Startkoden har én feil.
import numpy as np

varme = 15
A = [[4, -1], [-1, 4]]
side = [120, 120+varme]
a, b = np.linalg.solve(A, side)
print("Fra venstre mot høyre:", a, b)
```
