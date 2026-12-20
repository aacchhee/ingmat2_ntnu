### Partielle differensialligninger

*Alle lykkelige familier ligner hverandre, hver ulykkelig familie er ulykkelig på sin egen måte.* (Leo Tolstoj)

Arieh Iserles likte å sitere Tolstoj i forbindelse med differensialligninger. Hva har de ordinære differensialligningene vi har løst til nå, til felles?

Mange av dem kan skrives på formen $y'=F(t,y)$ med en startverdi $y(t_0)=y_0$. Hvis $F$ og $F_y$ er kontinuerlige i et område rundt $(t_0,y_0)$, finnes det en entydig løsning i et tidsintervall rundt $t_0$.

Vi kan bruke Eulers metode på mange slike problemer, men vi må velge tidssteget med omhu. For $y'=-100y$ avtar størrelsen på løsningen. Med tidssteg $0{,}1$ gir Eulers metode derimot $y_{n+1}=y_n-0{,}1\cdot 100y_n=-9y_n$. Da vokser størrelsen for hvert steg hvis vi starter med $y_0\ne 0$.

I en **partiell differensialligning** inngår partiellderiverte av en ukjent funksjon av flere variabler. Vi skal se hvordan både valget av numerisk metode og opplysningene vi trenger for å finne en entydig løsning, avhenger av ligningen.

### Eksempel 1 – en løsning som er konstant langs x-aksen

Det enkleste eksemplet vi kan tenke på er kanskje

$$
\frac{\partial f}{\partial x} = 0.
$$

Ligningen sier at $f$ ikke forandrer seg i $x$-retningen. For hver fast $y$ har vi altså $f(x_1,y)=f(x_2,y)$ for alle $x_1$ og $x_2$. Alle funksjoner av formen $f(x,y)=g(y)$ oppfyller dette kravet. Et av mange eksempler er $f(x,y)=y^2$.

Hva har skjedd med $x$? Funksjonen $f$ tar fremdeles to argumenter, men bare $y$ påvirker verdien. Hvis vi kjenner $f(0,y)$ for alle $y$, kjenner vi dermed $g(y)$ og har en entydig løsning.

Under ser vi plottet av funksjonen
$$
f(x,y) = \sin(\pi y),
$$
som er én av mange løsninger av ligningen. Som i [fellesmodulen](felles-01-surfaces.qmd#visualisering) lager `meshgrid` koordinatene. Her er `fig` hele figuren og `ax` koordinatsystemet der `ax.plot_surface` tegner flaten.

```{pyodide-python}
#| label: pde-solutions-constant-direction
import numpy as np
import matplotlib.pyplot as plt

# data
x = np.linspace(-1, 1, 256)
y = np.linspace(-1, 1, 256)
X, Y = np.meshgrid(x, y)
Z = np.sin(np.pi * Y)

fig, ax = plt.subplots(
    subplot_kw={"projection": "3d"},
    figsize=(6, 4)
)

ax.plot_surface(X, Y, Z)
ax.set_xlabel("x")
ax.set_ylabel("y")
ax.set_zlabel("f", labelpad=-2)
ax.set_box_aspect(None, zoom=0.85)

plt.show()
```

### Eksempel 2 – like partiellderiverte

Det enkleste eksemplet med partiellderiverte i begge variable er kanskje

$$
\frac{\partial f}{\partial x} = \frac{\partial f}{\partial y}.
$$

Denne ligningen er et eksempel på en klasse med partielle differensiallikninger som kalles **transportligninger**. Vi sjekker ved innsetting at $f (x, y) = x^2 + 2 x y + y^2$ løser denne ligningen, siden både

$$
\frac{\partial f}{\partial x} = 2x + 2y
$$

og

$$
\frac{\partial f}{\partial y} = 2x + 2y.
$$

Vi legger merke til at vi kan skrive om ligningen som

$$
\frac{\partial f}{\partial x} - \frac{\partial f}{\partial y} = 0
$$

eller med andre ord

$$
\frac{\partial f}{\partial \vec{n}} = 0, \quad
\vec{n} = \frac{1}{\sqrt{2}} \begin{pmatrix}
1 \\
-1
\end{pmatrix}.
$$

Som i eksempel 1 er en bestemt retningsderivert alltid null. Bytt koordinater til $p=x-y$ og $q=x+y$. Når vi varierer $p$ og holder $q$ fast, beveger vi oss langs retningen $(1,-1)$. Funksjonsverdien er derfor bare avhengig av $q$. Alle funksjoner på formen

$$
f(x,y) = g(x+y)
$$

løser ligningen når $g$ er deriverbar. I figuren bruker vi $g(q)=\sin(\pi q)$. Følg pilen for $p$ i kartet til høyre. Hva skjer med høyden på flaten?

```{pyodide-python}
#| label: pde-solutions-equal-partials
import numpy as np
import matplotlib.pyplot as plt

# data
x = np.linspace(-1, 1, 256)
y = np.linspace(-1, 1, 256)
X, Y = np.meshgrid(x, y)

# function
Z = np.sin(np.pi * (X + Y))

fig = plt.figure(figsize=(9, 4))
fig.subplots_adjust(wspace=0.3)
ax = fig.add_subplot(1, 2, 1, projection="3d")
ax.plot_surface(X, Y, Z)
ax.set_xlabel("x")
ax.set_ylabel("y")
ax.set_zlabel("f", labelpad=-2)
ax.set_box_aspect(None, zoom=0.85)

# Tegn retningene i xy-planet sammen med nivåkurvene.
kart = fig.add_subplot(1, 2, 2)
kart.contour(X, Y, Z, levels=9, colors="steelblue", linewidths=0.8)
kart.set_aspect("equal")
kart.set_xlabel("x")
kart.set_ylabel("y")
for navn, y_ende in [("p", -0.75), ("q", 0.75)]:
    kart.annotate("", xy=(0.75, y_ende), xytext=(0, 0),
                  arrowprops={"arrowstyle": "->", "lw": 2})
    kart.text(0.79, y_ende, navn, bbox={"fc": "white", "ec": "none", "pad": 1})

plt.show()
```
