Hvordan vet vi at metoden virker? La oss velge et problem vi kan løse for hånd. Vi setter $\omega=0$ og bruker et kildeledd som varierer langs intervallet.

$$
u_{xx}=-\pi^2\sin(\pi x),\qquad u(0)=-1,\quad u(1)=1.
$$

Vi integrerer to ganger og får

$$
u_x=\pi\cos(\pi x)+A,\qquad u(x)=\sin(\pi x)+Ax+B.
$$

Sinusleddet er null i begge endepunktene. Dermed må $B=-1$ og $A+B=1$, så den entydige løsningen er

$$
u(x)=\sin(\pi x)+2x-1.
$$

Vi legger inn kildeleddet i hvert indre punkt og trekker fra randbidragene. Sammenlign deretter den numeriske og den analytiske løsningen i de samme punktene.

```{pyodide-python}
#| label: pde-at-poisson1d-exact-solution
import numpy as np
import matplotlib.pyplot as plt
import numpy.linalg as la

a = -1.0
b = 1.0
m = 100                        # antall indre punkter
x = np.linspace(0, 1, m + 2)   # inkluderer randpunktene
h = x[1] - x[0]

L = (1 / h**2) * (
    np.diag((m - 1) * [1], -1) +
    np.diag(m * [-2], 0) +
    np.diag((m - 1) * [1], 1)
)

# Poissonligningen u'' = f med kjente randverdier
x_in = x[1:-1]
F = -np.pi**2 * np.sin(np.pi * x_in)
F[0]  -= a / h**2
F[-1] -= b / h**2
U_num = la.solve(L, F)

U_exact = np.sin(np.pi * x_in) + 2*x_in - 1
print("Maksimal absolutt feil:", np.max(np.abs(U_num - U_exact)))

# Ta med randverdiene i plottet.
u_full = np.concatenate(([a], U_num, [b]))
x_plot = np.linspace(0, 1, 301)
plt.figure(figsize=(6, 4))
plt.plot(x, u_full, label="numerisk")
plt.plot(x_plot, np.sin(np.pi*x_plot) + 2*x_plot - 1, "--", label="analytisk")
plt.xlabel("x")
plt.ylabel("u(x)")
plt.title("Poissonligningen med et sinusformet kildeledd")
plt.legend()
plt.show()
```

**Prøv selv.** Kjør med `m = 9`, deretter `m = 19` og `m = 39`. Hver gang halverer du $h$. Del den forrige maksimalfeilen på den nye. Får du omtrent 4, slik vi ventet i [5.2](#pde-8-2)?

**Hvorfor valgte vi $\omega=0$?** For Poissonligningen bestemmer de to randverdiene integrasjonskonstantene entydig. I den mer generelle ligningen kan valget av $\omega$ spille en rolle. Hvis $\omega=\pi$ og $f=0$, oppfyller alle funksjonene

$$
u(x)=-\cos(\pi x)+A\sin(\pi x)
$$

ligningen $u_{xx}+\pi^2u=0$ og de samme randverdiene $-1$ og $1$. Randverdiene forteller oss ingenting om $A$. Da kan vi ikke velge én bestemt kurve ut fra randverdiene alene.
