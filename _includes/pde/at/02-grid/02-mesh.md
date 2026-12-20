### Rader og kolonner i et rutenett

Du lurte kanskje på hvorfor vi brukte $f(x_j,y_i)$, og ikke $f(x_i,y_j)$?

Når vi skriver matriser kommer tradisjonelt radene først, dvs. tallet $A[i,j]$ er i rad $i$ og kolonne $j$.

Men når vi skal tegne grafen til en funksjon $f(x,y)$, er det vanligere å la $x$-aksen gå horisontalt og $y$-aksen vertikalt. Det mest naturlige rutenettet har derfor $x$-retning tilsvarende kolonner, og $y$ tilsvarende rader. Vi setter derfor opp

$$
F[i,j] = f(x_j, y_i)
$$

Som standard lager funksjonen meshgrid i NumPy et rutenett med $X[i,j]=x[j]$ og $Y[i,j]=y[i]$. Da gir $F=f(X,Y)$ akkurat tabellen over.

**To rader og tre kolonner.** La `x = [0, 1, 2]`, `y = [0, 10]` og $f(x,y)=x+y$. Med standardvalget blir tabellen

$$
F=\begin{pmatrix}0&1&2\\10&11&12\end{pmatrix}.
$$

Indeksene starter på 0. Går vi fra `F[1, 1]` til `F[1, 2]`, øker kolonneindeksen med én. Da går vi ett steg i $x$-retningen, fra $f(1,10)=11$ til $f(2,10)=12$. Rad 0 svarer til $y=0$, altså nederst i et vanlig koordinatsystem.

Med `indexing="ij"` velger vi i stedet $F[i,j]=f(x_i,y_j)$. Da bytter rader og kolonner plass. Vi får tre rader og to kolonner, og tallet 12 står i `F[2, 1]`. Sammenlign de to variantene i vinduet.

```{.pyodide-python}
#| label: pde-grid-meshgrid-indexing
import numpy as np
x = [0, 1, 2]
y = [0, 10]
# x langs kolonnene
X1, Y1 = np.meshgrid(x,y)
# x langs radene
X2, Y2 = np.meshgrid(x,y,indexing='ij')
print(X1 + Y1)
print(X2 + Y2)
```
