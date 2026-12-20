### Fra glatt bølge til bratt front

Startprofilen $u(x,0)=\exp(-x^2)$ har en topp som beveger seg raskere enn bølgen foran. Dermed blir høyre side brattere. Ved $x=\pm 4$ er startverdien $e^{-16}$, omtrent $0{,}00000011$. Vi fortsetter med denne lille verdien utenfor intervallet. Slik unngår vi å lage et nytt sprang ved kanten.

Kjør vinduet først. Hva skjer med fronten hvis toppen er smalere, men like høy? Bytt bare `u0 = np.exp(-(x_grid**2))` med `u0 = np.exp(-2*x_grid**2)`. Sammenlign høyresiden ved samme tid.

```{pyodide-python}
#| label: pde-at-waves-shock-formation
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation

def flux_burgers(u):
    """Fluksen f(u) for Burgers ligning."""
    return 0.5 * u**2

# Ett steg med Lax–Friedrichs-metoden for Burgers ligning.
# u: array med løsningen ved tid t (på romgitteret)
# dx: steglengde i rom
# dt: steglengde i tid
# Venstre og høyre er verdiene i ett ekstra punkt på hver side.
def lax_friedrichs_step(u, dx, dt, venstre, hoyre):
    if dx <= 0 or dt <= 0:
        raise ValueError("Velg positive steg i rom og tid.")
    utvidet = np.pad(np.asarray(u, dtype=float), 1, constant_values=(venstre, hoyre))
    # For Burgers ligning er f'(u) = u. Ta med begge de ekstra naboene.
    if dt/dx * np.max(np.abs(utvidet)) > 1 + 1e-12:
        raise ValueError("Velg et mindre tidssteg for Burgers ligning.")
    venstre_nabo, hoyre_nabo = utvidet[:-2], utvidet[2:]
    return ((venstre_nabo + hoyre_nabo)/2
            - dt/(2*dx) * (flux_burgers(hoyre_nabo) - flux_burgers(venstre_nabo)))

# Partall gir like mange punkter på hver side av spranget ved x = 0.
T = 1.6
nt = 201
xmin, xmax = -4.0, 4.0
nx = 800
t_grid = np.linspace(0.0, T, nt)
x_grid = np.linspace(xmin, xmax, nx)
dt = T / (nt - 1)
dx = (xmax - xmin) / (nx - 1)

# Initialbetingelse u(x,0)
u0 = np.exp(-(x_grid**2))

# CFL-sjekk (pedagogisk)
cfl = (dt / dx) * np.max(np.abs(u0))
print("max|u0| =", np.max(np.abs(u0)))
print("CFL ~ (dt/dx)*max|u0| =", cfl)

# Lagrer løsningen for alle tider (greit for animasjon)
u = np.zeros((t_grid.size, x_grid.size))
u[0, :] = u0

# Tidsløkken
for n_step in range(1, t_grid.size):
    u[n_step, :] = lax_friedrichs_step(
        u[n_step - 1, :], dx, dt, u0[0], u0[-1]
    )

# Diagnose: sjekk at løsningen faktisk endrer seg
print("Maks endring fra t0 til t1:", np.max(np.abs(u[1, :] - u[0, :])))

# Animasjon
fig, ax = plt.subplots(figsize=(6, 4))

# Faste aksegrenser (som i eksempelet)
ax.set_xlim(-2, 2)
ax.set_ylim(np.min(u) - 0.08, np.max(u) + 0.08)

ax.set_xlabel("x")
ax.set_ylabel("u(x,t)")
ax.set_title("En glatt bølge utvikler et sjokk", loc="left")

# Rød stiplet: startprofil
ax.plot(x_grid, u0, color="red", linestyle="--", label="u(x,0) (startprofil)")

# Blå kurve: løsningen som oppdateres
line, = ax.plot(x_grid, u[0, :], color="blue", label="u(x,t)")

ax.legend(loc="lower center")

tid = ax.set_title("", loc="right")

def animate(i):
    line.set_ydata(u[i, :])
    tid.set_text(f"t = {t_grid[i]:.3f}")
    return line, tid

ani = animation.FuncAnimation(
    fig,
    animate,
    frames=t_grid.size,
    interval=20,
    blit=False
)

# Vis animasjonen i både Jupyter og nettleseren.
if "inline" in plt.get_backend().lower():
    plt.close(fig)
    with plt.rc_context({"animation.html": "jshtml"}):
        display(ani)
else:
    plt.show()
```

Den eksakte løsningen utvikler et sprang, et **sjokk**, der karakteristikkene møtes. I de to neste fanene sammenligner vi to startprofiler med motsatt sprang. I begge tilfeller velger vi høyre verdi ved $x=0$.

**Sjokk**
$$
g(x) =
\begin{cases}
0 & x<0,\\
-1 & x\geq 0.
\end{cases}
$$

**Fortynningsbølge**
$$
g(x) =
\begin{cases}
-1 & x<0,\\
0 & x\geq 0.
\end{cases}
$$
