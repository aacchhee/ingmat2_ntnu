::: {.lesson-jumps}
[Andrederivertstesten](#second-derivative-test) · [Diagonalisering](#diagonalisation) · [Begrunnelse](#test-justification)
:::

### To metoder for å klassifisere kritiske punkter

I [3.1](#kritiske-punkt) undersøkte vi funksjoner der hessematrisen var diagonal i det kritiske punktet. Hva gjør vi når de blandede andrederiverte er forskjellige fra null?

### Når hessematrisen har ledd utenfor diagonalen

Vi kan velge nye koordinatakser slik at hessematrisen blir diagonal. Da ser vi hvilke retninger grafen krummer oppover eller nedover i. Hvis vi bare vil klassifisere punktet, er det ofte enklere å regne ut determinanten. Vi begynner med determinanten. Vil du øve på testen først, kan du gå rett fra det første regnestykket til [eksempel 2](#sinus-kryssledd).

### Eksempel 1 – et polynom med kryssledd

La oss se på funksjonen

$$
f(x,y) = xy - x^2 - y^2 + x + 4y.
$$

For å finne de kritiske punktene regner vi ut de partiellderiverte

$$
\frac{\partial f}{\partial x}=y-2x+1,\qquad
\frac{\partial f}{\partial y}=x-2y+4.
$$

Vi setter begge lik null og får ligningssystemet

$$
\begin{aligned}
y - 2x + 1 &= 0,\\
x - 2y + 4 &= 0.
\end{aligned}
$$

Den første ligningen gir $y=2x-1$. Setter vi dette inn i den andre, får vi $-3x+6=0$. Dermed er $(2,3)$ det eneste kritiske punktet.

De andrederiverte er

$$
\frac{\partial^2 f}{\partial x^2}=-2,\qquad
\frac{\partial^2 f}{\partial y^2}=-2,\qquad
\frac{\partial^2 f}{\partial x\partial y}=1.
$$

Kryssleddet $xy$ gir oss ettallene utenfor diagonalen i hessematrisen

$$
H = \begin{pmatrix}
-2 & 1 \\
1 & -2
\end{pmatrix}.
$$

### Andrederivertstesten {#second-derivative-test}

La $(x_0,y_0)$ være et kritisk punkt, og anta at $f$ har kontinuerlige andreordens partiellderiverte i en omegn av punktet. Vi skriver hessematrisen og determinanten i punktet som

$$
H=\begin{pmatrix}a&b\\b&c\end{pmatrix},\qquad
\Delta=\det H=ac-b^2.
$$

Her er $a=\frac{\partial^2 f}{\partial x^2}(x_0,y_0)$. Vi bruker fortegnene til $a$ og $\Delta$.

1. Hvis $\Delta>0$ og $a<0$, har vi et lokalt maksimum.
2. Hvis $\Delta>0$ og $a>0$, har vi et lokalt minimum.
3. Hvis $\Delta<0$, har vi et sadelpunkt.

Når $\Delta=0$, gir testen ikke svar. Da må vi undersøke funksjonen på en annen måte.

### Eksempel 1 – klassifisering med determinanten

For $f(x,y)=xy-x^2-y^2+x+4y$ får vi

$$
\Delta = \begin{vmatrix}
-2 & 1 \\
1 & -2
\end{vmatrix}
= (-2)\cdot(-2)-1\cdot1=3.
$$

Siden $\Delta>0$ og $a=-2<0$, ser vi at $(2,3)$ er et lokalt maksimumspunkt.

### Diagonalisering {#diagonalisation}

Hva forteller matrisen om retninger? Når $H\vec v=\lambda\vec v$ for en vektor $\vec v\ne\vec 0$, kaller vi $\vec v$ en *egenvektor* og tallet $\lambda$ den tilhørende *egenverdien*. Prøv å gange hver rad i matrisen med kolonnen under.

$$
\begin{pmatrix}-2&1\\1&-2\end{pmatrix}\begin{pmatrix}1\\1\end{pmatrix}
=\begin{pmatrix}-2+1\\1-2\end{pmatrix}
=-1\begin{pmatrix}1\\1\end{pmatrix}.
$$

Vektoren $(1,1)^T$ har altså egenverdi $-1$. På samme måte får vi

$$
\begin{aligned}
H(-1,1)^T&=(3,-3)^T\\
&=-3(-1,1)^T.
\end{aligned}
$$

De to vektorene står vinkelrett på hverandre. Begge har lengde $\sqrt{2}$, så vi deler dem på $\sqrt{2}$ for å få lengde 1.

Vi antar som i [3.1](#kritiske-punkt) at $f$ har kontinuerlige andreordens partiellderiverte i en omegn av det kritiske punktet. Da er $H$ symmetrisk. Vi kan derfor velge to egenvektorer $\vec{p}_1$ og $\vec{p}_2$ som står vinkelrett på hverandre og har lengde 1. Vi setter dem som kolonner i matrisen $P=[\vec{p}_1,\vec{p}_2]$. Da gir skalarproduktene mellom kolonnene $P^TP=I$, der $I$ har ettall på diagonalen og null ellers. Dermed er $P^{-1}=P^T$ og

$$
P^T H P = D =
\begin{pmatrix}
\lambda_1 & 0\\
0 & \lambda_2
\end{pmatrix},
$$

der $\lambda_1$ og $\lambda_2$ er de tilhørende egenverdiene. Med egenvektorene som nye koordinatakser kan vi bruke regelen for en diagonal hessematrise. Fortegnene til egenverdiene spiller nå samme rolle som fortegnene til $A$ og $B$ i [3.1](#kritiske-punkt).

### Eksempel 1 – egenverdiene til hessematrisen

For polynomet vårt kan vi velge

$$
D = \begin{pmatrix}
-3 & 0 \\
0 & -1
\end{pmatrix},\qquad
P = \frac{1}{\sqrt{2}}\begin{pmatrix}
-1 & 1 \\
1 & 1
\end{pmatrix}.
$$

Begge egenverdiene er negative. Vi har altså et lokalt maksimum i $(2,3)$, med verdi $f(2,3)=7$.

I Python bruker vi `np.linalg.eigh` for en reell symmetrisk matrise. Egenverdiene kommer i stigende rekkefølge. Kolonne nummer $i$ hører til egenverdi nummer $i$. En egenvektor kan ha motsatt fortegn av den som står i $P$ og likevel beskrive samme akse.

```{pyodide-python}
#| label: felles-extrema-hessian-eigenvalues
import numpy as np

H = np.array([[-2, 1], [1, -2]])
egenverdier, egenvektorer = np.linalg.eigh(H)

print(f"Egenverdiene er {egenverdier}\n\nEgenvektorene er\n{egenvektorer}")
```

Figuren viser grafen over rektangelet $[1,3]\times[2,4]$ med toppen markert.

```{pyodide-python}
#| label: felles-extrema-quadratic-peak
import numpy as np
import matplotlib.pyplot as plt

X, Y = np.meshgrid(np.linspace(1, 3, 49), np.linspace(2, 4, 49))
z = X*Y - X**2 - Y**2 + X + 4*Y

ax = plt.axes(projection="3d")
ax.plot_surface(X, Y, z)
ax.plot([2], [3], [7], "ro", zorder=5)
ax.set(xlabel="x", ylabel="y", zlabel="f(x, y)")
plt.show()
```

### Eksempel 2 – sinus av et produkt {#sinus-kryssledd}

Vi ser på funksjonen

$$
f(x,y) = \sin(xy).
$$

De partiellderiverte er

$$
\frac{\partial f}{\partial x}=y\cos(xy),\qquad
\frac{\partial f}{\partial y}=x\cos(xy).
$$

Hvis $\cos(xy)\ne 0$, er begge de partiellderiverte null bare i origo. Når $\cos(xy)=0$, er begge null langs hele kurven $xy=\pi/2+n\pi$ for hvert heltall $n$.

Vi regner ut de andrederiverte. For det blandede leddet bruker vi produktregelen på $y\cos(xy)$.

$$
\begin{aligned}
\frac{\partial^2 f}{\partial x^2} &= -y^2\sin(xy),\\
\frac{\partial^2 f}{\partial y\partial x} &= \cos(xy)-xy\sin(xy),\\
\frac{\partial^2 f}{\partial y^2} &= -x^2\sin(xy).
\end{aligned}
$$

I origo får vi

$$
H = \begin{pmatrix}
0 & 1 \\
1 & 0
\end{pmatrix},\qquad
\Delta=0\cdot0-1^2=-1.
$$

Vi har altså et sadelpunkt i origo, selv om begge diagonalelementene er null. Her er det de blandede andrederiverte som avgjør fortegnet til determinanten.

Hva skjer på kurvene $xy=\pi/2+n\pi$? Der er $\cos(xy)=0$, så

$$
\Delta=x^2y^2\sin^2(xy)-\big(-xy\sin(xy)\big)^2=0.
$$

Vi kan likevel klassifisere punktene ved å se på selve funksjonen. Siden $f(x,y)=(-1)^n$ langs kurven, gir partall $n$ globalt maksimum $1$ og oddetall $n$ globalt minimum $-1$. Hver av disse verdiene oppnås langs hele kurven.

```{pyodide-python}
#| label: felles-extrema-sine-product
import numpy as np
import matplotlib.pyplot as plt

X, Y = np.meshgrid(np.linspace(-2, 2, 49), np.linspace(-2, 2, 49))
z = np.sin(X*Y)

ax = plt.axes(projection="3d")
ax.plot_surface(X, Y, z)
ax.plot([0], [0], [0], "ro", zorder=5)
ax.set(xlabel="x", ylabel="y", zlabel="f(x, y)")
plt.show()
```

### Fordypning utenfor pensum – begrunnelse for testen {#test-justification}

La $\vec h=P\vec u$ være en forskyvning fra det kritiske punktet. Her er $\vec u$ koordinatene til forskyvningen i den ortonormale egenbasisen. I andreordensleddet i [Taylorutviklingen](felles-04-taylor.qmd#taylors-teorem-flere-variabler) møter vi uttrykket

$$
\vec h^{\,T}H\vec h
=\vec u^{\,T}P^THP\vec u
=\lambda_1 u_1^2+\lambda_2 u_2^2.
$$

Dermed bestemmer fortegnene til egenverdiene hvordan grafen krummer langs de nye aksene. Siden $\Delta=\lambda_1\lambda_2$, kan vi lese mye ut av determinanten.

- Når $\Delta<0$, har egenverdiene motsatt fortegn. Dette gir et sadelpunkt.
- Når $\Delta>0$, er egenverdiene enten begge positive eller begge negative. Da har uttrykket samme fortegn for alle $\vec h\ne\vec 0$. Med $\vec h=(1,0)^T$ blir uttrykket akkurat $a$. Derfor holder det å sjekke fortegnet til $a$.
- Når $\Delta=0$, er minst én egenverdi null. Langs en tilhørende egenvektor forsvinner andreordensleddet, og ledd av høyere orden kan avgjøre hva slags punkt vi har.
