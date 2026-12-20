Vi kjenner verdiene langs kanten av et kvadrat. Hvordan kan vi fylle ut resten av rutenettet slik at hvert indre tall blir gjennomsnittet av de fire nærmeste naboene? Vi skal se hvordan denne oppgaven henger sammen med Poissonligningen. I [kapittel 8](pde-08-heat2d.qmd#initial-boundary) bruker vi det samme rutenettet til å studere varmeledning i en plate.

### Poissonligningen på et kvadrat

Vi ser på enhetskvadratet og ligningen

$$
\Delta u=u_{xx}+u_{yy}=f(x,y),\qquad 0<x<1,\quad 0<y<1.
$$

Velg $m$ indre punkter i $x$-retningen og $n$ i $y$-retningen. Med endepunktene får vi

$$
x_i=ih,\quad h=\frac{1}{m+1},\quad i=0,\ldots,m+1,
$$

$$
y_j=jk,\quad k=\frac{1}{n+1},\quad j=0,\ldots,n+1.
$$

Vi bruker $U_{i,j}$ som tilnærming til $u(x_i,y_j)$. **Nå kommer $x$ først.** I standardrutenettet i [2.2](pde-02-grid.qmd#grid) fulgte $x$ kolonnene. Her følger $x$ radene og $y$ kolonnene, som med `indexing="ij"` i NumPy.

I hvert indre punkt bruker vi [trepunktsformelen](pde-05-poisson1d.qmd#matrix) én gang i hver retning. Summen gir *fempunktsformelen*.

$$
\frac{U_{i-1,j}-2U_{i,j}+U_{i+1,j}}{h^2}
+\frac{U_{i,j-1}-2U_{i,j}+U_{i,j+1}}{k^2}
=f(x_i,y_j).
$$

Når $f=0$ og $h=k$, kan vi gange med $h^2$ og samle de to midtleddene. Da får vi nettopp gjennomsnittet

$$
U_{i,j}=\frac{U_{i-1,j}+U_{i+1,j}+U_{i,j-1}+U_{i,j+1}}{4}.
$$

Når $f=0$ og steglengdene er ulike, får vi et vektet gjennomsnitt. Naboene i $x$-retningen får vekt $1/h^2$ og naboene i $y$-retningen vekt $1/k^2$. Vi deler den vektede summen på summen av vektene, $2/h^2+2/k^2$.

### Fra rutenett til vektor og tilbake

Vi lagrer de $mn$ ukjente i en tabell med $m$ rader og $n$ kolonner. Første indeks angir $x$, andre indeks angir $y$. I én rad er altså $x$ fast mens $y$ varierer.

For å løse systemet $L\vec{u}=\vec{F}$ legger vi radene etter hverandre i en vektor. Vi kaller dette [vektorisering](https://en.wikipedia.org/wiki/Vectorization_%28mathematics%29). Vi bruker samme rekkefølge som `reshape` i NumPy bruker som standard.

$$
\vec{u}=(U_{1,1},U_{1,2},\ldots,U_{1,n},U_{2,1},\ldots,U_{m,n})^T.
$$

### Oppgave om omforming av en matrise

Tenk deg at du legger den andre raden rett etter den første. Hvilken indeks får tallet 5 i vektoren når vi teller fra null? Kjør koden og sjekk svaret ditt.

```{.pyodide-python}
#| label: pde-poisson2d-reshape-grid
import numpy as np
import matplotlib.pyplot as plt

# Introduksjon til 2D-arrays i NumPy
# I 2D-problemer (for eksempel PDE-er i planet),
# vil løsningen ofte lagres som en matrise.

# Eksempel på en 2D-array (matrise)
u = np.array([
    [1, 2, 3, 4],
    [5, 6, 7, 8]
])

# Radindeksen angir x, kolonneindeksen angir y.
m = u.shape[0]
n = u.shape[1]

print("Antall rader m =", m)
print("Antall kolonner n =", n)

# Reshape: matrise <-> vektor
# Ofte må vi løse lineære systemer A u = f,
# der u må være en vektor.
# Da flater vi ut matrisen til én lang vektor.

# Gjør om fra matrise til vektor (radvis)
u_vec = np.reshape(u, m * n)

print("u som vektor:")
print(u_vec)

# Og tilbake til matrise igjen
u_mat = np.reshape(u_vec, (m, n))

print("u tilbake som matrise:")
print(u_mat)

# Enkel visualisering
# Vi plotter første rad i matrisen som et 1D-plott
plt.figure(figsize=(6, 4))
plt.plot(u_mat[0, :], marker="o")
plt.xticks(range(n))
plt.xlabel("kolonneindeks")
plt.ylabel("verdi")
plt.title("Første rad i matrisen u")
plt.show()
```

Tallet 5 står på plass `u_vec[4]`. Med `reshape` kan vi sette tallene tilbake i den opprinnelige tabellen.
