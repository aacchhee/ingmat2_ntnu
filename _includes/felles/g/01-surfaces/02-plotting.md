::: {.lesson-jumps}
[Sykkelveien](#bike-readings) · [Kurver](#curves) · [Romkurver](#space-curve) · [Loddrette snitt](#vertical-sections) · [Nivåkurver](#level-curves) · [Overflateplott](#surface-plot) · [Fargekart](#heatmap) · [Kjenne igjen kart](#match-maps)
:::

### Følg et punkt i bevegelse {#curves}

Vil du se direkte på skålen? Gå til [snitt fra siden](#vertical-sections) eller [vannkanten](#water-level). Vi begynner her med hvordan vi kan tegne bevegelsen til ett punkt.

Tenk deg at vi filmer en målespiss. På hvert bilde setter vi et merke der spissen er. Legger vi bildene oppå hverandre, ser vi en rekke prikker. Forbinder vi prikkene i tidsrekkefølge, får vi et bilde av **banen**.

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

Svarparet `3 9` betyr 3 cm til høyre og 9 cm fram. Endre `t` til `1.5`. Hvorfor ligger $x$ midt mellom 1 og 2 mens $y$ ligger litt under midten mellom 1 og 4?

Vi skriver posisjonen som $p(t)=(t,t^2)$. Ett tall inn gir et punkt ut. Tallet som styrer hvor vi er på kurven, kaller vi en **parameter**. Her er parameteren tiden.

#### Fire bilder, tre rette streker

Tegn en skisse før du kjører koden. Får vi en jevn sving når vi kobler de fire prikkene med rette streker?

Vi henter NumPy for å regne og Matplotlib for å tegne. I koden bruker vi kortnavnene `np` og `plt`. `np.linspace(0, 3, 4)` lager fire jevnt fordelte tall fra 0 til 3, med begge endepunktene. Tallene ligger i en tabell som kalles en *array*. Nå regner `t**2` ut alle fire kvadratene på én gang.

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

#### Ukesoppgave · Sykkelveien {#bike-readings}

**Hvor ligger dammen?**

Etter regn blir det stående vann langs kanten av en sykkelvei. Før kommunen legger ny asfalt, vil den vite hvor søkket ligger. Vi setter et merke for hver meter målt vannrett langs kanten og bruker en laser til å måle høydene over et fast referansenivå.

Her er fem **simulerte målinger**, avrundet til nærmeste millimeter. Hvilket merke ligger lavest? Hvor mye lavere ligger det enn det første?

| Avstand (m) | 0 | 1 | 2 | 3 | 4 |
|:---|---:|---:|---:|---:|---:|
| Høyde (mm) | 1016 | 1004 | 1000 | 1007 | 1024 |

Med `np.array` kan du skrive inn tallene fra måleboka. Første avstand hører sammen med første høyde, andre avstand med andre høyde og så videre. Python teller fra null, så `h[0]` er den første høyden. Hva får du hvis du trekker den fra alle fem?

```{.pyodide-python}
#| label: felles-surfaces-bike-readings
#| task: "Les fem simulerte høyder i mm med én meters mellomrom langs en sykkelvei. Finn laveste merke og høydeforskjellen fra start. Undersøk hva som skjer med grafen når alle høydene øker med 50 mm. Skill måling fra antatt forløp mellom merkene."
#| feedback-policy: measurement-study
import numpy as np
import matplotlib.pyplot as plt

x = np.array([0, 1, 2, 3, 4])
h = np.array([1016, 1004, 1000, 1007, 1024])
print("Fra første merke (mm):", h - h[0])
plt.plot(x, h - h[0], "o-")
plt.xlabel("Avstand (m)")
plt.ylabel("Høydeforskjell fra start (mm)")
plt.grid()
plt.show()
```

Legg 50 til alle høydene ved å skrive `h = h + 50` før `print`. Hva endrer seg i figuren? Forklar hvorfor. Hvilken del av grafen viser målinger, og hvilken del har vi lagt til selv?

Ta vare på skissen. Vi følger søkket videre i uke 2, 3 og 4. Du kan også prøve med egne høyder målt med én meters mellomrom.

#### En hel runde

En prikk på et hjul med radius 1 cm starter i $(1,0)$ og beveger seg mot klokka. Etter en kvart runde er den i $(0,1)$. Nå bruker vi vinkelen $t$ som parameter. Vi måler den i *radianer*, slik at en hel runde er $2\pi$ og en kvart runde er $\pi/2$.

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

`plt.axis("equal")` gir samme målestokk på begge aksene. Ellers kan en sirkel se ut som en ellipse. Når vi går hele runden, er avstanden til midten alltid 1 cm. Pytagoras gir $x^2+y^2=1$ uansett vinkel. Vi kan altså beskrive den samme sirkelen ved å fortelle **hvordan vi går**, eller ved å angi **hvilke punkter som er med**.

```{.math-exercise}
#| label: felles-surfaces-circle-position
#| field-labels: Første koordinat, Andre koordinat
#| partial-credit: true
En ny prikk følger $(2\cos t,2\sin t)$. Start i $(2,0)$ og gå tre kvart runde mot klokka.
Hvor stopper du? $x=$ _[0] cm og $y=$ _[-2] cm.
```

#### En kurve i rommet {#space-curve}

Hva om hjulet går rundt samtidig som vi løfter det? La høyden i cm være $z=t/(2\pi)$. Hver gang vinkelen øker med $2\pi$, øker høyden med 1 cm. Tenk deg gjengene på en skrue. Hvor mange runder får vi fra $t=0$ til $t=6\pi$?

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

`ax` er et koordinatsystem med tre akser. Nå får `ax.plot` også høyden. Vi ser tre runder, og siste punkt er $(1,0,3)$. Endre bare `z` til `2*t/(2*np.pi)`. Bruk tallene på høydeaksen til å finne den nye avstanden i høyde mellom to runder. Hva vil du se rett ovenfra?

::: {.callout-note collapse="true"}
### Kan en bane krysse seg selv?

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

### Hvordan ser skålen ut fra siden? {#vertical-sections}

Vi går tilbake til skålen med $z=f(x,y)=x^2+y^2$. Vi setter inn måltall i cm og får høyden i cm. Alle punktene $(x,y,f(x,y))$ danner en flate i rommet, **grafen** til $f$.

Se for deg et loddrett snitt tvers gjennom bunnen. La $x$ variere fra $-2$ til $2$ mens du holder $y=0$. Da blir $z=x^2+0^2=x^2$. Tegn punktene med $x=-2,-1,0,1,2$ og høydene $4,1,0,1,4$. Kurven har form som en U og kalles en *parabel*.

Flytt snittet 1 cm fram. Nå er $y=1$, så $z=x^2+1$. Hver eneste høyde øker med 1 cm. Hvis vi flytter snittet enda 1 cm fram, hvor mye høyere ligger bunnen av det nye snittet?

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

De laveste punktene ligger 0, 1 og 4 cm over bunnen av skålen. Siste flytting ga altså 3 cm økning. Like lange flyttinger gir ulike høydeendringer. Dette undersøker vi videre i [kapittel 2](felles-02-partials.qmd#slope).

```{.math-exercise}
#| label: felles-surfaces-fixed-coordinate
#| vars: y
#| field-labels: Høyde i snittet, Minste høyde
#| partial-credit: true
Snu snittet en kvart omdreining og legg det ved $x=-1$. Nå kan $y$ variere.
Skriv høyden som et uttrykk i $y$. $z=$ _[1+y**2]
Hvor høyt ligger det laveste punktet i dette snittet? _[1] cm.
```

### Hvordan ser skålen ut ovenfra? {#level-curves}

[**Vannkanten.**]{#water-level} Fyll skålen med vann til høyden 1 cm. Langs hele vannkanten er $z=1$. Dermed er $x^2+y^2=1$. Det er nettopp sirkelen vi gikk rundt tidligere. Ser vi rett ned, har vannflaten radius 1 cm.

**Prøv i figuren.** Her ser vi de nederste 4 cm av skålen. Hva tror du skjer med bredden hvis vannstanden øker fra 1 til 4 cm? Bruk skyveknappen for høyden $c$. Følg vannkanten fra skålen til kartet, der den stiplede linjen viser radien. Prøv også høyden 0. Planet ved vannhøyden er tegnet videre enn skålen for å vise snittet. Selve vannflaten ligger innenfor vannkanten.

{{< include /_includes/felles/g/01-surfaces/explore.html >}}

Ved 4 cm får vi $x^2+y^2=4$. Avstanden fra midten til vannkanten blir $r=\sqrt 4=2$ cm. Bredden tvers over vannflaten er dermed **4 cm**. Fire ganger så høy vannstand ga dobbelt så stor bredde.

Alle punktene $(x,y)$ der $f(x,y)$ har en bestemt verdi $c$, utgjør en **nivåmengde**. Når punktene danner en kurve på kartet, kaller vi den en **nivåkurve**. For skålen får vi

$$
f(x,y)=c\quad\Longleftrightarrow\quad x^2+y^2=c.
$$

Dobbeltpila betyr at de to ligningene sier det samme. Hver positiv høyde opp til kanten gir en sirkel med radius $\sqrt c$. For $c=0$ får vi bare ett punkt, origo. For $c<0$ er nivåmengden tom.


### Fra ni målepunkter til en flate {#surface-plot}

Hvordan får vi Python til å prøve alle kombinasjonene av $x$ og $y$? Velg tre verdier på hver akse. Bruk $z=x^2+y^2$ og fyll ut den nederste raden på papir før du kjører koden.

| $z$ | $x=-1$ | $x=0$ | $x=1$ |
|:---|---:|---:|---:|
| $y=-1$ | 2 | 1 | 2 |
| $y=0$ | 1 | 0 | 1 |
| $y=1$ | ? | ? | ? |

`np.meshgrid` lager to tabeller med koordinater. Les `X` og `Y` på samme plass for å få ett punkt. Nederst til venstre finner du $x=-1$ i `X` og $y=1$ i `Y`.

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

Den siste tabellen inneholder ni høyder. Prøv `print(x**2 + y**2)` nederst. Hvorfor får du bare tre tall? Med små bokstaver kobles første $x$ med første $y$, andre med andre, og så videre. Da får vi bare diagonalen.

#### Tegn skålen

Vi vil tegne den delen av skålen der både $x$ og $y$ går fra $-2$ til $2$. Vi velger 41 punkter langs hver akse. Det gir $41\cdot41=1681$ punkter i rutenettet. Hvor er høyden minst? Er den størst midt på en side eller i et hjørne?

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

Bytt `41` med `4`. Nå sier `z.min()` at den minste høyden er omtrent $0{,}89$ cm. Skriv ut `akse`. Ingen av de fire tallene er 0. Vi har målt **på hver side av bunnen**. Den minste verdien i et rutenett kan være større enn den virkelige minsteverdien.

#### Flere vannstander på samme kart

`plt.contour` tegner nivåkurvene vi velger i `levels`. Her er det 1 cm i høydeforskjell mellom nabokurvene. Blir også avstanden mellom dem på kartet den samme?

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

### Høyde som farge {#heatmap}

I et *fargekart* eller *varmeplott* får hvert sted en farge etter hvor stor verdien er. Tenk gjennom hvordan du vil finne bunnen av skålen på et slikt kart. Hvor vil punkter med høyde 1 cm ligge?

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

#### En prøveplate med varmest punkt utenfor midten

En ingeniør modellerer temperaturen på en plate med formelen

$$
T(x,y)=40-(x-1)^2-(y+1)^2.
$$

Her er $x$ og $y$ målt i cm, og $T$ er målt i °C. Begge kvadratene er minst null. Den største temperaturen får vi når begge er null samtidig. Løs $x-1=0$ og $y+1=0$ før du ser på kartet. I hvilken del av platen venter du å finne det varmeste punktet?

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

Den varmeste delen ligger rundt $(1,-1)$, til høyre og nedenfor midten. Der er temperaturen 40 °C. Bytt `Y + 1` med `Y - 1`. Hvilken vei flytter den varmeste delen seg? Hvor mange centimeter?

### Hvilket kart hører til formelen? {#match-maps}

På den opprinnelige platen vil vi finne alle stedene som holder 36 °C. Sett $T=36$ og flytt begge kvadratene over på den andre siden av likhetstegnet. Da får vi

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
Gå til 39 °C på den samme platen, der $T=40-(x-1)^2-(y+1)^2$.
Hva blir radien? _[1] cm.
Hvilken $x$-verdi har punktet lengst til høyre på denne sirkelen? _[2] cm.
```

Tegn begge nivåene. Hvilken temperatur skal stå på den innerste sirkelen?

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

Det er varmest i sentrum av sirklene. Derfor ligger 39 °C innerst. I skålen lå den minste verdien innerst. To kart kan ha akkurat samme kurver og likevel fortelle ulike historier. Se alltid etter tallene på kurvene.

#### Fordypning · når sirkelen er vanskeligere å få øye på {#hidden-square}

I [oppgave 8](#hand-circle) får du bruk for dette trikset. Vi vil finne nivået 1 for $g(x,y)=6y/(x^2+y^2+1)$. Nevneren er alltid positiv. Vi kan derfor gange begge sider med den og samle leddene med $y$.

$$
\begin{aligned}
\frac{6y}{x^2+y^2+1}&=1,\\
6y&=x^2+y^2+1,\\
x^2+y^2-6y&=-1.
\end{aligned}
$$

Hvordan får vi et kvadrat her? Siden $(y-3)^2=y^2-6y+9$, legger vi til 9 på begge sider. Da står det $x^2+(y-3)^2=8$. Nivåkurven er en sirkel med sentrum $(0,3)$ og radius $\sqrt 8$. Hele sirkelen ligger over $x$-aksen. Det stemmer med at brøken bare kan være positiv når $y>0$.
