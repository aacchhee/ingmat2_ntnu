### Temperaturutviklingen som fargekart

Kodevinduet setter opp beregningen på nytt med de opprinnelige verdiene fra 8.2. Hvor tror du temperaturen synker raskest i starten, nær sidekantene eller midt i platen? Kjør hele vinduet. Fargeskalaen går fra 0 til 1 i alle bildene, slik at samme farge alltid betyr samme temperatur.

Vi viser starttemperaturen og deretter hvert hundrede tidssteg. `range(0, len(t), stride)` starter på 0 og øker med `stride` så lenge indeksen er mindre enn antall tidspunkter. Bytt bare `stride = 100` med `stride = 200`. Hvor mange bilder får vi nå? Har tidssteget i selve beregningen endret seg?

```{.pyodide-python}
#| label: pde-heat2d-cooling-animation
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation

# Antall tidssteg mellom bildene
stride = 100

# Vi har m indre punkter i x-retning og n i y-retning.
m = 20
n = 20
x = np.linspace(0, 1, m + 2)
y = np.linspace(0, 1, n + 2)
dx = x[1] - x[0]
dy = y[1] - y[0]
x_in = x[1:-1]
y_in = y[1:-1]

# L tilnærmer summen av de to andrederiverte.
Lx = (1 / dx**2) * (
    np.diag((m - 1) * [1], -1) +
    np.diag(m * [-2], 0) +
    np.diag((m - 1) * [1], 1)
)
Ly = (1 / dy**2) * (
    np.diag((n - 1) * [1], -1) +
    np.diag(n * [-2], 0) +
    np.diag((n - 1) * [1], 1)
)
Ix = np.eye(m)
Iy = np.eye(n)
L = np.kron(Lx, Iy) + np.kron(Ix, Ly)

# Faste temperaturer på de fire kantene
def f1(x):  # y = 0
    return 0 * x

def f2(x):  # y = 1
    return np.sin(np.pi * x)

def f3(y):  # x = 0
    return 0 * y

def f4(y):  # x = 1
    return 0 * y

# Første og siste indre punkt i hver retning har en nabo på randen.
Zm_l = np.zeros(m)
Zm_r = np.zeros(m)
Zn_l = np.zeros(n)
Zn_r = np.zeros(n)
Zm_l[0] = -1 / dx**2    # venstre
Zm_r[-1] = -1 / dx**2   # høyre
Zn_l[0] = -1 / dy**2    # nederst
Zn_r[-1] = -1 / dy**2   # øverst

# En konstant temperatur kan også skrives som ett enkelt tall.
bunn = np.broadcast_to(f1(x), x.shape)
topp = np.broadcast_to(f2(x), x.shape)
venstre = np.broadcast_to(f3(y), y.shape)
hoyre = np.broadcast_to(f4(y), y.shape)

# Randbidraget inngår med minustegn i F siden u' = L @ u - F.
F = (
    np.kron(bunn[1:-1], Zn_l) +
    np.kron(topp[1:-1], Zn_r) +
    np.kron(Zm_l, venstre[1:-1]) +
    np.kron(Zm_r, hoyre[1:-1])
)
def euler(g, u0, t0, t1, N):
    """Løs u' = g(u,t) med forlengs Euler ved N tidspunkter."""
    t = np.linspace(t0, t1, N)
    dt = t[1] - t[0]
    u = np.zeros((N, u0.size))
    u[0] = u0

    for i in range(N - 1):
        u[i + 1] = u[i] + dt * g(u[i], t[i])

    return u, t

def g(u, t):
    return L @ u - F

# Første indeks velger x, andre indeks velger y.
X, Y = np.meshgrid(x_in, y_in, indexing="ij")

# Starttemperaturen i de indre punktene er u(x,y,0) = y.
U0 = Y
u0 = np.reshape(U0, m * n)

N = 10000
u, t = euler(g, u0, 0.0, 0.5, N)

# Hvert gitterpunkt skal ligge i midten av en fargerute.
extent = [x_in[0] - dx/2, x_in[-1] + dx/2,
          y_in[0] - dy/2, y_in[-1] + dy/2]

# Hvert bilde viser én tidsrad i u.
frame_idx = list(range(0, len(t), stride))

fig, ax = plt.subplots(figsize=(7, 5), layout="constrained")
Z0 = np.reshape(u[frame_idx[0]], (m, n))

# Z0 har x som første indeks. Vi bytter om rad og kolonne i bildet.
im = ax.imshow(Z0.T, origin="lower", aspect="equal", extent=extent,
               cmap="viridis", vmin=0, vmax=1)
ax.set_title(f"Temperatur i platen ved t = {t[0]:.3f}")
ax.set_xlabel("x")
ax.set_ylabel("y")
fig.colorbar(im, ax=ax, label="u(x,y,t)")

def animate(frame_number):
    j = frame_idx[frame_number]
    Z = np.reshape(u[j], (m, n))
    im.set_data(Z.T)
    ax.set_title(f"Temperatur i platen ved t = {t[j]:.3f}")

ani = animation.FuncAnimation(
    fig, animate, frames=len(frame_idx), interval=50, blit=False
)

# Vis animasjonen i både Jupyter og nettleseren.
if "inline" in plt.get_backend().lower():
    plt.close(fig)
    with plt.rc_context({"animation.html": "jshtml"}):
        display(ani)
else:
    plt.show()
```

Langs den øvre kanten brukte vi én sinuskurve. Hva tror du skjer med temperaturen inne i platen hvis vi legger sammen to sinuskurver på kanten? Tenk på hvordan vi regner ut bidraget fra hver av dem. Ta med starttemperaturen $y$ i det indre bare én gang. Hvilken starttemperatur kan du bruke for bidraget fra den andre sinuskurven?
