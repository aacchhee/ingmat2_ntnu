::: {.lesson-jumps}
[Sykkelveien](#bike-minimum) · [Intervall](#one-variable) · [Område](#two-variables) · [Rektangel](#quadratic-example) · [Skive](#square-root-example)
:::

### Må det høyeste punktet være en topp?

Tenk deg at du skal finne det høyeste punktet på en tomt som ligger i en jevn motbakke. Det er slitsomt å gå oppover helt til gjerdet. Ved gjerdet fortsetter bakken opp, men der slutter tomta.

Når vi leter etter den **største verdien på hele området**, må vi undersøke gjerdet også. Kanten av området kalles *randen*. Å finne største eller minste mulige verdi kaller vi *optimering*.

### Begynn med én variabel {#one-variable}

For $f(x)=x$ på intervallet $[0,5]$ er stigningen $1$ hele veien. Likevel finner vi den minste verdien ved $x=0$ og den største ved $x=5$. Her består randen av to endepunkter.

En kontinuerlig funksjon på et lukket, begrenset intervall $[a,b]$ har alltid en største og en minste verdi. Dette kalles *ekstremalverdisetningen*. «Lukket» betyr at vi tar med begge endepunktene. «Begrenset» betyr at intervallet har endelig lengde.

Vi lager en liste over mulige steder, kalt *kandidater*.

1. Finn punktene inne i intervallet der $f'(x)=0$.
2. Ta med steder inne i intervallet der den deriverte mangler, for eksempel en spiss.
3. Ta med endepunktene.
4. Regn ut **funksjonsverdiene** på listen og sammenlign dem.

### Eksempel 1 – en lokal topp som ligger lavere enn endepunktet

Vi bruker $f(x)=x^3-x^2-x+1$ for $-2\leq x\leq 2$. Deriver og faktoriser.

$$
f'(x)=3x^2-2x-1=(3x+1)(x-1).
$$

Produktet er null når én av faktorene er null. Det gir $x=-1/3$ eller $x=1$. Den deriverte finnes overalt. Da mangler vi bare endepunktene.

Vi setter hver kandidat inn i funksjonen. For eksempel får vi

$$
f(-1/3)=-\frac{1}{27}-\frac19+\frac13+1=\frac{32}{27}.
$$

| $x$ | $f(x)$ | Hvorfor er punktet med? |
|---|---:|---|
| $-2$ | $-9$ | Venstre endepunkt |
| $-1/3$ | $32/27$ | Vannrett tangent |
| $1$ | $0$ | Vannrett tangent |
| $2$ | $3$ | Høyre endepunkt |

Punktet $x=-1/3$ er en lokal topp fordi $f''(-1/3)=6(-1/3)-2=-4$. Den ligger på omtrent $1{,}19$, lavere enn høyden $3$ helt til høyre. Den globale minimumsverdien er $-9$ og den globale maksimumsverdien er $3$.

I koden er `kandidater` den første kolonnen i tabellen. NumPy regner ut $f$ for alle fire i ett kall. Hvilke to prikker venter du å finne øverst og nederst?

```{.pyodide-python}
#| label: felles-extrema-interval-extremes
import numpy as np
import matplotlib.pyplot as plt

def f(x):
    return x**3 - x**2 - x + 1

a, b = -2, 2
kandidater = np.array([a, -1/3, 1, b])
verdier = f(kandidater)
print("Minste verdi:", verdier.min())
print("Største verdi:", verdier.max())

x = np.linspace(a, b, 121)
plt.plot(x, f(x))
plt.plot(kandidater, verdier, "ro")
plt.xlabel("x")
plt.ylabel("f(x)")
plt.show()
```

Bytt høyre endepunkt fra `2` til `1.5`. Nå er $f(1{,}5)=0{,}625$. Hvorfor blir den lokale toppen nå også høyest på hele intervallet?

### Eksempel 2 – hva om endepunktene mangler?

Se på $f(x)=1/x$ for $0<x<1$. Velg for eksempel $x=1/2$. Da er verdien $2$.

- Vil du ha en større verdi? Halver $x$. Da dobler du funksjonsverdien.
- Vil du ha en mindre verdi? Flytt $x$ halvveis mot $1$. Da blir nevneren større.

Begge grepene virker for **hvert eneste** tillatte $x$. Derfor finnes verken en største eller en minste verdi. Dette intervallet er åpent, så ekstremalverdisetningen gir oss ingen garanti.

#### Ukesoppgave · Sykkelveien {#bike-minimum}

**Hvor bør vi måle tettere?**

Finn det laveste av de fem merkene langs veikanten ved hjelp av målingene i koden. En ingeniør foreslår en glatt modell for høyden i millimeter når $x$ er avstanden i meter,

$$
H(x)=1000+5(x-1{,}8)^2,\qquad 0\le x\le 4.
$$

Hvor har modellen sitt minimum? Sjekk så hvor godt modellen passer til de fem simulerte målingene. Hva betyr et positivt avvik her?

```{.pyodide-python}
#| label: felles-extrema-bike-minimum
#| task: "Sammenlign fem målte høyder i mm med H(x) = 1000 + 5*(x - 1.8)**2 for x fra 0 til 4 m. Finn minimum og tolk avvik og avrunding. Vurder om målinger ved 1.6, 1.8 og 2.0 m med en oppløsning på én mm skiller høydene."
#| feedback-policy: measurement-study
import numpy as np

x = np.array([0, 1, 2, 3, 4])
h = np.array([1016, 1004, 1000, 1007, 1024])
modell = 1000 + 5*(x - 1.8)**2
avvik = h - modell
print("Målt minus modell (mm):", np.round(avvik, 1))
print("Største absolutte avvik (mm):", round(np.max(abs(avvik)), 1))
```

Hvilket merke gir størst absolutt avvik? Kan avrunding til nærmeste millimeter alene forklare avviket?

Kommunen vil måle på nytt ved 1,6 m, 1,8 m og 2,0 m. Bytt ut den første tallrekken i koden med disse tre avstandene. Fjern linjene fra og med `avvik =` og skriv ut `modell`. Sammenlign høydene før og etter avrunding til nærmeste millimeter. Hva vil du anbefale kommunen å gjøre?

### Fra et intervall til et område {#two-variables}

Se for deg et rektangel på et kart. Hele randen er med, og vi kan tegne en sirkel rundt hele området. Vi sier at området er *lukket og begrenset*, eller *kompakt*.

Ekstremalverdisetningen gjelder også her. En kontinuerlig funksjon på et slikt område har en største og en minste verdi, så lenge området inneholder minst ett punkt.

Nå er randen fire hele linjestykker. Hvordan kan vi sjekke uendelig mange punkter? Langs venstre side er $x$ fast. Bare $y$ varierer. Da har vi akkurat et problem med **én variabel** på et lukket intervall. Vi tar én side om gangen og får med hjørnene som endepunkter.

### Eksempel 3 – finn alle kandidatene i et rektangel {#quadratic-example}

Vi leter etter største og minste verdi av

$$
f(x,y)=x^2-2xy+2y^2-2y+1
$$

på rektangelet $0\leq x\leq 3$, $0\leq y\leq 2$. Tegn det på et ark. Merk av hvert punkt etter hvert som du finner det.

#### Inne i rektangelet

Polynomet har ingen spisser. Vi setter begge de partiellderiverte lik null.

$$
\begin{aligned}
f_x&=2x-2y=0,\\
f_y&=-2x+4y-2=0.
\end{aligned}
$$

Den første ligningen gir $x=y$. Sett $y$ inn for $x$ i den andre. Da får vi $-2y+4y-2=0$, altså $y=1$. Punktet $(1,1)$ ligger inne i rektangelet. Vi skriver det på listen.

#### Langs venstre side

Her er $x=0$. Alle ledd med $x$ forsvinner. Vi gir uttrykket som står igjen, navnet $g$.

$$
\begin{aligned}
g(y)&=f(0,y)=2y^2-2y+1,\qquad 0\leq y\leq 2,\\
g'(y)&=4y-2.
\end{aligned}
$$

Ligningen $4y-2=0$ gir $y=1/2$. Det ligger på siden. Vi tar med $(0,1/2)$ og begge endepunktene $(0,0)$ og $(0,2)$.

#### De tre andre sidene

Prøv den øverste siden på egen hånd. Husk at $-2xy$ blir $-4x$ når du setter $y=2$.

```{.math-exercise}
#| label: felles-extrema-top-edge
#| partial-credit: true
#| vars: x
#| field-labels: Funksjon langs øverste side, x der den deriverte er null
Sett $y=2$ i $f(x,y)=x^2-2xy+2y^2-2y+1$.
$f(x,2)=$ __[x**2-4*x+5]
Den deriverte langs siden er null ved $x=$ _[2].
```

Her er oversikten. Et punkt som faller utenfor siden, skal vi stryke. Et hjørne holder det å ta med én gang.

::: {.table-responsive}
| Side | Uttrykk langs siden | Derivert | Hvor er den null? |
|---|---|---|---|
| $x=0$ | $2y^2-2y+1$ | $4y-2$ | $(0,1/2)$ |
| $x=3$ | $2y^2-8y+10$ | $4y-8$ | $(3,2)$, et hjørne |
| $y=0$ | $x^2+1$ | $2x$ | $(0,0)$, et hjørne |
| $y=2$ | $x^2-4x+5$ | $2x-4$ | $(2,2)$ |
:::

#### Sammenlign høydene

Vi har ett punkt inne i rektangelet, to punkter på sidene mellom hjørnene og fire hjørner. Vi setter alle sju inn i $f$.

| Plassering | Punkt | Høyde |
|---|---|---:|
| Inne i området | $(1,1)$ | $0$ |
| På venstre side | $(0,1/2)$ | $1/2$ |
| På øverste side | $(2,2)$ | $1$ |
| Hjørne | $(0,0)$ | $1$ |
| Hjørne | $(0,2)$ | $5$ |
| Hjørne | $(3,0)$ | $10$ |
| Hjørne | $(3,2)$ | $2$ |

Største verdi er $10$ i $(3,0)$. Minste verdi er $0$ i $(1,1)$. Vi kan sjekke minimumet ved å skrive $f=(x-y)^2+(y-1)^2$. Ingen av kvadratene kan bli negative. Begge blir null når $x=y=1$.

I koden står koordinatene på hver sin linje. Les tallene som står rett over hverandre som ett punkt. Hvilke verdier går vi glipp av hvis vi bare sjekker hjørnene?

```{.pyodide-python}
#| label: felles-extrema-rectangle-extremes
import numpy as np
import matplotlib.pyplot as plt

def f(x, y):
    return x**2 - 2*x*y + 2*y**2 - 2*y + 1

x = np.array([1, 0,   2, 0, 0, 3, 3])
y = np.array([1, 0.5, 2, 0, 2, 0, 2])
verdier = f(x, y)
print("Alle kandidatene:", verdier)
print("Bare hjørnene:", verdier[3:])

X, Y = np.meshgrid(np.linspace(0, 3, 49), np.linspace(0, 2, 49))
ax = plt.axes(projection="3d")
ax.plot_surface(X, Y, f(X, Y), alpha=0.6)
ax.plot(x, y, verdier, "ro", zorder=5)
ax.set(xlabel="x", ylabel="y", zlabel="Høyde")
plt.show()
```

`verdier[3:]` begynner på plass nummer fire fordi Python teller fra null. Blant hjørnene er den minste verdien $1$. Bare å sjekke hjørnene ville gitt oss feil minimum.

### Eksempel 4 – en spiss og en rund kant {#square-root-example}

Vi bytter ut rektangelet med en skive med radius $2$. Det betyr at $x^2+y^2\leq 4$. Vi skal finne største og minste verdi av

$$
f(x,y)=\sqrt{2x^2+y^2}.
$$

**Inne i skiven.** Langs $x$-aksen er $f(x,0)=\sqrt{2}|x|$. Grafen har form som en V. I spissen i origo mangler den deriverte. Det er akkurat her vi får den minste verdien $0$, siden kvadratroten alltid er minst null.

I alle andre indre punkter kan vi derivere. Kjerneregelen gir

$$
f_x=\frac{2x}{\sqrt{2x^2+y^2}},\qquad
f_y=\frac{y}{\sqrt{2x^2+y^2}}.
$$

For at begge brøkene skal bli null, må begge tellerne være null. Da er vi tilbake i origo, der brøkene er udefinerte. Vi har ingen flere kandidater i det indre.

**På sirkelen.** Her har vi likhet, $x^2+y^2=4$. Vi bruker den til å fjerne $y$.

$$
f(x,y)=\sqrt{x^2+(x^2+y^2)}=\sqrt{x^2+4}.
$$

```{.math-exercise}
#| label: felles-extrema-boundary-minimum
#| partial-credit: true
#| field-labels: Minste verdi langs sirkelen, Minste verdi i hele skiven
På sirkelen er $-2\leq x\leq 2$. Hvor liten kan $\sqrt{x^2+4}$ bli?
Minste verdi langs sirkelen er _[2].
Minste verdi på hele skiven er _[0].
```

På randen er høyden minst når $x=0$, altså i $(0,2)$ og $(0,-2)$. Størst høyde får vi når $x^2=4$, altså i $(2,0)$ og $(-2,0)$. Der er høyden $\sqrt{8}$.

For å tegne skiven lar vi avstanden $r$ fra sentrum gå fra $0$ til $2$. Vinkelen går én hel runde. Koden tegner en mørk kurve langs randen. Hvor mange ulike steder når den sin største høyde på én runde?

```{.pyodide-python}
#| label: felles-extrema-disk-extremes
import numpy as np
import matplotlib.pyplot as plt

radius = 2
r = np.linspace(0, radius, 41)
vinkel = np.linspace(0, 2*np.pi, 97)
R, V = np.meshgrid(r, vinkel)
X, Y = R*np.cos(V), R*np.sin(V)
Z = np.sqrt(2*X**2 + Y**2)

ax = plt.axes(projection="3d")
ax.plot_surface(X, Y, Z, alpha=0.6)
# Siste kolonne følger randen, der r er størst.
ax.plot(X[:, -1], Y[:, -1], Z[:, -1], color="navy", zorder=5)
ax.set(xlabel="x", ylabel="y", zlabel="Høyde")
plt.show()
print("Hele skiven:", Z.min(), Z.max())
print("Bare randen:", Z[:, -1].min(), Z[:, -1].max())
```

Endre `radius` fra `2` til `1`. Hvilke av de fire tallene halveres? Forklar hvorfor minimumet på hele skiven fortsatt ligger i spissen.
