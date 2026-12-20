### Tidssteg med Eulers metode

Vi kaller romstegene $\Delta x$ og $\Delta y$ og tidssteget $\Delta t$. Ved tiden $t_j=t_0+j\Delta t$ har vi en vektor $\vec u_j$ med temperaturene i alle indre punkter. Forlengs Euler gir

$$
\vec u_{j+1} = \vec u_j + \Delta t\, (L\vec u_j - \vec F).
$$

Nå bidrar naboene i begge retninger. Hver av de to naboene i $x$-retning får vekten $\Delta t/(\Delta x)^2$, og hver av de to i $y$-retning får vekten $\Delta t/(\Delta y)^2$. Midtpunktet får resten av vekten. For at alle vektene skal være ikke-negative, må

$$
\Delta t\left(\frac{1}{(\Delta x)^2}+\frac{1}{(\Delta y)^2}\right)\leq\frac12.
$$

Dette er en tilstrekkelig betingelse for stabilitet. Når $\Delta x=\Delta y=1/21$, blir grensen $\Delta t\leq 1/1764$. Vi går fra $t=0$ til $t=0{,}5$. Med `N` tidspunkter tar vi `N - 1` steg, så $\Delta t=0{,}5/(N-1)$. Vi trenger minst 883 tidspunkter for å oppfylle betingelsen. Her bruker vi 10 000.

Med baklengs Euler får vi i stedet

$$
\begin{aligned}
\vec u_{j+1} &= \vec u_j + \Delta t\, (L\vec u_{j+1}-\vec F),\\
(I-\Delta t\,L)\vec u_{j+1}&=\vec u_j-\Delta t\,\vec F.
\end{aligned}
$$

Da må vi løse et lineært system i hvert steg. I koden under bruker vi forlengs Euler.

**Kjør dette vinduet uten å endre noe.** Hvor venter du at platen er varmest ved start? Velg deretter bare `step` i det korte vinduet under fargekartet.

I `U0[i, j]` kommer $x$ først og $y$ sist, som i kapittel 7. `imshow` tegner `U0.T` med første bilderad nederst, slik at $x$ øker mot høyre og $y$ oppover. Vi viser bare de indre punktene. I `u` lagrer vi alle de indre verdiene i én vektor per tidspunkt. Med `m = n = 20` får vi derfor 10 000 rader med 400 temperaturer i hver.

```{.pyodide-python}
#| label: pde-heat2d-euler-plate
import numpy as np
import matplotlib.pyplot as plt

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

print("dt =", t[1] - t[0])
print("Største dt etter stabilitetsbetingelsen:", 0.5 / (1/dx**2 + 1/dy**2))
print("Størrelse på u:", u.shape)

# I et bilde ligger x langs kolonnene. Derfor bruker vi U0.T.
fig, ax = plt.subplots(figsize=(6, 4), layout="constrained")
im = ax.imshow(U0.T, origin="lower", aspect="equal", extent=extent,
               cmap="viridis", vmin=0, vmax=1)
fig.colorbar(im, ax=ax, label="u(x,y,0)")
ax.set_xlabel("x")
ax.set_ylabel("y")
ax.set_title("Starttemperatur i de indre punktene")
plt.show()
```

### Temperaturen ved ett tidspunkt {#snapshot}

Kjør først Euler-metoden øverst i [denne fanen](#temperature-map). Hver rad i `u` inneholder temperaturene ved ett tidspunkt. Rad 0 er starttilstanden. Bruk `step` til å velge en rad mellom 0 og `N - 1`.

```{.pyodide-python}
#| label: pde-heat2d-temperature-snapshot
# Kjør først Euler-metoden i vinduet over.
import numpy as np
import matplotlib.pyplot as plt

step = 500
print(f"Etter {step} steg er t = {t[step]:.4f}")

# Sett temperaturene tilbake på rutenettet med x som første indeks.
Z = np.reshape(u[step], (m, n))

fig, ax = plt.subplots(subplot_kw={"projection": "3d"}, figsize=(8, 6))
ax.plot_surface(X, Y, Z, cmap="viridis", vmin=0, vmax=1)

# Samme høyde- og fargeskala ved alle tidspunkter
ax.set_xlim(x_in[0], x_in[-1])
ax.set_ylim(y_in[0], y_in[-1])
ax.set_zlim(0, 1)
ax.set_xlabel("x")
ax.set_ylabel("y")
ax.set_zlabel("u(x,y,t)")
ax.set_title(f"Temperatur i platen ved t = {t[step]:.4f}")
plt.show()
```

Prøv `step` lik 0, 500, 2000 og 9999. Hvor på platen avtar temperaturen raskest i starten? Ved senere tidspunkter nærmer temperaturen seg [likevektstilstanden fra kapittel 7](pde-07-poisson2d.qmd#solution-error).

Hvis du øker `N` og beholder samme sluttid, blir tidssteget mindre. Da viser samme `step` et tidligere tidspunkt i simuleringen.
