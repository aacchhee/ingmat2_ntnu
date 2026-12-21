[Numerisk løsning](#numerical-analytic) · [Feilflate](#pointwise-error)

### Numerisk og analytisk løsning {#numerical-analytic}

Første kodevindu i denne fanen har en egen kopi av oppsettet fra [7.3](#matrix). Det starter med null kildeledd og en sinuskurve langs øvre kant, også hvis du har endret noe i den andre fanen. Endrer du problemet her, må du også tilpasse den analytiske løsningen før du tolker feilen.

Vi løser $L\vec{u}=\vec{F}$ og bruker `reshape` for å få tilbake tabellen med de indre verdiene. Med `indexing="ij"` ligger verdien `U[i,j]` i punktet `(x_in[i], y_in[j])`. Se også [2.2 Rutenett](pde-02-grid.qmd#grid).

**Første gjennomgang.** På hvilken kant venter du de største verdiene? Kjør først de tre vinduene for løsning og feil uendret. Du kan hoppe over oppsettet når du leser koden. Finn `u = la.solve(L, F)` og følg løsningen fram til `ax.plot_surface`. I neste forsøk skal du bare endre `m` og `n` øverst i første vindu.

```{.pyodide-python}
#| label: pde-poisson2d-numerical-solution
import numpy as np
import matplotlib.pyplot as plt
import numpy.linalg as la

# Antall INDRE punkter i x- og y-retning
m = 20
n = 20

# Gitter (inkl. randpunkter)
x = np.linspace(0, 1, m + 2)
y = np.linspace(0, 1, n + 2)

dx = x[1] - x[0]
dy = y[1] - y[0]

print(f"dx = {dx:.4f}, dy = {dy:.4f}")

# Matrisene for de indre punktene er tridiagonale som i kapittel 5.

Lx = (1 / dx**2) * (
    np.diag((m - 1) * [1], -1) +
    np.diag(m * [-2], 0) +
    np.diag((m - 1) * [1], 1)
)
Ix = np.eye(m)

Ly = (1 / dy**2) * (
    np.diag((n - 1) * [1], -1) +
    np.diag(n * [-2], 0) +
    np.diag((n - 1) * [1], 1)
)
Iy = np.eye(n)

# 2D Laplace-operator (på formen (m*n)×(m*n))
L = np.kron(Lx, Iy) + np.kron(Ix, Ly)
# Plasser bidragene ved første og siste indre punkt i hver retning.
Zm_l = np.zeros(m)     # x = 0
Zm_l[0] = -1 / dx**2
Zm_r = np.zeros(m)     # x = 1
Zm_r[-1] = -1 / dx**2

Zn_l = np.zeros(n)     # y = 0
Zn_l[0] = -1 / dy**2
Zn_r = np.zeros(n)     # y = 1
Zn_r[-1] = -1 / dy**2

# Dirichlet-randbetingelser (velg gjerne andre funksjoner)
def f1(x):
    """u(x,0) (bunnrand)"""
    return 0 * x

def f2(x):
    """u(x,1) (topprand)"""
    return np.sin(np.pi * x)

def f3(y):
    """u(0,y) (venstre rand)"""
    return 0 * y

def f4(y):
    """u(1,y) (høyre rand)"""
    return 0 * y

# En konstant randverdi skal også gi én verdi per punkt på kanten.
bunn = np.broadcast_to(f1(x), x.shape)
topp = np.broadcast_to(f2(x), x.shape)
venstre = np.broadcast_to(f3(y), y.shape)
hoyre = np.broadcast_to(f4(y), y.shape)

# Bare punktene mellom hjørnene er naboer til indre punkter.
F_rand = (
    np.kron(bunn[1:-1], Zn_l) +
    np.kron(topp[1:-1], Zn_r) +
    np.kron(Zm_l, venstre[1:-1]) +
    np.kron(Zm_r, hoyre[1:-1])
)
x_in = x[1:-1]   # m punkter
y_in = y[1:-1]   # n punkter

# Lager rutenett av indre punkter
# indexing="ij" betyr:
#   X[i,j] = x_in[i]  og  Y[i,j] = y_in[j]
# (dette passer med indeksering u(i,j) der i går i x-retning og j i y-retning)
X, Y = np.meshgrid(x_in, y_in, indexing="ij")

# Kildeledd f(x,y)
# Her bruker vi f=0 som standard (bytt gjerne til noe annet)
def f_source(x, y):
    """Kildeledd f(x,y) i Δu = f."""
    return 0 * x * y

# Også et konstant kildeledd gir en tabell med m rader og n kolonner.
Z = np.broadcast_to(f_source(X, Y), X.shape)

# Vektoriser (må samsvare med samme rekkefølge som vi bruker ellers)
G = np.reshape(Z, m * n)

# Legg volumleddet til høyresiden (som allerede inneholder randbidrag)
F = F_rand + G

# Løs systemet for de indre punktene.
u = la.solve(L, F)
U = np.reshape(u, (m, n))

# Første indeks følger x, andre indeks følger y.
# Ta med de kjente randverdiene når vi tegner flaten.
X_full, Y_full = np.meshgrid(x, y, indexing="ij")
U_full = np.zeros((m + 2, n + 2))
U_full[1:-1, 1:-1] = U
U_full[:, 0] = bunn
U_full[:, -1] = topp
U_full[0, :] = venstre
U_full[-1, :] = hoyre

# Felles høyde- og fargeskala for begge løsningene.
z_min = min(0, U_full.min())
z_max = max(1, U_full.max())

fig, ax = plt.subplots(subplot_kw={"projection": "3d"}, figsize=(10, 8))
ax.plot_surface(X_full, Y_full, U_full, cmap="viridis", vmin=z_min, vmax=z_max)
ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
ax.set_zlim(z_min, z_max)

ax.set_xlabel("x")
ax.set_ylabel("y")
ax.set_zlabel("u(x,y)")
ax.set_title("Numerisk løsning av Poissonligningen")

plt.show()
```

Nå tegner vi den eksakte løsningen på det samme rutenettet. Ser du noen forskjell mellom flatene?

```{.pyodide-python}
#| label: pde-poisson2d-exact-solution
# Bruk rutenettet fra den numeriske løsningen.
import numpy as np
import matplotlib.pyplot as plt

# Δu = 0 med sin(πx) på øvre kant og null langs de andre kantene.
def u_exact(x, y):
    return np.sin(np.pi * x) * np.sinh(np.pi * y) / np.sinh(np.pi)

Z_exact = u_exact(X_full, Y_full)

fig, ax = plt.subplots(subplot_kw={"projection": "3d"}, figsize=(10, 8))
ax.plot_surface(X_full, Y_full, Z_exact, cmap="viridis", vmin=z_min, vmax=z_max)
ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
ax.set_zlim(z_min, z_max)

ax.set_xlabel("x")
ax.set_ylabel("y")
ax.set_zlabel("u(x,y)")
ax.set_title("Analytisk løsning av Laplace-ligningen")

plt.show()
```

### Feilen i hvert punkt {#pointwise-error}

I stedet for å lete etter små forskjeller med øyet kan vi beregne den absolutte feilen i hvert indre punkt.

$$
E_{i,j}=\left|U_{i,j}-u(x_i,y_j)\right|.
$$

Randverdiene er gitt, så vi setter feilen der til null. Hvor på kvadratet er feilen størst?

```{.pyodide-python}
#| label: pde-poisson2d-error-surface
import numpy as np
import matplotlib.pyplot as plt

# Kjør først vinduene for numerisk og analytisk løsning.
U_exact = Z_exact[1:-1, 1:-1]
E = np.abs(U - U_exact)
print("Maksimal absolutt feil:", np.max(E))

# Vis også randen, der vi kjenner verdiene.
E_full = np.zeros_like(U_full)
E_full[1:-1, 1:-1] = E

fig, ax = plt.subplots(subplot_kw={"projection": "3d"}, figsize=(10, 8))
ax.plot_surface(X_full, Y_full, E_full, cmap="inferno")
ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
if np.max(E) > 0:
    ax.set_zlim(0, np.max(E))

ax.set_xlabel("x")
ax.set_ylabel("y")
ax.set_zlabel("Absolutt feil", labelpad=15)
ax.set_title("Absolutt feil i den numeriske løsningen")

plt.show()
```

Med $m=n=20$ er den største absolutte feilen omtrent $0{,}00064$. Prøv $m=n=9$ i det første kodevinduet i denne fanen og kjør vinduene på nytt. Hvordan påvirker et grovere rutenett feilen?

Figuren under viser veien fra Poissonligningen med randverdier til en beregnet løsning.

```{.pyodide-python}
#| label: pde-poisson2d-workflow-diagram
import matplotlib.pyplot as plt

# Vertikal oppsummeringsfigur: numerisk arbeidsflyt i 2D

fig, ax = plt.subplots(figsize=(6, 8))
ax.axis("off")

# Tekstbokser: (x, y, tekst)
boxes = [
    (0.5, 0.85, "Poissonligningen\nΔu = f i Ω\nu = g på randen"),
    (0.5, 0.65, "Diskretisering\n(gitter + differanser)"),
    (0.5, 0.45, "Lineært system\nL u = F"),
    (0.5, 0.25, "Numerisk løsning\n" r"$U_{i,j} \approx u(x_i,y_j)$"),
    (0.5, 0.08, "Visualisering\n(2D / 3D / feilflate)")
]

# Tegn bokser
for x0, y0, text in boxes:
    ax.text(
        x0, y0, text,
        ha="center", va="center",
        bbox=dict(boxstyle="round,pad=0.5", fc="lightgray", ec="black"),
        fontsize=11
    )

# Tegn piler mellom boksene
arrowprops = dict(arrowstyle="->", lw=2)

for i in range(len(boxes) - 1):
    ax.annotate(
        "",
        xy=(boxes[i+1][0], boxes[i+1][1] + 0.06),
        xytext=(boxes[i][0], boxes[i][1] - 0.06),
        arrowprops=arrowprops
    )

ax.set_title(
    "Fra Poissonligningen til en numerisk løsning",
    fontsize=13
)

plt.show()
```
