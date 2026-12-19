Vi viser de første 200 tidspunktene, fram til $t\approx 0{,}20$. Hvilke punkter holder samme temperatur hele tiden? Kjør først hele vinduet. Bytt så bare `c = 1.0` med `c = 0.5`. Hvordan tror du temperaturen i de to punktene nærmest midten endrer seg når diffusjonskoeffisienten blir en firedel så stor?

```{pyodide-python}
#| label: pde-at-heat1d-cooling
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation

# reuse: stav
# reuse: varme

n_frames = t.size // 5
fig, ax = plt.subplots(figsize=(6, 4), layout="constrained")
ax.set_xlim(x[0], x[-1])
ax.set_ylim(min(a, b, np.min(u)) - 0.03, max(a, b, np.max(u)) + 0.03)
ax.set_xlabel("x")
ax.set_ylabel("u(x,t)")
ax.set_title(f"Avkjøling av staven ved t = {t[0]:.3f}")
line, = ax.plot(x, profil(0))

def animate(i):
    line.set_ydata(profil(i))
    ax.set_title(f"Avkjøling av staven ved t = {t[i]:.3f}")

ani = animation.FuncAnimation(
    fig, animate, frames=n_frames, interval=20, blit=False
)

# Vis animasjonen i både Jupyter og nettleseren.
if "inline" in plt.get_backend().lower():
    plt.close(fig)
    with plt.rc_context({"animation.html": "jshtml"}):
        display(ani)
else:
    plt.show()
```

**Tenk videre.** Sett $c=1$ igjen. Tenk deg at vi måler temperaturforskjellen fra en fast referansetemperatur, slik at negative verdier betyr at staven er kaldere enn referansen. Hvis startprofilen er $\sin(4\pi x)-3\sin(\pi x)$, hvilke trekk tror du jevnes ut først, de korte svingningene eller den lange buen? Sammenlign hvor raskt de to sinusleddene endrer seg ved å sette dem inn i $u_t=u_{xx}$ ved $t=0$.
