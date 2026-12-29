::: {.lesson-jumps}
[Snitt fra siden](#vertical-sections) · [Vannkanten](#level-curves) · [Rutenett](#surface-plot) · [Kart](#heatmap) · [Temperaturkart](#match-maps) · [Parameterkurver](#curves)
:::

### Et snitt gjennom skålen {#vertical-sections}

La målespissen gli langs innsiden av skålen fra venstre mot høyre. Høyden følger regelen $z=f(x,y)=x^2+y^2$ fra [verkstedet](#several-variables). Vi måler alle avstander i centimeter. Setter vi et merke i hvert punkt $(x,y,f(x,y))$ på innsiden, får vi hele flaten. Den kalles **grafen** til $f$.

Følg først spissen rett gjennom bunnen. Når vi holder $y=0$ fast, får vi et **loddrett snitt**. Sett fra siden har det bare to akser, $x$ bortover og $z$ oppover. Siden $z=x^2+0^2=x^2$, får vi disse høydene.

| $x$ i cm | $-2$ | $-1$ | $0$ | $1$ | $2$ |
|:---|---:|---:|---:|---:|---:|
| $z$ i cm | $4$ | $1$ | $0$ | $1$ | $4$ |

Merk av punktene og tegn en jevn kurve gjennom dem. Kurven har form som en U og kalles en *parabel*.

Flytt snittet 1 cm fram. Nå er $y=1$, så $z=x^2+1$. Hver eneste høyde øker med 1 cm. Hvor mye høyere ligger bunnen av snittet hvis vi flytter det enda 1 cm fram?

#### Tre snitt i samme tegning

Vi bruker NumPy til å regne og Matplotlib til å tegne. De to første linjene gir dem kortnavnene `np` og `plt`.

- `np.linspace(-2, 2, 101)` lager 101 jevnt fordelte tall fra $-2$ til $2$, med begge endepunktene. En slik tabell med tall kaller vi en *array*.
- `x**2` kvadrerer alle tallene i tabellen. For hver verdi av `y` får vi dermed 101 høyder.
- `plt.plot(x, z)` tegner høydene mot $x$. Vi gir hvert snitt et navn med `label` og viser navnene med `plt.legend()`.

```{.pyodide-python}
#| label: felles-surfaces-vertical-sections
import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-2, 2, 101)
for y in [0, 1, 2]:
    z = x**2 + y**2
    plt.plot(x, z, label=f"y = {y} cm")
plt.xlabel("x (cm)")
plt.ylabel("z (cm)")
plt.legend()
plt.show()
```

Sammenlign høydeforskjellene mellom kurvene ved $x=0$. Hvorfor er den ene forskjellen større når vi flyttet snittet like langt begge ganger? Bytt ut `101` med `5`. Finn igjen de fem punktene fra tabellen på den nederste kurven.

```{.math-exercise}
#| label: felles-surfaces-fixed-coordinate
#| vars: y
#| field-labels: Høyde i snittet, Minste høyde
#| partial-credit: true
Innsiden av en skål har høyden $z=x^2+y^2$ over bunnen. Alle mål er i cm.

Se skålen ovenfra. Start 1 cm til venstre for midten. Flytt målespissen rett fram og tilbake uten å flytte den sideveis. Da holder vi $x=-1$ fast og lar $y$ variere.

Spissen følger innsiden av skålen opp og ned. Kurven den tegner, kaller vi et **loddrett snitt** gjennom skålen.

Skriv høyden som et uttrykk i $y$. $z=$ _[1+y**2]
Hvor mange centimeter over bunnen av skålen ligger det laveste punktet i dette snittet? _[1] cm.
```

### Vannkanten sett ovenfra {#level-curves}

[**Hold høyden fast.**]{#water-level} Fyll skålen til vannet står 1 cm over bunnen. Nå får vi et vannrett snitt. Langs hele vannkanten er $z=1$, så $x^2+y^2=1$. [Pytagoras](#domain-range) gir oss avstanden fra midten, $r=\sqrt{x^2+y^2}$. Sett ovenfra ligger dermed alle punktene på vannkanten 1 cm fra midten. De danner en sirkel.

**Hva skjer med bredden når vannstanden øker fra 1 til 4 cm?** Bruk skyveknappen til å endre høyden $c$. Følg vannkanten fra skålen til kartet. På kartet viser den stiplede linjen radien. I 3D-figuren er det den skjulte delen av vannkanten som er stiplet. Prøv også høyden 0.

Figuren viser de nederste 4 cm av skålen. Det vannrette planet fortsetter utenfor skålen for å vise snittet. Bare den delen som ligger innenfor vannkanten, er vannflaten.

{{< include /_includes/felles/g2024/01-surfaces/explore.html >}}

```{.math-exercise}
#| label: felles-surfaces-water-width
#| field-labels: Bredde ved én centimeter, Bredde ved fire centimeter
#| partial-credit: true
I en skål er vannkanten en sirkel med radius $r$ når vannstanden over bunnen er $c=r^2$. Alle mål er i cm.
Hvor bred er vannflaten tvers gjennom midten?
Ved $c=1$ er bredden _[2] cm.
Ved $c=4$ er bredden _[4] cm.
```

Ble vannflaten fire ganger så bred da vannstanden ble fire ganger så høy? Forklar med egne ord.

#### Fra vannkant til nivåkurve

Alle punktene $(x,y)$ der $f(x,y)$ har en bestemt verdi $c$, utgjør en **nivåmengde**. Når punktene danner en kurve på kartet, kaller vi den en **nivåkurve**. For skålen får vi

$$
f(x,y)=c\quad\Longleftrightarrow\quad x^2+y^2=c.
$$

Dobbeltpila betyr at de to ligningene sier det samme. Hver positiv høyde opp til kanten gir en sirkel med radius $\sqrt c$. For $c=0$ får vi bare ett punkt, origo. For $c<0$ er nivåmengden tom.

### Fra rutenett til flate {#surface-plot}

Nå vil vi tegne flere høyder på én gang. Velg tre verdier for $x$ og tre for $y$. Hver rad gir tre punkter i ett loddrett snitt. Til sammen har vi ni punkter. Prøv å fylle ut den nederste raden før du kjører koden.

::: {.table-responsive}
| $z$ | $x=-1$ | $x=0$ | $x=1$ |
|:---|---:|---:|---:|
| $y=-1$ | 2 | 1 | 2 |
| $y=0$ | 1 | 0 | 1 |
| $y=1$ | ? | ? | ? |
:::

```{.math-exercise}
#| label: felles-surfaces-grid-row
#| field-labels: Venstre høyde, Midtre høyde, Høyre høyde
#| partial-credit: true
I et rutenett på skålen $z=x^2+y^2$ følger vi raden med $y=1$. Alle mål er i cm.
Finn høyden når $x=-1$ _[2] cm, når $x=0$ _[1] cm og når $x=1$ _[2] cm.
```

Med `np.array` velger vi selv tallene langs hver akse. Deretter lager `np.meshgrid` to tabeller med koordinater, én for $x$ og én for $y$. Les `X` og `Y` på samme plass for å få ett punkt. Nederst til venstre finner du $x=-1$ i `X` og $y=1$ i `Y`.

```{.pyodide-python}
#| label: felles-surfaces-grid-coordinates
import numpy as np

x = np.array([-1, 0, 1])
y = np.array([-1, 0, 1])
X, Y = np.meshgrid(x, y)
z = X**2 + Y**2
print(X)
print(Y)
print(z)
```

Den siste tabellen inneholder ni høyder. Prøv `print(x**2 + y**2)` nederst. Med små bokstaver kobles første $x$ med første $y$, andre med andre, og så videre. Hvilke tre punkter i tabellen regner vi på da?

::: {.reading-step title="Gå i dybden · Tegn skålen med et finere rutenett"}

Vi vil tegne den delen av skålen der både $x$ og $y$ går fra $-2$ til $2$. Vi velger 41 punkter langs hver akse. Det gir $41\cdot41=1681$ punkter i rutenettet. Med `ax = plt.axes(projection="3d")` lager vi et koordinatsystem med tre akser. Hvor er høyden minst? Er den størst midt på en side eller i et hjørne?

```{.pyodide-python}
#| label: felles-surfaces-surface-plot
import numpy as np
import matplotlib.pyplot as plt

akse = np.linspace(-2, 2, 41)
X, Y = np.meshgrid(akse, akse)
z = X**2 + Y**2
print("Minste og største målte høyde (cm)", z.min(), z.max())
ax = plt.axes(projection="3d")
ax.plot_surface(X, Y, z, cmap="viridis")
ax.set(xlabel="x (cm)", ylabel="y (cm)", zlabel="z (cm)")
plt.show()
```

`ax.plot_surface` binder sammen høydene til et *overflateplott*. Vi ser bunnen i midten og de fire høyeste punktene i hjørnene av utsnittet. I hvert hjørne er $z=2^2+2^2=8$ cm. Selve skålen fortsetter helt ut til den runde kanten ved 9 cm.

Bytt `41` med `4`. Hva skjer med den minste høyden i utskriften? Skriv ut `akse` og undersøk om 0 er med. Den minste verdien i et rutenett kan være større enn den virkelige minsteverdien. Hvor må vi måle for å treffe bunnen?
:::

### Samme flate på to kart {#heatmap}

Tenk deg at du skal vise formen på skålen på et flatt ark. Du kan tegne linjer mellom steder med samme høyde eller bruke en fargeskala. Prøv begge deler på det samme utsnittet.

#### Høyder som linjer

`plt.contour` tegner nivåkurvene vi velger i `levels`. `plt.clabel` skriver høydene på kurvene. For å få samme målestokk på begge aksene bruker vi `plt.axis("equal")`. Her er det 1 cm i høydeforskjell mellom nabokurvene. Blir også avstanden mellom dem på kartet den samme?

```{.pyodide-python}
#| label: felles-surfaces-level-circles
import numpy as np
import matplotlib.pyplot as plt

akse = np.linspace(-2, 2, 101)
X, Y = np.meshgrid(akse, akse)
z = X**2 + Y**2
kurver = plt.contour(X, Y, z, levels=[1, 2, 3, 4])
plt.clabel(kurver)
plt.xlabel("x (cm)")
plt.ylabel("y (cm)")
plt.axis("equal")
plt.show()
```

Radiene er $1$, $\sqrt 2$, $\sqrt 3$ og $2$ cm. Avstanden fra første til andre sirkel er omtrent $0{,}41$ cm. Fra tredje til fjerde er den omtrent $0{,}27$ cm. Lenger ute må vi gå kortere for å komme 1 cm høyere. Der er skålen brattere. Samme idé hjelper oss å lese høydekurvene på et turkart.

#### Høyder som farger

I et *fargekart* eller *varmeplott* får hvert sted en farge etter hvor stor verdien er. Her fargelegger `plt.pcolormesh` kartet, og `plt.colorbar` tegner skalaen ved siden av. Hvor vil du finne sirkelen med høyde 1 cm?

```{.pyodide-python}
#| label: felles-surfaces-bowl-heat-map
import numpy as np
import matplotlib.pyplot as plt

akse = np.linspace(-2, 2, 101)
X, Y = np.meshgrid(akse, akse)
z = X**2 + Y**2
plt.pcolormesh(X, Y, z, shading="auto")
plt.colorbar(label="Høyde (cm)")
plt.xlabel("x (cm)")
plt.ylabel("y (cm)")
plt.axis("scaled")
plt.show()
```

Les først skalaen ved siden av kartet. Mørkt i midten betyr lavt. Den samme fargen går igjen langs en sirkel. Punkter som ser like ut, kan ha litt ulik høyde. Skal vi finne en bestemt høyde, er en merket nivåkurve lettere å lese av.

#### Fra høyde til temperatur

På kartet over skålen viste fargen høyden. La nå fargen vise hvor varm en prøveplate er. Vi vil finne det varmeste stedet før vi tegner kartet.

```{.math-exercise}
#| label: felles-surfaces-plate-hottest
#| field-labels: x-koordinat på platen, y-koordinat på platen
#| partial-credit: true
Temperaturen i °C på en prøveplate er gitt ved $T(x,y)=40-(x-1)^2-(y+1)^2$. Vi måler $x$ og $y$ i cm.
Begge kvadratene er minst null. Temperaturen er høyest når begge er null samtidig.
Hvor ligger det varmeste punktet?
$x=$ _[1] cm og $y=$ _[-1] cm.
```

Merk punktet på en skisse av platen. Hvilken form tror du linjene med samme temperatur har?

::: {.reading-step title="Gå i dybden · Flytt den varmeste delen av platen"}

```{.pyodide-python}
#| label: felles-surfaces-heat-map
import numpy as np
import matplotlib.pyplot as plt

akse = np.linspace(-3, 3, 121)
X, Y = np.meshgrid(akse, akse)
T = 40 - (X - 1)**2 - (Y + 1)**2
plt.pcolormesh(X, Y, T, shading="auto")
plt.colorbar(label="Temperatur (°C)")
plt.xlabel("x (cm)")
plt.ylabel("y (cm)")
plt.axis("scaled")
plt.show()
```

Sammenlign den varmeste delen av kartet med punktet på skissen din. Bytt `Y + 1` med `Y - 1`. Hvilken vei flytter den varmeste delen seg? Hvor mange centimeter?
:::

#### Hvor holder platen 36 °C? {#match-maps}

Vi leter etter alle stedene der temperaturen er 36 °C. I modellen vår betyr det at

$$
40-(x-1)^2-(y+1)^2=36.
$$

Flytter vi begge kvadratene over på den andre siden av likhetstegnet, får vi

$$
(x-1)^2+(y+1)^2=40-36=4.
$$

Nå måler vi avstander fra $(1,-1)$. Pytagoras gir en sirkel med sentrum $(1,-1)$ og radius 2 cm. Mer generelt har sirkelen med sentrum $(a,b)$ og radius $r$ ligningen

$$
(x-a)^2+(y-b)^2=r^2.
$$

```{.math-exercise}
#| label: felles-surfaces-plate-level
#| field-labels: Radius, Største x
#| partial-credit: true
På en plate er temperaturen i °C gitt ved $T(x,y)=40-(x-1)^2-(y+1)^2$. Alle avstander er i cm. Punktene med temperatur 39 °C danner en sirkel.
Hva blir radien? _[1] cm.
Hvilken $x$-verdi har punktet lengst til høyre på denne sirkelen? _[2] cm.
```

::: {.reading-step title="Gå i dybden · Sammenlign to temperaturkurver"}

Tegn begge nivåene. Hvilken temperatur skal stå på den innerste sirkelen? Sammenlign med høydene i skålen.

```{.pyodide-python}
#| label: felles-surfaces-contour-map
import numpy as np
import matplotlib.pyplot as plt

akse = np.linspace(-3, 3, 121)
X, Y = np.meshgrid(akse, akse)
T = 40 - (X - 1)**2 - (Y + 1)**2
kurver = plt.contour(X, Y, T, levels=[36, 39])
plt.clabel(kurver)
plt.xlabel("x (cm)")
plt.ylabel("y (cm)")
plt.axis("equal")
plt.show()
```
:::

I skålen ligger den laveste verdien i midten. På platen ligger den høyeste verdien i midten av sirklene. Se derfor alltid etter tallene på kurvene når du leser et kart.

::: {#hidden-square .reading-step title="Gå i dybden · Når sirkelen er vanskeligere å få øye på"}

I [oppgave 8](#hand-circle) får du bruk for dette trikset. Vi vil finne nivået 1 for $g(x,y)=6y/(x^2+y^2+1)$. Nevneren er alltid positiv. Vi kan derfor gange begge sider med den og samle leddene med $y$.

$$
\begin{aligned}
\frac{6y}{x^2+y^2+1}&=1,\\
6y&=x^2+y^2+1,\\
x^2+y^2-6y&=-1.
\end{aligned}
$$

Hvordan får vi et kvadrat her? Siden $(y-3)^2=y^2-6y+9$, legger vi til 9 på begge sider. Da står det $x^2+(y-3)^2=8$. Nivåkurven er en sirkel med sentrum $(0,3)$ og radius $\sqrt 8$. Hele sirkelen ligger over $x$-aksen. Det stemmer med at brøken bare kan være positiv når $y>0$.
:::

### Parameterkurver · følg et punkt i bevegelse {#curves}

For å lage et slikt kart med målinger må vi flytte en føler fra sted til sted. Hvordan beskriver vi hele turen? Gå tilbake til målespissen på verkstedet. Nå spør vi hvor spissen er på et bestemt tidspunkt. Vi starter med ett tall, tiden $t$, og får to koordinater tilbake.

Tenk deg at vi filmer spissen. På hvert bilde setter vi et merke der spissen er. Legger vi bildene oppå hverandre, ser vi en rekke prikker. Forbinder vi prikkene i tidsrekkefølge, får vi et bilde av **banen**.

Vi gjør først et forsøk over et flatt bord. Etter $t$ sekunder har spissen flyttet seg $t$ cm til høyre og $t^2$ cm fram. Vi ser bevegelsen ovenfra. Hvor ligger den fjerde prikken i tabellen?

| Tid $t$ i s | 0 | 1 | 2 | 3 |
|:---|---:|---:|---:|---:|
| $x$ i cm | 0 | 1 | 2 | 3 |
| $y$ i cm | 0 | 1 | 4 | ? |

```{.pyodide-python}
#| label: felles-surfaces-moving-point
t = 3
x = t
y = t**2
print(x, y)
```

Les av $x$ først, så $y$. Endre `t` til `1.5`. Hvorfor ligger $x$ midt mellom 1 og 2 mens $y$ ligger litt under midten mellom 1 og 4?

Vi skriver posisjonen som $p(t)=(t,t^2)$. Tallet som styrer hvor vi er på kurven, kaller vi en **parameter**. Her er parameteren tiden.

#### Fire bilder, tre rette streker

Tegn en skisse før du kjører koden. Får vi en jevn sving når vi kobler de fire prikkene med rette streker?

Med `np.linspace(0, 3, 4)` velger vi de fire tidspunktene i tabellen. Nå regner `t**2` ut alle fire kvadratene på én gang.

```{.pyodide-python}
#| label: felles-surfaces-parabola-path
import numpy as np
import matplotlib.pyplot as plt

t = np.linspace(0, 3, 4)
x = t
y = t**2
plt.plot(x, y, "o-")
plt.xlabel("x (cm)")
plt.ylabel("y (cm)")
plt.show()
```

`"o-"` ber Python tegne både prikker og linjer. De fire prikkene gir bare tre mellomrom. Bytt ut `4` med `31`. Nå er det 30 mellomrom på 3 sekunder, altså $0{,}1$ s mellom hvert bilde. Hvor på kurven ser du forskjellen best?

I [ukesoppgaven om sykkelveien](#bike-readings) skal du skille mellom det vi har målt, og det vi antar mellom målepunktene.

#### Følg vannkanten rundt

Gå tilbake til skålen med vannstand 1 cm. La en prikk følge vannkanten mot klokka, sett ovenfra. Den starter i $(1,0)$ og er i $(0,1)$ etter en kvart runde. Nå bruker vi vinkelen $t$ som parameter. Vi måler den i *radianer*, slik at en hel runde er $2\pi$ og en kvart runde er $\pi/2$.

På en sirkel med radius 1 er $\cos t$ den vannrette koordinaten og $\sin t$ den loddrette koordinaten på arket. Derfor er

$$
p(t)=(\cos t,\sin t).
$$

Hvor slutter sporet hvis vi stopper ved $t=\pi$? Kjør koden. Bytt så `np.pi` i `linspace` med `2*np.pi`.

```{.pyodide-python}
#| label: felles-surfaces-half-circle
import numpy as np
import matplotlib.pyplot as plt

t = np.linspace(0, np.pi, 101)
x = np.cos(t)
y = np.sin(t)
plt.plot(x, y)
plt.xlabel("x (cm)")
plt.ylabel("y (cm)")
plt.axis("equal")
plt.show()
```

Ligningen $x^2+y^2=1$ forteller **hvilke punkter som er med** på sirkelen. Med $p(t)=(\cos t,\sin t)$ kan vi i tillegg fortelle **hvor vi starter, og hvilken vei vi går**. Hva skjer med omløpsretningen hvis du bytter `np.sin(t)` med `-np.sin(t)`?

```{.math-exercise}
#| label: felles-surfaces-circle-position
#| field-labels: Første koordinat, Andre koordinat
#| partial-credit: true
En ny prikk følger $(2\cos t,2\sin t)$. Start i $(2,0)$ og gå tre kvart runde mot klokka.
Hvor stopper du? $x=$ _[0] cm og $y=$ _[-2] cm.
```

::: {#space-curve .reading-step title="Gå i dybden · Løft sirkelen til en skruelinje"}

Bruk sirkelen med radius 1 cm fra kodevinduet. Hva skjer hvis vi løfter prikken mens den går rundt? La høyden i cm være $z=t/(2\pi)$. Hver gang vinkelen øker med $2\pi$, øker høyden med 1 cm. Tenk deg gjengene på en skrue. Hvor mange runder får vi fra $t=0$ til $t=6\pi$? Gjett hvordan sporet ser ut fra siden.

```{.pyodide-python}
#| label: felles-surfaces-space-curve
import numpy as np
import matplotlib.pyplot as plt

t = np.linspace(0, 6*np.pi, 301)
x = np.cos(t)
y = np.sin(t)
z = t/(2*np.pi)
ax = plt.axes(projection="3d")
ax.plot(x, y, z)
ax.set(xlabel="x (cm)", ylabel="y (cm)", zlabel="z (cm)")
plt.show()
```

Nå får `ax.plot` også høyden. Les av høyden på slutten av siste runde. Endre bare `z` til `2*t/(2*np.pi)`. Bruk tallene på høydeaksen til å finne den nye avstanden i høyde mellom to runder. Hva vil du se rett ovenfra?
:::

::: {.reading-step title="Gå i dybden · Kan en bane krysse seg selv?"}

Sett $t=0$, $\pi$ og $2\pi$ inn i $p(t)=(\sin t,\sin(2t))$. Hvor mange ganger er du i origo?

```{.pyodide-python}
#| label: felles-surfaces-loop-curve
import numpy as np
import matplotlib.pyplot as plt

t = np.linspace(0, 2*np.pi, 401)
plt.plot(np.sin(t), np.sin(2*t))
plt.xlabel("x (cm)")
plt.ylabel("y (cm)")
plt.axis("equal")
plt.show()
```

Kurven ligner et liggende åttetall. Stopp ved `np.pi` i stedet for `2*np.pi`. Nå ser du hvilken løkke punktet fulgte først. Samme sted kan forekomme ved flere tider. Hvert tidspunkt har likevel bare én posisjon.
:::

Vi kan nå beskrive både målepunktene og veien mellom dem. Men hvordan finner vi ut om temperaturkartet stemmer med virkeligheten? I [neste fane](#electrical) setter vi en føler på platen.
