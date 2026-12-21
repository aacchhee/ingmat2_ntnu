### Kjente verdier ved endepunktene

Vi skal løse

$$
u_{xx}+\omega^2u=f(x),\qquad u(0)=a,\quad u(1)=b.
$$

La oss begynne med $m\ge 2$ indre punkter. I det første punktet har vi

$$
\frac{a-2U_1+U_2}{h^2}+\omega^2U_1=f(x_1).
$$

Vi kjenner $a$. Flytter vi $a/h^2$ over på høyre side, får vi

$$
\frac{-2U_1+U_2}{h^2}+\omega^2U_1=f(x_1)-\frac{a}{h^2}.
$$

I det siste punktet gjør vi det samme med $b/h^2$ og får

$$
\frac{U_{m-1}-2U_m}{h^2}+\omega^2U_m=f(x_m)-\frac{b}{h^2}.
$$

Dermed blir systemet

$$
(L+\omega^2 I_m)\vec{U}=\vec{F},\qquad
\vec{F}=
\begin{pmatrix}
f(x_1)\\ \vdots\\ f(x_m)
\end{pmatrix}
-\frac{a}{h^2}\vec{e}_1-\frac{b}{h^2}\vec{e}_m.
$$

Her er $I_m$ identitetsmatrisen og $\vec e_i$ kolonne $i$ i denne matrisen. Leddet $\omega^2 I_m$ legger $\omega^2$ til hvert tall på hoveddiagonalen i $L$. Hvis vi bare har ett indre punkt, går begge randbidragene inn i den samme ligningen.

Prøv først $\omega=1$ og $f(x)=0$. Sett så `omega = 0`. Kjenner du igjen den rette linjen fra [5.1](#boundary-values)?

```{.pyodide-python}
#| label: pde-poisson1d-fixed-boundaries
import numpy as np
import matplotlib.pyplot as plt
import numpy.linalg as la

m = 4                              # antall indre punkter
x = np.linspace(0, 1, m + 2)       # inkluderer randpunktene
h = x[1] - x[0]                    # steglengde i rom
L = (1 / h**2) * (
    np.diag((m - 1) * [1], -1) +
    np.diag(m * [-2], 0) +
    np.diag((m - 1) * [1], 1)
)

# Stasjonært randverdiproblem
#   u''(x) + ω^2 u(x) = f(x),    x ∈ (0,1)
#   u(0) = a,   u(1) = b
# Diskretisert med sentrale differanser.

omega = 1.0        # parameter i ligningen
a = -1.0           # randverdi u(0)
b =  1.0           # randverdi u(1)

# L gir bidraget fra de indre punktene til u''.
A = L + omega**2 * np.eye(m)

# Vi starter med f(x) = 0. Prøv også kildeleddet fra neste fane
# ved å bytte ut linjen under med F = -np.pi**2 * np.sin(np.pi * x[1:-1]).
F = np.zeros(m)

# Bidrag fra randbetingelser
# Når vi bruker sentrale differanser, vil u_0 og u_{m+1}
# (randpunktene) dukke opp i ligningene for de indre punktene.
# Disse flyttes over til høyresiden.
F[0]  -= a / h**2    # bidrag fra u(0) = a
F[-1] -= b / h**2    # bidrag fra u(1) = b

# Løs det lineære systemet
U = la.solve(A, F)

print("Løsning i de indre punktene:")
print(U)

# Visualisering av løsningen
# Vi setter sammen full løsning, inkludert randpunktene
u_full = np.zeros(m + 2)
u_full[0] = a
u_full[-1] = b
u_full[1:-1] = U

plt.figure(figsize=(6, 4))
plt.plot(x, u_full, "o-", label="Numerisk løsning")
plt.xlabel("x")
plt.ylabel("u(x)")
plt.title(f"Numerisk løsning med faste randverdier, ω = {omega:g}")
plt.legend()
plt.show()
```
