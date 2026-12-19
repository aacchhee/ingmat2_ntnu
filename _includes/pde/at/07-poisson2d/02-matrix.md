### Nabopunkter og matriserader

I [én dimensjon](pde-05-poisson1d.qmd#pde-8-2) fant vi naboene på plassen rett før og rett etter hvert punkt. Hvor ligger de fire naboene når vi har lagt hele rutenettet i én vektor?

I matematikken starter de indre indeksene på 1. Verdien $U_{i,j}$ ligger derfor i `U[i-1, j-1]` i en NumPy-tabell med bare de indre punktene. Før denne verdien ligger $i-1$ hele rader med $n$ tall i hver, og deretter $j-1$ tall i samme rad. Indeksen i Python-vektoren blir

$$
p=(i-1)n+(j-1).
$$

I koden under bruker vi `i` og `j` som **indekser fra null**. Da er `p = i*n + j`, og punktet har koordinatene `x[i+1]` og `y[j+1]` siden `x` og `y` også inneholder endepunktene.

Med to rader og tre kolonner er indeksene `[0, 1, 2]` i første rad og `[3, 4, 5]` i andre. Siden $4=1\cdot3+1$, gir heltallsdivisjonen `4 // 3` rad 1 og resten `4 % 3` kolonne 1. Fra punkt 4 går vi én rad tilbake til punkt 1 for å gå mot venstre i $x$-retningen. Ett steg opp i $y$-retningen går til neste kolonne, punkt 5.

| Retning | Indeks i vektoren | Koeffisient i $L$ |
|:---|:---|:---|
| Venstre og høyre ($x$) | $p-n$ og $p+n$ | $1/h^2$ |
| Ned og opp ($y$) | $p-1$ og $p+1$ | $1/k^2$ |
| Selve punktet | $p$ | $-2/h^2-2/k^2$ |

Vi tar bare med en nabo i $L$ hvis den er et indre punkt. Når `j == n - 1`, vil `p + 1` enten starte på neste rad eller gå utenfor vektoren. Naboen over oss ligger da på randen, og den kjente verdien der gir et bidrag til høyre side. Vi regner ut bidraget i [7.3](#pde-10-4).

I figuren under har vi to indre $x$-verdier og tre indre $y$-verdier. Finn naboene til punkt 1 i figuren og sammenlign med `L_for[1]`. Steglengdene $h$ og $k$ heter `dx` og `dy` i koden.

```{pyodide-python}
#| label: pde-at-poisson2d-matrix-loop
import numpy as np
import matplotlib.pyplot as plt

# 2D-gitter på [0,1]x[0,1] og 2D-Laplace-operator (for hånd)
# Vi har m indre punkter i x-retning og n indre punkter i y-retning.
# Totalt blir det m*n ukjente, og Laplace-operatoren blir en (m*n)x(m*n)-matrise.

# Antall indre punkter i hver retning
m = 2
n = 3

x = np.linspace(0, 1, m + 2)
y = np.linspace(0, 1, n + 2)
dx = x[1] - x[0]
dy = y[1] - y[0]
print("dx =", dx, "dy =", dy)

N = m * n
L_for = np.zeros((N, N))

for p in range(N):
    # Inversen til p = i*n + j
    i = p // n     # rad i tabellen, x-retning
    j = p % n      # kolonne i tabellen, y-retning

    # Ett steg i x går til samme kolonne i en annen rad.
    if i > 0:
        L_for[p, p - n] = 1 / dx**2
    if i < m - 1:
        L_for[p, p + n] = 1 / dx**2

    # Ett steg i y går til nabokolonnen i samme rad.
    if j > 0:
        L_for[p, p - 1] = 1 / dy**2
    if j < n - 1:
        L_for[p, p + 1] = 1 / dy**2

    L_for[p, p] = -2 / dx**2 - 2 / dy**2

print("2D-Laplace-matrise (for hånd):")
print(L_for)

# Vi skriver vektorindeksen ved hvert indre punkt.
X, Y = np.meshgrid(x, y, indexing="ij")
plt.figure(figsize=(5, 5))
plt.plot(X, Y, "k.", markersize=6)
for i in range(m):
    for j in range(n):
        plt.text(x[i+1], y[j+1] + 0.025, str(i*n + j), ha="center")
plt.title("Vektorindeks for de indre punktene")
plt.xlabel("x")
plt.ylabel("y")
plt.axis("equal")
plt.show()
```
