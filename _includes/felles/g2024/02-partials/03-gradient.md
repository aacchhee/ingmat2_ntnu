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

### Gradienten fra måledata {#measured-gradient}

#### Hvilken vei stiger bakken? {#grid-neighbours}

Vi skal legge en gangsti fra $P=(3,4)$ på [tomta fra kapittel 1](felles-01-surfaces.qmd#measured-surface). Vi måler $x$ mot øst og $y$ mot nord, begge i meter. Her ser du høyden i startpunktet og i de fire naboene vi trenger. Høydene er simulerte målinger i meter over havet.

| $y$ / $x$ | 0 | 3 | 6 |
|:---|---:|---:|---:|
| **0** | | 10,20 | |
| **4** | 10,10 | **10,26** | 10,46 |
| **8** | | 10,04 | |

Legg en finger på $P$. Finn naboene rett vest og øst. Det er 3 m til hver av dem. Fra vest til øst stiger bakken 36 cm på 6 m. Gjør så det samme fra sør til nord. Nå er det 4 m på hver side.

$$
\begin{aligned}
f_x(P)&\approx\frac{10{,}46-10{,}10}{2\cdot3}\\
&=0{,}06,\\
f_y(P)&\approx\frac{10{,}04-10{,}20}{2\cdot4}\\
&=-0{,}02.
\end{aligned}
$$

Begge tallene er i meter per meter. Vi anslår 6 % opp mot øst og 2 % ned mot nord. Husk at nord ligger **nedover i tabellen**.

Vi har brukt [sentraldifferansen](#slope-measurements) to ganger. Fra `z[i, j]` går vi én kolonne til hver side for å finne $f_x$ og én rad til hver side for å finne $f_y$. `dx` og `dy` er avstandene mellom nabopunkter.

**Prøv selv.** Kjør vinduene fra dette avsnittet i rekkefølge. Se hvordan `ost` flytter kolonnen. Erstatt `pass` i `nord` med én `return`-linje som flytter raden. Bruk avstanden langs riktig akse. Før du fyller inn linjen får du `None`.

```{.pyodide-python}
#| label: felles-partials-grid-gradient
#| task: "Skriv nord(i, j) med sentraldifferanse i et indre punkt. Bruk radene på hver side, avstanden i nordlig retning og fortegn. Kontroller ved to ulike kolonner."
#| feedback-policy: measurement-study
import numpy as np

z = np.array([[10.12, 10.20, 10.35, 10.30, 10.45],
              [10.10, 10.26, 10.46, 10.36, 10.55],
              [10.05, 10.04, 10.30, 10.44, 10.60],
              [10.02, 10.11, 10.33, 10.51, 10.72]])
dx, dy = 3, 4

def ost(i, j):
    return (z[i, j+1] - z[i, j-1]) / (2*dx)

def nord(i, j):
    pass

i, j = 1, 1
print("Øst (m/m)", ost(i, j))
print("Nord (m/m)", nord(i, j))
```

Sjekk begge svarene mot håndregningen. Flytt så til `j = 2`. Hvilke to høyder bruker `nord` nå? Blir fallet mot nord større eller mindre?

Ved sørkanten mangler naboen i sør. Bruker du `i = 0`, henter `i-1` den **siste** raden i Python. Du får et tall, men avstanden og retningen blir feil. Her trenger vi et indre punkt med like langt til hver nabo langs samme akse.

#### Hvilken vei ville du gått?

Tilbake i $P$ peker gradienten mot sørøst. På et tangentplan stiger vi raskest langs denne pila fordi [skalarproduktet](#gradient-field) er størst når retningene er like. Men den største målte høyden ligger **nordøst** for oss. Bakken kan skifte helning på veien. Pila forteller bare om nærområdet.

Velg én liten bevegelse som bør gi større høyde. Skriv ned fortegnene til begge stegene.

### Kan vi forutsi en ny måling? {#height-prediction}

Vi går 30 cm øst og 40 cm nord fra $P$. Begge koordinatene endrer seg. Bruk [tangentplanet](#direction) med de to stigningene vi nettopp anslo. La $\Delta z$ være høydeendringen i planet.

$$
\begin{aligned}
f(x+h,y+k)&\approx f(x,y)+\Delta z,\\
\Delta z&= f_x h+f_y k\\
&=0{,}018-0{,}008\\
&=0{,}010\ \text{m}.
\end{aligned}
$$

Mot øst får vi $0{,}06\cdot0{,}3=0{,}018$ m og mot nord $-0{,}02\cdot0{,}4=-0{,}008$ m. Vi venter altså en økning på 1 cm. Her er $h$ og $k$ **turen vi vil undersøke**. `dx` og `dy` i [måletabellen](#grid-neighbours) er fortsatt 3 og 4 m.

**Prøv selv.** Erstatt `pass` med én linje som starter med `return`. Funksjonen skal gi den nye høyden i meter, med starthøyden medregnet. Bruk håndregningen for $P$ uansett hvilken kolonne du prøvde sist. Hva bør du få med `h = 0`?

```{.pyodide-python}
#| label: felles-partials-predict-height
#| task: "Fullfør ny_hoyde slik at tangentplanet gir høyden i meter etter h meter øst og k meter nord. Bruk starthøyden og gradienten i P. Kontroller fortegn og enheter."
#| feedback-policy: measurement-study
gx, gy = 0.06, -0.02  # stigningene i P fra håndregningen

def ny_hoyde(start, gx, gy, h, k):
    pass

h, k = 0.3, 0.4
print("Anslag (m)", ny_hoyde(z[1, 1], gx, gy, h, k))
```

Sett `h` tilbake til `0.3` og skriv ned anslaget før du går videre.

#### Kontroll på et nytt sted

Vi måler høyden i meter tre ganger i $(3{,}3,\,4{,}4)$. Punktet ligger mellom rutelinjene. Ingen av disse målingene inngikk i starthøyden eller i de fire naboene.

| Måling | 1 | 2 | 3 |
|:---|---:|---:|---:|
| m | 10,25 | 10,27 | 10,28 |

Sammenlign økningen du ventet med forskjellen mellom høyeste og laveste avlesning. Ville én avlesning på 10,25 m fått deg til å snu? Når avlesningene spriker mer enn den ventede endringen, er det vanskelig å bekrefte stigningen med én måling. I [kapittel 4](felles-04-taylor.qmd#prediction-errors) undersøker vi også et punkt lenger unna.

::: {.reading-step title="Gå i dybden · Fall per meter og fall på hele turen"}
På en annen sti er gradienten $(0{,}03,-0{,}08)$ i meter per meter. Vi går rett mot punktet 4 m øst og 3 m nord for start. Den vannrette lengden er $\sqrt{4^2+3^2}=5$ m.

**Hvor bratt?** Del begge stegene på 5. I retning $(4/5,3/5)$ får vi $0{,}03\cdot4/5-0{,}08\cdot3/5=-0{,}024$. Bakken faller lokalt 2,4 cm per meter.

**Hvor langt ned?** Planet gir $5\cdot(-0{,}024)=-0{,}12$ m. Måler vi et fall på 15 cm, er avviket $-15-(-12)=-3$ cm. Endepunktet ligger 3 cm lavere enn anslått.

Gå i stedet rett mot punktet 4 m øst og 3 m sør for start. Nå gir planet $0{,}12+0{,}24=0{,}36$ m opp. Lengden er den samme, men bidragene virker nå samme vei.
:::

::: {#choose-direction .reading-step title="Gå i dybden · Hvilken vei bør vi vippe en plate for å få mer lys?"}
Vi kan bruke to stigningstall til å finne mer lys også. Nå lar vi to vinkler ta plassen til øst og nord. En plate får lys fra en lampe. Vi kan svinge den til høyre og vippe den opp. Ved start måler vi 50 lux (lx). Tre nye avlesninger i samme stilling gir 49, 51 og 50 lx. Her er simulerte målinger når vi endrer én vinkel om gangen.

| Vinkel | −5° | 0° | +5° |
|:---|---:|---:|---:|
| Sving | 44 | 50 | 56 |
| Vipp | 53 | 50 | 47 |

For sving får vi $(56-44)/10=1{,}2$ lx per grad. Regn ut tallet for vipp. Hvilken vei bør vi vippe? Prøv å svinge 1° mot høyre og vippe 1° ned. Er økningen større enn spennet i avlesningene ved start?

```{.pyodide-python}
#| label: felles-partials-light-direction
sving, vipp = 1, -1  # grader
bidrag_sving = (56 - 44)/10 * sving
bidrag_vipp = (47 - 53)/10 * vipp
print("Anslått endring (lx)", round(bidrag_sving + bidrag_vipp, 2))
```

Bytt bare fortegnet til `vipp`. Velg én bevegelse, skriv ned forventet lysnivå og forklar hvordan dere ville brukt nye avlesninger før og etter bevegelsen til å teste rådet.
:::

### Stigning langs en sti {#path-slope}

Vi skal skyve vogna opp bakken. Et kort, bratt parti kan være det som avgjør om vi klarer turen. Hvor mye forteller stigningen ved start om bakken som venter oss?

To forslag til sti går fra $P=(3,4)$ til $Q=(12,8)$. Alle svingene ligger i målepunkter. Tegn rutene på et ark. Hvilken har den bratteste motbakken?

| Sti | Sving 1 | Sving 2 |
|:---|:---|:---|
| A | $(6,8)$ | $(9,8)$ |
| B | $(6,4)$ | $(9,4)$ |

Første del av A har retningsvektor $(3,4)$. Den **vannrette** lengden er $\sqrt{3^2+4^2}=5$ m. Høydeforskjellen er bare $10{,}30-10{,}26=0{,}04$ m. Vi trenger to ulike regnestykker.

- **Ved start** bruker vi enhetsvektoren $(3/5,4/5)$. Den retningsderiverte anslås til $0{,}06\cdot3/5-0{,}02\cdot4/5=0{,}02$, altså 2 %.
- **Over hele første del** får vi i gjennomsnitt $0{,}04/5=0{,}008$, altså 0,8 %.

Bakken kan flate ut underveis. Det første tallet beskriver retningen akkurat ved start, det andre hele strekningen fram til svingen. Hvilket tall kan du bruke for å regne deg tilbake til høyden vi målte i første sving?

Kjør [vinduet med høydene](#grid-neighbours) og [vinduet med stigningene](#height-prediction) før du prøver koden. Prøv også første del av B. Bytt bare `tur` til `(3, 0, 10.46)`.

```{.pyodide-python}
#| label: felles-partials-path-direction
from math import sqrt

tur = (3, 4, 10.30)  # øst, nord og slutthøyde i meter
a, b, slutt = tur
lengde = sqrt(a**2 + b**2)
nx, ny = a/lengde, b/lengde
lokal = gx*nx + gy*ny
snitt = (slutt - z[1, 1])/lengde
print("Ved start (%)", round(100*lokal, 2))
print("Hele første del (%)", round(100*snitt, 2))
```

### Hvilken sti har den bratteste kneika? {#compare-routes}

Her er høydene i meter over havet, i den rekkefølgen vi passerer punktene.

| Sted | Sti A | Sti B |
|:---|---:|---:|
| Start | 10,26 | 10,26 |
| Første sving | 10,30 | 10,46 |
| Andre sving | 10,44 | 10,36 |
| Mål | 10,60 | 10,60 |

På begge stiene ender vi 34 cm høyere enn vi startet. På kartet er delene av A 5, 3 og 3 m lange. På B er de 3, 3 og 5 m. Begge stiene er altså 11 m lange. Gjennomsnittet blir dermed omtrent 3,1 % for begge. En kort, bratt kneik kan likevel gjøre det tungt å skyve en vogn.

I koden henter vi høydene fra rutenettet `z` i [det første kodevinduet med måledata](#grid-neighbours). Så bruker vi `np.diff` til å trekke hver høyde fra den neste. Sjekk den andre delen av B for hånd. Hvor i utskriften venter du et negativt tall?

```{.pyodide-python}
#| label: felles-partials-route-slopes
import numpy as np
import matplotlib.pyplot as plt

avstand_A = np.array([0, 5, 8, 11])  # meter fra start langs stien
avstand_B = np.array([0, 3, 6, 11])
profil_A = np.array([z[1, 1], z[2, 2], z[2, 3], z[2, 4]])
profil_B = np.array([z[1, 1], z[1, 2], z[1, 3], z[2, 4]])

def bakker(avstand, profil):
    return 100 * np.diff(profil) / np.diff(avstand)

for navn, s, profil in [("A", avstand_A, profil_A), ("B", avstand_B, profil_B)]:
    prosent = bakker(s, profil)
    print(navn, np.round(prosent, 2), "Brattest opp (%)", round(max(prosent), 2))
    plt.plot(s, profil, "o-", label=navn)

plt.xlabel("Vannrett avstand langs stien (m)")
plt.ylabel("Høyde (m)")
plt.legend()
plt.show()
```

Finn den bratteste delen av hver sti i utskriften. Hvilken sti ville du valgt med vogna?

På A får vi 2 % ved start, 0,8 % i snitt fram til første sving og 3,1 % i snitt for hele turen. Pek ut på kartet hva hvert tall gjelder. Ingen av dem forteller hvor bratt den siste delen er. Der stiger A med 16 cm på 3 m, omtrent 5,3 %. På B må vi opp 20 cm allerede på de første 3 m, omtrent 6,7 %. Hvis vi vil unngå den bratteste kneika, ser A best ut så langt.

#### Kan rådet endre seg?

Stå nå i første sving på A, i $(6,8)$. Neste del går rett østover. Ved starten anslår vi stigningen fra naboene på begge sider. Over hele delen bruker vi bare start og slutt.

$$
\begin{aligned}
\text{Ved start}&\approx\frac{10{,}44-10{,}04}{6},\\
\text{Hele delen}&=\frac{10{,}44-10{,}30}{3}.
\end{aligned}
$$

Regn om til prosent. Prøv så ved **hver** start. Vi bruker retningen ut fra svingen. Fullfør `nord` i [vinduet med måletabellen](#grid-neighbours) før du sammenligner.

```{.pyodide-python}
#| label: felles-partials-route-directions
if nord(1, 1) is None:
    print("Fullfør nord og kjør vinduet med måletabellen på nytt.")
else:
    # Skrått mot nordøst gir enhetsvektoren (3/5, 4/5).
    def skraa(i, j):
        return ost(i, j)*3/5 + nord(i, j)*4/5

    A = [skraa(1, 1), ost(2, 2), ost(2, 3)]
    B = [ost(1, 1), ost(1, 2), skraa(1, 3)]
    print("A ved start (%)", np.round(100*np.array(A), 2))
    print("B ved start (%)", np.round(100*np.array(B), 2))
```

Sammenlign den største verdien i hver rad. Hvilken sti ville du valgt ut fra de lokale anslagene? Forklar hvorfor rådet kan endre seg. Et parti på en halv meter kan være brattere enn alle tallene tyder på. Hvor ville du målt én gang til?

Når vi skal velge en hel sti, trenger vi altså høyder flere steder. Hvis vi bare skal velge retningen på neste skritt, kan vi bruke gradienten der vi står.

### Ett steg mot toppen {#along-gradient}

Nå vil vi oppover i [bakken med kjent formel](#gradient-field). Se på pilene som viser gradienten. Kall høydefunksjonen $f$. Velg en positiv **skrittfaktor** $h$, gang gradienten med $h$ og legg resultatet til punktet der du står.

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
