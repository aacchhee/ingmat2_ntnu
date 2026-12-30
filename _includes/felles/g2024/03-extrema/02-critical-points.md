::: {.lesson-jumps}
[Null stigning](#zero-gradient) · [Tre former](#local-minimum) · [Utforsk snitt](#saddle-slices) · [Når testen svikter](#inconclusive-test)
:::

### Topp eller bunn?

Tenk deg at du står i et fjellpass. Veien stiger opp til passet og faller ned på den andre siden. Går du av veien, stiger terrenget opp mot en fjelltopp på hver side.

Sett fra veien står du på en topp. Sett fra stien mellom fjelltoppene står du i en bunn. I [kapittel 2](felles-02-partials.qmd#gradient) brukte vi gradienten til å finne den bratteste veien opp. Hva kan vi si om terrenget når gradienten er null?

### Når begge stigningene er null {#zero-gradient}

Tenk først på en glatt vei. I et toppunkt midt på veien er tangenten vannrett. Den deriverte er null. Det samme gjelder i et bunnpunkt.

La nå $f(x,y)$ være høyden i et landskap. Legg to veier gjennom det samme punktet.

- Følg først en vei parallelt med $x$-aksen. Da holder du $y$ fast. Stigningen er $f_x$.
- Følg så en vei parallelt med $y$-aksen. Nå holder du $x$ fast. Stigningen er $f_y$.

På en glatt topp inne i området må **begge** veiene være vannrette i punktet. Det samme gjelder i en glatt bunn. Vi leter derfor etter løsninger av to ligninger samtidig,

$$
f_x(x,y)=0,\qquad f_y(x,y)=0.
$$

De to tallene utgjør [gradienten](felles-02-partials.qmd#gradient). Når begge er null, skriver vi $\nabla f=(0,0)$. Hvis funksjonen er differensierbar i et slikt indre punkt, kaller vi det et *stasjonært punkt*. Der er tangentplanet vannrett.

Her bruker vi også *kritisk punkt* om et stasjonært punkt. I noen framstillinger omfatter «kritiske punkter» også spisser og punkter på kanten. Vi undersøker alle disse i [3.4 Optimering](#optimisation).

### Tre former med vannrett tangentplan {#local-minimum}

Vi har funnet ut **hvor** vi skal lete. For å avgjøre **hva slags punkt** vi har, må vi sammenligne høyden der med høydene like ved.

#### Bunn – en skål som er flyttet

Husker du [skålen fra kapittel 1](felles-01-surfaces.qmd#several-variables) med $z=x^2+y^2$? Begge kvadratene er minst i origo, altså i $(0,0)$. Denne gangen lar vi flaten fortsette uten kant, slik at vi kan bruke alle verdier av $x$ og $y$. Flytt nå skålen 2 cm til høyre langs $x$-aksen og løft den 3 cm. Vi måler alle lengdene i centimeter.

$$
f(x,y)=(x-2)^2+y^2+3.
$$

Bunnen ligger i $(2,0)$ og har høyde $3$ cm. Begge kvadratene er null der og kan aldri bli negative.

::: {.reading-step title="Gå i dybden · Finn bunnen ved å derivere"}

Hvor er bunnen nå? Vi kan finne den med oppskriften over.

1. Deriver med hensyn på $x$. Da er $y^2+3$ konstant, så $f_x=2(x-2)$.
2. Deriver med hensyn på $y$. Da er $(x-2)^2+3$ konstant, så $f_y=2y$.
3. Løs $2(x-2)=0$ og $2y=0$. Vi får $x=2$ og $y=0$.
4. Sett tallene inn i **selve funksjonen**. Vi får $f(2,0)=0^2+0^2+3=3$.

**Punktet** er $(2,0)$. **Høyden** er $3$ cm. Begge kvadratene er alltid større enn eller lik null. Dermed kan ingen andre punkter gi en lavere verdi.

:::

Et *lokalt minimum* betyr at ingen punkter i nærheten har lavere verdi. Her gjelder det på hele flaten. Da har vi også et *globalt minimum*.

::: {.reading-step title="Gå i dybden · Hva skjer når vi flytter målepunktene?"}

I koden er `X` og `Y` koordinatene til punktene i et rutenett. `Z.min()` finner den laveste høyden blant disse punktene. Hva må til for at koden skal finne den nøyaktige bunnhøyden?

```{.pyodide-python}
#| label: felles-extrema-local-minimum
import numpy as np
import matplotlib.pyplot as plt

akse = np.linspace(-3, 3, 49)
X, Y = np.meshgrid(akse, akse)
Z = (X - 2)**2 + Y**2 + 3

print("Laveste høyde i cm:", Z.min())
ax = plt.axes(projection="3d")
ax.plot_surface(X, Y, Z, alpha=0.7)
ax.set(xlabel="x (cm)", ylabel="y (cm)", zlabel="Høyde (cm)")
plt.show()
```

Bytt `49` til `48`. Hvorfor blir den laveste høyden litt større enn $3$? Undersøk hvor $0$ ligger i forhold til de to midterste punktene på $y$-aksen.

:::

```{.math-exercise}
#| label: felles-extrema-shifted-bowl
#| partial-credit: true
#| field-labels: x-koordinat i cm, y-koordinat i cm, Minste høyde i cm
En skål har høyden $g(x,y)=(x+1)^2+(y-4)^2+6$. Alle mål er i centimeter.
Hvor ligger bunnen, og hvor høyt ligger den?
$x=$ _[-1] cm og $y=$ _[4] cm
Minste høyde er _[6] cm.
```

#### Topp – snu skålen opp ned {#local-maximum}

For $f(x,y)=-x^2-y^2$ er $f_x=-2x$ og $f_y=-2y$. Begge er null i origo. Nå gir hvert kvadrat et fratrekk. Ingen høyde blir større enn $f(0,0)=0$.

Origo gir et *lokalt maksimum* fordi ingen punkter i nærheten ligger høyere. Det er også et globalt maksimum.

```{.math-exercise}
#| label: felles-extrema-raised-peak
#| partial-credit: true
#| field-labels: Toppens x-koordinat, Toppens y-koordinat, Største høyde
Vi løfter flaten $z=-x^2-y^2$ slik at den nye høyden er $z=5-x^2-y^2$.
Hvor er toppen etter løftet?
$x=$ _[0] og $y=$ _[0]
Største høyde er _[5].
```

::: {.reading-step title="Gå i dybden · Flytt toppen i Python"}

Kjør koden først slik den står. Legg så til `5` i uttrykket for `Z`. Hvilken del av svaret ditt kan du sjekke med `Z.max()`?

```{.pyodide-python}
#| label: felles-extrema-local-maximum
import numpy as np
import matplotlib.pyplot as plt

akse = np.linspace(-3, 3, 49)
X, Y = np.meshgrid(akse, akse)
Z = -X**2 - Y**2

print("Største høyde i rutenettet:", Z.max())
ax = plt.axes(projection="3d")
ax.plot_surface(X, Y, Z)
ax.set(xlabel="x", ylabel="y", zlabel="Høyde")
plt.show()
```

Forklar det du ser, ved å sammenligne de partiellderiverte før og etter løftet.
:::

#### Sadel – tilbake til fjellpasset {#saddle-point}

Bytt fortegn på bare ett av kvadratene. For $f(x,y)=x^2-y^2$ er $f_x=2x$ og $f_y=-2y$. Begge er null i origo. Vi prøver et lite skritt $t$ langs hver akse.

| Vei fra origo | Høyde etter skrittet | For $t\ne 0$ |
|---|---|---|
| Langs $x$-aksen | $f(t,0)=t^2$ | Høyere enn $0$ |
| Langs $y$-aksen | $f(0,t)=-t^2$ | Lavere enn $0$ |

I koden regner vi ut $f(t,0)$ og $f(0,t)$. Hva skjer med høydeforskjellene når du tar et ti ganger kortere skritt? Prøv først `t = 1`, så `0.1` og `0.01`.

```{.pyodide-python}
#| label: felles-extrema-saddle-sections
def f(x, y):
    return x**2 - y**2

t = 1
print("Langs x-aksen:", f(t, 0))
print("Langs y-aksen:", f(0, t))
```

Høydeforskjellene blir mindre, men fortegnene holder seg. Uansett hvor nær origo vi ser, finner vi punkter som ligger høyere og punkter som ligger lavere. Et slikt stasjonært punkt kaller vi et *sadelpunkt*.

### Utforsk snittene i de tre flatene {#saddle-slices}

I figuren kan du velge tallene $a$ og $c$ i $z=ax^2+cy^2$. Kurven langs hver akse kaller vi et *snitt*. Den heltrukne kurven følger $x$-aksen. Den stiplede følger $y$-aksen. Start med $a=1$ og $c=-1$.

1. Hold $a=1$ fast. Hvilke verdier av $c$ får begge snittene til å bøye oppover?
2. Sett $c=0$. Følg $y$-aksen. Hvor mange steder har du nå den laveste høyden?
3. Still inn en topp. Hvilket fortegn valgte du for hvert tall?

{{< include /_includes/felles/g2024/03-extrema/explore.html >}}

**Les av høydeaksen.** Sett $a=c=2$ i figuren. Begge snittene er synlige i hele lengden, men hjørnene av flaten mangler. Hvorfor?

```{.math-exercise}
#| label: felles-extrema-corner-height
#| partial-credit: true
#| field-labels: Høyde ved enden av snittet, Høyde i hjørnet
Flaten $z=2x^2+2y^2$ ligger over kvadratet $-1\le x\le 1$, $-1\le y\le 1$. Finn to høyder langs kanten.
Der snittet langs $x$-aksen slutter i $(1,0)$, er $z=$ _[2].
I hjørnet $(1,1)$ er $z=$ _[4].
```

Sammenlign høydene med det romfiguren kan vise, fra $-2$ til $2$.

#### Hva forteller de andrederiverte?

Langs $x$-aksen har vi $z=ax^2$. Deriver én gang og få $2ax$. Deriver én gang til og få $2a$. Langs $y$-aksen får vi på samme måte $2c$ som andrederivert. Det er disse to tallene du finner på hoveddiagonalen i hessematrisen, fra øverst til venstre til nederst til høyre,

$$
H=\begin{pmatrix}2a&0\\0&2c\end{pmatrix}.
$$

| Fortegn for $2a$ og $2c$ | Snittene | Form i origo |
|---|---|---|
| Begge positive | Begge bøyer oppover | Bunn |
| Begge negative | Begge bøyer nedover | Topp |
| Ulike fortegn | Ett bøyer oppover og ett nedover | Sadel |

Når $a=1$ og $c=0$, er høyden $x^2$ uansett hva $y$ er. Hele $y$-aksen er da bunnen av en dal.

Tallet $\Delta$ i figuren er her produktet av de to tallene på diagonalen. I [3.3](#second-derivative-test) bruker vi det til å kjenne igjen en sadel også når den ligger på skrå.

```{.math-exercise}
#| label: felles-extrema-axis-curvature
#| partial-credit: true
#| field-labels: Andrederivert langs x, Andrederivert langs y
Finn de rene andrederiverte til $f(x,y)=-2x^2+y^2$, én langs hver akse.
$f_{xx}=$ _[-4] og $f_{yy}=$ _[2]
```

::: {.reading-step title="Gå i dybden · Tegn snittene i Python"}

Tegn $z=ax^2+cy^2$ med $a=-2$ og $c=1$. Hvilket av snittene krummer mest i origo? Bytt bare fortegn på `a` og forklar hva som skjer med origo.

```{.pyodide-python}
#| label: felles-extrema-saddle-surface
import numpy as np
import matplotlib.pyplot as plt

a, c = -2, 1
akse = np.linspace(-2, 2, 49)
X, Y = np.meshgrid(akse, akse)
Z = a*X**2 + c*Y**2

ax = plt.axes(projection="3d")
ax.view_init(elev=55, azim=-60)
ax.plot_surface(X, Y, Z, alpha=0.55)
ax.plot(akse, 0*akse, a*akse**2, label="y = 0")
ax.plot(0*akse, akse, c*akse**2, "--", label="x = 0")
ax.set(xlabel="x", ylabel="y", zlabel="Høyde")
ax.legend()
plt.show()
```

Ta like lange skritt langs de to aksene. Hvordan henger høydeendringene sammen med fortegnene og størrelsen på de andrederiverte?
:::

### Når alle de andrederiverte er null {#inconclusive-test}

Hvis alle de andrederiverte er null, gir de oss ingen avgjørelse. Da må vi undersøke selve funksjonen. Hva skjer hvis de to snittene langs aksene ser like ut, men flaten [bøyer av på skrå](#hessian)?

::: {.reading-step title="Gå i dybden · Topp, bunn eller sadel med samme hessematrise"}

Sammenlign disse tre funksjonene. I origo er alle de første og andre partiellderiverte null.

| Funksjon | Hva kan verdiene bli? | Punktet i origo |
|---|---|---|
| $x^4+y^4$ | Alltid minst $0$ | Bunn |
| $-x^4-y^4$ | Alltid høyst $0$ | Topp |
| $x^3+y^3$ | Både positive og negative | Sadel |

Vi får tre forskjellige svar. Når testen ikke avgjør typen, kan vi noen ganger lese den av formelen. I den siste raden holder det å undersøke $x$-aksen. Hva skjer når du går like langt til venstre som til høyre?

```{.pyodide-python}
#| label: felles-extrema-flat-point
def g(x, y):
    return x**3 + y**3

for x in [-0.1, 0, 0.1]:
    print(x, g(x, 0))
```

Bytt begge eksponentene fra `3` til `4`. Verdiene langs aksen viser nå en bunn. At det er en bunn på **hele flaten**, vet vi fordi begge fjerdepotensene er minst null for alle $x$ og $y$.

:::

::: {.reading-step title="Gå i dybden · Flere topper på samme flate"}

Hittil har vi sett på formen rundt ett punkt om gangen. Kan vi finne topper, bunner og sadelpunkter på samme flate? Prøv $f(x,y)=\sin x+\cos y$. Bølgene gjentar seg langs begge aksene. Vi kan undersøke de to leddene hver for seg.

$$
\begin{aligned}
f_x=\cos x=0 &\quad\Rightarrow\quad x=\pi/2+n\pi,\\
f_y=-\sin y=0 &\quad\Rightarrow\quad y=m\pi.
\end{aligned}
$$

Tallene $n$ og $m$ kan være hvilke som helst heltall. Vi kan kombinere hver løsning for $x$ med hver løsning for $y$.

::: {.table-responsive}
| Punkt | $\sin x$ | $\cos y$ | Sum | Hva ser vi? |
|---|---:|---:|---:|---|
| $(\pi/2,0)$ | $1$ | $1$ | $2$ | To topper gir en topp |
| $(-\pi/2,-\pi)$ | $-1$ | $-1$ | $-2$ | To bunner gir en bunn |
| $(\pi/2,-\pi)$ | $1$ | $-1$ | $0$ | Topp i ett snitt og bunn i det andre gir en sadel |
:::

Når vi endrer høyden til $g(x,y)=\sin x-\cos y$, hvilket av de tre punktene blir da en topp? Begrunn valget med formen på de to snittene.

I koden hører første tall i `xp` til første tall i `yp`, og slik fortsetter det. Kjør først med summen. Bytt så `+` til `-` i `hoyde` og sammenlign med svaret ditt.

```{.pyodide-python}
#| label: felles-extrema-sine-cosine
import numpy as np
import matplotlib.pyplot as plt

def hoyde(x, y):
    return np.sin(x) + np.cos(y)

akse = np.linspace(-5*np.pi/3, 5*np.pi/3, 41)
X, Y = np.meshgrid(akse, akse)
xp = np.array([np.pi/2, -np.pi/2, np.pi/2])
yp = np.array([0, -np.pi, -np.pi])
print("Høyder:", np.round(hoyde(xp, yp), 3))

ax = plt.axes(projection="3d")
ax.view_init(elev=62, azim=-82)
ax.plot_surface(X, Y, hoyde(X, Y), alpha=0.6)
ax.plot(xp, yp, hoyde(xp, yp), "ro", zorder=5)
ax.set(xlabel="x", ylabel="y", zlabel="Høyde")
plt.show()
```

Hva skjer med snittet langs hver akse når du bytter fortegn foran cosinus?
:::

**Ta med deg videre.** Når begge de første partiellderiverte er null, kan vi stå på en topp, i en bunn eller i en sadel. [Hva skjer når vi får et ledd med $xy$?](#hessian)
