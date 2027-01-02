### Kritiske punkter og optimering

Regn først på papir. Bruk Python uten SymPy. Hver oppgave kan kjøres for seg. **Sjekk** prøver flere verdier.

**Oppgave 1–3 · Fyll ut funksjonen**

Behold `def`. Erstatt `pass` med kode som gir svaret med `return`. Bruk fire mellomrom som innrykk.

#### 1. Determinanten til hessematrisen

I [3.3](#second-derivative-test) brukte vi

$$
H=\begin{pmatrix}a&b\\b&c\end{pmatrix},\qquad \Delta=ac-b^2.
$$

Her er $a=f_{xx}$, $b=f_{xy}$ og $c=f_{yy}$ i det stasjonære punktet. Legg merke til at $b$ står to steder i matrisen.

Fullfør `determinant(a, b, c)` slik at funksjonen returnerer $\Delta$ som et tall. Skriv $b^2$ som `b**2` eller `b*b`. Prøv med `determinant(1, 3, 2)`.

```{.py-exercise}
#| label: felles-extrema-hessian-determinant
#| caption: Determinanten til hessematrisen
#| task: Bruk vanlig Python uten SymPy. Determinanten til hessematrisen brukes i andrederivertstesten. I et kritisk punkt skriver vi hessematrisen som H = [[a, b], [b, c]]. Her er a den andrederiverte med hensyn på x, c den andrederiverte med hensyn på y og b den blandede andrederiverte. Fullfør determinant(a, b, c) slik at den returnerer determinanten Δ = ac - b^2 som et tall. Legg merke til at b står to steder i matrisen. Derfor trekker vi fra b·b. I Python skriver du b^2 som b**2 eller b*b. Prøv med determinant(1, 3, 2).
def determinant(a, b, c):
    # Regn ut Δ med formelen over og returner tallet.
    pass

## TESTS ##
check(determinant(1, 3, 2), -7, 'determinant(1, 3, 2) skal gi 1*2 - 3**2 = -7. Har du trukket fra b**2? Tallet b står to ganger i matrisen.')
check(determinant(-2, 1, -2), 3, 'determinant(-2, 1, -2) skal gi (-2)*(-2) - 1**2 = 3. Det er matrisen fra eksemplet med toppen i (2, 3).')
check(determinant(-2, -3, -4), -1, 'determinant(-2, -3, -4) skal gi 8 - 9 = -1. Kvadratet av b = -3 er 9, og det skal trekkes fra.')
check(determinant(0.5, 0.5, 1), 0.25, 'determinant(0.5, 0.5, 1) skal gi 0.5*1 - 0.5**2 = 0.25.')
all((check(determinant(a, 0, c), a * c, 'Når b = 0, er matrisen diagonal, og determinanten er a*c. For eksempel skal determinant(2, 0, 3) gi 6.') for a, c in ((2, 3), (-1, 4), (0.5, -2))))

## RIGHT ##
def determinant(a, b, c):
    return a*c - b**2

## WRONG ##
def determinant(a, b, c):
    return a*c - b
```

#### 2. Klassifiser det kritiske punktet

Når $b=0$, kan du bruke [snittene i 3.2](#saddle-slices). Her er $a=f_{xx}$ og $c=f_{yy}$, og begge er forskjellige fra null.

Fullfør `type_punkt(a, c)` slik at den returnerer ett av tre svar.

| Fortegn | Returner |
|---|---|
| Begge positive | `"min"` |
| Begge negative | `"maks"` |
| Ulike fortegn | `"sadel"` |

Bruk `if`, `elif` og `else`. Avslutt hver av disse linjene med kolon. Rykk inn linjen under fire mellomrom til. Husk anførselstegn rundt teksten du returnerer.

Prøv med $f(x,y)=x^2-y^2$. I origo er $a=2$ og $c=-2$. Hva venter du at `type_punkt(2, -2)` returnerer?

```{.py-exercise}
#| label: felles-extrema-classify-point
#| caption: Klassifiser det kritiske punktet
#| task: Bruk vanlig Python uten SymPy. Når de blandede andrederiverte er null i et kritisk punkt, er hessematrisen diagonal. Da kan vi klassifisere punktet ved å se på de to snittene langs aksene. La a være den andrederiverte med hensyn på x og c den andrederiverte med hensyn på y i punktet. Begge er ulike null. Fullfør type_punkt(a, c) slik at den returnerer teksten "min" når både a og c er positive, "maks" når begge er negative, og "sadel" når de har ulikt fortegn. Bruk if, elif og else. Avslutt hver linje som begynner med if, elif eller else, med kolon, og rykk inn linjen under fire mellomrom til. Sett anførselstegn rundt teksten du returnerer. Bruk f(x,y) = x^2 - y^2 i origo som eksempel.
def type_punkt(a, c):
    # To positive verdier gir et minimum.
    # To negative verdier gir et maksimum.
    # Ellers har a og c ulikt fortegn.
    pass

## TESTS ##
all((check(type_punkt(a, c), svar, "type_punkt(2, -2) og type_punkt(-1, 3) skal gi 'sadel'. Når a og c har ulikt fortegn, krummer flaten opp langs én akse og ned langs den andre. Ser koden din på både a og c?") for a, c, svar in ((2, -2, 'sadel'), (-1, 3, 'sadel'))))
all((check(type_punkt(a, c), svar, "type_punkt(-3, 2) og type_punkt(3, -2) skal gi 'sadel'. Ulikt fortegn gir et sadelpunkt, uansett om det er a eller c som er negativ.") for a, c, svar in ((-3, 2, 'sadel'), (3, -2, 'sadel'))))
all((check(type_punkt(a, c), svar, "type_punkt(2, -0.5) og type_punkt(-0.2, 3) skal gi 'sadel'. Det er fortegnene som avgjør, ikke hvor store tallene er.") for a, c, svar in ((2, -0.5, 'sadel'), (-0.2, 3, 'sadel'))))
check(type_punkt(-1, -2), 'maks', "type_punkt(-1, -2) skal gi 'maks'. To negative verdier gir et maksimum. Legg merke til at produktet a*c er positivt også her.")
all((check(type_punkt(a, c), svar, "type_punkt(2, 3) skal gi 'min', og type_punkt(-3, -1) skal gi 'maks'.") for a, c, svar in ((2, 3, 'min'), (-3, -1, 'maks'))))
all((check(type_punkt(a, c), svar, "type_punkt(0.2, 0.3) og type_punkt(3, 1) skal gi 'min', og type_punkt(-0.5, -4) skal gi 'maks'.") for a, c, svar in ((0.2, 0.3, 'min'), (3, 1, 'min'), (-0.5, -4, 'maks'))))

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

Nå skal funksjonen finne ekstremalverdier på et helt intervall. Vi ser på $f(x)=x^3-12x$ på intervallet $[a,b]$, der $a<-2$ og $b>2$. Den deriverte $f'(x)=3x^2-12$ er null ved $x=-2$ og $x=2$. Hvilke to tall må du også ha med på listen?

Fullfør `paa_intervall(a, b)` slik at den returnerer et par med **minste verdi først** og største verdi sist.

1. Lag en liste med de fire kandidatene i `np.array` som i [3.4](#one-variable).
2. Regn ut $f$ i alle kandidatene på én linje. NumPy bruker samme formel på hvert tall.
3. Bruk `.min()` og `.max()` på tallene du fikk i steg 2.

Regn først på intervallet $[-3,3]$. Sammenlign svaret med det `paa_intervall(-3, 3)` returnerer.

```{.py-exercise}
#| label: felles-extrema-interval-min-max
#| caption: Største og minste verdi på et intervall
#| task: Bruk vanlig Python uten SymPy. Vi skal finne den største og den minste verdien av en funksjon på et lukket intervall. Vi regner ut funksjonsverdien i alle kandidatene og sammenligner. Her ser vi på f(x) = x^3 - 12x på intervallet [a, b], der a < -2 og b > 2. Den deriverte f'(x) = 3x^2 - 12 er null for x = -2 og x = 2. Kandidatene er derfor endepunktene a og b og de kritiske punktene -2 og 2. Fullfør paa_intervall(a, b) slik at den returnerer et par med den minste og den største verdien av f på intervallet, i den rekkefølgen. Lag en NumPy-array med de fire kandidatene. Bruk np.array slik vi laget kandidater i eksempel 1 i fane 3.4. Regn så ut f i alle kandidatene på én linje. NumPy regner da ut verdien for hvert tall i arrayen. Bruk til slutt .min() og .max() på arrayen med funksjonsverdier, slik vi brukte Z.max() i fane 3.2. Be studenten sammenligne resultatet fra paa_intervall(-3, 3) med en utregning for hånd.
import numpy as np

def paa_intervall(a, b):
    # Lag en NumPy-array med de fire kandidatene.
    # Regn ut funksjonsverdiene i alle kandidatene på én gang.
    # Returner den minste og den største verdien som et par.
    pass

## TESTS ##
check(paa_intervall(-3, 3), (-16, 16), 'paa_intervall(-3, 3) skal gi (-16, 16). Verdiene er f(-3) = 9, f(-2) = 16, f(2) = -16 og f(3) = -9. Har du tatt med både endepunktene og de kritiske punktene -2 og 2, og satt den minste verdien først?')
check(paa_intervall(-5, 3.5), (-65, 16), 'paa_intervall(-5, 3.5) skal gi (-65, 16). Den minste verdien er f(-5) = -65 i et endepunkt, og den største er f(-2) = 16.')
check(paa_intervall(-3.5, 5), (-16, 65), 'paa_intervall(-3.5, 5) skal gi (-16, 65). Den minste verdien er f(2) = -16, og den største er f(5) = 65 i et endepunkt.')
check(paa_intervall(-2.2, 2.5), (-16, 16), 'paa_intervall(-2.2, 2.5) skal gi (-16, 16). Endepunktene gir bare f(-2.2) = 15.752 og f(2.5) = -14.375.')
check(paa_intervall(-6, 6), (-144, 144), 'paa_intervall(-6, 6) skal gi (-144, 144). Her ligger begge ekstremalverdiene i endepunktene.')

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

I oppgave 2 var de blandede andrederiverte null. Hvordan kan vi klassifisere et stasjonært punkt når de også kan være ulike null?

Startkoden bruker `np.linalg.eigh(H)` som i [forsøket med platen](#diagonalisation). Her er `H` en symmetrisk $2\times2$-matrise. Egenverdiene kommer i stigende rekkefølge.

- Er den minste positiv, er begge positive.
- Er den største negativ, er begge negative.
- Har de ulike fortegn, har vi en sadel.

Prøv `H = np.array([[-2, 3], [3, -2]])`. Finn egenverdiene for hånd. Hvorfor svarer startkoden `"maks"`?

Endre `hesse_type(H)` slik at den returnerer `"min"`, `"maks"` eller `"sadel"`. Testene bruker bare matriser der begge egenverdiene er forskjellige fra null.

```{.py-exercise}
#| label: felles-extrema-eigenvalue-signs
#| caption: Se på alle egenverdiene
#| task: Bruk Python uten SymPy. H er en symmetrisk 2 × 2-hessematrise i et stasjonært punkt. np.linalg.eigh(H) gir egenverdiene i stigende rekkefølge og egenvektorene. Startkoden ser bare på den minste egenverdien. Endre hesse_type(H) slik at den returnerer "min" for to positive egenverdier, "maks" for to negative og "sadel" for ulike fortegn. Ingen av egenverdiene er null i testene. Forklar hvorfor startkoden gir "maks" for [[-2, 3], [3, -2]].
import numpy as np

def hesse_type(H):
    egenverdier, egenvektorer = np.linalg.eigh(H)
    minst = egenverdier[0]
    if minst > 0:
        return "min"
    else:
        return "maks"

## TESTS ##
check(hesse_type(np.array([[-2, 3], [3, -2]])), 'sadel', 'Sjekk fortegnet til den største egenverdien også.')
check(hesse_type(np.array([[-2, 1], [1, -2]])), 'maks', 'Hva skjer når begge egenverdiene er negative?')
check(hesse_type(np.array([[2, -1], [-1, 3]])), 'min', 'Hva skjer når den minste egenverdien er positiv?')
check(hesse_type(np.array([[0, 1], [1, 0]])), 'sadel')
check(hesse_type(np.array([[1, 2], [2, 1]])), 'sadel', 'Er det nok å se på diagonalen?')
check(hesse_type(np.array([[-3, 0], [0, -1]])), 'maks')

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

I oppgave 3 undersøkte du et intervall. Nå skal du undersøke fire slike intervaller, ett langs hver side av et rektangel. Vi flytter sadelen $z=x^2-y^2$ slik at sadelpunktet ligger i $(1,1)$. Da får vi $f(x,y)=(x-1)^2-(y-1)^2$. Området er rektangelet $0\leq x\leq a$, $0\leq y\leq b$, der $a>1$ og $b>1$.

Startkoden sjekker bare $(1,1)$ og de fire hjørnene. Da gir `paa_rektangel(2, 2)` svaret `(0, 0)`. Tegn kvadratet og sett inn midtpunktet på hver side i $f$. Hva mangler?

Endre `paa_rektangel(a, b)` slik at den også tar med én kandidat mellom hjørnene på hver side. Følg [metoden i 3.4](#quadratic-example).

1. Hold én koordinat fast og deriver med hensyn på den andre. På siden $x=0$ er $g(y)=1-(y-1)^2$. Da gir $g'(y)=-2(y-1)=0$ punktet $(0,1)$.
2. Finn punktene på de tre andre sidene. Husk at sidene kan ha ulike lengder.
3. Utvid begge listene i koden. Et punkt skal ha $x$-koordinaten i `xs[k]` og $y$-koordinaten på samme plass i `ys[k]`.

Returner minste og største verdi som et par. Sammenlign `paa_rektangel(2, 2)` med verdiene du fant i midtpunktene.

```{.py-exercise}
#| label: felles-extrema-rectangle-candidates
#| caption: Ta med kandidatene på sidene
#| task: Bruk vanlig Python uten SymPy. Vi skal finne største og minste verdi på et rektangel. Vi sammenligner funksjonsverdiene i de kritiske punktene inni rektangelet, i kandidatene på sidene og i hjørnene. Her ser vi på f(x,y) = (x-1)^2 - (y-1)^2 på rektangelet 0 ≤ x ≤ a, 0 ≤ y ≤ b, der a > 1 og b > 1. Det eneste kritiske punktet er sadelpunktet (1,1). Vi har flyttet sadelflaten z = x^2 - y^2 fra fane 3.2 slik at sadelpunktet ligger i (1,1). Startkoden lagrer kandidatene i to NumPy-arrayer. Punkt nummer k har koordinatene xs[k] og ys[k]. Koden regner ut f i alle punktene og returnerer paret (verdier.min(), verdier.max()). Men den tar bare med (1,1) og de fire hjørnene. Endre paa_rektangel(a, b) slik at den også tar med kandidatene på de fire sidene. Finn dem som i fane 3.4. Hold én koordinat fast, og finn hvor den deriverte med hensyn på den andre er null. På siden x = 0 er for eksempel g(y) = f(0,y) = 1 - (y-1)^2, og g'(y) = -2(y-1) = 0 gir punktet (0,1). Skriv x-koordinaten til hvert nytt punkt sist i listen for xs og y-koordinaten sist i listen for ys. Startkoden gir (0, 0) for paa_rektangel(2, 2). Sammenlign med verdiene i midtpunktene på sidene.
import numpy as np

def paa_rektangel(a, b):
    # Det kritiske punktet (1, 1) og de fire hjørnene
    xs = np.array([1, 0, a, 0, a])
    ys = np.array([1, 0, 0, b, b])
    verdier = (xs - 1)**2 - (ys - 1)**2
    return (verdier.min(), verdier.max())

## TESTS ##
check(paa_rektangel(2, 2), (-1, 1), 'paa_rektangel(2, 2) skal gi (-1, 1). Den minste verdien er f(1, 0) = -1 og den største er f(0, 1) = 1. Begge punktene ligger på en side, ikke i et hjørne. Har du tatt med kandidatene på alle fire sidene?')
check(paa_rektangel(4, 5), (-16, 9), 'paa_rektangel(4, 5) skal gi (-16, 9). Den minste verdien er f(1, 5) = -16 på siden y = b, og den største er f(4, 1) = 9 på siden x = a. Har du tatt med punktene (1, b) og (a, 1)?')
check(paa_rektangel(1.5, 1.5), (-1, 1), 'paa_rektangel(1.5, 1.5) skal gi (-1, 1). Den minste verdien er f(1, 0) = -1 på siden y = 0, og den største er f(0, 1) = 1 på siden x = 0. Har du tatt med punktene (1, 0) og (0, 1)?')
check(paa_rektangel(3, 1.5), (-1, 4), 'paa_rektangel(3, 1.5) skal gi (-1, 4). Den minste verdien er f(1, 0) = -1 på siden y = 0, og den største er f(3, 1) = 4 på siden x = a.')
check(paa_rektangel(1.5, 4), (-9, 1), 'paa_rektangel(1.5, 4) skal gi (-9, 1). Den minste verdien er f(1, 4) = -9 på siden y = b, og den største er f(0, 1) = 1 på siden x = 0.')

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

### Feilsøking uten poeng {#debugging}

**Startkoden har én feil.** Trykk **Kjør** for å prøve den.

I [3.3](#hessian) fant vi et sadelpunkt i origo for $f(x,y)=x^2+3xy+y^2$. Programmet skriver ut «Lokalt minimum». Finn feilen, rett én linje og kjør igjen. Nå skal det stå «Sadelpunkt». Forklar hvorfor svaret passer med høydene langs $x$-aksen og langs linjen $y=-x$.

```{.pyodide-python}
#| label: felles-extrema-debug
#| task: "Programmet klassifiserer origo for f(x,y)=x^2+3xy+y^2. Det skriver Lokalt minimum selv om svaret skal være Sadelpunkt. Hjelp studenten med å undersøke feilen uten å gi den rettede koden."
#| feedback-policy: python-debugging
# Feilsøking. Startkoden har én feil.
a, b, c = 2, 3, 2
delta = a*c - b

if delta < 0:
    print("Sadelpunkt")
elif delta == 0:
    print("Testen gir ikke svar")
elif a > 0:
    print("Lokalt minimum")
else:
    print("Lokalt maksimum")
```
