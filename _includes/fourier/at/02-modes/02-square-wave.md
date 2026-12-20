### Start med tallet 1

La $f(x)=1$ for $0<x<1$. Den jevne utvidelsen er konstant. Vi får $a_0=2$ og $a_n=0$ for $n\ge1$. Den odde utvidelsen veksler mellom $-1$ og $1$. Den har sinuskoeffisienter

$$
\begin{aligned}
b_n&=2\int_0^1\sin(n\pi x)\,dx\\
&=\frac{2(1-(-1)^n)}{n\pi}.
\end{aligned}
$$

Når $n$ er et partall, får vi null. For oddetall får vi $4/(n\pi)$. **Odde funksjon** forklarer at vi bare får sinusledd. At bare oddetall er med, skyldes i tillegg formen på akkurat denne firkantbølgen.

### Bygg opp en flat topp

I `range(1, 2*N, 2)` starter vi på 1 og går to plasser om gangen. Med `N = 3` får vi 1, 3 og 5.

```{.pyodide-python}
#| label: fourier-modes-square-wave-sum
import numpy as np
import matplotlib.pyplot as plt

N = 3
x = np.linspace(-1, 1, 801)
s = np.zeros_like(x)
for n in range(1, 2*N, 2):
    s = s + 4*np.sin(n*np.pi*x)/(n*np.pi)

fig, ax = plt.subplots(figsize=(6, 3))
ax.plot(x, s)
ax.axhline(1, color="0.5", ls="--")
ax.axhline(-1, color="0.5", ls="--")
ax.set(xlabel="x", ylabel="Sum")
plt.show()
```

Øk til 20 ledd. Hvor er det størst forskjell mellom summen og den flate delen? Akkurat ved null får begge de ensidige grensene like stor vekt. Rekken gir null der.
