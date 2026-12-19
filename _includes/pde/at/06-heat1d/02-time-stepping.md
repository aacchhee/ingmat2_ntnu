### Fra Poissonligningen til varmeligningen

Vi går tilbake til en stav med lengde 1. I [kapittel 5](pde-05-poisson1d.qmd#pde-8-4) erstattet vi den andrederiverte med en differanse. Nå bruker vi den samme differansen ved hvert tidspunkt.

Vi deler staven inn i $m+1$ like lange stykker med lengde $h=1/(m+1)$. La $u_i(t)$ være tilnærmingen til $u(x_i,t)$ i punktet $x_i=ih$. Varmeligningen $u_t=c^2u_{xx}-f(x)$ gir da

$$
u_i'(t)=c^2\frac{u_{i-1}(t)-2u_i(t)+u_{i+1}(t)}{h^2}-f(x_i),
\qquad i=1,\ldots,m.
$$

### Matrisen ved faste randtemperaturer

Vi holder endene på faste temperaturer $u(0,t)=a$ og $u(1,t)=b$. Da er det bare temperaturene i de $m$ indre punktene som er ukjente. Vi samler dem i vektoren $\vec u(t)$.

La $L$ være matrisen fra kapittel 5 med $-2/h^2$ på diagonalen og $1/h^2$ på hver av nabodiagonalene. Setter vi $A=c^2L$, får vi systemet

$$
\frac{d\vec u}{dt}=A\vec u(t)-\vec F,\qquad
\vec u(0)=\vec g,\qquad g_i=g(x_i).
$$

Hvordan får vi med endepunktene? I den første ligningen bidrar venstre ende med $+c^2a/h^2$. Siden vi trekker fra $\vec F$, må vi trekke dette bidraget fra $F_1$ også.

Vi starter med $F_i=f(x_i)$ for alle indre punkter. For $m\geq 2$ blir første og siste komponent etter justeringen

$$
F_1=f(x_1)-\frac{c^2a}{h^2},\qquad
F_m=f(x_m)-\frac{c^2b}{h^2}.
$$

Har vi bare ett indre punkt, trekker vi begge bidragene fra samme komponent. I likevekt står vi igjen med det lineære systemet $A\vec u=\vec F$.

```{pyodide-python}
#| label: pde-at-heat1d-matrix
import numpy as np
import matplotlib.pyplot as plt

# begin: stav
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
# end

print("Størrelse på A:", A.shape)
print("F =", F)

fig, ax = plt.subplots(figsize=(6, 2.5), layout="constrained")
ax.plot(x[1:-1], np.zeros(m), "o", label="indre punkter")
ax.plot([x[0], x[-1]], [0, 0], "s", label="randpunkter")
ax.set_title("Romgitter på [0, 1]")
ax.set_xlabel("x")
ax.set_yticks([])
ax.legend()
plt.show()
```

Prøv å sette `a = 1.0` og `b = 2.0`. Hvilke to tall i `F` endrer seg? Forklar fortegnene.
