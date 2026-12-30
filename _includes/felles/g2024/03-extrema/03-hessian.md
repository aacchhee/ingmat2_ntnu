::: {.lesson-jumps}
[Testen](#second-derivative-test) · [Egenverdier](#diagonalisation) · [Undersøk gulvplaten](#plate-diagonal) · [Når testen ikke gir svar](#sine-product)
:::

### En sadel på skrå

På flaten $z=x^2+y^2$ fant vi en bunn i origo. Legg til et ledd som avhenger av begge koordinatene. Nå er høyden $f(x,y)=x^2+3xy+y^2$. Langs $x$-aksen er $y=0$, så vi ser bare $x^2$. Langs $y$-aksen ser vi bare $y^2$. Begge snittene viser fortsatt en bunn i origo.

Hva om du går på skrå? Sett $x=t$ og gå like langt i negativ $y$-retning, slik at $y=-t$. Nå bidrar også *kryssleddet* $3xy$.

$$
f(t,-t)=t^2-3t^2+t^2=-t^2.
$$

Du kommer **lavere** enn i origo, uansett hvor lite skritt du tar. Langs $x$-aksen kommer du høyere. De partiellderiverte $f_x=2x+3y$ og $f_y=3x+2y$ er begge null i origo. Vi har altså funnet et sadelpunkt.

```{.math-exercise}
#| label: felles-extrema-diagonal-section
#| vars: t
#| field-labels: Høyde på linjen y lik x
Flaten har høyden $f(x,y)=x^2+3xy+y^2$. Følg diagonalen $y=x$ gjennom origo. Sett $x=y=t$ og skriv høyden som et uttrykk i $t$.
$f(t,t)=$ _[5*t**2]
```

::: {.reading-step title="Gå i dybden · Se sadelen fra to sider"}

La $P$ stå i origo. Drei flaten til du ser det røde snittet fra siden. Skriv først $45$ og så $135$ i vinkelfeltet $\theta$. Hvilket snitt har en topp i midten? Se både på flaten og på retningen i kartet.

```{.jsxgraph #surface-diagonals scene="explorer" expression="x^2+3*x*y+y^2" x="0" y="0" overlays="direction" angle="45" fallback="To diagonale snitt gjennom origo på z = x² + 3xy + y². Drei retningen fra 45 til 135 grader og sammenlign hvordan snittene krummer."}
```

Stigningen i selve startpunktet er null i begge retninger. Hva må du se etter litt unna punktet for å skille en sadel fra en bunn?
:::

Hvordan kan vi fange opp det som skjer på skrå uten å gjette hvilken vei vi skal gå?

### Andrederivertstesten {#second-derivative-test}

Deriver $f_x=2x+3y$ én gang til. Med hensyn på $x$ får vi $2$. Med hensyn på $y$ får vi $3$. Det siste tallet måler hvordan stigningen i $x$-retningen endrer seg når vi går i $y$-retningen. Det er den *blandede andrederiverte*.

Gjør det samme med $f_y=3x+2y$. Skriv de to svarene i raden under den første. Tabellen over andrederiverte heter *hessematrisen*.

$$
H=\begin{pmatrix}
 f_{xx}& f_{xy}\\ f_{yx}& f_{yy}
\end{pmatrix}
=\begin{pmatrix}2&3\\3&2\end{pmatrix}.
$$

Vi ganger først de to tallene på hoveddiagonalen. Deretter trekker vi fra produktet av de to andre tallene. Resultatet kalles *determinanten* og skrives $\det H$ eller $\Delta$.

$$
\Delta=2\cdot 2-3\cdot 3=-5.
$$

Minustegnet bekrefter det vi så på skrå gjennom origo. Vi har en sadel.

#### Slik bruker du testen

**Før du bruker testen**, sjekk at punktet er stasjonært. Vi forutsetter også at alle andrederiverte er kontinuerlige i nærheten av punktet. Det gjelder blant annet for polynomer. Da er $f_{xy}=f_{yx}$.

Sett koordinatene til punktet inn i de andrederiverte. Kall de tre tallene $a=f_{xx}$, $b=f_{xy}$ og $c=f_{yy}$. I denne regelen er $a$ og $c$ de ferdig deriverte tallene.

$$
H=\begin{pmatrix}a&b\\b&c\end{pmatrix},
\qquad \Delta=ac-b^2.
$$

| Se først på $\Delta$ | Se så på $a$ | Konklusjon |
|---|---|---|
| $\Delta<0$ | Uansett fortegn | Sadelpunkt |
| $\Delta>0$ | $a>0$ | Lokalt minimum |
| $\Delta>0$ | $a<0$ | Lokalt maksimum |
| $\Delta=0$ | Uansett fortegn | Testen gir ikke svar |

Når $b=0$, er $\Delta=ac$. Vi kjenner igjen regelen fra [snittene i figuren](#saddle-slices). Ulike fortegn gir en sadel. To positive tall gir en bunn, og to negative gir en topp.

```{.math-exercise}
#| label: felles-extrema-negative-mixed
#| partial-credit: true
#| vars: b
#| field-labels: Determinant som funksjon av b, Determinant når b er minus to
I et stasjonært punkt er $f_{xx}=4$, $f_{xy}=f_{yx}=b$ og $f_{yy}=3$.
Skriv determinanten til hessematrisen som et uttrykk i $b$.
$\Delta=$ __[12-b**2]
Hva blir determinanten når $b=-2$? _[8]
```

Hva forteller testen om punktet når $b=-2$? Endrer konklusjonen seg hvis du bytter til $b=2$? Prøv så med $b=4$.

### Eksempel 1 – hvor ligger toppen? {#quadratic-peak}

For $f(x,y)=xy-x^2-y^2+x+4y$ er begge stigningene null i $(2,3)$. Der er høyden $7$. Deriver $f_x=y-2x+1$ og $f_y=x-2y+4$ én gang til. Sjekk tallene i matrisen,

$$
H=\begin{pmatrix}-2&1\\1&-2\end{pmatrix}.
$$

Vi får $\Delta=4-1=3$ og $f_{xx}=-2$. Vi står altså på en topp.

::: {.reading-step title="Gå i dybden · Finn det stasjonære punktet og høyden"}

Hvordan finner vi toppen når vi bare kjenner formelen? Vi bruker flaten

$$
f(x,y)=xy-x^2-y^2+x+4y.
$$

#### 1. Finn punktet

Hold $y$ fast når du deriverer med hensyn på $x$. Da gir $xy$ bidraget $y$. Hold i stedet $x$ fast når du finner $f_y$.

$$
\begin{aligned}
f_x&=y-2x+1=0,\\
f_y&=x-2y+4=0.
\end{aligned}
$$

Den første ligningen gir $y=2x-1$. Sett det inn for $y$ i den andre.

$$
x-2(2x-1)+4=0
\quad\Rightarrow\quad -3x+6=0.
$$

Vi får $x=2$ og dermed $y=2\cdot 2-1=3$.

#### 2. Bestem typen

Deriver de to uttrykkene én gang til.

$$
H=\begin{pmatrix}-2&1\\1&-2\end{pmatrix},
\qquad \Delta=(-2)(-2)-1^2=3.
$$

Først ser vi at $\Delta>0$. Så ser vi at $f_{xx}=-2<0$. Punktet $(2,3)$ er et lokalt maksimumspunkt.

#### 3. Finn høyden

Vi setter punktet inn i $f$ og får

$$
f(2,3)=2\cdot3-2^2-3^2+2+4\cdot3=7.
$$

:::

```{.math-exercise}
#| label: felles-extrema-peak-step
#| partial-credit: true
#| field-labels: Høyde etter skrittet, Fall fra toppen
På flaten $f(x,y)=xy-x^2-y^2+x+4y$ har toppen i $(2,3)$ høyden $7$.
Gå fra $x=2$ til $x=5/2$ mens du holder $y=3$ fast.
Ny høyde er _[27/4].
Hvor mye har høyden falt? Skriv et positivt tall. _[1/4]
```

::: {.reading-step title="Gå i dybden · Mål fallet ved siden av toppen"}

Sjekk høydene i Python. Hva skjer med fallet når du endrer `steg` fra `0.5` til `0.1`?

```{.pyodide-python}
#| label: felles-extrema-quadratic-peak
import numpy as np
import matplotlib.pyplot as plt

def f(x, y):
    return x*y - x**2 - y**2 + x + 4*y

steg = 0.5
print("På toppen:", f(2, 3))
print("Ved siden av:", f(2 + steg, 3))

X, Y = np.meshgrid(np.linspace(1, 3, 49), np.linspace(2, 4, 49))
ax = plt.axes(projection="3d")
ax.plot_surface(X, Y, f(X, Y))
ax.plot([2], [3], [f(2, 3)], "ro", zorder=5)
ax.set(xlabel="x", ylabel="y", zlabel="Høyde")
plt.show()
```

Sett $x=2+t$ og $y=3$ i formelen. Hvordan avhenger fallet av skrittlengden $t$?
:::

### Egenverdier og krumning {#diagonalisation}

Andrederivertstesten viste at vi sto på en topp. Hvilken vei synker høyden mest hvis vi tar ett lite skritt?

Legg to linjaler gjennom $(2,3)$ på kartet, én parallelt med hver akse. Vri dem sammen en åttendedels omdreining mot klokka. Den ene peker nå én enhet til høyre og én opp på kartet. Den andre peker én til venstre og én opp.

Langs disse to linjalene krummer flaten minst og mest. Målt med samme lengdeenhet er de andrederiverte $-1$ og $-3$. Disse tallene kalles *egenverdiene* til hessematrisen. Pilene langs de to linjalene kalles *egenvektorer*. Begge snittene krummer nedover. Høyden faller mest langs den andre linjalen.

Når vi ganger en *egenvektor* $\vec v$ med matrisen $H$, får vi samme pil ganget med et tall $\lambda$. Tallet kalles *egenverdien*. Vi skriver

$$
H\vec v=\lambda\vec v,\qquad \vec v\ne\vec 0.
$$

For en symmetrisk hessematrise kan vi alltid velge to slike akser. I det valgte punktet blir de blandede andrederiverte null i de nye koordinatene. Det å velge akser på denne måten kalles *diagonalisering*.

::: {.reading-step title="Gå i dybden · Sjekk retningene med matrisen"}

Vi skriver skrittene i en pil som to tall i en kolonne. For å gange en matrise med en kolonne regner vi ut ett tall per rad. Vi ganger sammen tall som står på samme plass, og legger sammen produktene.

$$
\begin{aligned}
\begin{pmatrix}-2&1\\1&-2\end{pmatrix}
\begin{pmatrix}1\\1\end{pmatrix}
&=\begin{pmatrix}-2\cdot1+1\cdot1\\1\cdot1-2\cdot1\end{pmatrix}\\
&=\begin{pmatrix}-1\\-1\end{pmatrix}
=-1\begin{pmatrix}1\\1\end{pmatrix}.
\end{aligned}
$$

Her er egenverdien $-1$. Pilen snur og beholder lengden.

Begge pilene har lengde $\sqrt{1^2+1^2}=\sqrt{2}$. Deler vi hver pil på $\sqrt{2}$, får vi en lengdeenhet langs hver av de nye aksene.
:::

```{.math-exercise}
#| label: felles-extrema-eigenvector-product
#| partial-credit: true
#| field-labels: Første komponent, Andre komponent
La $H=\begin{pmatrix}-2&1\\1&-2\end{pmatrix}$ og $\vec v=\begin{pmatrix}-1\\1\end{pmatrix}$.
Gang matrisen med vektoren.
$H\vec v=$ vec[3,-3]
```

Hvordan ser du av produktet at $\vec v$ er en egenvektor?

::: {.reading-step title="Gå i dybden · Fra matrisen til en likning"}

#### Finn egenverdiene for hånd

Trekk det ukjente tallet $\lambda$ fra begge tallene på hoveddiagonalen. Sett så determinanten lik null. Dette er ligningen for egenverdiene.

$$
\begin{aligned}
(-2-\lambda)^2-1^2&=0,\\
(-2-\lambda)^2&=1,\\
-2-\lambda&=1\quad\text{eller}\quad -1.
\end{aligned}
$$

Vi får tilbake $\lambda=-3$ og $\lambda=-1$.
:::

Akkurat som i [3.2](#saddle-slices) kan vi bruke fortegnene til å finne formen. I et stasjonært punkt med kontinuerlige andrederiverte i nærheten gjelder denne regelen.

| De to egenverdiene | Konklusjon i et stasjonært punkt |
|---|---|
| Begge negative | Lokalt maksimum |
| Begge positive | Lokalt minimum |
| Én positiv og én negativ | Sadelpunkt |
| Minst én null | Testen gir ikke svar |

### Undersøk gulvplaten {#plate-diagonal}

**Er det trygt å kalle midten en topp?** To kvadratiske plater har de samme [fem målingene](#three-heights). Alle målingene er simulerte. Midten har høyde 0 mm. Én meter mot øst, vest, nord og sør er høyden $-1$ mm. Tegn et kryss for hver plate og før på tallene. Hvor ville du målt hvis du fikk velge ett punkt til?

#### 1. Finn forskjellen mellom platene

Mål $x$ mot øst og $y$ mot nord i meter fra midten. Vi prøver en modell for høyden i millimeter,

$$
h(x,y)=-x^2+bxy-y^2.
$$

Sett inn $(1,0)$ og $(0,1)$. Hvorfor kan ingen av disse målingene bestemme $b$? I det nordøstre hjørnet får vi $h(1,1)=b-2$. Vi kan derfor finne $b$ ved å legge 2 til måltallet for høyden i millimeter.

| Plate | Høyde (mm) | $b$ |
|---|---:|---:|
| A | $-1$ | $1$ |
| B | $+1$ | ? |

For A får vi $-1+2=1$. Regn ut $b$ for B. Se for deg snittene langs $y=x$ og $y=-x$. Skisser dem for begge platene. Hvilket snitt tror du går fra å ha en topp til å ha en bunn i midten?

#### 2. Lag snittene i Python {#plate-profiles}

På diagonalen mot nordøst er $x=y=t$. På den andre er $x=t$ og $y=-t$. Avstanden fra sentrum er $\sqrt{2}|t|$ m på begge diagonalene. Sett $t=1$ i begge snittene på A. Hvilken høyde får du i hvert hjørne? Kjør koden og sjekk mot skissen.

```{.pyodide-python}
#| label: felles-extrema-plate-profiles
#| feedback-policy: measurement-study
#| task: To plater har høyde h(x,y) = -x² + bxy - y² i mm med x og y i meter. Finn b fra målingene i (1,1), først -1 mm og så +1 mm. Sammenlign snittene langs y = x og y = -x og prøv modellen mot to nye målinger. Hjelp studenten å skille mellom retningene og finne fortegnsfeil.
import numpy as np
import matplotlib.pyplot as plt

def platehoyde(x, y, b):
    return -x**2 + b*x*y - y**2

b = 1
print("Nordøst (mm)", platehoyde(1, 1, b))

t = np.linspace(-1, 1, 41)
plt.figure()
plt.plot(t, platehoyde(t, t, b), label="Sørvest–nordøst")
plt.plot(t, platehoyde(t, -t, b), "--", label="Nordvest–sørøst")
plt.axhline(0, color="gray", linewidth=0.7)
plt.xlabel("x (m)")
plt.ylabel("Høyde (mm)")
plt.legend()
plt.show()
```

Følg begge kurvene fra midten mot høyre. Hvilket hjørne ender du i? Her er `t` bare $x$-koordinaten. Legg til en `print`-linje som gir høyden i det sørøstre hjørnet $(1,-1)$. Stemmer den med grafen?

Endre bare `b` til verdien for B. Hvilket snitt bøyer nå den andre veien? Pek ut et punkt som ligger høyere enn midten, og et som ligger lavere.

#### 3. Finn igjen snittene i egenvektorene {#plate-directions}

Sjekk at $h_x=-2x+by$ og $h_y=bx-2y$ begge er null i midten for **begge** platene. Deriver én gang til,

$$
H=\begin{pmatrix}-2&b\\b&-2\end{pmatrix}.
$$

For A kjenner vi igjen matrisen fra [toppen i $(2,3)$](#quadratic-peak). Hvilke fortegn venter du for egenverdiene til B? Regn ut $\Delta=4-b^2$ for hånd som kontroll.

##### Sjekk med Python

Dette vinduet kan kjøres for seg. Kjør først med `b = 1`. Sett deretter inn verdien for B. `np.linalg.eigh` gir egenverdiene i stigende rekkefølge. `[:, 0]` henter hele første kolonne, altså pilen til den minste egenverdien.

```{.pyodide-python}
#| label: felles-extrema-hessian-eigenvalues
import numpy as np

b = 1
H = np.array([[-2, b], [b, -2]])
egenverdier, egenvektorer = np.linalg.eigh(H)
print("Høyde i nordøst (mm)", b - 2)
print("Høyde i nordvest (mm)", -b - 2)
print("Egenverdier:", egenverdier)
print("Første pil:", egenvektorer[:, 0])
print("Andre pil:", egenvektorer[:, 1])
```

Har pilen to komponenter med samme fortegn, følger den $y=x$. Med ulike fortegn følger den $y=-x$. Pilen kan snus uten at linjen endres. Pek ut kurven som hører til den **største** egenverdien på B. Hva skjer med høyden når du går fra midten langs denne linjen?

```{.math-exercise}
#| label: felles-extrema-mixed-eigenvalues
#| partial-credit: true
#| field-labels: Minste egenverdi, Største egenverdi, Determinant
I et stasjonært punkt er hessematrisen $H=\begin{pmatrix}-2&3\\3&-2\end{pmatrix}$.
Finn egenverdiene til $H$ og regn ut determinanten.
Minste egenverdi er _[-5].
Største egenverdi er _[1].
$\det H=$ _[-5]
```

#### 4. Prøv modellen mot en ny måling {#plate-check}

Bruk plate B. Les av begge kurvene ved $x=0{,}5$ m. Den ene går gjennom $(0{,}5,0{,}5)$, den andre gjennom $(0{,}5,-0{,}5)$ på kartet. Kontroller anslagene ved å sette inn koordinatene i formelen eller ved å endre koordinatene i `print`-linjene i [vinduet med snittene](#plate-profiles).

Skriv ned begge høydene i millimeter før du åpner målingene. Vi godtar et avvik på høyst $0{,}10$ mm i absoluttverdi.

::: {.details title="Vis kontrollmålingene for plate B"}

| Sted | Målt høyde |
|---|---:|
| Halvveis mot nordøst | $0{,}20$ mm |
| Halvveis mot sørøst | $-0{,}95$ mm |

Regn ut **måling minus anslag** begge steder. Hvor holder modellen kravet?
:::

Hvor ville du målt på nytt? Begrunn valget med et avvik. Forklar hvordan de fem første målingene kunne skjule en sadel. Hva vet du sikkert om **modellen**, og hva krever flere målinger på selve platen?

::: {.reading-step title="Gå i dybden · Mellom topp og sadel"}

Finn først en verdi av `b` som gjør snittet langs $y=x$ vannrett. Prøv så `b = 2` i begge vinduene. Hva skjer med den største egenverdien? Sett $y=x$ i formelen for $h$ og undersøk hva testen ikke kan avgjøre alene.
:::

#### Hvorfor gir begge metodene samme svar? {#test-justification}

Determinanten er produktet av egenverdiene. For toppen i $(2,3)$ med $b=1$ gir $(-3)\cdot(-1)=3$ den samme determinanten som i andrederivertstesten.

::: {.reading-step title="Gå i dybden · Sammenhengen mellom determinanten og egenverdiene"}

Når vi trekker $\lambda$ fra begge diagonaltallene i $H$ og regner ut determinanten, får vi

$$
(a-\lambda)(c-\lambda)-b^2
=\lambda^2-(a+c)\lambda+\Delta.
$$

Egenverdiene $\lambda_1$ og $\lambda_2$ er nullpunktene til polynomet. Skriver vi polynomet som $(\lambda-\lambda_1)(\lambda-\lambda_2)$, ser vi at konstantleddet er $\lambda_1\lambda_2=\Delta$.

- Et negativt produkt betyr ulike fortegn. Flaten krummer opp langs én av de nye aksene og ned langs den andre.
- Et positivt produkt betyr like fortegn. Begge krummer samme vei. Da holder det å sjekke én retning, for eksempel den opprinnelige $x$-aksen der den andrederiverte er $a$.
- Et produkt lik null betyr at minst én retning har andrederivert null. Da kan tredje- og fjerdepotenser få siste ord, slik vi så i [3.2](#inconclusive-test).

I [neste kapittel](felles-04-taylor.qmd#several-variables) ser vi hvordan andrederiverte gir en tilnærming til selve flaten rundt punktet.
:::

### Eksempel 2 – når testen ikke gir svar {#sine-product}

Når $\Delta=0$, kan vi fortsatt undersøke selve funksjonen. For $f(x,y)=\sin(xy)$ vet vi at høyden aldri overstiger $1$. Langs hele kurven $xy=\pi/2$ er høyden akkurat $1$.

::: {.reading-step title="Gå i dybden · Finn de stasjonære punktene til sinus av et produkt"}

#### Finn de stasjonære punktene

For $f(x,y)=\sin(xy)$ gir kjerneregelen

$$
f_x=y\cos(xy),\qquad f_y=x\cos(xy).
$$

Begge uttrykkene skal være null. Vi må passe på at vi ikke deler bort en mulig løsning.

- Er $\cos(xy)$ forskjellig fra null, må både $x$ og $y$ være null. Det gir origo.
- Er $\cos(xy)=0$, er begge uttrykkene allerede null. Det skjer langs kurvene $xy=\pi/2+n\pi$ for hvert heltall $n$.

#### Prøv testen

I origo er $\sin(0)=0$ og $\cos(0)=1$. De to rene andrederiverte blir null, mens den blandede blir $1$. Derfor får vi

$$
H(0,0)=\begin{pmatrix}0&1\\1&0\end{pmatrix},
\qquad \Delta=0\cdot0-1^2=-1.
$$

Origo er et sadelpunkt. Langs kurvene med $\cos(xy)=0$ får vi derimot $\Delta=0$. Der gir testen ikke svar.

#### Regn ut de andrederiverte

For å finne $f_{xy}$ deriverer vi $y\cos(xy)$ med hensyn på $y$. Produktregelen gir ett ledd fra hver faktor.

$$
\begin{aligned}
f_{xy}&=\cos(xy)-xy\sin(xy),\\
f_{xx}&=-y^2\sin(xy),\\
f_{yy}&=-x^2\sin(xy).
\end{aligned}
$$

På kurvene der $\cos(xy)=0$, forsvinner det første leddet i $f_{xy}$. Setter vi de tre andrederiverte inn i formelen for determinanten, får vi

$$
\Delta=x^2y^2\sin^2(xy)-\big(-xy\sin(xy)\big)^2=0.
$$

#### Bruk det vi vet om sinus

Når $xy=\pi/2$, er $\sin(xy)=1$. Det er så høyt sinus kan komme. **Alle** punkter langs denne kurven gir et globalt maksimum. Når $xy=-\pi/2$, får vi på samme måte et globalt minimum. Generelt gir partall $n$ en topp og oddetall $n$ en bunn.

:::

```{.math-exercise}
#| label: felles-extrema-sine-peak-curve
#| partial-credit: true
#| field-labels: y når x er minus én, y når x er én
På flaten $z=\sin(xy)$ gir alle punktene på kurven $xy=\pi/2$ størst mulig høyde.
Finn to punkter på denne kurven. Skriv pi for $\pi$.
Når $x=-1$, er $y=$ _[-pi/2].
Når $x=1$, er $y=$ _[pi/2].
```

::: {.reading-step title="Gå i dybden · Tegn punktene der sinus er størst"}

Koden markerer de to punktene. Bytt `produkt` til `-np.pi/2`. Hvordan flytter punktene seg i $xy$-planet, og hva skjer med høydene?

```{.pyodide-python}
#| label: felles-extrema-sine-product
import numpy as np
import matplotlib.pyplot as plt

akse = np.linspace(-2, 2, 49)
X, Y = np.meshgrid(akse, akse)
produkt = np.pi/2
x = np.array([-1, 1])
y = produkt/x
print("Høyder:", np.sin(x*y))

ax = plt.axes(projection="3d")
ax.plot_surface(X, Y, np.sin(X*Y), alpha=0.65)
ax.plot(x, y, np.sin(x*y), "ro", zorder=5)
ax.set(xlabel="x", ylabel="y", zlabel="Høyde")
plt.show()
```
:::

Vi har undersøkt formen nær ett punkt om gangen. [Hvordan finner vi største og minste verdi på et helt område?](#optimisation)
