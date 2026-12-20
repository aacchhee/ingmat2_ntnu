### Sjokkets fart og retning

Til venstre er $u_L=0$ og til høyre er $u_R=-1$. Vi fortsetter med de samme verdiene utenfor intervallet. Siden $u_L>u_R$, går karakteristikkene mot hverandre. Vi får et sjokk. Hastigheten til sjokket følger av forholdet mellom endringen i fluks og endringen i verdi (Rankine–Hugoniot-betingelsen).

$$
s=\frac{f(u_R)-f(u_L)}{u_R-u_L}=\frac{1/2-0}{-1-0}=-\frac12.
$$

Sjokket går altså mot **venstre** med fart $1/2$. Ved $t=1$ ligger det ved $x=-0{,}5$. Sammenlign den beregnede overgangen med den svarte, loddrette linjen ved $x=-t/2$ i animasjonen.

Den numeriske metoden glatter ut spranget. Dette kalles numerisk viskositet. Vi kan også studere ligningen $u_t+u u_x=\epsilon u_{xx}$ med positiv viskositet og la $\epsilon$ gå mot null. Det gir entropiløsningen, som her er et sjokk.

Hvor langt rekker sjokket ved $t=0{,}8$? Kjør først med de opprinnelige verdiene. Bytt så bare sluttiden `T = 1.6` til `T = 0.8` og sjekk plasseringen av den svarte linjen i siste bilde.

```{pyodide-python}
#| label: pde-at-waves-shock-speed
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

# Bruk 0 til venstre og −1 fra og med x = 0.
u0 = np.where(x_grid < 0, 0.0, -1.0)
u_L, u_R = u0[0], u0[-1]
# Rankine–Hugoniot-betingelsen gir hastigheten til sjokket.
s = (flux_burgers(u_R) - flux_burgers(u_L)) / (u_R - u_L)

# Lagrer løsningen for alle tider (praktisk for animasjon)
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

# Rød stiplet: startprofil
ax.plot(x_grid, u0, color="red", linestyle="--", label="u(x,0) (startprofil)")

# Blå kurve: løsning som oppdateres
line, = ax.plot(x_grid, u[0, :], color="blue", label="u(x,t)")

# Svart stiplet: sjokket ved x = s*t. En fortynningsbølge får ingen linje.
if u_L > u_R:
    ax.set_title(f"Sjokk med hastighet {s:g}", loc="left")
    position = ax.axvline(0, color="black", linestyle="--", label="x = s·t")
else:
    ax.set_title(f"Fortynningsbølge mellom {u_L:g} og {u_R:g}", loc="left")
    position = ax.axvline(0, visible=False)
ax.legend(loc="center right")
tid = ax.set_title("", loc="right")

def animate(i):
    line.set_ydata(u[i, :])
    tid.set_text(f"t = {t_grid[i]:.3f}")
    position.set_xdata([s*t_grid[i]]*2)
    return line, tid, position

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
