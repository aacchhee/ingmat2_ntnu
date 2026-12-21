### Én tann fra 0 til 2

Sett $f(x)=x$ på $[0,2)$ og gjenta stykket. Perioden er 2, så $\omega_1=\pi$. Gjennomsnittet er 1. For å beregne $b_n$ setter vi $k=n\pi$ og bruker delvis integrasjon.

$$
\begin{aligned}
b_n&=\int_0^2 x\sin(kx)\,dx\\
&=\left[-\frac{x\cos(kx)}k
+\frac{\sin(kx)}{k^2}\right]_0^2\\
&=-\frac2{n\pi}.
\end{aligned}
$$

For $a_n$ blir uttrykket i klammen $x\sin(kx)/k+\cos(kx)/k^2$. Det gir samme verdi i begge ender. Dermed er $a_n=0$ og

$$
f(x)\sim 1-\frac2\pi\sum_{n=1}^\infty
\frac{\sin(n\pi x)}n.
$$

### Hvor godt passer ti bølger?

Start med gjennomsnittet 1 og legg til én bølge om gangen. Ved $x=1/4$ gir de to første rundene

$$
\begin{aligned}
S_1&=1-\frac{2\sin(\pi/4)}{\pi}=1-\frac{\sqrt{2}}{\pi},\\
S_2&=S_1-\frac{2\sin(\pi/2)}{2\pi}=S_1-\frac{1}{\pi}.
\end{aligned}
$$

`np.ones_like(x)` gir oss én ener for hvert punkt i `x`. `range(1, N+1)` gir heltallene fra 1 til og med `N`. Hver runde oppdaterer `s` i alle punktene samtidig. Prøv `N = 1`, `2`, `10` og `60`. Hva skjer ved $x=2$?

```{.pyodide-python}
#| label: fourier-series-sawtooth-sum
import numpy as np
import matplotlib.pyplot as plt

N = 10
x = np.linspace(0, 4, 1201)
s = np.ones_like(x)
for n in range(1, N+1):
    s = s - 2*np.sin(n*np.pi*x)/(n*np.pi)

fig, ax = plt.subplots(figsize=(6, 3), layout="constrained")
ax.plot([0, 2], [0, 2], "--", color="0.4", label="Sagtann")
ax.plot([2, 4], [0, 2], "--", color="0.4")
ax.plot(x, s, label=f"{N} ledd etter konstanten")
ax.set(xlabel="x", ylabel="Verdi")
ax.legend(loc="lower center", bbox_to_anchor=(0.5, 1), ncols=2)
plt.show()
```

Hvert sinusledd er null ved $x=2$, uansett hvor mange vi tar med. Summen blir 1, midt mellom 2 og 0. De små områdene med oversving ved spranget blir smalere. Det største oversvinget går likevel ikke mot null. Dette kalles **Gibbs-fenomenet**.
