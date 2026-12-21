::: {.lesson-jumps}
[Retning](#direction) · [Utregning](#directional-derivative) · [Gradient](#gradient-at-point) · [Tolkning](#gradient-field) · [Klatring](#along-gradient)
:::

### Den deriverte som lineær avbildning

I 2.1 fant vi stigningen i én retning ved å følge en linje gjennom et punkt. Hva om vi vil sammenligne mange retninger fra samme punkt? Da lønner det seg å regne ut de partiellderiverte én gang og samle dem i en vektor, *gradienten*.

Vi forutsetter her at $f$ er deriverbar i punktet vi undersøker. Det er for eksempel nok at de partiellderiverte finnes og er kontinuerlige i en omegn av punktet.

### Retningens betydning for stigningen {#direction}

La $f$ være en skalar funksjon på et åpent område i $\mathbb R^m$. Når $f$ er deriverbar i $\vec{x}$, kan vi tilnærme endringen i funksjonsverdien med en lineær avbildning av forflytningen $\vec{h}$,

$$
f(\vec{x}+\vec{h})-f(\vec{x})\approx Df(\vec{x})\vec{h}.
$$

Her er $Df(\vec{x}):\mathbb R^m\to\mathbb R$ den deriverte i punktet. Feilen delt på $\|\vec{h}\|$ går mot null når $\vec{h}\to\vec{0}$. Setter vi $\vec{h}=t\vec{n}$, deler på $t$ og lar $t$ gå mot null, får vi derfor

$$
D_{\vec{n}}f(\vec{x})=Df(\vec{x})\vec{n}.
$$

I to dimensjoner kan vi skrive enhver vektor som $\vec{n}=n_x\vec{e}_x+n_y\vec{e}_y$, der $\vec{e}_x=(1,0)^T$ og $\vec{e}_y=(0,1)^T$. Fra 2.2 vet vi at

$$
Df(\vec{x})\vec{e}_x=\frac{\partial f}{\partial x}(\vec{x}),
\qquad
Df(\vec{x})\vec{e}_y=\frac{\partial f}{\partial y}(\vec{x}).
$$

Disse to tallene er kolonnene i matrisen til den lineære avbildningen. Siden $f$ gir oss ett tall, har matrisen bare én rad,

$$
Df(\vec{x})=
\begin{pmatrix}
\frac{\partial f}{\partial x}(\vec{x}) &
\frac{\partial f}{\partial y}(\vec{x})
\end{pmatrix}.
$$

### Fra partiellderiverte til retningsderivert {#directional-derivative}

Nå kan vi multiplisere raden med kolonnevektoren $\vec{n}$ for å finne stigningen,

$$
D_{\vec{n}}f(\vec{x})
= n_x\frac{\partial f}{\partial x}(\vec{x})
+ n_y\frac{\partial f}{\partial y}(\vec{x}).
$$

I $m$ dimensjoner får vi på samme måte

$$
D_{\vec{n}}f(\vec{x})=
\sum_{i=1}^m n_i\frac{\partial f}{\partial x_i}(\vec{x}).
$$

Deriverbarheten er viktig her. For eksempel har funksjonen $f(x,y)=x^3/(x^2+y^2)$ med $f(0,0)=0$ partiellderiverte $1$ og $0$ i origo. Langs linjen $(t,t)$ har vi derimot $f(t,t)=t/2$. Den deriverte med hensyn på $t$ er $1/2$, mens formelen over ville gitt $1$. Denne funksjonen er ikke deriverbar i origo.

### Eksempel 1 – stigning i en gitt retning
La oss bruke denne metoden til å finne den retningsderiverte til $f(x,y) = x^2 y$ i retningen $\vec{n} = \frac{1}{\sqrt{5}}(1,-2)$ og punktet $\vec{x}=(-1,1)$.

Om vi først finner de partiellderiverte får vi at
$$
\frac{\partial f}{\partial x} = 2xy,\quad \text{og} \quad
\frac{\partial f}{\partial y} = x^2.
$$
Dermed er
$$
\left(\frac{\partial f}{\partial x}(-1,1),
\frac{\partial f}{\partial y}(-1,1)\right) =(-2, 1) .
$$

Bruker vi formelen over, får vi
$$
\frac{\partial f}{\partial \vec{n}}(-1, 1) =
(-2, 1)\cdot \frac{1}{\sqrt{5}}(1,-2)
= \frac{1}{\sqrt{5}}(-2\cdot 1 + 1\cdot (-2)) = \frac{-4}{\sqrt{5}}.
$$

### Gradienten i et punkt {#gradient-at-point}

Vi får *gradienten* ved å skrive de partiellderiverte i en kolonne. Den er altså den transponerte av raden $Df(\vec{x})$,

$$
\nabla f(\vec{x})=Df(\vec{x})^T
=\begin{pmatrix}
\frac{\partial f}{\partial x_1}(\vec{x})\\
\vdots\\
\frac{\partial f}{\partial x_m}(\vec{x})
\end{pmatrix}.
$$

I et bestemt punkt er gradienten en vektor i $\mathbb R^m$. Når vi lar punktet variere, får vi et *vektorfelt* $\vec{x}\mapsto\nabla f(\vec{x})$.

Formelen for den retningsderiverte kan vi nå skrive som et skalarprodukt,

$$
D_{\vec{n}}f(\vec{x})=Df(\vec{x})\vec{n}
=\nabla f(\vec{x})\cdot\vec{n}.
$$

### Eksempel 2 – gradienten til et polynom

La oss gå tilbake til $f(x,y)=x^2 y$ fra eksempel 1. Vi fant de partiellderiverte

$$
\frac{\partial f}{\partial x} = 2xy, \quad
\frac{\partial f}{\partial y} = x^2
$$

Dermed er gradienten

$$
\nabla f(x,y) = \begin{pmatrix}
2xy \\
x^2
\end{pmatrix}
$$

### Eksempel 3 – en rotasjonssymmetrisk flate

La $\vec{x}=(x,y)^T$ og se på funksjonen

$$
f(x,y)=-\frac{1}{\sqrt{x^2+y^2}}=-(x^2+y^2)^{-1/2},\qquad (x,y)\ne(0,0).
$$

Vi bruker kjerneregelen for én variabel mens vi holder den andre variabelen fast. Da får vi

$$
\frac{\partial f}{\partial x}
=\frac{1}{2}(x^2+y^2)^{-3/2}\cdot 2x,\qquad
\frac{\partial f}{\partial y}
=\frac{1}{2}(x^2+y^2)^{-3/2}\cdot 2y.
$$

Dermed er
$$
\nabla f(\vec{x}) = \begin{pmatrix}
\frac{x}{(x^2 + y^2)^{\frac{3}{2}}} \\
\frac{y}{(x^2 + y^2)^{\frac{3}{2}}}
\end{pmatrix}
=
\frac{\vec{x}}{\|\vec{x}\|^3}
$$

### Gradienten som vektorfelt {#gradient-field}

I hvilken retning stiger terrenget mest akkurat der vi står? For en enhetsvektor $\vec{n}$ og en gradient som er forskjellig fra null, kan vi bruke vinkelen $\alpha$ mellom dem til å skrive

$$
D_{\vec{n}}f(\vec{x})=\|\nabla f(\vec{x})\|\cos\alpha.
$$

Dette uttrykket er størst når $\alpha=0$. Vi får altså størst stigning i retning av gradienten, og stigningstallet er $\|\nabla f(\vec{x})\|$. Hvis gradienten er null, er alle retningsderiverte null. Da peker ingen retning seg ut ved hjelp av førsteordens deriverte.

Hva om vi følger en jevn nivåkurve? Høyden er konstant langs kurven, så stigningen i tangentretningen $\vec n$ er null. Det gir $\nabla f\cdot\vec n=0$. Der gradienten er forskjellig fra null, står den altså vinkelrett på nivåkurven. For $f(x,y)=x+y$ har vi for eksempel gradient $(1,1)^T$ og en tangentvektor $(1,-1)^T$. Skalarproduktet er $1-1=0$.

Flaten i eksempel 3 har form som en dyp brønn. Høyden går mot $-\infty$ når vi nærmer oss origo. Skriver vi $r=\sqrt{x^2+y^2}$ og $\vec{e}_r=\vec{x}/r$, får vi for $r>0$

$$
f(x,y)=-\frac{1}{r},\qquad
\nabla f(\vec{x})=\frac{1}{r^2}\vec{e}_r.
$$

En klatrer som følger den bratteste retningen oppover her, går rett bort fra origo. For andre landskap er bratteste retning i hvert punkt ingen garanti for den korteste veien til toppen.

I fysikken møter vi den samme avhengigheten av avstanden i Newtons gravitasjonslov og Coulombs lov. Hvis $f$ er potensiell energi, er kraften $\vec{F}=-\nabla f$. For brønnen vår peker kraften derfor **inn** mot origo. For et gravitasjonspotensial gir den negative gradienten akselerasjonen. For et elektrostatisk potensial gir den feltet $\vec{E}$, og kraften på en ladning $q$ er $q\vec{E}$.

Vi tegner brønnen med sirkler rundt origo. Hvert punkt er bestemt av avstanden $r$ og vinkelen $v$. Vi starter med $r=0{,}1$ fordi vi ikke kan dele på null.

```{.pyodide-python}
#| label: felles-partials-potential-well
import numpy as np
import matplotlib.pyplot as plt

r = np.linspace(0.1, 1.25, 50)
v = np.linspace(0, 2*np.pi, 50)
R, V = np.meshgrid(r, v)
X = R*np.cos(V)
Y = R*np.sin(V)

ax = plt.axes(projection="3d")
ax.plot_surface(X, Y, -1/R)
ax.set(xlabel="x", ylabel="y", zlabel="f(x, y)")
plt.show()
```

Nå vil vi se hvilken vei gradienten peker. Med `quiver` tegner vi en pil i hvert punkt. Pilene har lik lengde, og fargen viser hvor bratt det er. Hvor finner du de største verdiene på fargeskalaen?

```{.pyodide-python}
#| label: felles-partials-gradient-field
import numpy as np
import matplotlib.pyplot as plt

from matplotlib.colors import LogNorm

# Forskyv punktene slik at vi unngår origo.
akse = np.linspace(-4.75, 4.75, 20)
X, Y = np.meshgrid(akse, akse)
R = np.sqrt(X**2 + Y**2)

# Pilene viser retningen, og fargen viser lengden av gradienten.
fig, ax = plt.subplots()
piler = ax.quiver(X, Y, X/R, Y/R, 1/R**2, angles="xy",
                  scale_units="xy", scale=3, norm=LogNorm())
ax.set_aspect("equal")
ax.set(xlim=(-5.25, 5.25), ylim=(-5.25, 5.25), xlabel="x", ylabel="y")
fig.colorbar(piler, ax=ax, label="Lengden av gradienten")

plt.show()
```

### Eksempel 4 – bevegelse langs gradienten {#along-gradient}

Alle pilene i figuren er tegnet like lange for at vi skal se retningene tydelig. Fargen viser lengden av gradienten, $1/r^2$, på en logaritmisk skala. Når vi halverer avstanden til origo, blir stigningen i den bratteste retningen fire ganger så stor.

La oss anta at klatreren står i punktet $\vec{x}=(3,4)^T$.

Da blir $\|(3,4)\|=\sqrt{3^2+4^2}=5$, slik at

$$
\nabla f(3,4) = \frac{(3,4)^T}{5^3} = \frac{1}{125}
\begin{pmatrix}
3 \\
4
\end{pmatrix}
$$

Hvordan kan vi bruke gradienten til å ta et steg oppover? Vi velger en positiv skrittfaktor $h$ og går fra $\vec{x}$ til

$$
\vec{x} + h\nabla f(\vec{x}).
$$

Når gradienten er forskjellig fra null, gir dette en økning i funksjonsverdien for tilstrekkelig små $h$. Bytter vi ut pluss med minus, får vi i stedet en nedstigning.

Med $h=5$ i eksemplet vårt kommer vi til

$$
\begin{pmatrix}
3 \\
4
\end{pmatrix}
+ 5 \cdot
\frac{1}{125}
\begin{pmatrix}
3 \\
4
\end{pmatrix}
= \begin{pmatrix}
3{,}12 \\
4{,}16
\end{pmatrix}.
$$

Steget har lengde $h\|\nabla f(3,4)\|=5/25=0{,}2$. Vi kan nå beregne gradienten på nytt i det nye punktet og ta et nytt steg. I denne brønnen fortsetter vi i samme retning, mens retningen i andre landskap kan endre seg fra steg til steg.
