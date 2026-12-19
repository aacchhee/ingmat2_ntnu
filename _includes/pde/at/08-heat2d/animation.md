### Temperaturutviklingen som fargekart

Kodevinduet setter opp beregningen på nytt med de opprinnelige verdiene fra 8.2. Hvor tror du temperaturen synker raskest i starten, nær sidekantene eller midt i platen? Kjør hele vinduet. Fargeskalaen går fra 0 til 1 i alle bildene, slik at samme farge alltid betyr samme temperatur.

Vi viser starttemperaturen og deretter hvert hundrede tidssteg. `range(0, len(t), stride)` starter på 0 og øker med `stride` så lenge indeksen er mindre enn antall tidspunkter. Bytt bare `stride = 100` med `stride = 200`. Hvor mange bilder får vi nå? Har tidssteget i selve beregningen endret seg?

```{pyodide-python}
#| label: pde-at-heat2d-animation
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation

# Antall tidssteg mellom bildene
stride = 100

# reuse: plate
# reuse: euler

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

Langs den øvre kanten brukte vi én sinuskurve. Hva tror du skjer med temperaturen inne i platen hvis vi legger sammen to sinuskurver på kanten? Tenk på hvordan vi regner ut bidraget fra hver av dem.
