::: {.lesson-jumps}
[Kurver](#kurveplott) · [Kurver i rommet](#kurveplott-i-rommet) · [Overflateplott](#overflateplott) · [Nivåkurver](#nivåkurveplott) · [Varmeplott](#varmeplott)
:::

En kurve viser hvor et punkt beveger seg. En flate viser hvor høyt vi er på ulike steder. Vi begynner med to tall om gangen. Etterpå skal vi se hvordan det samme landskapet kan tegnes som en flate, med høydekurver eller med farger.

Vi bruker NumPy til å regne og Matplotlib til å tegne. Hvert kodevindu kan kjøres for seg.

### Kurver i planet og i rommet {#kurveplott}

#### Fra et tall til et punkt

La $t$ være tiden. Et punkt beveger seg slik at $x=t$ og $y=t^2$. Etter to sekunder er det i $(2,4)$. Hvor er det etter tre? Endre `t` og kjør.

```{pyodide-python}
#| label: felles-all-surfaces-point
t = 2
x = t
y = t**2
print(x, y)
```

Vi skriver bevegelsen som $f(t)=(t,t^2)$. Ett tall inn gir to tall ut. Vi kaller $t$ en **parameter**. Når vi tegner punktene i rekkefølge, får vi en kurve i planet.

#### Fra punkter til en kurve

Nå vil vi se hele bevegelsen fra $t=0$ til $t=3$. De to første linjene gir oss kortnavnene `np` og `plt`. Med `np.linspace(0, 3, 4)` får vi fire tidspunkter, nemlig 0, 1, 2 og 3. Python regner ut alle de fire høydene med én linje.

```{pyodide-python}
#| label: felles-all-surfaces-parabola
import numpy as np
import matplotlib.pyplot as plt

t = np.linspace(0, 3, 4)
x = t
y = t**2
plt.plot(x, y)
plt.show()
```

`plt.plot(x, y)` binder sammen nabopunktene med rette linjer. `plt.show()` viser figuren. Hvorfor ser du tre linjestykker når det er fire punkter? Bytt ut `4` med `40` og kjør på nytt. Hva skjer med formen?

#### En plan kurve med to løkker
I en litt mer sammensatt bevegelse er koordinatene

$$
\begin{aligned}
x(t)&=\frac{t+t^3}{1+t^4},\\
y(t)&=\frac{t-t^3}{1+t^4}.
\end{aligned}
$$

Sett inn $t=0$, $1$ og $-1$. Vi får $(0,0)$, $(1,0)$ og $(-1,0)$. Finn igjen punktene på tegningen. I begge brøkene har nevneren høyere grad enn telleren. Derfor nærmer begge koordinatene seg null når $t$ går mot uendelig.

Nå går vi fra $t=-12$ til $t=12$. Med `plt.axis("equal")` blir én enhet like lang på begge aksene. Prøv også med bare 20 punkter. Hvilke deler av kurven blir dårlig gjengitt?

```{pyodide-python}
#| label: felles-all-surfaces-loops
import numpy as np
import matplotlib.pyplot as plt

t = np.linspace(-12, 12, 1009)
x = (t + t**3)/(1 + t**4)
y = (t - t**3)/(1 + t**4)

plt.plot(x, y)
plt.axis("equal")
plt.show()
```

Kan du se av tegningen alene hvilken vei punktet beveger seg?

#### Oppgave om parametriske kurver

Vi vil tegne $(\cos t,\sin t)$ for $0\le t\le\pi$. Hvilke tre punkter får du når $t$ er 0, $\pi/2$ og $\pi$?

Koden tegner foreløpig en rett linje. Endre `x` og `y` ved hjelp av `np.cos(t)` og `np.sin(t)`. Sjekk at kurven går gjennom de tre punktene.

```{pyodide-python}
#| label: felles-all-surfaces-parameter-exercise
import numpy as np
import matplotlib.pyplot as plt

t = np.linspace(0, np.pi, 101)
x = t
y = t
plt.plot(x, y)
plt.axis("equal")
plt.show()
```

#### En romkurve {#kurveplott-i-rommet}
Med én koordinat til kan vi også beskrive høyden. Sett $r=1+t^2/(4\pi^2)$. Nå lar vi

$$
\begin{aligned}
x&=r\sin t,\\
y&=r\cos t,\\
z&=t/(2\pi).
\end{aligned}
$$

Når $t$ øker med $2\pi$, går vi én hel omdreining og kommer én enhet høyere. Avstanden til $z$-aksen er $r$. Hva skjer med den på veien fra $-4\pi$ til 0 og videre til $4\pi$?

For å tegne i rommet lager vi først et koordinatsystem med tre akser. Vi kaller det `ax`. Nå får `ax.plot` tre koordinater, og `ax.set` gir aksene navn.

```{pyodide-python}
#| label: felles-all-surfaces-space-curve
import numpy as np
import matplotlib.pyplot as plt

t = np.linspace(-4*np.pi, 4*np.pi, 500)
r = 1 + t**2/(4*np.pi**2)
x = r*np.sin(t)
y = r*np.cos(t)
z = t/(2*np.pi)

ax = plt.axes(projection="3d")
ax.plot(x, y, z)
ax.set(xlabel="x", ylabel="y", zlabel="z")
plt.show()
```

Partikkelen følger en spiral. På én omdreining endres høyden like mye uansett hvor bred spiralen er.

### Grafer for funksjoner av to variabler

Et punkt på et kart har to koordinater. Kjenner vi i tillegg høyden $z=f(x,y)$, kan vi tegne punktet $(x,y,z)$ i rommet. Alle disse punktene danner grafen til $f$.

#### Overflateplott {#overflateplott}

Vi skal bruke samme funksjon i tre figurer. For å gjøre uttrykket lettere å lese deler vi det i to faktorer.

$$
\begin{aligned}
p&=1-x/2+x^5+y^3,\\
f(x,y)&=p\,e^{-x^2-y^2}.
\end{aligned}
$$

Vi tegner grafen over rektangelet $[-3,3]\times[-4,4]$. Det betyr at $x$ varierer fra $-3$ til $3$, og $y$ fra $-4$ til $4$. Regn først ut høyden i origo. Prøv så punktet $(3,2)$ og et punkt litt til venstre for origo.

Linjen `from math import exp` henter funksjonen `exp` fra modulen `math`. Den regner ut $e^x$ for ett tall om gangen. Når vi regner i mange punkter samtidig, bruker vi `np.exp`.

```{pyodide-python}
#| label: felles-all-surfaces-height
from math import exp

x, y = 0, 0
p = 1 - x/2 + x**5 + y**3
print("Høyde:", p*exp(-x**2-y**2))
```

Hvor er flaten høyest? I punktet $(3,2)$ er funksjonsverdien omtrent $0{,}00057$. I origo er den $1$, og litt til venstre finner vi en enda større verdi, $f(-0{,}2,0)\approx 1{,}05656$. En numerisk beregning gir den største høyden på rektangelet, omtrent $1{,}05706$, ved $(-0{,}22,0)$.

I et **overflateplott** tegner vi høyden i mange punkter samtidig. Vi velger 41 verdier langs hver akse. `np.meshgrid` setter dem sammen til et rutenett med $41\cdot41=1681$ punkter. Tabellene `X` og `Y` inneholder koordinatene til hvert punkt. I hvert punkt regner vi ut høyden `z`. Så tegner `ax.plot_surface` flaten. Med `z.max()` finner vi den største av høydene vi har regnet ut. Hvilken del ville du undersøkt for å finne toppen?

```{pyodide-python}
#| label: felles-all-surfaces-surface
import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-3, 3, 41)
y = np.linspace(-4, 4, 41)
X, Y = np.meshgrid(x, y)
p = 1 - X/2 + X**5 + Y**3
z = p * np.exp(-X**2 - Y**2)

ax = plt.axes(projection="3d")
print("Største verdi i rutenettet:", z.max())
ax.plot_surface(X, Y, z)
ax.set(xlabel="x", ylabel="y", zlabel="f(x, y)")
plt.show()
```

Avstanden mellom to nabopunkter langs $x$-aksen er $6/40=0{,}15$. Er $x=-0{,}22$ med i rutenettet? Hvorfor kan det høyeste punktet i plottet ligge litt ved siden av den virkelige toppen? Prøv å bytte ut 41 med 121 langs begge aksene. Sammenlign tallene i utskriften. Tegningen kan vise færre punkter enn vi har regnet ut.

#### Nivåkurver {#nivåkurveplott}

Alle punktene $(x,y)$ som oppfyller $g(x,y)=c$, utgjør *nivåmengden* til $g$ for verdien $c$. Når punktene danner en kurve, kaller vi den en *nivåkurve*.

For eksempel gir funksjonen

$$g(x,y)=x^2+y^2$$

nivåkurven $x^2+y^2=1$ når $c=1$. Det er en sirkel med sentrum i origo og radius $1$. For $c=0$ består nivåmengden bare av origo, og for $c<0$ er den tom.

[**Fra flate til kart.**]{#vannkant} Tenk deg at skålen fylles med vann. Vannkanten har samme høyde hele veien rundt. Endre høyden $c$ og se hvor kanten havner på kartet. Hva skjer med radien når høyden øker fra $0{,}5$ til $2$?

{{< include /_includes/felles/all/01-surfaces/level.html >}}

Vi tegner tre sirkler på $[-2,2]\times[-2,2]$. Her bruker vi samme tall langs begge aksene. Med `plt.contour` velger vi hvilke høyder vi vil tegne. Prøv å bytte ut `2` i listen over høyder med `3`. Hvilken sirkel endrer seg?

```{pyodide-python}
#| label: felles-all-surfaces-circles
import numpy as np
import matplotlib.pyplot as plt

akse = np.linspace(-2, 2, 101)
X, Y = np.meshgrid(akse, akse)
z = X**2 + Y**2

kurver = plt.contour(X, Y, z, levels=[0.5, 1, 2])
plt.axis("equal")
plt.show()
```

Vi kan også tegne høydekurver for flaten fra [overflateplottet](#overflateplott). På et turkart følger høydekurvene steder med samme høyde over havet. Vi har valgt høyder med $0{,}3$ mellom hvert nivå. Når kurver for to påfølgende nivåer ligger tett, endrer høyden seg raskt over en kort avstand. Hvor ville det vært bratt å gå? Nå skriver vi også høydene på kurvene med `plt.clabel`. Med `plt.axis("scaled")` beholder vi både kartutsnittet og lik målestokk på aksene.

```{pyodide-python}
#| label: felles-all-surfaces-contours
import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-3, 3, 301)
y = np.linspace(-4, 4, 401)
X, Y = np.meshgrid(x, y)
p = 1 - X/2 + X**5 + Y**3
z = p * np.exp(-X**2 - Y**2)

nivaaer = [-0.6, -0.3, 0, 0.3, 0.6, 0.9]
kurver = plt.contour(X, Y, z, levels=nivaaer)
plt.clabel(kurver)
plt.axis("scaled")
plt.show()
```

#### Fargekart {#varmeplott}
Et *fargekart*, også kalt et *varmeplott*, viser funksjonsverdier med farger. Fargeskalaen ved siden av kartet lar oss lese av omtrentlige høyder. Punkter med samme farge kan ha litt ulike verdier.

Vi bruker samme rektangel og samme funksjon som i nivåkurvekartet. Her fargelegger `plt.pcolormesh` rutene, og `plt.colorbar()` viser fargeskalaen. Sammenlign plasseringen av de høyeste punktene i de to kartene.

```{pyodide-python}
#| label: felles-all-surfaces-heatmap
import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-3, 3, 301)
y = np.linspace(-4, 4, 401)
X, Y = np.meshgrid(x, y)
p = 1 - X/2 + X**5 + Y**3
z = p * np.exp(-X**2 - Y**2)

plt.pcolormesh(X, Y, z)
plt.colorbar()
plt.axis("scaled")
plt.axis([-3, 3, -4, 4])
plt.show()
```

Tenk deg at vi varmer opp en stålplate langs kantene. Hvis $f(x,y)$ beskriver temperaturen i punktet $(x,y)$ på platen, kan vi bruke et slikt fargekart til å se hvor platen er varmest.

#### Oppgave om overflater og fargekart
Koden tegner et fargekart for `z = X + Y`. Prøv først å forutsi hvor fargen er lysest. Endre så **bare høyden** til $g(x,y)=x^2+y^2$. Bruk store bokstaver for `X` og `Y` i koden. Hvilken farge får bunnen? Hvor i fargekartet kjenner du igjen sirklene fra [vannkanten](#vannkant)? Tegn til slutt grafen til $g$ som en flate i en ny kodeblokk. Bruk `ax.plot_surface` som i [overflateplottet](#overflateplott).

```{pyodide-python}
#| label: felles-all-surfaces-surface-exercise
import numpy as np
import matplotlib.pyplot as plt

akse = np.linspace(-2, 2, 51)
X, Y = np.meshgrid(akse, akse)
z = X + Y

plt.pcolormesh(X, Y, z)
plt.colorbar()
plt.axis("scaled")
plt.show()
```
