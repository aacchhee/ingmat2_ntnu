[Kroneckerprodukt](#kronecker) · [Randbetingelser](#pde-10-4)

### Matrisen bygd med Kroneckerproduktet {#kronecker}

Vi kan bygge den samme matrisen ved hjelp av [Kroneckerproduktet](https://en.wikipedia.org/wiki/Kronecker_product), som vi skriver $\otimes$. I produktet $A\otimes B$ erstatter vi hvert tall $a_{ij}$ i $A$ med blokken $a_{ij}B$.

La $L_x$ og $L_y$ være matrisene for den andrederiverte i hver sin retning, med steglengdene $h$ og $k$. La $I_m$ og $I_n$ være identitetsmatrisene av størrelse $m$ og $n$. Med rekkefølgen fra [7.2](#pde-10-2) får vi

$$
L=L_x\otimes I_n+I_m\otimes L_y.
$$

Det første leddet kobler sammen verdier i samme kolonne i naborader. Det andre leddet bruker $L_y$ på hver rad for seg. Dermed får vi akkurat de samme naboene som i løkken.

**Prøv selv.** Sett `m = 2` og `n = 3` og legg til `print(L)`. Sammenlign med matrisen fra 7.2. Sett så begge tilbake til 20 for å se eksempelet med like steglengder.

```{pyodide-python}
#| label: pde-at-poisson2d-kronecker
import numpy as np
import matplotlib.pyplot as plt

# Vi kombinerer de to endimensjonale Laplace-matrisene.

# begin: operator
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
# end

print("Størrelse på L:", L.shape)

# Visualisering: strukturen til matrisen
# (Spy-plot viser hvor de ikke-null elementene ligger)
plt.figure(figsize=(6, 4))
plt.spy(L, markersize=1)
plt.title("Plassering av elementer ulik null i matrisen")
plt.xlabel("kolonneindeks")
plt.ylabel("radindeks")
plt.show()
```

Hver rad har høyst fem tall som er ulike null. En slik matrise kalles *sparsom*. Her bruker vi vanlige NumPy-matriser. På store rutenett kan vi spare mye plass ved å lagre bare de elementene som er ulike null, og hvor de står.

### Kjente verdier langs kanten {#pde-10-4}

Vi gir dirichletbetingelser på de fire sidene av kvadratet. Langs nederste og øverste kant varierer $x$, så vi bruker $f_1(x)$ og $f_2(x)$. Langs venstre og høyre kant varierer $y$, så vi bruker $f_3(y)$ og $f_4(y)$.

| Kant | Randverdi |
|:---|:---|
| Nederst | $u(x,0)=f_1(x)$ |
| Øverst | $u(x,1)=f_2(x)$ |
| Til venstre | $u(0,y)=f_3(y)$ |
| Til høyre | $u(1,y)=f_4(y)$ |

For en løsning som er kontinuerlig helt ut til randen, må de to funksjonene som møtes i et hjørne, gi samme verdi der.

La oss se på punktet $(h,k)$ nederst til venstre blant de indre punktene. Hvis $m,n\ge 2$, har dette punktet to indre naboer og to naboer på randen. Vi setter inn $U_{0,1}=f_3(k)$ og $U_{1,0}=f_1(h)$ i fempunktsformelen og flytter de kjente leddene over på høyre side.

$$
\frac{U_{2,1}}{h^2}+\frac{U_{1,2}}{k^2}
-\left(\frac{2}{h^2}+\frac{2}{k^2}\right)U_{1,1}
=f(h,k)-\frac{f_3(k)}{h^2}-\frac{f_1(h)}{k^2}.
$$

Hva om vi bare har ett indre punkt? Når $m=n=1$, ligger **alle fire** naboene på randen. Da blir ligningen

$$
-\left(\frac{2}{h^2}+\frac{2}{k^2}\right)U_{1,1}
=f(h,k)-\frac{f_3(k)+f_4(k)}{h^2}
-\frac{f_1(h)+f_2(h)}{k^2}.
$$

Når vi endrer de oppgitte randverdiene, endres bare $\vec{F}$. Bytter vi til en annen type randbetingelse, kan vi også måtte endre $L$.

### En sinuskurve langs den øvre kanten

Vi velger $f(x,y)=0$ og lar $u(x,1)=\sin(\pi x)$. På de tre andre kantene setter vi $u=0$. Fra [5.1](pde-05-poisson1d.qmd#pde-8-1) kjenner vi den eksakte løsningen

$$
u(x,y)=\frac{\sin(\pi x)\sinh(\pi y)}{\sinh(\pi)}.
$$

Hvordan får vi randbidragene på riktig plass i vektoren? For eksempel skal verdien øverst trekkes fra i den siste ligningen i hver rad av tabellen, med faktor $1/k^2$. Vi lager en vektor `Zn_r` med $-1/k^2$ på siste plass og null ellers. Med Kroneckerproduktet ganger vi denne vektoren med én randverdi om gangen og legger resultatene etter hverandre.

```{pyodide-python}
#| label: pde-at-poisson2d-edges
# Kjør først vinduet med Kroneckerproduktet i denne fanen.
import numpy as np
import matplotlib.pyplot as plt

# Vi samler bidragene fra de fire sidene i F_rand.

# begin: rand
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
# end

print("Størrelse på F_rand:", F_rand.shape)

plt.figure(figsize=(6, 4))
plt.plot(x, bunn, "--", label="u(x,0) = f1(x)")
plt.plot(x, topp, "-", label="u(x,1) = f2(x)")
plt.xlabel("x")
plt.ylabel("randverdi")
plt.title("Randbetingelser på y=0 og y=1")
plt.legend()
plt.show()
```

Nå legger vi til kildeleddet. Prøv gjerne å bytte `return 0 * x * y` med `return 1` eller `return x + 2*y` og se på fargekartet. I det siste tilfellet skal verdien øke raskere i $y$-retningen enn i $x$-retningen.

I `Z[i, j]` velger `i` en $x$-verdi og `j` en $y$-verdi. `imshow` viser kolonnene vannrett. Vi bytter derfor om rader og kolonner med `Z.T` og legger første bilderad nederst med `origin="lower"`. Da vokser $x$ mot høyre og $y$ oppover.

```{pyodide-python}
#| label: pde-at-poisson2d-source
import numpy as np
import matplotlib.pyplot as plt

# Kjør først vinduet som beregner F_rand.
# For Δu = f skal vi legge f(x,y) til høyresiden i hvert indre punkt.

# begin: kilde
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
# end

print("Størrelse på G:", G.shape)
print("Størrelse på F:", F.shape)

# Pikslene skal ha sentrum i de indre gitterpunktene.
# I et bilde går x langs kolonnene. Derfor viser vi Z transponert.
plt.figure(figsize=(5, 4))
plt.imshow(Z.T, origin="lower", aspect="equal",
           extent=[x_in[0] - dx/2, x_in[-1] + dx/2,
                   y_in[0] - dy/2, y_in[-1] + dy/2])
plt.colorbar(label="f(x,y)")
plt.xlabel("x")
plt.ylabel("y")
plt.title("Kildeledd f(x,y) på indre gitterpunkter")
plt.show()
```

Verdiene i `G`, `F_rand` og løsningsvektoren følger alle samme rekkefølge. I hver rad av tabellen går vi gjennom $y$-verdiene mens vi holder $x$ fast.
