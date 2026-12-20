Vi viser de første 200 tidspunktene, fram til $t\approx 0{,}20$. Hvilke punkter holder samme temperatur hele tiden? Kjør først hele vinduet. Bytt så bare `c = 1.0` med `c = 0.5`. Hvordan tror du temperaturen i de to punktene nærmest midten endrer seg når diffusjonskoeffisienten blir en firedel så stor?

```{.pyodide-python}
#| label: pde-heat1d-cooling-animation
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation

# Vi har m indre punkter og to endepunkter.
m = 20
x = np.linspace(0, 1, m + 2)
h = x[1] - x[0]

c = 1.0  # diffusjonskoeffisienten er c**2
a = 0.0  # temperatur ved x = 0
b = 0.0  # temperatur ved x = 1

# L tilnærmer den andrederiverte på de indre punktene.
L = (1 / h**2) * (
    np.diag((m - 1) * [1], -1) +
    np.diag(m * [-2], 0) +
    np.diag((m - 1) * [1], 1)
)
A = c**2 * L

# I systemet u' = A @ u - F trekker vi fra F.
def f(x):
    return 0.0 * x

F = np.broadcast_to(f(x[1:-1]), (m,)).astype(float)
F[0] -= c**2 * a / h**2
F[-1] -= c**2 * b / h**2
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
    return A @ u - F

# Vi regner ut temperaturen i de indre punktene.
u0 = np.sin(np.pi * x[1:-1])
u, t = euler(g, u0, 0.0, 1.0, 1000)

# Når vi tegner staven, tar vi med begge endene.
def profil(i):
    return np.concatenate(([a], u[i], [b]))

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
