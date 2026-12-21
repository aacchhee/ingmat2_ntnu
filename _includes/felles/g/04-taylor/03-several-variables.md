::: {.lesson-jumps}
[Tangentplanet](#tangent-plane) · [Andre orden](#second-order-several) · [Prøv på en halvkule](#move-tangent-plane) · [Kritiske punkter](#critical-points) · [Restledd](#remainder-several)
:::

### En målespiss som flytter seg i to retninger

Vi bruker målespissen fra [kapittel 1](felles-01-surfaces.qmd#several-variables) på en ny flate. Den står 5 cm over bordet. Akkurat her synker flaten med 3 cm per cm mot høyre. Rett fram er stigningen null.

Flytt spissen $0{,}1$ cm mot høyre. Hvis vi bruker stigningstallet i startpunktet, må vi senke spissen $3\cdot 0{,}1=0{,}3$ cm. Vi anslår høyden til $5-0{,}3=4{,}7$ cm.

Hva om vi i tillegg går $0{,}2$ cm fram? Bidraget i den retningen blir $0\cdot 0{,}2=0$. Vi får fortsatt $4{,}7$ cm. Betyr det at høyden på den virkelige flaten er den samme begge steder?

### Tangentplanet {#tangent-plane}

La $x$ måle posisjonen mot høyre og $y$ posisjonen framover. Vi måler alle lengdene i centimeter. Flaten i forsøket er

$$
f(x,y)=8-x^2-xy-y^2.
$$

Startstedet er $(2,-1)$. Vi finner høyden og stigningene ved å sette inn de to koordinatene.

| Hva trenger vi? | Regnestykke i startpunktet | Verdi |
|:---|:---|---:|
| Høyde | $8-2^2-2\cdot(-1)-(-1)^2$ | $5$ |
| Stigning mot høyre | $f_x=-2x-y$ | $-3$ |
| Stigning framover | $f_y=-x-2y$ | $0$ |

Når vi går til $(x,y)$, er stegene $h_1=x-2$ og $h_2=y-(-1)=y+1$. Vi bruker startverdien og legger til endringen fra hver retning.

$$
P_1(x,y)=5-3(x-2)+0(y+1).
$$

Grafen $z=P_1(x,y)$ er et plan. Det har samme høyde og samme stigning i begge koordinatretningene som flaten i startpunktet. Vi kaller det **tangentplanet**.

```{.math-exercise}
#| label: felles-taylor-plane-shift
#| field-labels: Steg mot høyre, Steg framover, Høyde fra tangentplanet
#| partial-credit: true
Gå fra $(2,-1)$ til $(1{,}9\,;\,-0{,}8)$. Bruk punktum i svarene.
$h_1=$ _[-1/10] cm og $h_2=$ _[1/5] cm
Hvilken høyde gir planet? $P_1=$ _[53/10] cm
```

**Den generelle regelen.** Vi starter i $p=(x_0,y_0)$ og går stegene $h_1=x-x_0$ og $h_2=y-y_0$. Når $f$ er differensierbar i $p$, har vi den lineære tilnærmingen

$$
P_1(x,y)=f(p)+f_x(p)h_1+f_y(p)h_2.
$$

De to stigningstallene utgjør [gradienten](felles-02-partials.qmd#gradient). Samler vi stegene i $\vec h=(h_1,h_2)$, kan vi skrive summen av de to produktene som et *prikkprodukt*, $\nabla f(p)\cdot\vec h$. Med tre eller flere variabler legger vi til ett produkt for hver ny retning.

### Hva mangler når vi bruker planet? {#second-order-several}

Sett $x=2+h_1$ og $y=-1+h_2$ inn i selve funksjonen. Gang ut parentesene og samle ledd av samme grad.

$$
\begin{aligned}
f(2+h_1,-1+h_2)
&=8-(2+h_1)^2\\
&\quad -(2+h_1)(-1+h_2)-(-1+h_2)^2\\
&=\underbrace{5-3h_1}_{\text{tangentplanet}}
\underbrace{-h_1^2-h_1h_2-h_2^2}_{\text{det vi manglet}}.
\end{aligned}
$$

Med $h_1=0{,}1$ og $h_2=0$ får vi $4{,}7-0{,}01=4{,}69$ cm. Med $h_2=0{,}2$ i tillegg får vi $4{,}7-0{,}01-0{,}02-0{,}04=4{,}63$ cm. Spissen må altså senkes ytterligere $0{,}06$ cm selv om stigningen framover var null i startpunktet.

Vi kan finne akkurat disse leddene med andrederiverte. For flaten vår er

$$
f_{xx}=-2,\qquad f_{xy}=f_{yx}=-1,\qquad f_{yy}=-2.
$$

For en funksjon med kontinuerlige andrederiverte nær $p$ får vi **Taylorpolynomet av andre orden** ved å legge tre ledd til planet. Alle de deriverte i formelen skal regnes ut i $p$.

$$
P_2(x,y)=P_1(x,y)+\frac12\left(
f_{xx}h_1^2+2f_{xy}h_1h_2+f_{yy}h_2^2\right).
$$

Hvorfor får $f_{xy}$ en faktor 2? Vi kan derivere først i $x$ og så i $y$, eller i motsatt rekkefølge. Begge bidragene er like. Når vi deler på 2, blir det blandede leddet $f_{xy}h_1h_2$.

```{.math-exercise}
#| label: felles-taylor-mixed-term
#| field-labels: Bidrag fra blandet ledd
For flaten med målespissen er $f_{xy}=-1$. Prøv $h_1=0{,}1$ og $h_2=-0{,}2$.
Hva blir bidraget fra det blandede leddet med fortegn? _[1/50] cm
```

I [hessematrisen](felles-03-extrema.qmd#hessian) står de fire andrederiverte i en tabell. Med stegene skrevet under hverandre i $\vec h$ betyr $\vec h^T$ at vi legger dem ved siden av hverandre. Du kan møte formelen i denne korte formen.

$$
\begin{aligned}
H_f(p)&=\begin{pmatrix}f_{xx}&f_{xy}\\f_{yx}&f_{yy}\end{pmatrix},\\
P_2(x,y)&=f(p)+\nabla f(p)\cdot\vec h+\tfrac12\vec h^T H_f(p)\vec h.
\end{aligned}
$$

Det siste produktet gir de samme tre leddene som ovenfor. For målespissen blir summen av dem $-h_1^2-h_1h_2-h_2^2$. Her treffer $P_2$ nøyaktig **overalt** fordi selve funksjonen er et andregradspolynom.

### Flytt tangeringspunktet på en halvkule {#move-tangent-plane}

Kan et andregradspolynom følge en rund flate? Se på den øvre halvdelen av en kuleflate med radius 3. Høyden er

$$
f(x,y)=\sqrt{9-x^2-y^2},\qquad x^2+y^2\le9.
$$

På toppen, rett over $(0,0)$, er høyden 3. Tangentplanet er vannrett, så $P_1(x,y)=3$. I $(1,1)$ ligger flaten lavere, i høyden $\sqrt{7}\approx2{,}646$.

Vi kan bruke kvadratroten fra [fane 4.1](#tangent-line) til å finne $P_2$ med lite regning. Trekk 9 utenfor rottegnet som 3. Da kjenner vi igjen formen $\sqrt{1+h}$ med $h=-(x^2+y^2)/9$.

$$
\begin{aligned}
\sqrt{9-x^2-y^2}
&=3\sqrt{1-\frac{x^2+y^2}{9}}\\
&\approx 3\left(1-\frac{x^2+y^2}{18}\right)
=3-\frac{x^2+y^2}{6}.
\end{aligned}
$$

Selve steget $h$ inneholder allerede kvadrater. Neste ledd i kvadratrotformelen ville inneholde $h^2$ og dermed fjerdepotenser. Her har vi alt vi trenger til andre orden.

**Prøv i figuren.** Start med $a=0$ og $x=1$. Den stiplede kurven viser tilnærmingen langs diagonalen $x=y$. Bytt fra første til andre orden. Hvor mye mindre blir feilen? Flytt så utviklingspunktet $(a,a)$ til $(1,1)$ mens du holder målepunktet fast. Hva skjer med feilen for begge ordener?

{{< include /_includes/felles/g/04-taylor/explore.html >}}

Romfiguren viser høyder fra 0 til 4. Hvis polynomet går utenfor dette området, kan du følge det videre i snittet. Legg merke til at skalaen i snittet da endrer seg.

Når $a=0$ og $x=1$, gir planet høyde 3 og andre orden høyde $3-2/6=8/3$. Når $a=x$, må begge anslagene gi riktig høyde. Se om det også stemmer ved $a=x=2$.

#### Hvordan regner vi med et annet startpunkt?

Inne i sirkelen $x^2+y^2<9$ gir kjerneregelen

$$
f_x(x,y)=\frac{-x}{\sqrt{9-x^2-y^2}},\qquad
f_y(x,y)=\frac{-y}{\sqrt{9-x^2-y^2}}.
$$

I punktet $(2,2)$ er høyden 1 og begge stigningstallene $-2$. Da er

$$
P_1(x,y)=1-2(x-2)-2(y-2).
$$

```{.math-exercise}
#| label: felles-taylor-diagonal-height
#| field-labels: Høyde fra tangentplanet langs diagonalen
Gå fra $(2,2)$ til $(1{,}9\,;\,1{,}9)$. Begge koordinatene minker med $0{,}1$.
Hvilken høyde gir tangentplanet? _[7/5]
```

For et startpunkt $(a,a)$ skriver vi `z0` for høyden der. Begge stigningstallene blir $-a/z_0$. Koden viser et lite utsnitt av halvkulen med tangentplanet som et nett. Hvordan vil nettet helle når du bytter fra `a = 0` til `a = 2`?

```{.pyodide-python}
#| label: felles-taylor-tangent-plane
import numpy as np
import matplotlib.pyplot as plt

a = 0
akse = np.linspace(a - 0.1, a + 0.1, 15)
X, Y = np.meshgrid(akse, akse)
Z = np.sqrt(9 - X**2 - Y**2)
z0 = np.sqrt(9 - 2*a**2)
P1 = z0 - a/z0 * (X - a) - a/z0 * (Y - a)

ax = plt.axes(projection="3d")
ax.plot_surface(X, Y, Z, color="tab:blue")
ax.plot_wireframe(X, Y, P1, color="orange")
ax.set(xlabel="x", ylabel="y", zlabel="z")
plt.show()
```

Ved $a=2$ synker planet både når $x$ øker og når $y$ øker. Langs diagonalen øker begge samtidig. Der endrer planhøyden seg med $-4$ per enhet økning i $x$.

#### Hvor mye bedre blir anslaget?

::::: {.grid}
::: {.g-col-12 .g-col-lg-5}
Vi går tilbake til utviklingspunktet $(0,0)$ og sammenligner

$$
P_1=3,\quad P_2=3-\frac{x^2+y^2}{6}.
$$

Hvilket anslag kommer nærmest i $(1,1)$? Halver så `t` i koden. Da halverer du begge koordinatene samtidig.
:::

::: {.g-col-12 .g-col-lg-7}
```{.pyodide-python}
#| label: felles-taylor-approximation-error
from math import sqrt

t = 1
x, y = t, t
hoyde = sqrt(9 - x**2 - y**2)
p2 = 3 - (x**2 + y**2)/6
print("Feil med plan:", abs(3 - hoyde))
print("Feil med P2:", abs(p2 - hoyde))
```
:::
:::::

Begge feilene avtar, og feilen med $P_2$ avtar raskest. For å se forskjellen mellom flaten og $P_2$ kan vi tegne selve feilen som en høyde. Hvor i kvadratet fra $-1$ til $1$ langs hver akse tror du denne høyden blir størst?

```{.pyodide-python}
#| label: felles-taylor-quadratic-surface
import numpy as np
import matplotlib.pyplot as plt

bredde = 1
akse = np.linspace(-bredde, bredde, 31)
X, Y = np.meshgrid(akse, akse)
Z = np.sqrt(9 - X**2 - Y**2)
P2 = 3 - (X**2 + Y**2)/6
feil = abs(Z - P2)

ax = plt.axes(projection="3d")
ax.plot_surface(X, Y, feil)
ax.set(xlabel="x", ylabel="y", zlabel="Absolutt feil")
plt.show()
print("Største feil i rutenettet:", feil.max())
```

Alle fire hjørner ligger like langt fra origo og gir like stor feil. Sett `bredde = 0.5`. Se på tallet under figuren når du sammenligner. Python tilpasser høydeaksen til det nye området.

### Hvorfor virker andrederivertstesten? {#critical-points}

På toppen av halvkulen er begge de første partiellderiverte null. I slike stasjonære punkter er tangentplanet vannrett. Andregradsleddene forteller hvordan vi beveger oss vekk fra planet.

| Andregradsledd | Hva skjer når vi går ut fra punktet? |
|:---|:---|
| $-(h_1^2+h_2^2)/6$ | Ned i alle retninger, som fra toppen av halvkulen. |
| $h_1^2+h_2^2$ | Opp i alle retninger, som fra bunnen av en skål. |
| $h_1^2-h_2^2$ | Opp langs én akse og ned langs den andre. Vi har en sadel. |

Når de andrederiverte er kontinuerlige nær punktet, blir resten liten sammenlignet med $h_1^2+h_2^2$ for små steg. Hvis andregradsleddene har samme strenge fortegn i alle retninger, avgjør de derfor om vi har en topp eller en bunn. Dette er ideen bak [andrederivertstesten i kapittel 3](felles-03-extrema.qmd#hessian).

Hvis andregradsleddene forsvinner helt, kan vi trenge flere ledd. I origo har både $x^4+y^4$ og $x^4-y^4$ Taylorpolynom $P_2=0$. Bare den første funksjonen har en bunn der. Prøv å gå langs $y$-aksen for å se forskjellen.

### Fordypning · Restleddet langs en rett linje {#remainder-several}

**Dette avsnittet er ikke pensum.** Vi kan følge en rett linje fra startpunktet til målepunktet. La $t$ fortelle hvor stor del av veien vi har gått.

$$
g(t)=f(x_0+t h_1,y_0+t h_2),\qquad 0\le t\le1.
$$

Ved $t=0$ er vi i startpunktet. Ved $t=1$ er vi framme. Hvis $f$ har kontinuerlige andrederiverte i et åpent område rundt hele linjestykket, kan vi bruke [Taylors teorem i én variabel](#error-bounds) på $g$. Steget i $t$ er 1, så for et tall $s$ mellom 0 og 1 får vi

$$
g(1)=g(0)+g'(0)+\tfrac12 g''(s).
$$

Kjerneregelen gir $g'(0)=f_x(p)h_1+f_y(p)h_2$. Vi kjenner igjen tangentplanet i de to første leddene. Restleddet er altså $g''(s)/2$.

For halvkulen med start i origo kan vi sjekke fortegnet direkte. Gang teller og nevner med $\sqrt{9-x^2-y^2}+3$.

$$
R_2(x,y)=\sqrt{9-x^2-y^2}-3
=-\frac{x^2+y^2}{\sqrt{9-x^2-y^2}+3}.
$$

Dette er negativt overalt utenfor origo der flaten er definert. Det vannrette tangentplanet ligger over flaten, akkurat som vi så i figuren.
