::: {.lesson-jumps}
[Tangentplan](#direction) · [På skrå](#directional-derivative) · [Gradient](#gradient-at-point) · [Brattest opp](#gradient-field) · [Nivåkurver](#gradient-map) · [Ett steg](#along-gradient)
:::

### Fra to stigninger til et tangentplan {#direction}

Hvordan kan vi bruke de to stigningene langs aksene når vi går på skrå? I $P=(1,1)$ faller bakken 6 cm per meter østover og 8 cm per meter nordover. Nå vil du anslå høydeendringen fram til et punkt 10 cm lenger øst og 10 cm lenger nord. Hvor mye bidrar hver del av turen?

- Østover får vi omtrent $-0{,}06\cdot0{,}10=-0{,}006$ m.
- Nordover får vi omtrent $-0{,}08\cdot0{,}10=-0{,}008$ m.

Til sammen er det et fall på omtrent 14 mm. Vi brukte begge stigningene i **startpunktet**. Siden bakken kan bli brattere underveis, er dette et anslag. Høydeformelen $h(x,y)=10-0{,}03x^2-0{,}04y^2$ gir et faktisk fall på $14{,}7$ mm.

Vi skriver $\Delta x$ og $\Delta y$ for endringene i de to koordinatene. Den greske bokstaven $\Delta$ leses «delta». Anslaget vårt blir

$$
\text{høydeendring}\approx h_x(P)\,\Delta x+h_y(P)\,\Delta y.
$$

Se for deg at vi legger en stiv, flat plate mot bakken i $P$ med akkurat de to stigningene. Dette er **tangentplanet**. Anslaget er høydeendringen langs platen. Legger vi til starthøyden, får vi hele formelen for [høyden i tangentplanet](felles-04-taylor.qmd#several-variables),

$$
z=h(P)+h_x(P)\,\Delta x+h_y(P)\,\Delta y.
$$

### Stigningen på skrå {#directional-derivative}

Gå tilbake til startpunktet og se langs [stien mot skiltet](#map-step). For hver meter går vi $3/5$ meter vestover og $4/5$ meter sørover. Hva blir stigningen på platen per meter i denne retningen?

$$
\begin{aligned}
\text{bidrag fra vest}&=(-0{,}06)\cdot(-3/5)=0{,}036,\\
\text{bidrag fra sør}&=(-0{,}08)\cdot(-4/5)=0{,}064.
\end{aligned}
$$

Summen er $0{,}10$. Det er akkurat de $10\,\%$ vi fant ved å derivere høydeprofilen. Platen og bakken har samme stigning ved start. Derfor får vi **nøyaktig stigning i punktet**, selv om anslaget for høyden lenger bort har en feil.

For en glatt flate $z=f(x,y)$ og en enhetsvektor $\vec n=(n_x,n_y)$ blir oppskriften

$$
D_{\vec n}f(P)=f_x(P)n_x+f_y(P)n_y.
$$

Her trenger vi at funksjonen er **differensierbar** i $P$. Det betyr at ett og samme plan gir en god lokal tilnærming i alle retninger. Det holder at begge de partiellderiverte finnes og er kontinuerlige i et område rundt punktet. Da endrer stigningene seg gradvis uten sprang.

### Gradienten i et punkt {#gradient-at-point}

Samle de to stigningene i en pil. Denne pilen kalles **gradienten**. Symbolet $\nabla$ leses «nabla».

$$
\nabla f(P)=\begin{pmatrix} f_x(P)\\ f_y(P)\end{pmatrix}.
$$

Vi skriver også tallene ved siden av hverandre, slik som i $\nabla h(1,1)=(-0{,}06,-0{,}08)$. Første tall hører til $x$, andre til $y$.

Når vi ganger sammen første tall i to vektorer, gjør det samme med andre tall og legger sammen produktene, får vi **skalarproduktet**, også kalt *prikkproduktet*. Det gir ett tall,

$$
(a,b)\cdot(c,d)=ac+bd.
$$

I formelen for stigning på skrå ser vi akkurat disse to produktene. Med gradienten kan vi derfor skrive

$$
\boxed{D_{\vec n}f(P)=\nabla f(P)\cdot\vec n.}
$$

::: {.reading-step title="Gå i dybden · Når virker tangentplanet?"}

I tangentplanet la vi sammen ett bidrag fra hver av to variabler. Når kan vi bruke samme framgangsmåte med flere variabler?

For en funksjon av $m$ variabler kan vi sette alle de partiellderiverte på én rad, $Df(P)=(f_{x_1}(P),\ldots,f_{x_m}(P))$. Gradienten er den samme listen skrevet som kolonne, $\nabla f(P)=Df(P)^T$. Ganger vi raden med en liten forflytning $\vec u$ skrevet som en kolonne, får vi anslaget

$$
f(P+\vec u)-f(P)\approx Df(P)\vec u
=\sum_{i=1}^m f_{x_i}(P)u_i.
$$

Denne regelen som ganger med faste tall og legger sammen, er en *lineær avbildning*. For en differensierbar funksjon blir feilen delt på lengden av forflytningen så liten vi vil når forflytningen blir kort nok, uansett retning.

To målinger langs aksene alene er ingen garanti. Ta $f(x,y)=x^3/(x^2+y^2)$ utenfor origo og sett $f(0,0)=0$. Langs aksene har vi $f(x,0)=x$ og $f(0,y)=0$. Et plan med de stigningene ville gitt høyde $t$ i $(t,t)$. Men den virkelige høyden der er $t^3/(2t^2)=t/2$ for $t\ne0$. Avstanden til origo er $\sqrt{2}|t|$. Deler vi absoluttfeilen $|t|/2$ på avstanden, får vi $1/(2\sqrt{2})$ uansett hvor lite $|t|$ blir. Funksjonen er ikke differensierbar i origo.
:::

#### Fra pil til stigning

Ved starten av stien mot skiltet trakk både bevegelsen vestover og bevegelsen sørover oss oppover. Hva skjer når ett bidrag trekker opp og det andre ned?

La $f(x,y)=x^2y$ og start i $P=(1,1)$. Pilen $\vec v=(4,-3)$ peker mot høyre og nedover på kartet. Går vi opp eller ned i terrenget?

1. Finn gradienten. Vi har $f_x=2xy$ og $f_y=x^2$, så $\nabla f(1,1)=(2,1)$.
2. Finn enhetsvektoren. Lengden er $\|\vec v\|=\sqrt{4^2+(-3)^2}=5$, så $\vec n=(4/5,-3/5)$.
3. Ta skalarproduktet.

$$
D_{\vec n}f(P)=2\cdot\frac45+1\cdot\left(-\frac35\right)=1.
$$

Vi går altså oppover. Økningen langs $x$ er større enn fallet langs $y$.

```{.math-exercise}
#| label: felles-partials-same-heading
#| partial-credit: true
#| field-labels: Vektorlengde, Stigning per lengdeenhet
På et kart er høyden gitt ved $f(x,y)=x^2y$. Du starter i $(1,1)$ og går i retningen til pilen $\vec v=(6,-8)$.
Finn først lengden av pilen.
$\|\vec v\|=$ _[10]
Hva er stigningen ved start per lengdeenhet på kartet i denne retningen? _[2/5]
```

::: {.reading-step title="Gå i dybden · Endre lengden på pilen i Python"}

To piler kan ha ulik lengde og likevel peke samme vei. Vi undersøker hva det betyr for stigningen på flaten $f(x,y)=x^2y$ i $(1,1)$, der gradienten er $(2,1)$.

Koden anslår stigningen fra to høyder og beregner den nøyaktig fra gradienten. `v / np.linalg.norm(v)` deler begge tallene i pilen på lengden. `P + d*n` er et punkt like foran oss.

Start med pilen $(4,-3)$. Bytt deretter `[4, -3]` med `[8, -6]`. Hvilke av tallene på skjermen tror du vil endre seg?

```{.pyodide-python}
#| label: felles-partials-check-direction
import numpy as np

def f(p):
    x, y = p
    return x**2*y

P = np.array([1, 1])
v = np.array([4, -3])
n = v / np.linalg.norm(v)
d = 0.001
print("Pil for én enhet", n)
print("Fra profilen", (f(P + d*n) - f(P - d*n))/(2*d))
print("Fra gradienten", 2*n[0] + n[1])
```

Snu pilen til `[-4, 3]`. Sammenlign det du ser med det som skjedde da du [snudde deg i bakken](#reverse-direction).
:::

### Hvilken vei er brattest? {#gradient-field}

Tilbake i bakken vår peker $\nabla h(1,1)=(-0{,}06,-0{,}08)$ mot sørvest. Lengden er $\sqrt{0{,}06^2+0{,}08^2}=0{,}10$. Deler vi pilen på lengden, får vi $(-3/5,-4/5)$. Det er jo retningen mot skiltet! Kan det finnes en enda brattere vei?

Legg en linjal langs den retningen du vil gå, med nullmerket i $P$. Trekk en strek fra spissen av gradientpilen vinkelrett inn på linjalen. Hvilket tall treffer du? Legger du linjalen langs pilen, får du med hele lengden. Dreier du linjalen en kvart omdreining, treffer du nullmerket.

Det er dette skalarproduktet med en enhetsvektor måler, med fortegn. Kaller vi vinkelen mellom en gradient ulik null og gangretningen $\alpha$, får vi

$$
D_{\vec n}f(P)=\|\nabla f(P)\|\cos\alpha.
$$

| Retning | Vinkel med gradienten | Stigning |
|---|---:|---:|
| Samme vei | $0^\circ$ | $\lVert\nabla f\rVert$ |
| På tvers | $90^\circ$ | $0$ |
| Motsatt vei | $180^\circ$ | $-\lVert\nabla f\rVert$ |

Cosinus kan aldri bli større enn 1. **Gradienten peker brattest oppover. Lengden gir den største stigningen.** Hvis gradienten er null, er stigningen null i alle retninger. Vi må undersøke mer for å avgjøre om vi står på en topp, i en bunn eller på en sadel.

Prøv å finne den bratteste veien i [figuren](#reverse-direction). Kontroller svaret med **Brattest opp**. Vinkelen i figuren måles fra øst, mens $\alpha$ ovenfor måles fra gradienten. Hvorfor er vinkelen i figuren omtrent $233^\circ$ når $\alpha=0^\circ$?

### Nivåkurver og gradientpiler {#gradient-map}

Følger vi en nivåkurve, holder vi samme høyde. Stigningen langs kurvens tangent må derfor være null. Tabellen viser at **gradienten står vinkelrett på nivåkurven** der gradienten er ulik null.

::: {.reading-step title="Gå i dybden · Snu deg på en høydekurve"}

På kartet står du i $(1,1)$ i den samme bakken. Dra i håndtaket på kartet til retningen din står vinkelrett på gradientpilen. Du kan også skrive vinkelen i grader i feltet $\theta$. Hvilket stigningstall venter du når retningen følger tangenten til høydekurven?

```{.jsxgraph #surface-heading scene="explorer" expression="10-0.03*x^2-0.04*y^2" x="1" y="1" overlays="gradient,direction" angle="0" fallback="Bakken h = 10 − 0,03x² − 0,04y² med høydekurver, gradient og en dreibar pil. Sammenlign stigningen i ulike retninger fra (1, 1)."}
```

Flytt deg til $(-1,1)$ og behold vinkelen. Hvilken av de to komponentene i gradienten skifter fortegn? Hvordan må du snu deg for å gå på tvers av gradienten igjen?
:::

Én gradient viser hvor det går brattest opp fra ett sted. For å planlegge en hel rute kan vi tegne gradienten i mange punkter. Samlingen av piler kalles et **vektorfelt**. I koden tegner `contour` høydekurvene og `quiver` pilene. Hvor tror du pilene blir lengst?

```{.pyodide-python}
#| label: felles-partials-gradient-field
import numpy as np
import matplotlib.pyplot as plt

akse = np.linspace(-3, 3, 81)
X, Y = np.meshgrid(akse, akse)
H = 10 - 0.03*X**2 - 0.04*Y**2
x, y = np.meshgrid(np.arange(-3, 4), np.arange(-3, 4))
gx, gy = -0.06*x, -0.08*y

fig, ax = plt.subplots()
kurver = ax.contour(X, Y, H, levels=8)
ax.clabel(kurver, fmt="%.2f")
ax.quiver(x, y, gx, gy, angles="xy", scale_units="xy", scale=0.4)
ax.set(xlabel="Øst (m)", ylabel="Nord (m)", aspect="equal")
plt.show()
```

Bytt `gx, gy` til `-gx, -gy` i kallet til `ax.quiver`. Hvordan viser pilene hvilken vei vannet vil renne? Sammenlign pilene der det er tett og der det er langt mellom høydekurvene.

### Ett steg mot toppen {#along-gradient}

Nå vil vi oppover. Gå tilbake til pilene som viser gradienten. Kall høydefunksjonen $f$. Velg en positiv **skrittfaktor** $h$, gang gradienten med $h$ og legg resultatet til punktet der du står.

$$
P_{\text{ny}}=P+h\nabla f(P).
$$

Steget har lengde $h\|\nabla f(P)\|$. I bakken vår måler vi stigning i meter per meter. Derfor har $h$ enhet meter. Fra $(1,1)$ gir $h=10$ et steg på $10\cdot0{,}10=1$ meter til $(0{,}4,\,0{,}2)$. Der finner vi gradienten på nytt før vi tar neste steg.

```{.math-exercise}
#| label: felles-partials-next-step
#| partial-credit: true
#| field-labels: Ny x-koordinat i meter, Ny y-koordinat i meter
I en bakke er gradienten $\nabla f(x,y)=(-0{,}06x,-0{,}08y)$. Du står i $P=(0{,}4,\,0{,}2)$ målt i meter.
Ta ett steg etter regelen $P_{\mathrm{ny}}=P+h\nabla f(P)$ med skrittfaktor $h=10$ m. Hvor ender du?
$x_{\mathrm{ny}}=$ _[4/25] m
$y_{\mathrm{ny}}=$ _[1/25] m
```

Bruker vi minustegn i stedet for pluss, går vi nedover. Begge deler forutsetter at gradienten er ulik null og at steget er kort nok. Hele turen mot skiltet endte jo lavere enn vi startet.

::: {.reading-step title="Gå i dybden · Gradienten i et gravitasjonsfelt"}

På kartet peker den negative gradienten brattest nedover. I fysikken kan en slik pil også vise hvilken vei en gjenstand akselererer. Da bytter vi ut høyden på kartet med et **potensial**, altså potensiell energi per masseenhet.

I en modell for et gravitasjonsfelt er potensialet $f(x,y)=-1/r$ når vi har valgt passende enheter. Her er $r=\sqrt{x^2+y^2}$ avstanden til origo. Ved $r=0$ er funksjonen ikke definert. Skriv $f=-(x^2+y^2)^{-1/2}$ og bruk kjerneregelen,

$$
f_x=\tfrac12(x^2+y^2)^{-3/2}\cdot2x=\frac{x}{r^3},
\qquad f_y=\frac{y}{r^3}.
$$

Gradienten $(x,y)/r^3$ peker utover og har lengde $r/r^3=1/r^2$. Akselerasjonen er den **negative** gradienten og peker innover.

Hvordan endrer størrelsen på akselerasjonen seg når du halverer avstanden til sentrum? Forklar det med uttrykket for lengden av gradienten.

Tegn potensialet som en brønn. Vi lager sirkler med radius fra $0{,}1$ til $1{,}25$. Hva skjer med den dypeste delen av figuren om du bytter $0{,}1$ med $0{,}05$?

```{.pyodide-python}
#| label: felles-partials-potential-well
import numpy as np
import matplotlib.pyplot as plt

r = np.linspace(0.1, 1.25, 50)
v = np.linspace(0, 2*np.pi, 80)
R, V = np.meshgrid(r, v)
X = R*np.cos(V)
Y = R*np.sin(V)

ax = plt.axes(projection="3d")
ax.plot_surface(X, Y, -1/R)
ax.set(xlabel="x", ylabel="y", zlabel="Potensial")
plt.show()
```
:::

På [tomta fra kapittel 1](#measured-gradient) har vi ingen høydeformel. Hvordan finner vi gradienten der?
