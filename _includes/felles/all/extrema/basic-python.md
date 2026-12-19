### Kritiske punkt og optimering

**Bruk vanlig Python uten SymPy.** Finn først uttrykket du trenger. Skriv så beregningen i Python. Hver oppgave er uavhengig av de andre. **Sjekk** tester svaret ditt med flere verdier. Bruk `return` for å gi svaret tilbake.

**Oppgave 1–3 · Fyll ut funksjonen**

Behold linjen som begynner med `def`. Bytt ut `pass` med din egen kode. Behold innrykket på fire mellomrom.

#### 1. Finn minimumspunktet

Hvor er $f(x,y)=(x-a)^2+(y+b)^2$ minst? Fullfør `bunn(a, b)`. Returner koordinatene $(x,y)$ til minimumspunktet som et par. Du skal finne punktet der funksjonen er minst. Selve minimumsverdien er 0.

```{py-exercise}
#| label: felles-3-bunn
#| caption: Finn minimumspunktet
#| task: Bruk vanlig Python uten SymPy. Hvor er f(x,y)=(x-a)^2+(y+b)^2 minst? Fullfør bunn(a, b). Returner koordinatene (x,y) til minimumspunktet som et par. Du skal finne punktet der funksjonen er minst. Selve minimumsverdien er 0.
#| show-test-hints: true
def bunn(a, b):
    pass

## TESTS ##
assert (lambda resultat: (isinstance(resultat, (tuple, list)) or getattr(resultat, "shape", None) == (2,)) and len(resultat) == 2 and all(isinstance(x, __import__("numbers").Real) and not isinstance(x, bool) and abs(x-y) < 1e-8 for x, y in zip(resultat, (2, -3))))(bunn(2, 3)), "Finn punktet der begge parentesene er null."
assert (lambda resultat: (isinstance(resultat, (tuple, list)) or getattr(resultat, "shape", None) == (2,)) and len(resultat) == 2 and all(isinstance(x, __import__("numbers").Real) and not isinstance(x, bool) and abs(x-y) < 1e-8 for x, y in zip(resultat, (0.25, 0.5))))(bunn(0.25, -0.5)), "bunn(0.25, -0.5) skal gi (0.25, 0.5)."
assert (lambda resultat: (isinstance(resultat, (tuple, list)) or getattr(resultat, "shape", None) == (2,)) and len(resultat) == 2 and all(isinstance(x, __import__("numbers").Real) and not isinstance(x, bool) and abs(x-y) < 1e-8 for x, y in zip(resultat, (-1, 4))))(bunn(-1, -4)), "Sjekk verdien av bunn(-1, -4)."
assert (lambda resultat: (isinstance(resultat, (tuple, list)) or getattr(resultat, "shape", None) == (2,)) and len(resultat) == 2 and all(isinstance(x, __import__("numbers").Real) and not isinstance(x, bool) and abs(x-y) < 1e-8 for x, y in zip(resultat, (0, -2))))(bunn(0, 2)), "Sjekk verdien av bunn(0, 2)."

## RIGHT ##
def bunn(a, b):
    return (a, -b)

## WRONG ##
def bunn(a, b):
    return (a, b)
```

#### 2. Determinanten til hessematrisen

De andrederiverte i et punkt er samlet i en matrise med to rader og to kolonner, $H=\begin{pmatrix}a & b \\ b & c\end{pmatrix}$. Fullfør `determinant(a, b, c)` slik at den returnerer determinanten til $H$.

```{py-exercise}
#| label: felles-3-determinant
#| caption: Determinanten til hessematrisen
#| task: Bruk vanlig Python uten SymPy. De andrederiverte i et punkt er samlet i en matrise med to rader og to kolonner, H=[[a, b], [b, c]]. Fullfør determinant(a, b, c) slik at den returnerer determinanten til H.
#| show-test-hints: true
def determinant(a, b, c):
    pass

## TESTS ##
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (6)) < 1e-8)(determinant(2, 0, 3)), "Trekk fra produktet av de to like elementene utenfor diagonalen."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (-3)) < 1e-8)(determinant(1, 2, 1)), "Sjekk verdien av determinant(1, 2, 1)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (-1)) < 1e-8)(determinant(-2, -3, -4)), "Sjekk verdien av determinant(-2, -3, -4)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (0)) < 1e-8)(determinant(4, 2, 1)), "Sjekk verdien av determinant(4, 2, 1)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (0.5)) < 1e-8)(determinant(.5,0,1)), "determinant(.5,0,1) skal gi 0.5."

## RIGHT ##
def determinant(a, b, c):
    return a*c - b**2

## WRONG ##
def determinant(a, b, c):
    return a*c - b
```

#### 3. Klassifiser det kritiske punktet

Anta at de andrederiverte er kontinuerlige nær et indre kritisk punkt. I dette punktet er de andrederiverte langs aksene $a$ og $c$. Begge er ulike null, og de blandede andrederiverte er null. Fullfør `type_punkt(a, c)`. Returner teksten `"min"` for et lokalt minimum, `"maks"` for et lokalt maksimum eller `"sadel"` for et sadelpunkt. To positive verdier gir et minimum, to negative gir et maksimum, og ulike fortegn gir et sadelpunkt. Bruk gjerne `if`, `elif` og `else`. Avslutt hver betingelseslinje med kolon og rykk inn linjen med `return` fire mellomrom til. Sett anførselstegn rundt teksten du returnerer.

```{py-exercise}
#| label: felles-3-type-punkt
#| caption: Klassifiser det kritiske punktet
#| task: Bruk vanlig Python uten SymPy. Anta at de andrederiverte er kontinuerlige nær et indre kritisk punkt. I dette punktet er de andrederiverte langs aksene a og c. Begge er ulike null, og de blandede andrederiverte er null. Fullfør type_punkt(a, c). Returner teksten "min" for et lokalt minimum, "maks" for et lokalt maksimum eller "sadel" for et sadelpunkt. To positive verdier gir et minimum, to negative gir et maksimum, og ulike fortegn gir et sadelpunkt. Bruk gjerne if, elif og else. Avslutt hver betingelseslinje med kolon og rykk inn linjen med return fire mellomrom til. Sett anførselstegn rundt teksten du returnerer.
#| show-test-hints: true
def type_punkt(a, c):
    pass

## TESTS ##
assert (lambda resultat: isinstance(resultat, str) and resultat == 'min')(type_punkt(2, 3)), "Begge de andrederiverte er positive. Hvilken vei krummer flaten da?"
assert (lambda resultat: isinstance(resultat, str) and resultat == 'maks')(type_punkt(-1, -2)), "Begge de andrederiverte er negative. Hvilken vei krummer flaten da?"
assert (lambda resultat: isinstance(resultat, str) and resultat == 'sadel')(type_punkt(1, -2)), "Sjekk verdien av type_punkt(1, -2)."
assert (lambda resultat: isinstance(resultat, str) and resultat == 'sadel')(type_punkt(-3, 2)), "Sjekk verdien av type_punkt(-3, 2)."
assert (lambda resultat: isinstance(resultat, str) and resultat == 'min')(type_punkt(1, 1)), "type_punkt(1, 1) skal gi min."
assert (lambda resultat: isinstance(resultat, str) and resultat == 'maks')(type_punkt(-3, -1)), "type_punkt(-3, -1) skal gi maks."
assert (lambda resultat: isinstance(resultat, str) and resultat == 'min')(type_punkt(3, 1)), "type_punkt(3, 1) skal gi min."
assert (lambda resultat: isinstance(resultat, str) and resultat == 'min')(type_punkt(0.2, 0.3)), "type_punkt(0.2, 0.3) skal gi min."

## RIGHT ##
def type_punkt(a, c):
    if (a < 0) != (c < 0):
        return "sadel"
    return "min" if a > 0 else "maks"

## WRONG ##
def type_punkt(a, c):
    return "min" if a > 0 else "maks"
```

**Oppgave 4–5 · Endre startkoden**

#### 4. Ta med det indre punktet

Startkoden sammenligner funksjonsverdiene `venstre` og `hoyre` i endene av et intervall. Verdien i et kritisk punkt inne i intervallet er `indre`. Endre `minste` slik at den returnerer den minste av de tre verdiene.

```{py-exercise}
#| label: felles-3-minste
#| caption: Ta med det indre punktet
#| task: Bruk vanlig Python uten SymPy. Startkoden sammenligner funksjonsverdiene venstre og hoyre i endene av et intervall. Verdien i et kritisk punkt inne i intervallet er indre. Endre minste slik at den returnerer den minste av de tre verdiene.
#| show-test-hints: true
def minste(indre, venstre, hoyre):
    return min(venstre, hoyre)

## TESTS ##
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (1)) < 1e-8)(minste(1, 4, 5)), "Alle tre funksjonsverdiene må være med i sammenligningen."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (-3)) < 1e-8)(minste(2, -3, 1)), "Sjekk verdien av minste(2, -3, 1)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (0)) < 1e-8)(minste(5, 2, 0)), "Sjekk verdien av minste(5, 2, 0)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (0)) < 1e-8)(minste(1, 2, 0)), "minste(1, 2, 0) skal gi 0."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (0.5)) < 1e-8)(minste(.5,1,2)), "minste(.5,1,2) skal gi 0.5."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (-2)) < 1e-8)(minste(-2, 0, 4)), "minste(-2, 0, 4) skal gi -2."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (1)) < 1e-8)(minste(1, 1, 2)), "minste(1, 1, 2) skal gi 1."

## RIGHT ##
def minste(indre, venstre, hoyre):
    return min(indre, venstre, hoyre)

## WRONG ##
def minste(indre, venstre, hoyre):
    return min(venstre, hoyre)
```

#### 5. Fra to til tre variabler

Startkoden gir kvadratet av avstanden fra origo til punktet $(x,y)$ i planet. Endre `verdi(x, y, z)` slik at den returnerer kvadratet av avstanden til punktet $(x,y,z)$ i rommet, altså $x^2+y^2+z^2$. Funksjonen har minimum i origo. Hva skjer med verdien når du går bort fra origo langs $z$-aksen?

```{py-exercise}
#| label: felles-3-verdi
#| caption: Fra to til tre variabler
#| task: Bruk vanlig Python uten SymPy. Startkoden gir kvadratet av avstanden fra origo til punktet (x,y) i planet. Endre verdi(x, y, z) slik at den returnerer kvadratet av avstanden til punktet (x,y,z) i rommet, altså x^2+y^2+z^2. Funksjonen har minimum i origo. Hva skjer med verdien når du går bort fra origo langs z-aksen?
#| show-test-hints: true
def verdi(x, y, z):
    return x*x + y*y

## TESTS ##
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (4)) < 1e-8)(verdi(0, 0, 2)), "Punktet (0, 0, 2) ligger to enheter fra origo. Husk å kvadrere avstanden."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (14)) < 1e-8)(verdi(1, 2, -3)), "Kvadrer alle tre koordinatene med **2, også den negative."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (13)) < 1e-8)(verdi(-2, 3, 0)), "Sjekk verdien av verdi(-2, 3, 0)."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (0.25)) < 1e-8)(verdi(.5,0,0)), "verdi(.5,0,0) skal gi 0.25."

## RIGHT ##
def verdi(x, y, z):
    return x*x + y*y + z*z

## WRONG ##
def verdi(x, y, z):
    return x*x + y*y
```
