::: {.lesson-jumps}
[Kritiske punkter](#zero-gradient) · [Maks](#local-maximum) · [Min](#local-minimum) · [Sadelpunkt](#saddle-point) · [Unntak](#inconclusive-test)
:::

### Lokale ekstremalpunkter

Tenk deg at du står på en fjelltopp. Uansett hvilken retning du ser i, ligger terrenget like ved deg like høyt eller lavere. Vi sier at høydefunksjonen har et *lokalt maksimum* der du står. I et *lokalt minimum* ligger terrenget like ved like høyt eller høyere.

Vi husker at en deriverbar funksjon av én variabel har $f'(x_0)=0$ i et indre punkt $x_0$ der den har et lokalt maksimum eller minimum. Når vi finner et punkt der $f'(x_0)=0$, kan vi ofte bruke den andrederiverte til å avgjøre hvilken type punkt vi har. Hvis $f''(x_0)<0$, har vi et lokalt maksimum, og hvis $f''(x_0)>0$, har vi et lokalt minimum. Når $f''(x_0)=0$ eller den andrederiverte mangler, må vi undersøke funksjonen på en annen måte.

Hva skjer med denne testen når vi har flere variabler? Da må vi ta hensyn til hvordan grafen krummer i forskjellige retninger.

**Læringsmål**

- Finne kritiske punkter for funksjoner av to eller tre variabler.
- Skille mellom lokale maksimumspunkter, lokale minimumspunkter og sadelpunkter.
- Bruke egenverdiene til hessematrisen og andrederivertstesten til å klassifisere kritiske punkter.
- Kjenne igjen tilfeller der testen ikke gir svar.
- Finne den største og minste verdien av en funksjon på et område ved å undersøke både det indre av området og randen.

### Punkter der gradienten er null {#zero-gradient}

Her bruker vi *kritisk punkt* om et indre punkt der funksjonen er differensierbar og gradienten er null. Et slikt punkt kalles også et *stasjonært punkt*.

For en differensierbar funksjon $f$ av to variabler er den retningsderiverte i retningen $\vec{n}=(n_1,n_2)$ gitt ved

$$
D_{\vec{n}}f=\nabla f\cdot\vec{n}
=\frac{\partial f}{\partial x}n_1+\frac{\partial f}{\partial y}n_2.
$$

Dermed er alle retningsderiverte null akkurat når begge de partiellderiverte er null. Det holder altså å undersøke de to koordinatretningene.

I et indre punkt der $f$ er differensierbar og har et lokalt maksimum eller minimum, må begge de partiellderiverte være null. Men et kritisk punkt kan også være et *sadelpunkt*. Da finnes det både større og mindre funksjonsverdier vilkårlig nær punktet.

Et ekstremalpunkt kan også ligge på randen eller i et punkt der funksjonen ikke er differensierbar. Vi skal se eksempler på begge deler i [3.3 Optimering](#optimisation).

### Eksempel 1 – en flate med sinus og cosinus

La $f(x,y)=\sin(x)+\cos(y)$. De partiellderiverte er

$$
\frac{\partial f}{\partial x}(x,y)=\cos(x),\qquad
\frac{\partial f}{\partial y}(x,y)=-\sin(y).
$$

Vi løser $\cos(x)=0$ og $-\sin(y)=0$. De kritiske punktene er

$$
(x,y)=\left(\frac{\pi}{2}+n\pi,m\pi\right),\qquad n,m\in\mathbb{Z}.
$$

Vi markerer tre av dem på flaten. I `ax.plot` gir `"ro"` røde punkter, og `zorder=5` gjør dem synlige også når flaten ligger foran dem. Klarer du å se hvilket som er et maksimumspunkt, hvilket som er et minimumspunkt og hvilket som er et sadelpunkt?

```{.pyodide-python}
#| label: felles-extrema-sine-cosine
import numpy as np
import matplotlib.pyplot as plt

# Velg et rutenett som inneholder alle de markerte punktene.
akse = np.linspace(-5*np.pi/3, 5*np.pi/3, 41)
X, Y = np.meshgrid(akse, akse)
z = np.sin(X) + np.cos(Y)

ax = plt.axes(projection="3d")
ax.plot_surface(X, Y, z)
xp = np.array([np.pi/2, -np.pi/2, np.pi/2])
yp = np.array([0, -np.pi, -np.pi])
ax.plot(xp, yp, np.sin(xp) + np.cos(yp), "ro", zorder=5)
ax.set(xlabel="x", ylabel="y", zlabel="f(x, y)")
plt.show()
```

### Klassifisering med diagonal hessematrise

Hvordan kan vi avgjøre hvilken type kritisk punkt vi har uten å tegne grafen? For å bruke andrederivertstesten antar vi at $f$ har kontinuerlige andreordens partiellderiverte i en omegn av det kritiske punktet $(x_0,y_0)$. Da er de blandede andrederiverte like, og hessematrisen er symmetrisk.

$$
H =
\begin{pmatrix}
\frac{\partial^2 f}{\partial x^2} & \frac{\partial^2 f}{\partial x\partial y}\\
\frac{\partial^2 f}{\partial y\partial x} & \frac{\partial^2 f}{\partial y^2}
\end{pmatrix}.
$$

Vi begynner med tilfellet der de blandede andrederiverte er null i punktet. Da er $H$ diagonal. Vi setter

$$
A=\frac{\partial^2 f}{\partial x^2}(x_0,y_0),\qquad
B=\frac{\partial^2 f}{\partial y^2}(x_0,y_0).
$$

1. Når $A$ og $B$ er negative, har vi et lokalt maksimum.
2. Når $A$ og $B$ er positive, har vi et lokalt minimum.
3. Når $A$ og $B$ har forskjellig fortegn, har vi et sadelpunkt.

Hvis $A$ eller $B$ er null, avgjør ikke testen for en diagonal hessematrise hvilken type punkt vi har. Generelle metoder for å klassifisere slike punkter er **ikke pensum**.

### Lokalt maksimum {#local-maximum}

Funksjonen $f(x,y)=-x^2-y^2$ kan skrives på matriseform som

$$
f(\vec{x}) =
\begin{pmatrix}x & y\end{pmatrix}
\begin{pmatrix}-1 & 0\\0 & -1\end{pmatrix}
\begin{pmatrix}x\\y\end{pmatrix}.
$$

De partiellderiverte er

$$
\frac{\partial f}{\partial x}=-2x,\qquad \frac{\partial f}{\partial y}=-2y.
$$

Dermed er $(0,0)$ det eneste kritiske punktet. De blandede andrederiverte er null, og $A=B=-2<0$. Vi er i tilfelle 1 og har et lokalt maksimum i origo. Her kan vi også se direkte at $f(x,y)\leq 0$ overalt. I neste kapittel bruker vi Taylors teorem til å forklare sammenhengen mellom slike kvadratiske uttrykk og hessematrisen.

```{.pyodide-python}
#| label: felles-extrema-local-maximum
import numpy as np
import matplotlib.pyplot as plt

# Med 49 punkter langs hver akse får vi med origo.
akse = np.linspace(-3, 3, 49)
X, Y = np.meshgrid(akse, akse)
z = -X**2 - Y**2

ax = plt.axes(projection="3d")
ax.plot_surface(X, Y, z)
ax.plot([0], [0], [0], "ro", zorder=5)
ax.set(xlabel="x", ylabel="y", zlabel="f(x, y)")
plt.show()
```

### Lokalt minimum {#local-minimum}

Hva skjer når vi snur fortegnet? Funksjonen $f(x,y)=x^2+y^2$ kan skrives som

$$
f(\vec{x}) =
\begin{pmatrix}x & y\end{pmatrix}
\begin{pmatrix}1 & 0\\0 & 1\end{pmatrix}
\begin{pmatrix}x\\y\end{pmatrix}.
$$

De partiellderiverte er

$$
\frac{\partial f}{\partial x}=2x,\qquad \frac{\partial f}{\partial y}=2y.
$$

Igjen er $(0,0)$ det eneste kritiske punktet. De blandede andrederiverte er null, og $A=B=2>0$. Vi er i tilfelle 2 og har et lokalt minimum i origo.

```{.pyodide-python}
#| label: felles-extrema-local-minimum
import numpy as np
import matplotlib.pyplot as plt

akse = np.linspace(-3, 3, 49)
X, Y = np.meshgrid(akse, akse)
z = X**2 + Y**2

ax = plt.axes(projection="3d")
ax.plot_surface(X, Y, z)
ax.plot([0], [0], [0], "ro", zorder=5)
ax.set(xlabel="x", ylabel="y", zlabel="f(x, y)")
plt.show()
```

### Sadelpunkt {#saddle-point}

Se på $f(x,y)=x^2-y^2$. Prøv å flytte deg like langt langs hver av aksene. Bytt ut `t` med 0,1 og deretter 0,01. Bruk punktum i Python. Kan du finne både en positiv og en negativ verdi så nær origo du vil?

```{.pyodide-python}
#| label: felles-extrema-saddle-sections
def f(x, y):
    return x**2 - y**2

t = 1
print("Langs x-aksen:", f(t, 0))
print("Langs y-aksen:", f(0, t))
```

Langs $x$-aksen har vi $f(x,0)=x^2$ med minimum i origo. Langs $y$-aksen har vi $f(0,y)=-y^2$ med maksimum i origo. Dette gjør at grafen ser ut som en sadel rundt punktet. På matriseform får vi

$$
f(\vec{x}) =
\begin{pmatrix}x & y\end{pmatrix}
\begin{pmatrix}1 & 0\\0 & -1\end{pmatrix}
\begin{pmatrix}x\\y\end{pmatrix}.
$$

De partiellderiverte er

$$
\frac{\partial f}{\partial x}=2x,\qquad \frac{\partial f}{\partial y}=-2y.
$$

[**Se på ett snitt om gangen.**]{#saddle-slices} Drei linjen gjennom origo fra $x$-aksen mot $y$-aksen. I figuren er $t$ avstanden langs linjen med fortegn. Prøv $0^\circ$, $45^\circ$ og $90^\circ$. Kan du finne en retning der høyden er null langs hele linjen?

{{< include /_includes/felles/at/03-extrema/saddle.html >}}

Det eneste kritiske punktet er $(0,0)$. De blandede andrederiverte er null, og $A=2>0$ og $B=-2<0$. Vi er i tilfelle 3 og har et sadelpunkt i origo.

```{.pyodide-python}
#| label: felles-extrema-saddle-surface
import numpy as np
import matplotlib.pyplot as plt

akse = np.linspace(-3, 3, 49)
X, Y = np.meshgrid(akse, akse)
z = X**2 - Y**2

ax = plt.axes(projection="3d")
ax.plot_surface(X, Y, z)
ax.plot([0], [0], [0], "ro", zorder=5)
ax.set(xlabel="x", ylabel="y", zlabel="f(x, y)")
plt.show()
```

### Når andrederivertstesten ikke gir svar {#inconclusive-test}

Hva kan skje når hele hessematrisen er null i et kritisk punkt? Se på disse tre funksjonene. Alle har nullgradient og nullmatrise som hessematrise i origo.

- $f(x,y)=x^4+y^4$ har et minimum i origo fordi begge leddene er større enn eller lik null.
- $-f(x,y)=-x^4-y^4$ har et maksimum i origo.
- $g(x,y)=x^3+y^3$ har et sadelpunkt i origo. Langs $x$-aksen er $g(x,0)=x^3$, som skifter fortegn ved $x=0$.

Her er grafen til $g$.

```{.pyodide-python}
#| label: felles-extrema-flat-point
import numpy as np
import matplotlib.pyplot as plt

akse = np.linspace(-3, 3, 49)
X, Y = np.meshgrid(akse, akse)
z = X**3 + Y**3

ax = plt.axes(projection="3d")
ax.plot_surface(X, Y, z)
ax.plot([0], [0], [0], "ro", zorder=5)
ax.set(xlabel="x", ylabel="y", zlabel="g(x, y)")
plt.show()
```

### Eksempel 1 – klassifisering av punktene

La oss gå tilbake til $f(x,y)=\sin(x)+\cos(y)$. Vi fant de kritiske punktene

$$
(x_n,y_m)=\left(\frac{\pi}{2}+n\pi,m\pi\right),\qquad n,m\in\mathbb{Z}.
$$

Hessematrisen er diagonal siden de blandede andrederiverte er null. I hvert av punktene får vi

$$
\begin{aligned}
A&=\frac{\partial^2 f}{\partial x^2}(x_n,y_m)
=-\sin\left(\frac{\pi}{2}+n\pi\right)=(-1)^{n+1},\\
B&=\frac{\partial^2 f}{\partial y^2}(x_n,y_m)
=-\cos(m\pi)=(-1)^{m+1}.
\end{aligned}
$$

Dermed vet vi hvilken type punkt vi har for alle heltall $n$ og $m$.

1. Når begge er partall, er $A=B=-1$. Vi har maksimum med verdi $2$, for eksempel i $(\pi/2,0)$.
2. Når begge er oddetall, er $A=B=1$. Vi har minimum med verdi $-2$, for eksempel i $(-\pi/2,-\pi)$.
3. Når det ene er et partall og det andre et oddetall, har $A$ og $B$ forskjellig fortegn. Vi har et sadelpunkt med verdi $0$, for eksempel i $(\pi/2,-\pi)$.

Siden både sinus og cosinus tar verdier mellom $-1$ og $1$, er alle maksimums- og minimumsverdiene vi har funnet, også globale.
