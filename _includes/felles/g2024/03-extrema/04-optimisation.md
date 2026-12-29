::: {.lesson-jumps}
[Intervall](#one-variable) · [Område](#two-variables) · [Rektangel](#quadratic-example) · [Skive](#square-root-example)
:::

### Må det høyeste punktet være en topp?

En tomt ligger i en jevn motbakke. Du går oppover helt til gjerdet. Bak gjerdet fortsetter bakken å stige. Likevel står du nå på det høyeste stedet på tomta.

Å finne største eller minste mulige verdi kaller vi *optimering*. Når vi skal finne den største verdien på **hele** tomta, må vi undersøke gjerdet også. Kanten av området kalles *randen*.

#### Hva kan vi si om randen? {#survey-edge}

På [tomta med 20 målepunkter](felles-01-surfaces.qmd#measured-peak) lå den største avlesningen i det nordøstre hjørnet. Der målte vi 10,72 m. Kan vi bruke fire naboer til å vise at gradienten er null der? Tegn inn én ekstra måling langs gjerdet som ville endret konklusjonen om hvor det er høyest.

Vi kan altså finne den største avlesningen uten å vite hvor toppen er. Når vi har en formel, kan vi undersøke hele området. Når vi bare har målinger, kan vi [prøve et lokalt anslag på et nytt sted](felles-04-taylor.qmd#prediction-errors).

### Begynn med én variabel {#one-variable}

Følg en rett sti opp bakken fra det ene gjerdet til det andre. Langs stien trenger vi bare én variabel for å angi hvor vi er. For $f(x)=x$ på intervallet $[0,5]$ er stigningen $1$ hele veien. Likevel finner vi den minste verdien ved $x=0$ og den største ved $x=5$. Her består randen av to endepunkter.

En kontinuerlig funksjon på et lukket, begrenset intervall $[a,b]$ har alltid en største og en minste verdi. Dette kalles *ekstremalverdisetningen*. «Lukket» betyr at vi tar med begge endepunktene. «Begrenset» betyr at intervallet har endelig lengde.

Vi lager en liste over mulige steder, kalt *kandidater*.

1. Finn punktene inne i intervallet der $f'(x)=0$.
2. Ta med steder inne i intervallet der den deriverte mangler, for eksempel en spiss.
3. Ta med endepunktene.
4. Regn ut **funksjonsverdiene** på listen og sammenlign dem.

#### Eksempel 1 – når endepunktet ligger høyest

På intervallet $[-2,2]$ har $f(x)=x^3-x^2-x+1$ en lokal topp ved $x=-1/3$. Likevel er $f(2)=3$ større enn $f(-1/3)=32/27$. Hva skjer hvis vi flytter det høyre endepunktet?

::: {.reading-step title="Gå i dybden · Finn og sammenlign alle kandidatene på intervallet"}

Deriver og faktoriser.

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

Ved $x=-1/3$ er $f''(-1/3)=-4$. Her har vi en lokal topp. Den ligger på omtrent $1{,}19$, lavere enn høyden $3$ helt til høyre. Den globale minimumsverdien er $-9$ og den globale maksimumsverdien er $3$.

:::

```{.math-exercise}
#| label: felles-extrema-shorter-interval
#| partial-credit: true
#| field-labels: Verdi i høyre endepunkt, x der funksjonen er størst
Hvor er $f(x)=x^3-x^2-x+1$ størst på intervallet $-2\le x\le 3/2$?
De stasjonære punktene har $x=-1/3$ og $x=1$. Sammenlign verdiene der med verdiene i begge endepunktene.
$f(3/2)=$ _[5/8]
Funksjonen er størst ved $x=$ _[-1/3].
```

I koden inneholder `kandidater` de to endepunktene og de to stasjonære punktene. NumPy regner ut $f$ for alle fire i ett kall. Kjør først med `b` lik `2` og bytt så til `1.5`. Hvilken av prikkene flytter seg?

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

Forklar hvordan maksimumet kan endre seg selv om formelen for $f$ er den samme.

I [ukesoppgaven om sykkelveien](#bike-minimum) kan du sammenligne det laveste punktet i en modell med det laveste punktet vi har målt.

::: {.reading-step title="Gå i dybden · Eksempel 2 – hva om endepunktene mangler?"}

Se på $f(x)=1/x$ for $0<x<1$. Velg for eksempel $x=1/2$. Da er verdien $2$.

- Vil du ha en større verdi? Halver $x$. Da dobler du funksjonsverdien.
- Vil du ha en mindre verdi? Flytt $x$ halvveis mot $1$. Da blir nevneren større.

Begge grepene virker for **hvert eneste** tillatte $x$. Derfor finnes verken en største eller en minste verdi. Dette intervallet er åpent, så ekstremalverdisetningen gir oss ingen garanti.
:::

### Fra et intervall til et område {#two-variables}

Se for deg et rektangel på et kart. Hele randen er med, og vi kan tegne en sirkel rundt hele området. Vi sier at området er *lukket og begrenset*, eller *kompakt*.

Ekstremalverdisetningen gjelder også her. En kontinuerlig funksjon på et slikt område har en største og en minste verdi, så lenge området inneholder minst ett punkt.

For å finne verdiene lager vi igjen en liste med kandidater.

1. **Inne i området** finner vi de stasjonære punktene og punktene der funksjonen ikke er differensierbar, for eksempel spisser.
2. **På randen** undersøker vi én del av kanten om gangen. På et rektangel med sider langs aksene varierer bare én koordinat på hver side. Da kan vi bruke metoden for ett intervall.
3. **Til slutt** sammenligner vi høydene i alle kandidatene. Husk hjørnene. De er endepunktene på sidene.

### Hvilke punkter må vi sjekke? {#quadratic-example}

På et rektangel kan det laveste punktet ligge mellom to hjørner eller inne i området. Tegn en skisse. I oppgaven under er $(1,1)$ bunnpunktet. På randen trenger vi de fire hjørnene og punktene $(0,1/2)$ og $(2,2)$. Regn ut høydene og sammenlign.

:::: {.reading-step title="Gå i dybden · Eksempel 3 – finn kandidatene på et rektangel"}

Vi leter etter største og minste verdi av

$$
f(x,y)=x^2-2xy+2y^2-2y+1
$$

på rektangelet $0\leq x\leq 3$, $0\leq y\leq 2$. Tegn det på et ark. Merk av hvert punkt etter hvert som du finner det.

#### 1. Finn kandidatene i det indre

Polynomet har ingen spisser. Vi setter begge de partiellderiverte lik null.

$$
\begin{aligned}
f_x&=2x-2y=0,\\
f_y&=-2x+4y-2=0.
\end{aligned}
$$

Den første ligningen gir $x=y$. Sett $y$ inn for $x$ i den andre. Da får vi $-2y+4y-2=0$, altså $y=1$. Punktet $(1,1)$ ligger inne i rektangelet. Vi skriver det på listen.

#### 2. Undersøk randen

Vi begynner på venstre side. Her er $x=0$, så alle ledd med $x$ forsvinner. Vi gir uttrykket som står igjen, navnet $g$.

$$
\begin{aligned}
g(y)&=f(0,y)=2y^2-2y+1,\qquad 0\leq y\leq 2,\\
g'(y)&=4y-2.
\end{aligned}
$$

Ligningen $4y-2=0$ gir $y=1/2$. Det ligger på siden. Vi tar med $(0,1/2)$ og begge endepunktene $(0,0)$ og $(0,2)$.

Gjør det samme på de tre andre sidene. På den øverste siden setter vi $y=2$ og får

$$
f(x,2)=x^2-4x+8-4+1=x^2-4x+5.
$$

Deriver med hensyn på $x$. Da gir $2x-4=0$ kandidaten $(2,2)$. Her er alle fire sidene samlet. Vi tar bare med punkter som ligger på siden, og teller hvert hjørne én gang.

::: {.table-responsive}
| Side | Uttrykk langs siden | Derivert | Hvor er den null? |
|---|---|---|---|
| $x=0$ | $2y^2-2y+1$ | $4y-2$ | $(0,1/2)$ |
| $x=3$ | $2y^2-8y+10$ | $4y-8$ | $(3,2)$, et hjørne |
| $y=0$ | $x^2+1$ | $2x$ | $(0,0)$, et hjørne |
| $y=2$ | $x^2-4x+5$ | $2x-4$ | $(2,2)$ |
:::

#### 3. Sammenlign høydene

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

::::

```{.math-exercise}
#| label: felles-extrema-corner-minimum
#| partial-credit: true
#| field-labels: Feil med bare hjørnene, Feil med hele randen
Høyden er $f(x,y)=x^2-2xy+2y^2-2y+1$ på rektangelet $0\le x\le 3$, $0\le y\le 2$.
Vi vil anslå den minste høyden. Sammenlign hvert anslag med den faktiske høyden i bunnpunktet $(1,1)$.
Hvor mye for høyt blir anslaget hvis vi bare undersøker de fire hjørnene? _[1]
Hvor mye for høyt blir det hvis vi undersøker hele randen, men hopper over det indre? _[1/2]
```

::: {.reading-step title="Gå i dybden · Hva overser vi hvis vi bare sjekker hjørnene?"}

Hvorfor går det bedre å bruke bare hjørnene når vi skal finne maksimumet i dette eksemplet?

I koden står koordinatene på hver sin linje. Les tallene som står rett over hverandre som ett punkt. De fire siste punktene er hjørnene. Sammenlign den minste verdien i de to utskriftene.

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
ax.view_init(elev=42, azim=-60)
ax.plot_surface(X, Y, f(X, Y), alpha=0.6)
ax.plot(x, y, verdier, "ro", zorder=5)
ax.set(xlabel="x", ylabel="y", zlabel="Høyde")
plt.show()
```

`verdier[3:]` begynner på plass nummer fire fordi Python teller fra null. Hvorfor gir det mening å undersøke sidene i tillegg til hjørnene og det indre punktet?
:::

#### Prøv selv på en ny flate

```{.math-exercise}
#| label: felles-extrema-top-edge
#| partial-credit: true
#| vars: x
#| field-labels: Funksjon langs øverste side, x der den deriverte er null
Vi undersøker $g(x,y)=x^2-xy+y^2$ på kvadratet $0\le x\le 3$, $0\le y\le 3$.
På den øverste siden er $y=3$. Skriv funksjonen der som et uttrykk i $x$.
$g(x,3)=$ __[x**2-3*x+9]
Den deriverte langs siden er null ved $x=$ _[3/2].
```

### Hva endrer seg når kanten er rund? {#square-root-example}

På en sirkel med radius $r$ kan vi bruke $x^2+y^2=r^2$. Da er $2x^2+y^2=x^2+r^2$. Hvor lite og hvor stort kan $x^2$ bli på sirkelen? Husk at en spiss i midten av skiven også kan gi et minimum.

::: {.reading-step title="Gå i dybden · Eksempel 4 – en spiss og en rund kant"}

Hva gjør vi når ingen av koordinatene er fast langs kanten? Vi prøver på en skive med radius $2$. Det betyr at $x^2+y^2\leq 4$. Vi skal finne største og minste verdi av

$$
f(x,y)=\sqrt{2x^2+y^2}.
$$

#### 1. Finn kandidatene i det indre

Langs $x$-aksen er $f(x,0)=\sqrt{2}|x|$. Grafen har form som en V. I spissen i origo mangler den deriverte. Det er akkurat her vi får den minste verdien $0$, siden kvadratroten alltid er minst null.

I alle andre indre punkter kan vi derivere. Kjerneregelen gir

$$
f_x=\frac{2x}{\sqrt{2x^2+y^2}},\qquad
f_y=\frac{y}{\sqrt{2x^2+y^2}}.
$$

For at begge brøkene skal bli null, må begge tellerne være null. Da er vi tilbake i origo, der brøkene er udefinerte. Vi har ingen flere kandidater i det indre.

#### 2. Undersøk randen

På sirkelen har vi likhet, $x^2+y^2=4$. Vi bruker den til å fjerne $y$.

$$
f(x,y)=\sqrt{x^2+(x^2+y^2)}=\sqrt{x^2+4}.
$$

Langs sirkelen er $-2\leq x\leq 2$. Kvadratet $x^2$ varierer derfor fra $0$ til $4$.

- Minst høyde på randen får vi når $x=0$. Punktene $(0,2)$ og $(0,-2)$ gir høyden $\sqrt{4}=2$.
- Størst høyde på randen får vi når $x^2=4$. Punktene $(2,0)$ og $(-2,0)$ gir høyden $\sqrt{8}$.

#### 3. Sammenlign høydene

Husk spissen inne i skiven. Hele skiven har minste verdi $0$ i origo og største verdi $\sqrt{8}$ i de to punktene på $x$-aksen.

:::

```{.math-exercise}
#| label: felles-extrema-unit-circle-heights
#| partial-credit: true
#| field-labels: Minste høyde på sirkelen, Største høyde på sirkelen
Finn ekstremalverdiene til $f(x,y)=\sqrt{2x^2+y^2}$ langs sirkelen $x^2+y^2=1$. Skriv kvadratrøtter med sqrt, for eksempel sqrt(3).
Minste høyde er _[1].
Største høyde er _[sqrt(2)].
```

::: {.reading-step title="Gå i dybden · Endre radius og følg høyden langs kanten"}

For å tegne skiven lar vi avstanden $r$ fra sentrum gå fra $0$ til $2$. Vinkelen går én hel runde. Koden tegner en mørk kurve langs randen.

Kjør først med `radius = 2` og deretter med `radius = 1`. Sammenlign de to utskriftene for randen.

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

Hvilke av de fire tallene endrer seg? Forklar hvorfor minimumet på hele skiven fortsatt ligger i spissen.
:::

#### Prøv selv på en større skive

```{.math-exercise}
#| label: felles-extrema-boundary-minimum
#| partial-credit: true
#| field-labels: Minste verdi langs sirkelen, Minste verdi på hele skiven
Flaten har høyden $g(x,y)=4+\sqrt{2x^2+y^2}$. Finn den minste høyden først på kanten av en skive med radius $3$ og så på hele skiven.
Langs sirkelen $x^2+y^2=9$ er den _[7].
På hele skiven $x^2+y^2\leq 9$ er den _[4].
```

Gå tilbake til [gjerdet rundt tomta](#survey-edge). Hvilke steder ville du undersøkt først hvis du bare fikk gjøre to nye målinger? Begrunn valget.
