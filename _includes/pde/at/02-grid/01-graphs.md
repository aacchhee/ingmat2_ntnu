Hvordan kan vi anslå hvor bratt terrenget er når vi bare kjenner høyden i noen punkter? Vi skal bruke forskjeller mellom naboverdier til å tilnærme de partiellderiverte.

### Funksjonsverdier i utvalgte punkter

Et endelig antall målinger $(x_i,f(x_i))$ forteller oss ikke nøyaktig hva som skjer mellom målepunktene. Likevel kommer vi ofte langt hvis punktene ligger tett nok til å fange opp variasjonene i funksjonen.

### Grafen til en funksjon av én variabel

Ta en titt på koden under. Vi tegner grafen til $f(x)=\sin(\pi x)$ ved å koble sammen $100$ punkter $(x_i,\sin(\pi x_i))$ med rette linjestykker.

```{.pyodide-python}
#| label: pde-grid-sine-graph
import numpy as np
import matplotlib.pyplot as plt
plt.figure(figsize=(6,4))
# lag 100 punkter mellom 0 og 1
x = np.linspace(0,1,100)
# beregn f(x) på alle punktene
f = np.sin(np.pi * x)
# Tegn grafen fra de 100 parene (x, f(x)).
plt.plot(x,f)
plt.xlabel("x")
plt.ylabel("f(x)")
plt.show()
```

### Overflaten til en funksjon av to variabler

På samme måte, hvis vi har en funksjon $\mathbb{R}^2\rightarrow\mathbb{R}$ av to variabler, er det ofte nok å ha en mengde med verdier $\big(x_j, y_i, f(x_j, y_i)\big)$.

*Hvorfor kommer $j$ før $i$? Vi ser nærmere på det i [2.2 Rutenett](#grid).*

Vi lager et rutenett av punkter $(x_j, y_i)$ og beregner funksjonsverdiene $f(x_j,y_i)=\sin(\pi x_j y_i)$. Matplotlib tegner flaten ved å koble sammen nabopunkter.

```{.pyodide-python}
#| label: pde-grid-sine-surface
import numpy as np
import matplotlib.pyplot as plt
# vi lager verdiene for x og y med 100 verdier for hver
x = np.linspace(-1,1,100)
y = np.linspace(-1,1,100)
# lager rutenettet med 100x100 = 10.000 punkter
X, Y = np.meshgrid(x,y)
# finn sin(pi*x*y) på disse 10.000 punktene
Z = np.sin(np.pi * X * Y)
# Matplotlib bruker som standard et utvalg av punktene når flaten tegnes.
fig, ax = plt.subplots(subplot_kw={"projection": "3d"}, figsize=(6, 5))
ax.plot_surface(X, Y, Z)
ax.set_xlabel("x")
ax.set_ylabel("y")
ax.set_zlabel("f", labelpad=-2)
ticks = np.linspace(-1, 1, 5)
ax.set_xticks(ticks)
ax.set_yticks(ticks)
ax.set_zticks(ticks)
ax.set_box_aspect(None, zoom=0.85)
plt.show()
```
