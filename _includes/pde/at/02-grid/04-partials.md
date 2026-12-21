### Partiellderiverte på et rutenett

Partiell derivasjon fungerer som over, bare at vi nå har et rutenett med punkter $(x_j,y_i)$.

La $h$ være avstanden mellom punktene i $x$-retningen. Vi holder $y_i$ fast og beveger oss langs én rad for å tilnærme $f_x$.

1. Forlengs differanser

$$
f_x(x_j,y_i) \approx \frac{f(x_{j+1},y_i)-f(x_j,y_i)}{h}
$$

2. Baklengs differanser

$$
f_x(x_j, y_i) \approx \frac{f(x_j,y_i)-f(x_{j-1},y_i)}{h}
$$

3. Sentrale differanser

$$
f_x(x_j, y_i) \approx \frac{f(x_{j+1},y_i)-f(x_{j-1},y_i)}{2h}
$$

La nå $k$ være avstanden mellom punktene i $y$-retningen. Vi holder $x_j$ fast og følger én kolonne for å tilnærme $f_y$.

1. Forlengs differanser

$$
f_y(x_j,y_i) \approx \frac{f(x_j,y_{i+1})-f(x_j,y_i)}{k}
$$

2. Baklengs differanser

$$
f_y(x_j,y_i) \approx \frac{f(x_j,y_{i})-f(x_j,y_{i-1})}{k}
$$

3. Sentrale differanser

$$
f_y(x_j,y_i) \approx \frac{f(x_j,y_{i+1})-f(x_j,y_{i-1})}{2k}
$$

I koden under bruker vi forlengs differanser på flaten fra 2.1. I `Z[:, 1:]` betyr den første `:` alle rader, og `1:` velger alle kolonner fra og med kolonne 1. Derfor bruker `Z[:, 1:] - Z[:, :-1]` naboer i $x$-retningen. I `Z[1:, :] - Z[:-1, :]` tar vi differansen mellom rader, altså i $y$-retningen. Vi mister den siste kolonnen når vi tilnærmer $f_x$, og den siste raden når vi tilnærmer $f_y$.

```{.pyodide-python}
#| label: pde-grid-forward-partials
import numpy as np
import matplotlib.pyplot as plt
# vi lager verdiene for x og y
x = np.linspace(-1,1,100)
y = np.linspace(-1,1,100)
# vi lager rutenettet med 100x100 = 10.000 punkter
X, Y = np.meshgrid(x,y)
# regner sin(pi*x*y) på disse 10.000 punktene
Z = np.sin(np.pi * X * Y)
# vi tar differansene langs x-aksen, dZx[i,j] = Z[i,j+1] - Z[i,j]
# Kolonneindeksen j følger x-retningen, se 2.2 Rutenett.
dZx = Z[:,1:] - Z[:,:-1]
# Finn avstanden mellom nabopunkter langs x-aksen.
dX = X[:,1:] - X[:,:-1]
# vi regner den deriverte i x-retning
# vi kan erstatte dX med et tall h hvis avstanden mellom punktene i x er konstant lik h, slik de er her
Zx = dZx / dX
# Tilsvarende beregning i y-retning
dZy = Z[1:,:] - Z[:-1,:]
dY = Y[1:,:] - Y[:-1,:]
Zy = dZy / dY
# Vi plotter f_x til venstre og f_y til høyre
# Hver differanse bruker to nabopunkter, så vi får ett punkt mindre langs den aktuelle aksen.
fig, (ax1, ax2) = plt.subplots(1, 2, subplot_kw={"projection": "3d"}, figsize=(10, 5))
ax1.plot_surface(X[:,:-1], Y[:,:-1], Zx)
ax2.plot_surface(X[:-1,:], Y[:-1,:], Zy)
ax1.set_title("Tilnærming til $f_x$")
ax2.set_title("Tilnærming til $f_y$")
for ax in (ax1, ax2):
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.set_box_aspect(None, zoom=0.85)

plt.show()
```
