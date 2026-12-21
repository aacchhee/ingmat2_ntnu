::: {.lesson-jumps}
[Én variabel](#one-variable) · [To variabler](#two-variables) · [Eksempel 3](#quadratic-example) · [Eksempel 4](#square-root-example)
:::

### Største og minste verdi på et område

Hvordan finner vi den høyeste toppen i et landskap? Et lokalt maksimum forteller oss hvor det er høyest i en liten omegn. For å finne et *globalt maksimum* må vi sammenligne med resten av området, også randen. Tilsvarende gjelder for et globalt minimum.

Vi begynner med én variabel før vi går videre til to.

### Funksjoner av én variabel {#one-variable}

En kontinuerlig funksjon $f:[a,b]\rightarrow\mathbb R$ på et lukket, begrenset intervall har både en største og en minste verdi. Dette er *ekstremalverdisetningen*.

For å finne verdiene undersøker vi følgende kandidater.

1. Finn alle punkter i $(a,b)$ der $f'(x)=0$.
2. Ta også med eventuelle punkter i $(a,b)$ der $f$ ikke er deriverbar.
3. Ta med endepunktene $a$ og $b$.
4. Sammenlign funksjonsverdiene i alle kandidatene. Den største og den minste er de globale ekstremalverdiene.

### Eksempel 1 – et polynom på et lukket intervall

La oss se på $f(x)=x^3-x^2-x+1$ for $-2\leq x\leq 2$. Hva er den største og den minste verdien?

Funksjonen er deriverbar overalt. Vi beregner

$$
f'(x)=3x^2-2x-1=(3x+1)(x-1).
$$

De kritiske punktene er $x=-\frac13$ og $x=1$. Den andrederiverte er

$$
f''(x)=6x-2,
$$

slik at $f''(-\frac13)=-4$ og $f''(1)=4$. Dermed er $x=-\frac13$ et lokalt maksimumspunkt og $x=1$ et lokalt minimumspunkt.

Vi tar med begge endepunktene og regner ut alle fire funksjonsverdiene.

$$
\begin{aligned}
f(-2)&=-8-4+2+1=-9,\\
f\left(-\frac13\right)&=-\frac{1}{27}-\frac19+\frac13+1
=\frac{32}{27}\approx 1{,}185,\\
f(1)&=1-1-1+1=0,\\
f(2)&=8-4-2+1=3.
\end{aligned}
$$

De globale ekstremalverdiene ligger begge i endepunktene. I figuren tegner vi alle fire kandidatene som røde punkter. Minimumsverdien er $-9$ ved $x=-2$, og maksimumsverdien er $3$ ved $x=2$.

```{.pyodide-python}
#| label: felles-extrema-interval-extremes
import numpy as np
import matplotlib.pyplot as plt

def f(x):
    return x**3 - x**2 - x + 1

x = np.linspace(-2, 2, 121)
kandidater = np.array([-2, -1/3, 1, 2])

plt.plot(x, f(x))
plt.plot(kandidater, f(kandidater), "ro")
plt.xlabel("x")
plt.ylabel("f(x)")
plt.show()
```

### Eksempel 2 – et åpent intervall uten ekstremalverdier

Nå ser vi på funksjonen $f:(0,1)\rightarrow\mathbb R$ gitt ved

$$
f(x)=\frac{1}{x}.
$$

Når $x\to 0^+$, går $f(x)$ mot uendelig. Funksjonen har derfor ingen maksimumsverdi. Den har heller ingen minimumsverdi. For alle $x$ i intervallet er $f(x)>1$, men $f(x)$ kommer så nær 1 vi vil når $x\to 1^-$.

Funksjonen er kontinuerlig på $(0,1)$. Intervallet er åpent, så ekstremalverdisetningen for lukkede intervaller gjelder ikke her.

### Funksjoner av to variabler {#two-variables}

En **kontinuerlig** funksjon $f:D\to\mathbb R$ har både en største og en minste verdi når $D\subseteq\mathbb R^2$ er **ikke-tom og kompakt**. I planet betyr kompakt at mengden er lukket og begrenset. Da er hele randen med, og hele mengden får plass i en skive med endelig radius.

I det indre av $D$ finner vi punktene der $\nabla f=\vec 0$, og tar med eventuelle punkter der $f$ ikke er differensierbar. Deretter undersøker vi randen.

På intervallet $[a,b]$ er randen de to punktene $a$ og $b$. På et rektangel $[a,b]\times[c,d]$ består randen av fire linjestykker.

1. $x=a$ og $c\leq y\leq d$.
2. $x=b$ og $c\leq y\leq d$.
3. $y=c$ og $a\leq x\leq b$.
4. $y=d$ og $a\leq x\leq b$.

Langs hvert linjestykke holder vi én koordinat fast. Dermed får vi et optimeringsproblem i én variabel. På den første siden undersøker vi for eksempel

$$
g(y)=f(a,y),\qquad c\leq y\leq d.
$$

Vi følger samme fremgangsmåte som i [eksemplet med én variabel](#one-variable). Endepunktene på sidene gir oss de fire hjørnene $(a,c)$, $(a,d)$, $(b,c)$ og $(b,d)$. Til slutt sammenligner vi funksjonsverdiene i alle kandidatpunktene.

### Eksempel 3 – en andregradsfunksjon {#quadratic-example}

La oss se på

$$
f(x,y)=x^2-2xy+2y^2-2y+1
$$

på rektangelet $0\leq x\leq 3$, $0\leq y\leq 2$.

**Det indre av rektangelet**

Først finner vi de partiellderiverte

$$
\frac{\partial f}{\partial x}=2x-2y,\qquad
\frac{\partial f}{\partial y}=-2x+4y-2.
$$

Vi setter begge lik null og får ligningssystemet

$$
\begin{pmatrix}
2 & -2 \\
-2 & 4
\end{pmatrix}
\begin{pmatrix}x\\y\end{pmatrix}
=
\begin{pmatrix}0\\2\end{pmatrix}.
$$

Den første ligningen gir $x=y$. Den andre gir da $2y=2$. Vi får ett kritisk punkt i det indre, nemlig $(1,1)$.

**Sidene og hjørnene**

1. På siden $x=0$ med $0\leq y\leq2$ setter vi $g_1(y)=f(0,y)$. Da er $g_1(y)=2y^2-2y+1$. Ligningen $g_1'(y)=4y-2=0$ gir $y=\frac12$. Kandidaten er $(0,\frac12)$.
2. På siden $x=3$ med $0\leq y\leq2$ setter vi $g_2(y)=f(3,y)$. Da er $g_2(y)=2y^2-8y+10$. Ligningen $g_2'(y)=4y-8=0$ gir $y=2$. Dette er hjørnet $(3,2)$.
3. På siden $y=0$ med $0\leq x\leq3$ setter vi $g_3(x)=f(x,0)$. Da er $g_3(x)=x^2+1$. Ligningen $g_3'(x)=2x=0$ gir $x=0$. Dette er hjørnet $(0,0)$.
4. På siden $y=2$ med $0\leq x\leq3$ setter vi $g_4(x)=f(x,2)$. Da er $g_4(x)=x^2-4x+5$. Ligningen $g_4'(x)=2x-4=0$ gir $x=2$. Kandidaten er $(2,2)$.

Vi tar med alle fire hjørnene og teller hvert punkt bare én gang. Til sammen har vi sju kandidater.

**Sammenligning av funksjonsverdiene**

$$
\begin{aligned}
f(1,1)&=1-2+2-2+1=0,\\
f\left(0,\frac12\right)&=2\cdot\left(\frac12\right)^2-2\cdot\frac12+1=\frac12,\\
f(2,2)&=4-8+8-4+1=1,\\
f(0,0)&=0^2-2\cdot0\cdot0+2\cdot0^2-2\cdot0+1=1,\\
f(0,2)&=8-4+1=5,\\
f(3,0)&=9+1=10,\\
f(3,2)&=9-12+8-4+1=2.
\end{aligned}
$$

Den største verdien er $10$ i hjørnet $(3,0)$. Den minste verdien er $0$ i $(1,1)$. Vi kan også se hvorfor dette er minimumspunktet ved å skrive $f(x,y)=(x-y)^2+(y-1)^2$. Begge kvadratene er null akkurat når $x=y=1$.

```{.pyodide-python}
#| label: felles-extrema-rectangle-extremes
import numpy as np
import matplotlib.pyplot as plt

X, Y = np.meshgrid(np.linspace(0, 3, 49), np.linspace(0, 2, 49))
z = X**2 - 2*X*Y + 2*Y**2 - 2*Y + 1

ax = plt.axes(projection="3d")
ax.plot_surface(X, Y, z)
ax.plot([1, 3], [1, 0], [0, 10], "ro", zorder=5)
ax.set(xlabel="x", ylabel="y", zlabel="f(x, y)")
plt.show()
```

### Eksempel 4 – en kvadratrotfunksjon {#square-root-example}

Hva er største og minste verdi av $f(x,y)=\sqrt{2x^2+y^2}$ på skiven $x^2+y^2\leq4$? Funksjonen er kontinuerlig, og skiven er lukket og begrenset. Dermed vet vi at begge verdiene finnes.

**Det indre av skiven**

I origo er $f(0,0)=0$, og i alle andre punkter er $f(x,y)>0$. Vi har altså allerede funnet det globale minimumet. Likevel finner vi ikke dette punktet ved å sette gradienten lik null. Langs $x$-aksen er $f(x,0)=\sqrt{2}|x|$, som har en knekk ved $x=0$. Den partiellderiverte med hensyn på $x$ finnes derfor ikke i origo.

I alle andre punkter i det indre får vi

$$
\nabla f(x,y)=\frac{1}{\sqrt{2x^2+y^2}}(2x,y)^T.
$$

Denne vektoren er aldri null der den er definert. Det finnes derfor ingen maksimumspunkter i det indre av skiven.

**Randen**

På sirkelen $x^2+y^2=4$ er

$$
f(x,y)=\sqrt{x^2+(x^2+y^2)}=\sqrt{x^2+4}.
$$

- Størst verdi får vi når $|x|$ er størst, altså når $x=\pm2$. Da må $y=0$. Begge punktene $(\pm2,0)$ gir verdien $\sqrt8$.
- Minst verdi på randen får vi når $x=0$. Da er $y=\pm2$. Begge punktene $(0,\pm2)$ gir verdien $2$.

På hele skiven er altså minimumsverdien $0$ i origo og maksimumsverdien $\sqrt8$ i $(\pm2,0)$.

Vi tegner skiven ved å variere avstanden $r$ fra origo mellom 0 og 2 og vinkelen $v$ mellom 0 og $2\pi$. Den mørke kurven viser funksjonsverdiene langs randen.

```{.pyodide-python}
#| label: felles-extrema-disk-extremes
import numpy as np
import matplotlib.pyplot as plt

R, V = np.meshgrid(np.linspace(0, 2, 41), np.linspace(0, 2*np.pi, 97))
X, Y = R*np.cos(V), R*np.sin(V)
z = np.sqrt(2*X**2 + Y**2)

ax = plt.axes(projection="3d")
ax.plot_surface(X, Y, z, rstride=1, cstride=1, alpha=0.75)
# Siste kolonne har r = 2 og følger hele randen.
ax.plot(X[:, -1], Y[:, -1], z[:, -1], color="navy")
ax.plot([-2, 0, 2], [0, 0, 0], [np.sqrt(8), 0, np.sqrt(8)], "ro", zorder=5)
ax.set(xlabel="x", ylabel="y", zlabel="f(x, y)")
plt.show()
```

#### Oppgave om kritiske punkter

Prøv å løse oppgaven på nytt ved å undersøke $g(x,y)=f(x,y)^2=2x^2+y^2$. Finn det kritiske punktet til $g$ og klassifiser det. Hvorfor har $f$ og $g$ de samme maksimums- og minimumspunktene på skiven, selv om bare $g$ er differensierbar i origo?
