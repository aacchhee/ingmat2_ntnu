### Bølgen mellom to tilstander

Her er $u_L=-1$ og $u_R=0$. Vi fortsetter med disse verdiene på hver sin side av intervallet. Siden $u_L<u_R$, går karakteristikkene fra hverandre. Mellom $x=-t$ og $x=0$ fylles mellomrommet av en vifte der $u=x/t$ for $t>0$. Følg med på hvordan overgangen blir bredere.

Hvor bred bør viften være ved $t=0{,}8$? Sammenlign startprofilen `u0` med den i 4.4. Kjør vinduet og bytt deretter bare `T = 1.6` med `T = 0.8`. Se etter de to endene av viften i siste bilde. I den numeriske løsningen er overgangene gradvise, så det er vanskelig å lese av endepunktene nøyaktig.

```{pyodide-python}
#| label: pde-at-waves-rarefaction
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation

# reuse: burgers

# Bruk −1 til venstre og 0 fra og med x = 0.
u0 = np.where(x_grid < 0, -1.0, 0.0)
u_L, u_R = u0[0], u0[-1]

# Lagrer løsningen for alle tider
u = np.zeros((t_grid.size, x_grid.size))
u[0, :] = u0

# CFL-sjekk
cfl = (dt / dx) * np.max(np.abs(u0))
print("max|u0| =", np.max(np.abs(u0)))
print("CFL ~ (dt/dx)*max|u0| =", cfl)

# Tidsløkken (Lax–Friedrichs)
for n_step in range(1, t_grid.size):
    u[n_step, :] = lax_friedrichs_step(
        u[n_step - 1, :], dx, dt, u0[0], u0[-1]
    )

# Diagnose: sjekk at løsningen endrer seg
print("Maks endring fra t0 til t1:", np.max(np.abs(u[1, :] - u[0, :])))

# Animasjon
fig, ax = plt.subplots(figsize=(6, 4))

ax.set_xlim(-2, 2)
ax.set_ylim(np.min(u) - 0.08, np.max(u) + 0.08)
ax.set_xlabel("x")
ax.set_ylabel("u(x,t)")
if u_L < u_R:
    ax.set_title(f"Fortynningsbølge mellom {u_L:g} og {u_R:g}", loc="left")
else:
    ax.set_title("Sjokk", loc="left")

# Rød stiplet: startprofil
ax.plot(x_grid, u0, color="red", linestyle="--", label="u(x,0) (startprofil)")

# Blå kurve: løsning som oppdateres
line, = ax.plot(x_grid, u[0, :], color="blue", label="u(x,t)")

ax.legend(loc="center right")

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
