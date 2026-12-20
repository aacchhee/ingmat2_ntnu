### Kritiske punkt og optimering

**Bruk vanlig Python uten SymPy.** Finn først uttrykket du trenger. Skriv så beregningen i Python. Hver oppgave er uavhengig av de andre. **Sjekk** tester svaret ditt med flere verdier. Bruk `return` for å gi svaret tilbake.

**Oppgave 1–3 · Fyll ut funksjonen**

Behold linjen som begynner med `def`. Bytt ut `pass` med din egen kode. Behold innrykket på fire mellomrom.

#### 1. Determinanten til hessematrisen

Determinanten til hessematrisen brukes i andrederivertstesten i fane 3.2. I et kritisk punkt skriver vi hessematrisen som $H=\begin{pmatrix}a & b \\ b & c\end{pmatrix}$. Her er $a$ den andrederiverte med hensyn på $x$, $c$ den andrederiverte med hensyn på $y$ og $b$ den blandede andrederiverte. Fullfør `determinant(a, b, c)` slik at den returnerer determinanten $\Delta=ac-b^2$ som et tall. Legg merke til at $b$ står to steder i matrisen. Derfor trekker vi fra $b\cdot b$. I Python skriver du $b^2$ som `b**2` eller `b*b`. For eksempel skal `determinant(1, 3, 2)` gi $1\cdot 2-3^2=-7$.

```{.py-exercise}
#| label: felles-extrema-hessian-determinant
#| caption: Determinanten til hessematrisen
#| task: Bruk vanlig Python uten SymPy. Determinanten til hessematrisen brukes i andrederivertstesten i fane 3.2. I et kritisk punkt skriver vi hessematrisen som H = [[a, b], [b, c]]. Her er a den andrederiverte med hensyn på x, c den andrederiverte med hensyn på y og b den blandede andrederiverte. Fullfør determinant(a, b, c) slik at den returnerer determinanten Δ = ac - b^2 som et tall. Legg merke til at b står to steder i matrisen. Derfor trekker vi fra b·b. I Python skriver du b^2 som b**2 eller b*b. For eksempel skal determinant(1, 3, 2) gi 1·2 - 3^2 = -7.
def determinant(a, b, c):
    # Regn ut Δ med formelen over og returner tallet.
    pass

## TESTS ##
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (-7)) < 1e-8)(determinant(1, 3, 2)), "determinant(1, 3, 2) skal gi 1*2 - 3**2 = -7. Har du trukket fra b**2? Tallet b står to ganger i matrisen."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (3)) < 1e-8)(determinant(-2, 1, -2)), "determinant(-2, 1, -2) skal gi (-2)*(-2) - 1**2 = 3. Det er matrisen fra eksempel 1 i fane 3.2."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (-1)) < 1e-8)(determinant(-2, -3, -4)), "determinant(-2, -3, -4) skal gi 8 - 9 = -1. Kvadratet av b = -3 er 9, og det skal trekkes fra."
assert (lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - (0.25)) < 1e-8)(determinant(0.5, 0.5, 1)), "determinant(0.5, 0.5, 1) skal gi 0.5*1 - 0.5**2 = 0.25."
assert all((lambda resultat: isinstance(resultat, __import__("numbers").Real) and not isinstance(resultat, bool) and abs(resultat - a*c) < 1e-8)(determinant(a, 0, c)) for a, c in ((2, 3), (-1, 4), (0.5, -2))), "Når b = 0, er matrisen diagonal, og determinanten er a*c. For eksempel skal determinant(2, 0, 3) gi 6."

## RIGHT ##
def determinant(a, b, c):
    return a*c - b**2

## WRONG ##
def determinant(a, b, c):
    return a*c - b
```
#### 2. Klassifiser det kritiske punktet

Når de blandede andrederiverte er null i et kritisk punkt, er hessematrisen diagonal. Da kan vi klassifisere punktet med regelen i fane 3.1. La $a$ være den andrederiverte med hensyn på $x$ og $c$ den andrederiverte med hensyn på $y$ i punktet. Begge er ulike null. Fullfør `type_punkt(a, c)` slik at den returnerer teksten `"min"` når både $a$ og $c$ er positive, `"maks"` når begge er negative, og `"sadel"` når de har ulikt fortegn. Bruk `if`, `elif` og `else`. Avslutt hver linje som begynner med `if`, `elif` eller `else`, med kolon, og rykk inn linjen under fire mellomrom til. Sett anførselstegn rundt teksten du returnerer. For eksempel har $f(x,y)=x^2-y^2$ fra fane 3.1 $a=2$ og $c=-2$ i origo, så `type_punkt(2, -2)` skal gi `"sadel"`.

```{.py-exercise}
#| label: felles-extrema-classify-point
#| caption: Klassifiser det kritiske punktet
#| task: Bruk vanlig Python uten SymPy. Når de blandede andrederiverte er null i et kritisk punkt, er hessematrisen diagonal. Da kan vi klassifisere punktet med regelen i fane 3.1. La a være den andrederiverte med hensyn på x og c den andrederiverte med hensyn på y i punktet. Begge er ulike null. Fullfør type_punkt(a, c) slik at den returnerer teksten "min" når både a og c er positive, "maks" når begge er negative, og "sadel" når de har ulikt fortegn. Bruk if, elif og else. Avslutt hver linje som begynner med if, elif eller else, med kolon, og rykk inn linjen under fire mellomrom til. Sett anførselstegn rundt teksten du returnerer. For eksempel har f(x,y) = x^2 - y^2 fra fane 3.1 a = 2 og c = -2 i origo, så type_punkt(2, -2) skal gi "sadel".
def type_punkt(a, c):
    # To positive verdier gir et minimum.
    # To negative verdier gir et maksimum.
    # Ellers har a og c ulikt fortegn.
    pass

## TESTS ##
assert all((lambda resultat: isinstance(resultat, str) and resultat == svar)(type_punkt(a, c)) for a, c, svar in ((2, -2, 'sadel'), (-1, 3, 'sadel'))), "type_punkt(2, -2) og type_punkt(-1, 3) skal gi 'sadel'. Når a og c har ulikt fortegn, krummer flaten opp langs én akse og ned langs den andre. Ser koden din på både a og c?"
assert all((lambda resultat: isinstance(resultat, str) and resultat == svar)(type_punkt(a, c)) for a, c, svar in ((-3, 2, 'sadel'), (3, -2, 'sadel'))), "type_punkt(-3, 2) og type_punkt(3, -2) skal gi 'sadel'. Ulikt fortegn gir et sadelpunkt, uansett om det er a eller c som er negativ."
assert all((lambda resultat: isinstance(resultat, str) and resultat == svar)(type_punkt(a, c)) for a, c, svar in ((2, -0.5, 'sadel'), (-0.2, 3, 'sadel'))), "type_punkt(2, -0.5) og type_punkt(-0.2, 3) skal gi 'sadel'. Det er fortegnene som avgjør, ikke hvor store tallene er."
assert (lambda resultat: isinstance(resultat, str) and resultat == 'maks')(type_punkt(-1, -2)), "type_punkt(-1, -2) skal gi 'maks'. To negative verdier gir et maksimum. Legg merke til at produktet a*c er positivt også her."
assert all((lambda resultat: isinstance(resultat, str) and resultat == svar)(type_punkt(a, c)) for a, c, svar in ((2, 3, 'min'), (-3, -1, 'maks'))), "type_punkt(2, 3) skal gi 'min', og type_punkt(-3, -1) skal gi 'maks'."
assert all((lambda resultat: isinstance(resultat, str) and resultat == svar)(type_punkt(a, c)) for a, c, svar in ((0.2, 0.3, 'min'), (3, 1, 'min'), (-0.5, -4, 'maks'))), "type_punkt(0.2, 0.3) og type_punkt(3, 1) skal gi 'min', og type_punkt(-0.5, -4) skal gi 'maks'."

## RIGHT ##
def type_punkt(a, c):
    if a > 0 and c > 0:
        return "min"
    elif a < 0 and c < 0:
        return "maks"
    else:
        return "sadel"

## WRONG ##
def type_punkt(a, c):
    if a > 0:
        return "min"
    else:
        return "maks"
```
#### 3. Største og minste verdi på et intervall

I fane 3.3 finner vi den største og den minste verdien av en funksjon på et lukket intervall. Vi regner ut funksjonsverdien i alle kandidatene og sammenligner. Her ser vi på $f(x)=x^3-12x$ på intervallet $[a,b]$, der $a<-2$ og $b>2$. Den deriverte $f'(x)=3x^2-12$ er null for $x=-2$ og $x=2$. Kandidatene er derfor endepunktene $a$ og $b$ og de kritiske punktene $-2$ og $2$. Fullfør `paa_intervall(a, b)` slik at den returnerer et par med den minste og den største verdien av $f$ på intervallet, i den rekkefølgen. Lag en NumPy-array med de fire kandidatene. Bruk `np.array` slik vi laget `kandidater` i eksempel 1 i fane 3.3. Regn så ut $f$ i alle kandidatene på én linje. NumPy regner da ut verdien for hvert tall i arrayen. Bruk til slutt `.min()` og `.max()` på arrayen med funksjonsverdier, slik vi brukte `z.max()` i fane 1.2. For eksempel skal `paa_intervall(-3, 3)` gi `(-16, 16)`, fordi $f(-3)=9$, $f(-2)=16$, $f(2)=-16$ og $f(3)=-9$.

```{.py-exercise}
#| label: felles-extrema-interval-min-max
#| caption: Største og minste verdi på et intervall
#| task: Bruk vanlig Python uten SymPy. I fane 3.3 finner vi den største og den minste verdien av en funksjon på et lukket intervall. Vi regner ut funksjonsverdien i alle kandidatene og sammenligner. Her ser vi på f(x) = x^3 - 12x på intervallet [a, b], der a < -2 og b > 2. Den deriverte f'(x) = 3x^2 - 12 er null for x = -2 og x = 2. Kandidatene er derfor endepunktene a og b og de kritiske punktene -2 og 2. Fullfør paa_intervall(a, b) slik at den returnerer et par med den minste og den største verdien av f på intervallet, i den rekkefølgen. Lag en NumPy-array med de fire kandidatene. Bruk np.array slik vi laget kandidater i eksempel 1 i fane 3.3. Regn så ut f i alle kandidatene på én linje. NumPy regner da ut verdien for hvert tall i arrayen. Bruk til slutt .min() og .max() på arrayen med funksjonsverdier, slik vi brukte z.max() i fane 1.2. For eksempel skal paa_intervall(-3, 3) gi (-16, 16), fordi f(-3) = 9, f(-2) = 16, f(2) = -16 og f(3) = -9.
import numpy as np

def paa_intervall(a, b):
    # Lag en NumPy-array med de fire kandidatene.
    # Regn ut funksjonsverdiene i alle kandidatene på én gang.
    # Returner den minste og den største verdien som et par.
    pass

## TESTS ##
assert (lambda resultat: (isinstance(resultat, (tuple, list)) or getattr(resultat, "shape", None) == (2,)) and len(resultat) == 2 and all(isinstance(x, __import__("numbers").Real) and not isinstance(x, bool) and abs(x-y) < 1e-8 for x, y in zip(resultat, (-16, 16))))(paa_intervall(-3, 3)), "paa_intervall(-3, 3) skal gi (-16, 16). Verdiene er f(-3) = 9, f(-2) = 16, f(2) = -16 og f(3) = -9. Har du tatt med både endepunktene og de kritiske punktene -2 og 2, og satt den minste verdien først?"
assert (lambda resultat: (isinstance(resultat, (tuple, list)) or getattr(resultat, "shape", None) == (2,)) and len(resultat) == 2 and all(isinstance(x, __import__("numbers").Real) and not isinstance(x, bool) and abs(x-y) < 1e-8 for x, y in zip(resultat, (-65, 16))))(paa_intervall(-5, 3.5)), "paa_intervall(-5, 3.5) skal gi (-65, 16). Den minste verdien er f(-5) = -65 i et endepunkt, og den største er f(-2) = 16."
assert (lambda resultat: (isinstance(resultat, (tuple, list)) or getattr(resultat, "shape", None) == (2,)) and len(resultat) == 2 and all(isinstance(x, __import__("numbers").Real) and not isinstance(x, bool) and abs(x-y) < 1e-8 for x, y in zip(resultat, (-16, 65))))(paa_intervall(-3.5, 5)), "paa_intervall(-3.5, 5) skal gi (-16, 65). Den minste verdien er f(2) = -16, og den største er f(5) = 65 i et endepunkt."
assert (lambda resultat: (isinstance(resultat, (tuple, list)) or getattr(resultat, "shape", None) == (2,)) and len(resultat) == 2 and all(isinstance(x, __import__("numbers").Real) and not isinstance(x, bool) and abs(x-y) < 1e-8 for x, y in zip(resultat, (-16, 16))))(paa_intervall(-2.2, 2.5)), "paa_intervall(-2.2, 2.5) skal gi (-16, 16). Endepunktene gir bare f(-2.2) = 15.752 og f(2.5) = -14.375."
assert (lambda resultat: (isinstance(resultat, (tuple, list)) or getattr(resultat, "shape", None) == (2,)) and len(resultat) == 2 and all(isinstance(x, __import__("numbers").Real) and not isinstance(x, bool) and abs(x-y) < 1e-8 for x, y in zip(resultat, (-144, 144))))(paa_intervall(-6, 6)), "paa_intervall(-6, 6) skal gi (-144, 144). Her ligger begge ekstremalverdiene i endepunktene."

## RIGHT ##
import numpy as np

def paa_intervall(a, b):
    kandidater = np.array([a, -2, 2, b])
    verdier = kandidater**3 - 12*kandidater
    return (verdier.min(), verdier.max())

## WRONG ##
import numpy as np

def paa_intervall(a, b):
    kandidater = np.array([a, b])
    verdier = kandidater**3 - 12*kandidater
    return (verdier.min(), verdier.max())
```
**Oppgave 4–5 · Endre startkoden**

#### 4. Se på alle egenverdiene

I fane 3.2 og 3.4 klassifiserer vi et kritisk punkt med fortegnene til egenverdiene til hessematrisen $H$. Hvis alle egenverdiene er positive, har vi et lokalt minimum. Hvis alle er negative, har vi et lokalt maksimum. Hvis minst én er positiv og minst én er negativ, har vi et sadelpunkt. Startkoden regner ut egenverdiene med `np.linalg.eigh(H)` som i fane 3.2. Her er `H` en symmetrisk NumPy-array med to eller tre rader. Egenverdiene kommer i stigende rekkefølge. Derfor er `egenverdier[0]` den minste og `egenverdier[-1]` den største, både med to og med tre egenverdier. Startkoden ser bare på den minste egenverdien. Alle egenverdiene er positive akkurat når den minste er positiv, så `"min"` blir riktig. Men ellers gir koden alltid `"maks"`, også for et sadelpunkt. Endre `hesse_type(H)` slik at den returnerer `"min"`, `"maks"` eller `"sadel"` etter regelen over. Hent også ut den største egenverdien. Alle egenverdiene er negative akkurat når den største er negativ. For eksempel har matrisen `H = np.array([[0, 0, 1], [0, 0, 1], [1, 1, 0]])` fra fane 3.4 med $t=0$ egenverdiene $-\sqrt2$, $0$ og $\sqrt2$. Da skal `hesse_type(H)` gi `"sadel"`, men startkoden gir `"maks"`. Du trenger ikke å tenke på matriser der en egenverdi er null og de andre har samme fortegn. Da gir ikke regelen svar, og testene bruker ingen slike matriser.

```{.py-exercise}
#| label: felles-extrema-eigenvalue-signs
#| caption: Se på alle egenverdiene
#| task: Bruk vanlig Python uten SymPy. I fane 3.2 og 3.4 klassifiserer vi et kritisk punkt med fortegnene til egenverdiene til hessematrisen H. Hvis alle egenverdiene er positive, har vi et lokalt minimum. Hvis alle er negative, har vi et lokalt maksimum. Hvis minst én er positiv og minst én er negativ, har vi et sadelpunkt. Startkoden regner ut egenverdiene med np.linalg.eigh(H) som i fane 3.2. Her er H en symmetrisk NumPy-array med to eller tre rader. Egenverdiene kommer i stigende rekkefølge. Derfor er egenverdier[0] den minste og egenverdier[-1] den største, både med to og med tre egenverdier. Startkoden ser bare på den minste egenverdien. Alle egenverdiene er positive akkurat når den minste er positiv, så "min" blir riktig. Men ellers gir koden alltid "maks", også for et sadelpunkt. Endre hesse_type(H) slik at den returnerer "min", "maks" eller "sadel" etter regelen over. Hent også ut den største egenverdien. Alle egenverdiene er negative akkurat når den største er negativ. For eksempel har matrisen H = np.array([[0, 0, 1], [0, 0, 1], [1, 1, 0]]) fra fane 3.4 med t = 0 egenverdiene -√2, 0 og √2. Da skal hesse_type(H) gi "sadel", men startkoden gir "maks". Du trenger ikke å tenke på matriser der en egenverdi er null og de andre har samme fortegn. Da gir ikke regelen svar, og testene bruker ingen slike matriser.
import numpy as np

def hesse_type(H):
    egenverdier, egenvektorer = np.linalg.eigh(H)
    minst = egenverdier[0]
    if minst > 0:
        return "min"
    else:
        return "maks"

## TESTS ##
assert (lambda resultat: isinstance(resultat, str) and resultat == 'sadel')(hesse_type(__import__("numpy").array([[0, 0, 1], [0, 0, 1], [1, 1, 0]]))), "Matrisen [[0, 0, 1], [0, 0, 1], [1, 1, 0]] fra fane 3.4 har egenverdiene -1.41, 0 og 1.41 og skal gi 'sadel'. Én egenverdi er negativ og én er positiv. Ser koden din også på den største egenverdien, egenverdier[-1]?"
assert all((lambda resultat: isinstance(resultat, str) and resultat == svar)(hesse_type(__import__("numpy").array(H))) for H, svar in (([[0, 1], [1, 0]], 'sadel'), ([[-2, 1], [1, -2]], 'maks'))), "Matrisen [[0, 1], [1, 0]] fra eksempel 2 i fane 3.2 har egenverdiene -1 og 1 og skal gi 'sadel'. Matrisen [[-2, 1], [1, -2]] fra eksempel 1 har egenverdiene -3 og -1 og skal gi 'maks'. Begge egenverdiene er negative der."
assert all((lambda resultat: isinstance(resultat, str) and resultat == svar)(hesse_type(__import__("numpy").array(H))) for H, svar in (([[-3, 0, 0], [0, 2, 0], [0, 0, -1]], 'sadel'), ([[-2, -1, 0], [-1, -2, 0], [0, 0, -1]], 'maks'))), "Diagonalmatrisen med -3, 2 og -1 på diagonalen har egenverdiene -3, -1 og 2 og skal gi 'sadel'. Matrisen [[-2, -1, 0], [-1, -2, 0], [0, 0, -1]] har egenverdiene -3, -1 og -1 og skal gi 'maks'. Den største egenverdien er egenverdier[-1], både med to og med tre egenverdier."
assert all((lambda resultat: isinstance(resultat, str) and resultat == svar)(hesse_type(__import__("numpy").array(H))) for H, svar in (([[-2, 1, 0], [1, -2, 0], [0, 0, 1]], 'sadel'), ([[1, 2], [2, 1]], 'sadel'))), "Matrisen [[-2, 1, 0], [1, -2, 0], [0, 0, 1]] har egenverdiene -3, -1 og 1, og matrisen [[1, 2], [2, 1]] har egenverdiene -1 og 3. Begge skal gi 'sadel'."
assert all((lambda resultat: isinstance(resultat, str) and resultat == svar)(hesse_type(__import__("numpy").array(H))) for H, svar in (([[1, 2, 0], [2, 1, 0], [0, 0, -2]], 'sadel'), ([[-1, 0, 0], [0, -3, 1], [0, 1, -3]], 'maks'))), "Matrisen [[1, 2, 0], [2, 1, 0], [0, 0, -2]] har egenverdiene -2, -1 og 3 og skal gi 'sadel'. Matrisen [[-1, 0, 0], [0, -3, 1], [0, 1, -3]] har egenverdiene -4, -2 og -1 og skal gi 'maks'."
assert all((lambda resultat: isinstance(resultat, str) and resultat == svar)(hesse_type(__import__("numpy").array(H))) for H, svar in (([[2, 0], [0, 3]], 'min'), ([[2, 1, 0], [1, 2, 0], [0, 0, 1]], 'min'), ([[-3, 0], [0, -1]], 'maks'), ([[-2, -1, 0], [-1, -2, 0], [0, 0, -3]], 'maks'))), "Når alle egenverdiene er positive, skal svaret være 'min', og når alle er negative, 'maks'. For eksempel skal [[2, 0], [0, 3]] gi 'min', og [[-3, 0], [0, -1]] skal gi 'maks'."

## RIGHT ##
import numpy as np

def hesse_type(H):
    egenverdier, egenvektorer = np.linalg.eigh(H)
    minst = egenverdier[0]
    storst = egenverdier[-1]
    if minst > 0:
        return "min"
    elif storst < 0:
        return "maks"
    else:
        return "sadel"

## WRONG ##
import numpy as np

def hesse_type(H):
    egenverdier, egenvektorer = np.linalg.eigh(H)
    minst = egenverdier[0]
    if minst > 0:
        return "min"
    else:
        return "sadel"
```
#### 5. Ta med kandidatene på sidene

I eksempel 3 i fane 3.3 finner vi største og minste verdi på et rektangel. Vi sammenligner funksjonsverdiene i de kritiske punktene inni rektangelet, i kandidatene på sidene og i hjørnene. Her ser vi på $f(x,y)=(x-1)^2-(y-1)^2$ på rektangelet $0\le x\le a$, $0\le y\le b$, der $a>1$ og $b>1$. Det eneste kritiske punktet er sadelpunktet $(1,1)$, som for $x^2-y^2$ i fane 3.1. Startkoden lagrer kandidatene i to NumPy-arrayer. Punkt nummer `k` har koordinatene `xs[k]` og `ys[k]`. Koden regner ut $f$ i alle punktene og returnerer paret `(verdier.min(), verdier.max())`. Men den tar bare med $(1,1)$ og de fire hjørnene. Endre `paa_rektangel(a, b)` slik at den også tar med kandidatene på de fire sidene. Finn dem som i fane 3.3. Hold én koordinat fast, og finn hvor den deriverte med hensyn på den andre er null. På siden $x=0$ er for eksempel $g(y)=f(0,y)=1-(y-1)^2$, og $g'(y)=-2(y-1)=0$ gir punktet $(0,1)$. Skriv $x$-koordinaten til hvert nytt punkt sist i listen for `xs` og $y$-koordinaten sist i listen for `ys`. For eksempel skal `paa_rektangel(2, 2)` gi `(-1, 1)`, men startkoden gir `(0, 0)`.

```{.py-exercise}
#| label: felles-extrema-rectangle-candidates
#| caption: Ta med kandidatene på sidene
#| task: Bruk vanlig Python uten SymPy. I eksempel 3 i fane 3.3 finner vi største og minste verdi på et rektangel. Vi sammenligner funksjonsverdiene i de kritiske punktene inni rektangelet, i kandidatene på sidene og i hjørnene. Her ser vi på f(x,y) = (x-1)^2 - (y-1)^2 på rektangelet 0 ≤ x ≤ a, 0 ≤ y ≤ b, der a > 1 og b > 1. Det eneste kritiske punktet er sadelpunktet (1,1), som for x^2 - y^2 i fane 3.1. Startkoden lagrer kandidatene i to NumPy-arrayer. Punkt nummer k har koordinatene xs[k] og ys[k]. Koden regner ut f i alle punktene og returnerer paret (verdier.min(), verdier.max()). Men den tar bare med (1,1) og de fire hjørnene. Endre paa_rektangel(a, b) slik at den også tar med kandidatene på de fire sidene. Finn dem som i fane 3.3. Hold én koordinat fast, og finn hvor den deriverte med hensyn på den andre er null. På siden x = 0 er for eksempel g(y) = f(0,y) = 1 - (y-1)^2, og g'(y) = -2(y-1) = 0 gir punktet (0,1). Skriv x-koordinaten til hvert nytt punkt sist i listen for xs og y-koordinaten sist i listen for ys. For eksempel skal paa_rektangel(2, 2) gi (-1, 1), men startkoden gir (0, 0).
import numpy as np

def paa_rektangel(a, b):
    # Det kritiske punktet (1, 1) og de fire hjørnene
    xs = np.array([1, 0, a, 0, a])
    ys = np.array([1, 0, 0, b, b])
    verdier = (xs - 1)**2 - (ys - 1)**2
    return (verdier.min(), verdier.max())

## TESTS ##
assert (lambda resultat: (isinstance(resultat, (tuple, list)) or getattr(resultat, "shape", None) == (2,)) and len(resultat) == 2 and all(isinstance(x, __import__("numbers").Real) and not isinstance(x, bool) and abs(x-y) < 1e-8 for x, y in zip(resultat, (-1, 1))))(paa_rektangel(2, 2)), "paa_rektangel(2, 2) skal gi (-1, 1). Den minste verdien er f(1, 0) = -1 og den største er f(0, 1) = 1. Begge punktene ligger på en side, ikke i et hjørne. Har du tatt med kandidatene på alle fire sidene?"
assert (lambda resultat: (isinstance(resultat, (tuple, list)) or getattr(resultat, "shape", None) == (2,)) and len(resultat) == 2 and all(isinstance(x, __import__("numbers").Real) and not isinstance(x, bool) and abs(x-y) < 1e-8 for x, y in zip(resultat, (-16, 9))))(paa_rektangel(4, 5)), "paa_rektangel(4, 5) skal gi (-16, 9). Den minste verdien er f(1, 5) = -16 på siden y = b, og den største er f(4, 1) = 9 på siden x = a. Har du tatt med punktene (1, b) og (a, 1)?"
assert (lambda resultat: (isinstance(resultat, (tuple, list)) or getattr(resultat, "shape", None) == (2,)) and len(resultat) == 2 and all(isinstance(x, __import__("numbers").Real) and not isinstance(x, bool) and abs(x-y) < 1e-8 for x, y in zip(resultat, (-1, 1))))(paa_rektangel(1.5, 1.5)), "paa_rektangel(1.5, 1.5) skal gi (-1, 1). Den minste verdien er f(1, 0) = -1 på siden y = 0, og den største er f(0, 1) = 1 på siden x = 0. Har du tatt med punktene (1, 0) og (0, 1)?"
assert (lambda resultat: (isinstance(resultat, (tuple, list)) or getattr(resultat, "shape", None) == (2,)) and len(resultat) == 2 and all(isinstance(x, __import__("numbers").Real) and not isinstance(x, bool) and abs(x-y) < 1e-8 for x, y in zip(resultat, (-1, 4))))(paa_rektangel(3, 1.5)), "paa_rektangel(3, 1.5) skal gi (-1, 4). Den minste verdien er f(1, 0) = -1 på siden y = 0, og den største er f(3, 1) = 4 på siden x = a."
assert (lambda resultat: (isinstance(resultat, (tuple, list)) or getattr(resultat, "shape", None) == (2,)) and len(resultat) == 2 and all(isinstance(x, __import__("numbers").Real) and not isinstance(x, bool) and abs(x-y) < 1e-8 for x, y in zip(resultat, (-9, 1))))(paa_rektangel(1.5, 4)), "paa_rektangel(1.5, 4) skal gi (-9, 1). Den minste verdien er f(1, 4) = -9 på siden y = b, og den største er f(0, 1) = 1 på siden x = 0."

## RIGHT ##
import numpy as np

def paa_rektangel(a, b):
    # Det kritiske punktet (1, 1), de fire hjørnene og ett punkt på hver side
    xs = np.array([1, 0, a, 0, a, 0, a, 1, 1])
    ys = np.array([1, 0, 0, b, b, 1, 1, 0, b])
    verdier = (xs - 1)**2 - (ys - 1)**2
    return (verdier.min(), verdier.max())

## WRONG ##
import numpy as np

def paa_rektangel(a, b):
    # Det kritiske punktet (1, 1), de fire hjørnene og sidene x = 0 og x = a
    xs = np.array([1, 0, a, 0, a, 0, a])
    ys = np.array([1, 0, 0, b, b, 1, 1])
    verdier = (xs - 1)**2 - (ys - 1)**2
    return (verdier.min(), verdier.max())
```