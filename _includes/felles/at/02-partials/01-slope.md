### Fra én til flere variabler

Hvordan kan vi finne ut hvor bratt en fjellside er? I dette kapitlet skal du lære å

- beregne og tolke partiellderiverte
- finne gradienten og bruke den til å beregne retningsderiverte
- beregne andrederiverte.

I 2.4 ser vi også på kjerneregelen i flere variabler. Dette er en fordypning utenfor pensum.

### Den deriverte langs en retning
La $f:\mathbb R^2\to\mathbb R$ beskrive høyden i et landskap. Hvor bratt det er i et punkt $\vec{x}$, avhenger av hvilken vei vi går. Velger vi en vektor $\vec{n}\ne\vec{0}$, kan vi følge den rette linjen $\vec{x}+t\vec{n}$. Høyden langs linjen er en funksjon av én variabel, $t$.

Den *retningsderiverte* i punktet $\vec{x}$ er den deriverte av denne funksjonen ved $t=0$, dersom grenseverdien finnes.

$$
\frac{\partial f}{\partial \vec{n}}(\vec{x}) = \left.\frac{d}{dt}f(\vec{x} + t\vec{n})\right|_{t=0} =  \lim_{t\rightarrow 0} \frac{f(\vec{x}+t\vec{n}) - f(\vec{x})}{t}.
$$

Vi bruker også skrivemåten $D_{\vec{n}}f(\vec{x})$ for denne deriverte.

Når $\vec{n}$ er en enhetsvektor, måler vi høydeendringen per lengdeenhet i horisontalplanet. Ellers måler vi endringen per enhet av parameteren $t$. For å sammenligne stigningen i ulike retninger bruker vi derfor enhetsvektorer. Du kan gjøre en vektor $\vec{v}\ne\vec{0}$ om til en enhetsvektor ved å dele på lengden, $\vec{n}=\vec{v}/\|\vec{v}\|$.

### Stigning på en sinusflate
La oss se hvordan det fungerer for funksjonen $f(x,y)=\sin(xy)$.

La $\vec{n}$ være retningen $\vec{n} = \frac{1}{\sqrt{2}}(1,-1)$ og la $\vec{x}$ være punktet
 $\vec{x} = (2,-1)$. Da er
$$
\vec{x} + t\vec{n} = \begin{pmatrix}
2 + \frac{1}{\sqrt{2}}t \\
-1  -\frac{1}{\sqrt{2}}t
\end{pmatrix},
$$

og

$$
f(\vec{x}+t\vec{n}) = \sin\left(\left(2 + \frac{1}{\sqrt{2}}t \right)\left(-1  -\frac{1}{\sqrt{2}}t\right)\right) = \sin\left(-2-\frac{3}{\sqrt{2}}t-t^2/2\right).
$$

La oss kalle funksjonen langs linjen $g(t)=f(\vec{x}+t\vec{n})$. Med kjerneregelen for én variabel får vi

$$
g'(t)=(-t-3/\sqrt{2})\cos\left(-2-\frac{3}{\sqrt{2}}t-t^2/2\right).
$$

Setter vi inn for $t=0$ får vi at den retningsderiverte er

$$
\left.\frac{d}{dt}f(\vec{x} + t\vec{n})\right|_{t=0} = -\frac{3}{\sqrt{2}}\cos\left(-2\right)=-\frac{3}{\sqrt{2}}\cos\left(2\right)\approx 0.8828.
$$

[**Snu retningen.**]{#snu-retningen} Vi blir stående i $(2,-1)$. Vinkelen måles fra positiv $x$-akse, mot klokka. Retningen i regnestykket svarer til $-45^\circ$. Følg den heltrukne kurven i retning av økende $t$. Hva skjer med stigningstallet til den stiplede tangenten når du snur deg $180^\circ$?

{{< include /_includes/felles/at/02-partials/slope.html >}}

Vi kan kontrollere stigningstallet med to punkter som ligger tett på hver sin side av $t=0$. Kjør med `h = 0.1` og deretter med `h = 0.01`. Hvilke sifre stemmer med regnestykket over?

```{pyodide-python}
#| label: felles-partials-slope-estimate
from math import sin, sqrt

def g(t):
    return sin(-2 - 3*t/sqrt(2) - t**2/2)

h = 0.1
print((g(h) - g(-h))/(2*h))
```

La oss sammenligne flaten $z=f(x,y)$ med grafen til $g(t)$. Vi velger $-1\leq t\leq 1$ slik at hele den viste delen av linjen ligger innenfor rutenettet. Vi tegner først flaten og deretter snittet i det samme koordinatsystemet. Med `alpha=0.5` blir flaten delvis gjennomsiktig. Med `"r"` blir snittet rødt, og `zorder=5` tegner det oppå flaten.

```{pyodide-python}
#| label: felles-partials-surface-with-section
import numpy as np
import matplotlib.pyplot as plt

akse = np.linspace(-3, 3, 101)
X, Y = np.meshgrid(akse, akse)
t = np.linspace(-1, 1, 201)
u = 2 + t/np.sqrt(2)
v = -1 - t/np.sqrt(2)

ax = plt.axes(projection="3d")
ax.plot_surface(X, Y, np.sin(X*Y), alpha=0.5)
ax.plot(u, v, np.sin(u*v), "r", zorder=5)
ax.set(xlabel="x", ylabel="y", zlabel="f(x, y)")
plt.show()
```

Vi kan også tegne snittet alene. Nå bruker vi `plt.plot` to ganger før `plt.show()`. Den andre grafen er tangenten. Med `"--"` får vi en stiplet linje. Navnene i `label` kommer fram når vi bruker `plt.legend()`.

```{pyodide-python}
#| label: felles-partials-section-tangent
import numpy as np
import matplotlib.pyplot as plt

t = np.linspace(-1, 1, 201)
z2 = np.sin(-2 - 3*t/np.sqrt(2) - t**2/2)
stigningstall = -3/np.sqrt(2) * np.cos(2)
tangent = np.sin(-2) + stigningstall*t

plt.plot(t, z2, label="g(t)")
plt.plot(t, tangent, "--", label="Tangent")
plt.xlabel("t")
plt.ylabel("Høyde")
plt.legend()
plt.show()
```

Tangenten stiger mot høyre. Det stemmer med det positive stigningstallet vi regnet ut,

$$
g'(0)=D_{\vec{n}}f(\vec{x})\approx 0.8828.
$$

For et nytt punkt eller en ny retning må vi finne et nytt uttrykk for $g(t)$. I 2.3 skal vi se hvordan vi kan bruke gradienten til å finne stigningstallet direkte.

### Oppgave om stigning i x-retningen {#oppgave-om-stigning-langs-x-aksen}

1. Finn den retningsderiverte til funksjonen $f$ i punktet $\vec{x}=(0,1)$ i retningen $\vec{n}=(1,0)$.
2. Endre `z2`, `stigningstall` og `tangent` i det siste kodevinduet slik at grafen og tangenten passer til den nye linjen. Stemmer stigningstallet med svaret ditt?
3. Hva skjer med den deriverte med hensyn på $t$ hvis du bytter fra $\vec{n}=(1,0)$ til $\vec{n}=(3,0)$? Hvor langt går du i horisontalplanet når $t$ øker med én enhet?
