::: {.lesson-jumps}
[Linearisering](#linearisation) · [Andre orden](#quadratic-approximation) · [Kritiske punkter](#critical-points) · [Restledd](#remainder)
:::

### Taylorpolynomer i flere variabler

Hva spiller rollen til tangentlinjen når grafen er en flate? Vi skal finne tangentplanet og deretter se hvordan vi kan få med krumningen til flaten.

Vi ser på funksjoner $f:U\to\mathbb R$, der $U\subseteq\mathbb R^n$. I eksemplene er $n=2$. For et utviklingspunkt i det indre av $U$ skriver vi

$$
f(x,y)=P_k(x,y)+R_{k+1}(x,y),
$$

der $P_k$ er Taylorpolynomet av orden $k$ og $R_{k+1}$ er restleddet.

### Lineær tilnærming {#linearisation}

Et polynom av grad høyst én i to variabler har formen

$$
P_1(x,y)=ax+by+c=\vec a\cdot\vec x+c,
\qquad
\vec a=\begin{pmatrix}a\\b\end{pmatrix},
\quad
\vec x=\begin{pmatrix}x\\y\end{pmatrix}.
$$

Anta at $f$ er deriverbar i $\vec x_0=(x_0,y_0)^T$. Vi skriver $\vec h=\vec x-\vec x_0$ for forflytningen. Den deriverte $Df(\vec x_0)$ er en radvektor, og gradienten $\nabla f(\vec x_0)=Df(\vec x_0)^T$ er en kolonnevektor.

*Lineariseringen* er polynomet

$$
\begin{aligned}
P_1(\vec x)&=f(\vec x_0)+Df(\vec x_0)\vec h\\
&=f(\vec x_0)+\nabla f(\vec x_0)\cdot\vec h.
\end{aligned}
$$

Grafen $z=P_1(x,y)$ er tangentplanet. Bruker vi planet til å anslå høyden på flaten, er restleddet $R_2(x,y)=f(x,y)-P_1(x,y)$.

### Eksempel 1 – tangentplanet til en halvkule

Grafen til

$$
f(x,y)=\sqrt{9-x^2-y^2},\qquad x^2+y^2\le9,
$$

er den øvre halvdelen av en kuleflate med radius 3. Vi skal finne tangentplanene ved $(0,0)$ og $(2,2)$. Begge punktene ligger innenfor sirkelen $x^2+y^2=9$. For $x^2+y^2<9$ finner vi

$$
f_x(x,y)=\frac{-x}{\sqrt{9-x^2-y^2}},\qquad
f_y(x,y)=\frac{-y}{\sqrt{9-x^2-y^2}}.
$$

**Rundt $(0,0)$** er $f(0,0)=3$ og $Df(0,0)=(0,0)$. Tangentplanet er vannrett,

$$
P_1(x,y)=3+0\cdot x+0\cdot y=3.
$$

**Rundt $(2,2)$** er $f(2,2)=1$ og $Df(2,2)=(-2,-2)$. Da får vi

$$
\begin{aligned}
P_1(x,y)&=1+(-2,-2)\begin{pmatrix}x-2\\y-2\end{pmatrix}\\
&=1-2(x-2)-2(y-2)=9-2x-2y.
\end{aligned}
$$

[**Flytt tangeringspunktet.**]{#flytt-tangentplanet} La punktet $(a,a)$ følge diagonalen fra $(0,0)$ til $(2,2)$. Det oransje nettet er en liten del av tangentplanet. I snittet ser vi halvkulen og tangenten langs linjen $(x,y)=(t,t)$. Hva er stigningstallet med hensyn på $t$ når $a=2$? Husk at både $x$ og $y$ øker når vi går fra $(a,a)$ til $(a+h,a+h)$.

{{< include /_includes/felles/at/04-taylor/plane.html >}}

I punktet $(a,a)$ er høyden $z_0=\sqrt{9-2a^2}$, og begge de partiellderiverte er $-a/z_0$. Vi tegner et lite utsnitt av halvkulen i blått. `plot_wireframe` legger et oransje nett over flaten for å vise tangentplanet. Kjør først med `a = 0` og så med `a = 2`. Hvorfor må vi velge et lite utsnitt for å holde oss innenfor sirkelen når vi er nær kanten?

```{pyodide-python}
#| label: felles-taylor-tangent-plane
import numpy as np
import matplotlib.pyplot as plt

a = 0
akse = np.linspace(a - 0.1, a + 0.1, 15)
X, Y = np.meshgrid(akse, akse)
Z1 = np.sqrt(9 - X**2 - Y**2)
z0 = np.sqrt(9 - 2*a**2)
Z2 = z0 - a/z0 * (X - a) - a/z0 * (Y - a)

ax = plt.axes(projection="3d")
ax.plot_surface(X, Y, Z1, color="tab:blue")
ax.plot_wireframe(X, Y, Z2, color="orange")
ax.set(xlabel="x", ylabel="y", zlabel="z")
plt.show()
```

### Tilnærming av andre orden {#quadratic-approximation}

Et polynom av grad høyst to i to variabler kan skrives på formen

$$
P_2(x,y)=\vec x^T A\vec x+\vec b\cdot\vec x+c,
$$

der $A$ er en $2\times2$-matrise, $\vec b$ er en kolonnevektor og $c$ er et tall.

Anta at $f$ har kontinuerlige partiellderiverte til og med andre orden nær $\vec x_0$. La $H_f(\vec x_0)=D^2f(\vec x_0)$ være hessematrisen i punktet. Med $\vec h=\vec x-\vec x_0$ får vi

$$
P_2(\vec x)=f(\vec x_0)+Df(\vec x_0)\vec h
+\frac12\vec h^T H_f(\vec x_0)\vec h.
$$

For $\vec h=(h_1,h_2)^T$ blir det siste leddet

$$
\frac12\big(f_{xx}h_1^2+2f_{xy}h_1h_2+f_{yy}h_2^2\big),
$$

der alle de deriverte er evaluert i $\vec x_0$. De to blandede deriverte er like og gir til sammen faktoren $2$ foran $f_{xy}$.

### Eksempel 2 – en andregradstilnærming til en halvkule

Vi fortsetter med $f(x,y)=\sqrt{9-x^2-y^2}$ og setter $q=9-x^2-y^2$. Når $q>0$, kan vi derivere uttrykkene fra eksempel 1 én gang til,

$$
\begin{aligned}
f_{xx}&=-q^{-1/2}-x^2q^{-3/2},\\
f_{xy}=f_{yx}&=-xyq^{-3/2},\\
f_{yy}&=-q^{-1/2}-y^2q^{-3/2}.
\end{aligned}
$$

I origo er $q=9$. Hessematrisen blir derfor

$$
H_f(0,0)=
\begin{pmatrix}
-1/3&0\\
0&-1/3
\end{pmatrix}.
$$

Siden $Df(0,0)=(0,0)$, forsvinner førsteordensleddet. Vi får

$$
\begin{aligned}
P_2(x,y)&=3+\frac12(x,y)
\begin{pmatrix}-1/3&0\\0&-1/3\end{pmatrix}
\begin{pmatrix}x\\y\end{pmatrix}\\
&=3-\frac{x^2+y^2}{6}.
\end{aligned}
$$

Ved $(1,1)$ er $f(1,1)=\sqrt7\approx2{,}646$. Tangentplanet gir høyden $3$, mens $P_2(1,1)=8/3\approx2{,}667$.

Hvor mye mindre blir feilen når vi tar med andregradsleddene? Prøv med `x = 1` og `y = 1`. Halver deretter begge koordinatene.

```{pyodide-python}
#| label: felles-taylor-approximation-error
from math import sqrt

x, y = 1, 1
hoyde = sqrt(9 - x**2 - y**2)
p2 = 3 - (x**2 + y**2)/6
print("Feil med planet:", abs(3-hoyde))
print("Feil med andre grad:", abs(p2-hoyde))
```

Vi bruker det samme oransje nettet for $P_2$. Det ligger så nær halvkulen at det er vanskelig å se forskjellen. Derfor tegner vi også den absolutte feilen $|R_3|=|f-P_2|$ i en egen figur. Hvor er feilen størst?

```{pyodide-python}
#| label: felles-taylor-quadratic-surface
import numpy as np
import matplotlib.pyplot as plt

akse = np.linspace(-1, 1, 21)
X, Y = np.meshgrid(akse, akse)
Z1 = np.sqrt(9 - X**2 - Y**2)
Z3 = 3 - (X**2 + Y**2)/6
absolutt_feil = abs(Z1 - Z3)

ax = plt.axes(projection="3d")
ax.plot_surface(X, Y, Z1, color="tab:blue")
ax.plot_wireframe(X, Y, Z3, color="orange")
ax.set(xlabel="x", ylabel="y", zlabel="z")

plt.figure()
ax = plt.axes(projection="3d")
ax.plot_surface(X, Y, absolutt_feil)
ax.set(xlabel="x", ylabel="y", zlabel="Absolutt feil")
plt.show()
```

### Sammenhengen med kritiske punkter {#critical-points}

I et kritisk punkt $\vec x_0$ er $Df(\vec x_0)=\vec 0^T$. For en funksjon med kontinuerlige andrederiverte i nærheten har vi

$$
f(\vec x_0+\vec h)-f(\vec x_0)
=\frac12\vec h^T H_f(\vec x_0)\vec h+R_3(\vec x_0+\vec h),
$$

der $R_3(\vec x_0+\vec h)/\|\vec h\|^2\to0$ når $\vec h\to\vec 0$. Restleddet blir altså lite sammenlignet med kvadratet av avstanden til $\vec x_0$.

Dette forklarer [andrederivertstesten i kapittel 3](felles-03-extrema.qmd#kritiske-punkt-fortsettelse). I to variabler får vi tre tilfeller når begge egenverdiene til hessematrisen er forskjellige fra null.

- To positive egenverdier gir et strengt lokalt minimum.
- To negative egenverdier gir et strengt lokalt maksimum, som for halvkulen i origo.
- Én positiv og én negativ egenverdi gir et sadelpunkt. Funksjonen stiger i én egenvektorretning og synker i den andre når vi går ut fra punktet.

Hvis minst én av de to egenverdiene er null, kan vi ikke avgjøre typen med denne testen. For eksempel har $x^4+y^4$ og $x^4-y^4$ begge nullmatrisen som hessematrise i origo. Den første har et minimum der, og den andre har et sadelpunkt.

### Restledd og nøyaktighet {#remainder}

**Dette avsnittet og eksempel 3 er ikke pensum.**

Vi kan bruke Taylors teorem i én variabel langs linjestykket fra $\vec x_0$ til $\vec x=\vec x_0+\vec h$. Anta at $f$ har kontinuerlige deriverte til og med orden $k+1$ i en åpen mengde som inneholder hele linjestykket. Sett

$$
g(t)=f(\vec x_0+t\vec h),\qquad 0\le t\le1.
$$

Vi utvikler $g$ rundt $t=0$ og setter inn $t=1$. Da er $g(0)=f(\vec x_0)$ og $g(1)=f(\vec x)$. For et tall $s$ med $0<s<1$ får vi

$$
\begin{aligned}
P_k(\vec x)&=f(\vec x_0)+\sum_{j=1}^k\frac{g^{(j)}(0)}{j!},\\
R_{k+1}(\vec x)&=\frac{g^{(k+1)}(s)}{(k+1)!}.
\end{aligned}
$$

Kjerneregelen gir $g^{(j)}(t)=D^jf(\vec x_0+t\vec h)[\vec h,\ldots,\vec h]$. Her tar den deriverte av orden $j$ inn $j$ vektorer, og vi setter inn samme forflytning $\vec h$ i alle plassene. Dermed er

$$
R_{k+1}(\vec x)=\frac{1}{(k+1)!}
D^{k+1}f(\vec a)[\vec h,\ldots,\vec h],
\qquad \vec a=\vec x_0+s\vec h.
$$

Punktet $\vec a$ ligger altså på selve linjestykket. Når $\vec h=\vec 0$, er restleddet null.

### Eksempel 3 – restleddet ved linearisering

For halvkulen i eksempel 1 er lineariseringen i origo $P_1(x,y)=3$. La $x^2+y^2<9$. Med $(a,b)=(sx,sy)$ for et tall $0<s<1$ gir formelen med $k=1$

$$
R_2(x,y)=\frac12(x,y)H_f(a,b)
\begin{pmatrix}x\\y\end{pmatrix}.
$$

Vi kan kontrollere fortegnet uten å finne $s$. Siden $R_2=f-P_1$, kan vi også regne ut restleddet direkte ved å gange teller og nevner med konjugatet,

$$
R_2(x,y)=\sqrt{9-x^2-y^2}-3
=-\frac{x^2+y^2}{3+\sqrt{9-x^2-y^2}}.
$$

Restleddet er negativt utenfor origo. Tangentplanet ligger altså over halvkulen, slik vi så i det første plottet.
