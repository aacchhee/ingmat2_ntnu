Hvordan fordeler varmen seg i en kvadratisk plate? Vi bruker matrisen fra [kapittel 7](pde-07-poisson2d.qmd#pde-10-3) og tar ett tidssteg om gangen slik vi gjorde for [staven i kapittel 6](pde-06-heat1d.qmd#pde-9-3).

### Starttemperatur og temperatur langs kanten

Temperaturen $u(x,y,t)$ i platen oppfyller varmeligningen

$$
u_t = u_{xx} + u_{yy}, \qquad 0<x<1,\quad 0<y<1,\quad t>0.
$$

Vi starter med $u(x,y,0)=y$ i det indre av platen. Jo nærmere vi kommer den øvre kanten, desto varmere er platen ved start.

Fra vi setter i gang, holder vi tre kanter på null grader. Langs den øvre kanten varierer temperaturen som en sinuskurve. For $t>0$ har vi dermed

$$
\begin{aligned}
u(x,0,t)&=u(0,y,t)=u(1,y,t)=0,\\
u(x,1,t)&=\sin(\pi x).
\end{aligned}
$$

Startprofilen passer ikke overalt med de nye randverdiene. For eksempel går starttemperaturen mot $1/2$ når vi nærmer oss midten av venstre kant, mens selve kanten holdes på null grader. Derfor kan vi vente oss raske endringer nær kanten i starten.

Vi beregner temperaturen i de indre punktene. Som i [kapittel 7](pde-07-poisson2d.qmd#pde-10-4) gir de kjente randverdiene et bidrag til $\vec F$. Da får vi

$$
\frac{d\vec u}{dt}=L\vec u-\vec F.
$$

Her er diffusjonskoeffisienten 1, så matrisen $A$ fra kapittel 6 er nå $L$. Når temperaturen slutter å endre seg, får vi $L\vec u=\vec F$.

**Finn kantene.** Kjør hele vinduet. Finn så `f1` og `f2` i koden. Hvilken funksjon gir den buede linjen i figuren? Endre bare `return np.sin(np.pi * x)` til `return 0.5*np.sin(np.pi * x)` og sjekk hvor høy toppen blir. Toppen ligger ved $x=1/2$, mellom to av punktene våre. Hvorfor blir den største verdien i `topp` litt mindre enn $0{,}5$? Neste fane bruker den opprinnelige sinuskurven.

```{pyodide-python}
#| label: pde-at-heat2d-matrix
import numpy as np
import matplotlib.pyplot as plt

# begin: plate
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
# end

print(f"dx = {dx:.4f}, dy = {dy:.4f}")
print("Størrelse på L:", L.shape)
print("Størrelse på F:", F.shape)

fig, ax = plt.subplots(figsize=(6, 4), layout="constrained")
ax.plot(x, bunn, "--", label="Nedre kant, y = 0")
ax.plot(x, topp, label="Øvre kant, y = 1")
ax.set_xlabel("x")
ax.set_ylabel("Temperatur")
ax.set_title("Temperatur langs to av kantene")
ax.legend()
plt.show()
```
