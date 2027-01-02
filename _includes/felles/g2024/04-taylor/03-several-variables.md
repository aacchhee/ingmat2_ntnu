### Ett steg mot høyre og ett fram

Med én variabel anslo vi endringen ved å gange stigningstallet med steget. Kan vi legge sammen to slike anslag når vi flytter oss i to retninger på en flate?

Vi bruker målespissen fra [kapittel 1](felles-01-surfaces.qmd#several-variables) på en ny flate. Spissen står 5 cm over bordet. Akkurat her synker flaten med 3 cm per cm mot høyre. Rett fram er stigningen null.

Flytt spissen $0{,}1$ cm mot høyre. Bruker vi stigningstallet i startpunktet, må vi senke spissen $3\cdot 0{,}1=0{,}3$ cm. Vi anslår høyden til $5-0{,}3=4{,}7$ cm.

Gå så $0{,}2$ cm fram. Bidraget fra denne retningen blir $0\cdot 0{,}2=0$. Anslaget er fortsatt $4{,}7$ cm. **Er den virkelige høyden den samme begge steder?**

### Første orden · tangentplanet {#tangent-plane}

La $x$ måle posisjonen mot høyre og $y$ posisjonen framover. Alle lengdene er i centimeter. Flaten i forsøket er

$$
f(x,y)=8-x^2-xy-y^2.
$$

Vi starter i $(2,-1)$. Tabellen viser hvor høyden og de to stigningstallene kommer fra.

| Hva trenger vi? | Uttrykk | Verdi i $(2,-1)$ |
|:---|:---|---:|
| Høyde | $8-x^2-xy-y^2$ | $5$ |
| Stigning mot høyre | $f_x=-2x-y$ | $-3$ |
| Stigning framover | $f_y=-x-2y$ | $0$ |

Når vi går til $(x,y)$, er stegene $h_1=x-2$ og $h_2=y-(-1)=y+1$. Vi bruker startverdien og legger til endringen fra hver retning.

$$
P_1(x,y)=5-3(x-2)+0(y+1).
$$

Grafen $z=P_1(x,y)$ er et plan. I startpunktet har det samme høyde og samme stigning i begge koordinatretningene som flaten. Vi kaller det **tangentplanet**.

```{.math-exercise}
#| label: felles-taylor-plane-shift
#| field-labels: Steg i x-retningen, Steg i y-retningen, Høyde fra tangentplanet
#| partial-credit: true
En målespiss følger en flate. I $(2,-1)$ er høyden $5$ cm. Stigningstallene er $-3$ i $x$-retningen og $0$ i $y$-retningen.
Flytt spissen til $(1{,}9\,;\,-0{,}8)$. Alle mål er i centimeter. Bruk punktum i svarene.
Finn steget $h_1$ i $x$-retningen og steget $h_2$ i $y$-retningen. Ta med fortegn.
$h_1=$ _[-1/10] cm og $h_2=$ _[1/5] cm
Bruk tangentplanet fra $(2,-1)$. Hvilken høyde anslår du i den nye posisjonen? $P_1=$ _[53/10] cm
```

::: {.reading-step title="Gå i dybden · Se hvor planet treffer flaten"}

Se på flaten fra siden. Slå **Tangentplan** av og på. Ligger planet over eller under flaten litt unna $(2,-1)$? Hva betyr det for høydene du anslår med $P_1$?

```{.jsxgraph #surface-tangent scene="explorer" expression="8-x^2-x*y-y^2" x="2" y="-1" overlays="plane" fallback="Flaten z = 8 − x² − xy − y² med tangentplanet i (2, −1). Flytt kontaktpunktet og sammenlign helningen til de to planene."}
```

Figuren beregner stigningene med små steg. Ser du et tall som `1,78E−11` foran $y$? Det betyr $1{,}78\cdot 10^{-11}$. Her skyldes det lille avviket fra null avrunding.

Flytt kontaktpunktet $P$ til $(0,0)$. Hvordan har helningen endret seg? Bruk uttrykkene for $f_x$ og $f_y$ i tabellen til å forklare det du ser.
:::

#### Slik setter du opp planet i et nytt punkt

Start i $p=(x_0,y_0)$ og finn stegene $h_1=x-x_0$ og $h_2=y-y_0$. Når $f$ er differensierbar i $p$, er den lineære tilnærmingen

$$
P_1(x,y)=f(p)+f_x(p)h_1+f_y(p)h_2.
$$

De to stigningstallene utgjør [gradienten](felles-02-partials.qmd#gradient). Samler vi stegene i $\vec h=(h_1,h_2)$, kan vi skrive summen av de to produktene som et *skalarprodukt*, $\nabla f(p)\cdot\vec h$. Med tre eller flere variabler legger vi til ett produkt for hver ny retning.

### Hvor langt kan vi bruke samme plan? {#prediction-errors}

Vi skal anslå høyden langs [sti A](felles-02-partials.qmd#path-slope). Målelaget starter i $P=(3,4)$ på høyden 10,26 m. Først går de 0,3 m øst og 0,4 m nord. Deretter prøver de fem ganger så langt fra samme startpunkt, i samme retning. Alle avstandene i tabellen er i meter.

| Fra $P$ | Øst | Nord | På kartet |
|:---|---:|---:|---:|
| Nær | 0,3 | 0,4 | 0,5 |
| Fjern | 1,5 | 2,0 | 2,5 |

#### Anslag på to avstander {#check-heights}

I [kapittel 2](felles-02-partials.qmd#grid-neighbours) brukte vi bare de fire naboene langs aksene for å anslå stigningene. Vi fikk $0{,}06$ mot øst og $-0{,}02$ mot nord, begge i m/m.

Med nøyaktig høyde og nøyaktige deriverte ville vi fått [Taylorpolynomet av første orden](#tangent-plane). Vi setter inn måletallene i stedet. Med $h$ meter øst og $k$ meter nord gir planet vårt høyden

$$
L(h,k)=10{,}26+0{,}06h-0{,}02k.
$$

I det nærmeste punktet får vi $10{,}26+0{,}018-0{,}008=10{,}27$ m. Når vi femdobler begge stegene, hva blir fem ganger så stort? Skriv ned begge anslagene før du kjører koden. Vent med å bla ned til kontrollmålingene.

```{.pyodide-python}
#| label: felles-taylor-height-estimates
def planhoyde(h, k):
    return 10.26 + 0.06*h - 0.02*k

for faktor in [1, 5]:
    anslag = planhoyde(0.3*faktor, 0.4*faktor)
    print("Avstand (m)", 0.5*faktor, "Anslag (m)", round(anslag, 3))
```

#### Sjekk mot målinger som ble holdt utenfor

Her er tre simulerte kontrollmålinger i meter på hvert sted. Ingen av stedene inngikk i beregningen av planet. Første rad er den samme [kontrollen som i kapittel 2](felles-02-partials.qmd#height-prediction).

| Fra $P$ | 1 | 2 | 3 |
|:---|---:|---:|---:|
| 0,5 m | 10,25 | 10,27 | 10,28 |
| 2,5 m | 10,26 | 10,27 | 10,28 |

Vi regner **måling minus anslag**. Første avlesning nær start gir $10{,}25-10{,}27=-0{,}02$ m. Minustegnet betyr at planet ligger for høyt. Den absolutte feilen mot denne avlesningen er $0{,}02$ m.

Bruk nå gjennomsnittet av tre målinger som sammenligningsverdi. `np.mean` finner gjennomsnittet, og `abs` gir størrelsen uten fortegn. Vil alle tre målingene ligge på samme side av planet begge steder? Kjør først [vinduet med planet](#prediction-errors).

Nær start er avvikene i mm $-20$, $0$ og $+10$. Hvor mye bommer vi i gjennomsnitt? Prøv to måter. Tar du absoluttverdien **etter** at du har regnet ut gjennomsnittet, kan avvik med motsatt fortegn oppheve hverandre. Tar du den **først**, teller hvert avvik fullt ut. Sammenlign $|{-20}+0+10|/3$ med $(20+0+10)/3$ før du kjører koden.

```{.pyodide-python}
#| label: felles-taylor-height-residuals
import numpy as np

def kontroller(faktor, malt):
    anslag = planhoyde(0.3*faktor, 0.4*faktor)
    feil = np.array(malt) - anslag
    avvik = np.mean(feil)
    spenn = max(malt) - min(malt)
    print("Avstand (m)", 0.5*faktor)
    print("Gjennomsnittsavvik (mm)", round(1000*avvik, 1))
    print("Absoluttverdi av snittet (mm)", round(1000*abs(avvik), 1))
    print("Snitt av absoluttavvik (mm)", round(1000*np.mean(abs(feil)), 1))
    print("Spenn i målingene (mm)", round(1000*spenn, 1))

kontroller(1, [10.25, 10.27, 10.28])
kontroller(5, [10.26, 10.27, 10.28])
```

Bytt bare den første avlesningen fra `10.25` til `10.27`. Skifter gjennomsnittsavviket fortegn? Hvorfor endrer ingen av anslagene seg? Hvilket av de to målene uten fortegn ville du brukt for å sammenligne to metoder på mange steder?

### Hva skyldes avviket? {#measurement-error}

- **Tilnærmingsfeil.** Selv med perfekte målinger kan bakken bøye av fra tangentplanet. For en glatt flate beskriver [andregradsleddene](#second-order-several) hvordan krumningen bidrar. Femdobler vi begge stegene, blir hvert ledd med $h^2$, $hk$ eller $k^2$ ganget med 25.
- **Måleusikkerhet.** Avlesningene varierer. Også starthøyden og naboene kan være målt litt feil. Spennet i tre målinger sier noe om variasjonen, men gir ingen sikker feilgrense. En feil i nullpunktet kan for eksempel flytte alle tre avlesningene like mye.

Det observerte avviket omfatter også feilen ved å anslå stigningene fra naboer flere meter unna. Vi kan derfor ikke lese av det matematiske [restleddet](#taylor-error) direkte. Hvilket av de to stedene gir tydeligst grunn til å måle tettere?

**Prøv med egne data eller et annet sted på [tomta](felles-01-surfaces.qmd#measured-surface).** Velg et nytt punkt nær et indre målepunkt. På tomta kan dere holde av første sving på sti A og bruke startpunktet $P$. Skriv ned startverdien, begge stigningene og stegene med enheter. Regn ut anslaget før dere åpner kontrollmålingen. Har dere gjentatte målinger på stedet, sammenlign avviket med variasjonen. Hva ville fått dere til å forkaste anslaget?

::: {.reading-step title="Gå i dybden · Hva om høydemåleren viser to centimeter for mye?"}
Vi skal sjekke et tangentplan ute på en sti. Fra starten regner vi med å komme 5 cm høyere. Måleren viser 10,20 m ved start og 10,23 m ved slutten. Vi har målt en økning på 3 cm. Det mangler altså 2 cm. Så oppdager vi at måleren hele tiden har vist 2 cm for mye. Har vi funnet forklaringen?

Trekk 2 cm fra begge høydene. Nå får vi $10{,}21-10{,}18=0{,}03$ m. Forskjellen er fortsatt 3 cm. En fast feil i nullpunktet faller bort når vi tar differansen.

Hva om måleren bare viste 2 cm for mye **ved start**? Da blir økningen $10{,}23-10{,}18=0{,}05$ m. Denne gangen stemmer anslaget. Det er verdt å sjekke nullpunktet både før og etter turen.
:::

::: {#physical-increments .reading-step title="Gå i dybden · Kan mer luft veie opp for mer varme?"}
En plate varmes opp mens luft strømmer forbi. Vi vil holde temperaturen stabil. Rundt 100 W og 2 m/s har vi målt disse endringene etter at temperaturen har stabilisert seg.

| Endring alene | Temperaturendring |
|:---|---:|
| 10 W mer effekt | $+2$ °C |
| 1 m/s høyere lufthastighet | $-3$ °C |

La $P$ være effekten i watt og $v$ lufthastigheten i m/s. Vi anslår $T_P\approx 2/10=0{,}2$ °C per watt og $T_v\approx -3$ °C per m/s. Vi kan ikke sammenligne 0,2 og 3 direkte. Hvor mye kan vi faktisk endre hver innstilling?

Øker vi effekten med 5 W og lufthastigheten med 0,2 m/s, får vi to bidrag i **samme enhet**. Det første er $0{,}2\cdot5=1$ °C. Regn ut det andre. Blir platen varmere eller kaldere?

Dette vinduet virker for seg. Erstatt `pass` med en linje som returnerer den samlede temperaturendringen. Prøv så å endre bare fartsøkningen. Hvor stor må den være for at de to bidragene skal oppheve hverandre ifølge modellen?

```{.pyodide-python}
#| label: felles-taylor-temperature-change
#| task: "Bruk de to målte stigningene og endringene i watt og meter per sekund til å anslå samlet temperaturendring i grader. Undersøk hvordan økt lufthastighet kan veie opp for økt effekt."
#| feedback-policy: measurement-study
def temperaturendring(watt, fart):
    per_watt = 0.2
    per_fart = -3
    pass

endring = temperaturendring(5, 0.2)
if endring is None:
    print("Fyll inn return-linjen.")
else:
    print("Endring (°C)", round(endring, 3))
```

Med 5 W ekstra må vi få bort én grad. Hver ekstra m/s senker temperaturen med tre grader ifølge modellen. Derfor trenger vi omtrent $1/3$ m/s høyere lufthastighet. Hvordan ville du sjekket anslaget med en ny måling?
:::

### Andre orden · hva mangler i planet? {#second-order-several}

På stien kunne vi måle et avvik uten å vite hvor mye av det som skyldtes krumningen. La oss gå tilbake til målespissen. Vi fikk samme anslag, 4,7 cm, både før og etter at vi flyttet den fram. Her kjenner vi formelen for flaten og kan se nøyaktig hva planet utelater.

Vi sjekker anslaget ved å sette $x=2+h_1$ og $y=-1+h_2$ inn i selve funksjonen. Gang ut parentesene og samle ledd av samme grad.

$$
\begin{aligned}
f(2+h_1,-1+h_2)
&=8-(2+h_1)^2\\
&\quad -(2+h_1)(-1+h_2)-(-1+h_2)^2\\
&=\underbrace{5-3h_1}_{\text{tangentplanet}}
\underbrace{-h_1^2-h_1h_2-h_2^2}_{\text{det vi manglet}}.
\end{aligned}
$$

Sett inn stegene fra starten av fanen. Vi måler fortsatt i centimeter.

| Hvor er spissen? | Anslag fra planet | Høyde på flaten |
|:---|---:|---:|
| $0{,}1$ mot høyre | $4{,}7$ | $4{,}69$ |
| I tillegg $0{,}2$ fram | $4{,}7$ | $4{,}63$ |

I første rad trekker vi fra $0{,}01$ cm. I andre rad trekker vi i tillegg fra $0{,}02$ cm og $0{,}04$ cm. Vi må senke spissen ytterligere $0{,}06$ cm når vi går fram, selv om stigningen framover var null i startpunktet.

#### Finn de tre leddene med andrederiverte

For flaten vår er $f_{xx}=-2$, $f_{xy}=f_{yx}=-1$ og $f_{yy}=-2$. Se hvordan disse tallene gir de tre leddene vi manglet.

$$
\frac12\big(-2h_1^2-2h_1h_2-2h_2^2\big)
=-h_1^2-h_1h_2-h_2^2.
$$

For en funksjon med kontinuerlige andrederiverte nær $p$ får vi **Taylorpolynomet av andre orden** på samme måte. Alle de deriverte i formelen skal regnes ut i $p$.

$$
P_2(x,y)=P_1(x,y)+\frac12\left(
f_{xx}h_1^2+2f_{xy}h_1h_2+f_{yy}h_2^2\right).
$$

Hvorfor får $f_{xy}$ en faktor 2? Vi kan derivere først i $x$ og så i $y$, eller i motsatt rekkefølge. Begge bidragene er like. Når vi deler på 2, blir det blandede leddet $f_{xy}h_1h_2$.

```{.math-exercise}
#| label: felles-taylor-mixed-term
#| field-labels: Bidrag fra blandet ledd
Høyden på en flate er $f(x,y)=8-x^2-xy-y^2$. Alle mål er i centimeter. Den blandede deriverte er $f_{xy}=-1$.
Vi tar stegene $h_1=0{,}1$ i $x$-retningen og $h_2=-0{,}2$ i $y$-retningen.
Hvor mye bidrar det blandede leddet i Taylorpolynomet av andre orden til høyden? Ta med fortegnet.
$f_{xy}h_1h_2=$ _[1/50] cm
```

::: {.reading-step title="Gå i dybden · Slik leser du formelen med hessematrisen"}

Vi kan samle de tre andregradsleddene i ett produkt. I [hessematrisen](felles-03-extrema.qmd#hessian-matrix) står de fire andrederiverte i en tabell. Skriver vi stegene under hverandre i $\vec h$, betyr $\vec h^T$ at vi legger dem ved siden av hverandre. Da kan vi skrive

$$
\begin{aligned}
H_f(p)&=\begin{pmatrix}f_{xx}&f_{xy}\\f_{yx}&f_{yy}\end{pmatrix},\\
P_2(x,y)&=P_1(x,y)+\tfrac12\vec h^T H_f(p)\vec h.
\end{aligned}
$$

Prøv med tallene for målespissen. Gang først hver rad i matrisen med kolonnen av steg.

$$
\begin{pmatrix}-2&-1\\-1&-2\end{pmatrix}
\begin{pmatrix}h_1\\h_2\end{pmatrix}
=\begin{pmatrix}-2h_1-h_2\\-h_1-2h_2\end{pmatrix}.
$$

Gang det øverste uttrykket med $h_1$ og det nederste med $h_2$. Legg sammen og del på 2. Ser du hvor de to like bidragene til det blandede leddet kommer fra?
:::

::: {.reading-step title="Gå i dybden · Hva vinner vi på å halvere steget?"}
Prøv flaten $f(x,y)=1+x+xy+x^3$ nær origo, med enhetsløse tall. Planet gir $P_1=1+x$. Siden $f_{xy}(0,0)=1$, legger vi til $\tfrac12(2xy)=xy$ for å få $P_2$.

- Ved $(0{,}4,0{,}2)$ er $P_1=1{,}4$ og $P_2=1{,}48$. Fasiten er $1{,}48+0{,}064=1{,}544$. Feilene $f-P_1$ og $f-P_2$ er 0,144 og 0,064.
- Halver begge steg. Nå blir $f=1{,}2+0{,}02+0{,}008=1{,}228$. Feilene er 0,028 og 0,008. Tredjegradsleddet er blitt åtte ganger så lite.

Hva hvis bare $y$ skifter fortegn i det første punktet? Da er $f-P_1=-0{,}08+0{,}064=-0{,}016$. Ledd med motsatte fortegn kan gjøre planet mer treffsikkert enn andregradsanslaget akkurat der.
:::

### Prøv på en halvkule {#move-tangent-plane}

For målespissen treffer $P_2$ nøyaktig overalt fordi selve funksjonen er et andregradspolynom. Hvor godt følger det en rund flate?

Vi velger en kule med radius 3 og måler alle lengdene i samme enhet. På den øvre halvdelen av kuleflaten er høyden

$$
f(x,y)=\sqrt{9-x^2-y^2},\qquad x^2+y^2\le9.
$$

På toppen, rett over $(0,0)$, er høyden 3. Tangentplanet er vannrett, så $P_1(x,y)=3$. Vi finner en bedre tilnærming ved å bruke kvadratroten fra [fane 4.1](#tangent-line). Trekk 9 utenfor rottegnet som 3. Da får vi formen $\sqrt{1+h}$ med $h=-(x^2+y^2)/9$.

$$
\begin{aligned}
\sqrt{9-x^2-y^2}
&=3\sqrt{1-\frac{x^2+y^2}{9}}\\
&\approx 3\left(1-\frac{x^2+y^2}{18}\right)
=3-\frac{x^2+y^2}{6}.
\end{aligned}
$$

Steget $h$ inneholder allerede kvadrater. Neste ledd i kvadratrotformelen ville inneholde $h^2$ og dermed fjerdepotenser. Her har vi alt vi trenger til andre orden.

#### Sammenlign anslagene i figuren

1. Start med utviklingspunktet $(a,a)=(0,0)$ og målepunktet $(x,x)=(1,1)$. Les av feilen med første orden.
2. Bytt til andre orden. Sammenlign feilene og følg den stiplede kurven i snittet langs diagonalen $x=y$.
3. Hold målepunktet fast og flytt utviklingspunktet til $(1,1)$. Hva skjer med feilen for begge ordener?

{{< include /_includes/felles/g2024/04-taylor/explore.html >}}

Romfiguren viser høyder fra 0 til 4. Går polynomet utenfor dette området, kan du følge det videre i snittet. Legg merke til at skalaen i snittet da endrer seg.

#### Kontroller feilen i Python

Vi starter igjen i $(0,0)$ og sammenligner

$$
P_1=3,\quad P_2=3-\frac{x^2+y^2}{6}.
$$

```{.math-exercise}
#| label: felles-taylor-hemisphere-error
#| field-labels: Reduksjon i absolutt feil
Halvkulen har høyde $f(x,y)=\sqrt{9-x^2-y^2}$. Rundt origo er $P_1=3$ og $P_2=3-(x^2+y^2)/6$.
I $(1,1)$ ligger begge anslagene over flaten. Finn forskjellen mellom de absolutte feilene i dette punktet.
Når vi går fra første til andre orden, avtar feilen med _[1/3] lengdeenheter. Svar med en brøk.
```

Sjekk tallene fra figuren ved $x=y=1$. Halver så `t`. Da halverer du begge koordinatene samtidig. Hvilken av de to feilene tror du avtar raskest?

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

Begge feilene avtar når vi nærmer oss toppen. Ved selve utviklingspunktet må begge anslagene gi riktig høyde.

#### Flytt utviklingspunktet mot kanten

Hva skjer med det vannrette planet når vi flytter utviklingspunktet til $(2,2)$? Inne i sirkelen $x^2+y^2<9$ gir kjerneregelen

$$
f_x(x,y)=\frac{-x}{\sqrt{9-x^2-y^2}},\qquad
f_y(x,y)=\frac{-y}{\sqrt{9-x^2-y^2}}.
$$

I $(2,2)$ er høyden 1 og begge stigningstallene $-2$. Nå er tangentplanet gitt ved

$$
P_1(x,y)=1-2(x-2)-2(y-2).
$$

```{.math-exercise}
#| label: felles-taylor-diagonal-height
#| field-labels: Høyde fra tangentplanet langs diagonalen
På halvkulen $z=\sqrt{9-x^2-y^2}$ er høyden $1$ i $(2,2)$. Begge stigningstallene der er $-2$.
Bruk tangentplanet fra $(2,2)$ til å anslå høyden i $(1{,}9\,;\,1{,}9)$.
$P_1(1{,}9\,;\,1{,}9)=$ _[7/5] lengdeenheter
```

Sjekk anslaget i figuren ved å bruke første orden og sette $a=2$ og $x=1{,}9$.

::: {.reading-step title="Gå i dybden · Tegn tangentplanet og feilen i Python"}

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

Hittil har vi målt feilen langs diagonalen. Hvordan fordeler den seg over et helt område? Gå tilbake til utviklingspunktet $(0,0)$. Nå tegner vi den absolutte feilen med andre orden som en egen høyde. Hvor i kvadratet fra $-1$ til $1$ langs hver akse tror du feilen blir størst?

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
:::

### Kritiske punkter · topp, bunn eller sadel? {#critical-points}

På toppen av halvkulen er begge de første partiellderiverte null. I slike stasjonære punkter er tangentplanet vannrett. Andregradsleddene forteller hvordan vi beveger oss vekk fra planet.

| Andregradsledd | Hva skjer når vi går ut fra punktet? |
|:---|:---|
| $-(h_1^2+h_2^2)/6$ | Ned i alle retninger, som fra toppen av halvkulen. |
| $h_1^2+h_2^2$ | Opp i alle retninger, som fra bunnen av en skål. |
| $h_1^2-h_2^2$ | Opp langs én akse og ned langs den andre. Vi har en sadel. |

Når de andrederiverte er kontinuerlige nær punktet, blir resten liten sammenlignet med $h_1^2+h_2^2$ for små steg. Hvis andregradsleddene har samme strenge fortegn i alle retninger, avgjør de derfor om vi har en topp eller en bunn. Dette er ideen bak [andrederivertstesten i kapittel 3](felles-03-extrema.qmd#second-derivative-test).

Hvis andregradsleddene forsvinner helt, kan vi trenge flere ledd. Vi kan se hvorfor ved å sammenligne to flater langs aksene.

```{.math-exercise}
#| label: felles-taylor-fourth-order-slices
#| vars: y
#| field-labels: Snitt gjennom den første flaten, Snitt gjennom den andre flaten
#| partial-credit: true
Funksjonene $f(x,y)=x^4+y^4$ og $g(x,y)=x^4-y^4$ har begge Taylorpolynom $P_2=0$ i origo.
Følg $y$-aksen. Skriv høydene som uttrykk i $y$.
$f(0,y)=$ __[y**4] og $g(0,y)=$ __[-y**4]
```

Langs $x$-aksen har begge flatene høyde $x^4$. Hvilken flate har et sadelpunkt i origo? Hvordan kan du vise at den andre har en bunn?

::: {#remainder-several .reading-step title="Gå i dybden · Restleddet langs en rett linje"}

**Dette avsnittet er ikke pensum.** Hvor mye kan tangentplanet bomme når vi tar to steg samtidig? Vi kan bruke restleddet fra én variabel ved å følge en rett linje fra startpunktet $p=(x_0,y_0)$ til målepunktet $(x_0+h_1,y_0+h_2)$. La $t$ fortelle hvor stor del av veien vi har gått.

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
:::

I [Regn for hånd](#by-hand) kan du prøve å bygge et polynom selv. Begynn med å velge utviklingspunktet og skrive ned stegene med fortegn.
