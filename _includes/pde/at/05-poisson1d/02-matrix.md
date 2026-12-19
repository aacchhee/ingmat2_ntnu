### Fra randverdiproblem til ligningssystem

La oss nå betrakte den ordinære differensialligningen

$$
u_{xx} + \omega^2 u = f(x), \quad u(0) = a,\;\; u(1) = b.
$$

Når $\omega=0$, får vi Poissonligningen. Vi tar med leddet $\omega^2u$ for å se hvordan det påvirker matrisen. Vi kjenner en verdi i hver ende av intervallet og vil finne verdiene i alle de indre punktene samtidig.

### En differanseformel for den andrederiverte

Sett av $m$ jevnt fordelte indre punkter mellom 0 og 1. Med endepunktene får vi $m+2$ punkter og $m+1$ mellomrom. Vi setter

$$
h=\frac{1}{m+1},\qquad x_i=ih,\qquad i=0,\ldots,m+1.
$$

I hvert indre punkt har vi én nabo på hver side. Anta at $u$ har fire kontinuerlige deriverte på intervallet. Legger vi sammen [Taylorpolynomene](felles-04-taylor.qmd#tema-4-1-3) av grad tre for $u(x_i+h)$ og $u(x_i-h)$, faller leddene med $h$ og $h^3$ bort. Hvert [restledd](felles-04-taylor.qmd#tema-4-2-3) er i absoluttverdi høyst $\max |u^{(4)}| h^4/24$. Vi trekker fra $2u(x_i)$ og deler på $h^2$. Da får vi

$$
u_{xx}(x_i)=\frac{u(x_i+h)-2u(x_i)+u(x_i-h)}{h^2}+O(h^2).
$$

Her betyr $O(h^2)$ at absoluttverdien av feilen i differanseformelen er høyst $C h^2$ for små $h$, med en konstant $C$ som er uavhengig av $h$. Vi kan bruke $C=\max |u^{(4)}|/12$. Når et ledd proporsjonalt med $h^2$ dominerer feilen, venter vi omtrent en firedel så stor feil når vi halverer $h$. I [5.4](#pde-8-5) undersøker vi om feilen i selve løsningen også følger dette mønsteret.

Vi bruker $U_i$ som tilnærming til $u(x_i)$ for $i=1,\ldots,m$. Verdiene $U_0=a$ og $U_{m+1}=b$ er kjent. Hver ligning blir da

$$
\frac{U_{i-1}-2U_i+U_{i+1}}{h^2}+\omega^2 U_i=f(x_i).
$$

La $\vec{U}=(U_1,\ldots,U_m)^T$. Vi samler koeffisientene til de ukjente i differanseformelen i en $m\times m$-matrise $L$. For $m=4$ får vi

$$
L=\frac{1}{h^2}
\begin{pmatrix}
-2 & 1 & 0 & 0\\
1 & -2 & 1 & 0\\
0 & 1 & -2 & 1\\
0 & 0 & 1 & -2
\end{pmatrix}.
$$

Rad 2 gir for eksempel $(U_1-2U_2+U_3)/h^2$. For å få med begge endepunktene må vi legge $a/h^2$ til første komponent av $L\vec{U}$ og $b/h^2$ til siste. I [5.3](#pde-8-4) flytter vi disse kjente leddene over på høyre side.

### Matrisen bygd med diagonaler

Med `np.diag` kan vi fylle ut én diagonal om gangen. Sammenlign matrisen som skrives ut med uttrykket over. Husk faktoren $1/h^2$.

```{pyodide-python}
#| label: pde-at-poisson1d-diagonals
import numpy as np
import matplotlib.pyplot as plt

# Diskretisering av andrederivert (1D Laplace-operator)
# Vi ser på intervallet [0, 1] og deler det inn i like store steg.
# Endepunktene x = 0 og x = 1 er randpunkter.
# De m indre punktene brukes som ukjente i det lineære systemet.

# begin: romgitter
m = 4                              # antall indre punkter
x = np.linspace(0, 1, m + 2)       # inkluderer randpunktene
h = x[1] - x[0]                    # steglengde i rom
# end

print("Romgitter x:")
print(x)
print("Steglengde h =", h)

# Matrise for u'' ≈ (u_{i-1} - 2u_i + u_{i+1}) / h^2
# Dette gir en tridiagonal matrise:
#   -2 på hoveddiagonalen
#    1 på overdiagonalen og underdiagonalen
# Matrisen har størrelse m x m, siden vi kun har m indre punkter.

# begin: matrise
L = (1 / h**2) * (
    np.diag((m - 1) * [1], -1) +
    np.diag(m * [-2], 0) +
    np.diag((m - 1) * [1], 1)
)
# end

print("\nDiskret Laplace-matrise L:")
print(L)

# Enkel visualisering av romgitteret
plt.figure(figsize=(6, 2.5))

# Marker indre punkter og randpunkter forskjellig
plt.plot(x[1:-1], np.zeros(m), "o", label="indre punkter")
plt.plot([x[0], x[-1]], [0, 0], "s", label="randpunkter")

plt.title("Romgitter på [0, 1]")
plt.xlabel("x")
plt.yticks([])
plt.legend()
plt.show()
```

### Matrisen bygd med løkker {#pde-8-3}

Vi kan også fylle ut matrisen med en `for`-løkke. Da ser vi hvordan hvert indre punkt er koblet til naboene sine. Med `m = 4` gir `range(m - 1)` indeksene 0, 1 og 2. Første runde setter vi $-2$ på plass `[0, 0]` og $1$ på plassene `[0, 1]` og `[1, 0]`. Hvilke tre plasser fyller vi i neste runde? I [kapittel 7](pde-07-poisson2d.qmd#pde-10-2) bruker vi løkker for å holde styr på naboer i to retninger.

```{pyodide-python}
#| label: pde-at-poisson1d-matrix-loop
# Kjør først vinduet som lager gitteret x.
import numpy as np
import matplotlib.pyplot as plt

# Bygging av Laplace-matrisen med løkke (for hånd)
# Vi bruker samme oppsett som tidligere:
#  - m indre punkter
#  - steglengde h
# Målet er å konstruere den tridiagonale matrisen
# som representerer den andrederiverte.

# Initialiserer matrisen med nuller
L_for = np.zeros((m, m))

# Løkke over radene
# For i = 0, 1, ..., m-2 fyller vi:
#   - hoveddiagonalen (i,i)
#   - overdiagonalen (i,i+1)
#   - underdiagonalen (i+1,i)
for i in range(m - 1):
    L_for[i, i]     = -2
    L_for[i, i + 1] =  1
    L_for[i + 1, i] =  1

# Siste diagonalelement (nederst til høyre)
# Dette blir ikke satt i løkka over
L_for[-1, -1] = -2

# Skalerer med 1/h^2 (kommer fra sentraldifferansen)
L_for = L_for / h**2

print("Laplace-matrise bygget med løkke:")
print(L_for)

print("Gir de to metodene samme matrise?", np.allclose(L_for, L))

plt.figure(figsize=(6, 2.5))
plt.plot(x[1:-1], np.zeros(m), "o", label="indre punkter")
plt.plot([x[0], x[-1]], [0, 0], "s", label="randpunkter")

plt.title("Romgitter på [0, 1]")
plt.xlabel("x")
plt.yticks([])
plt.legend()
plt.show()
```
