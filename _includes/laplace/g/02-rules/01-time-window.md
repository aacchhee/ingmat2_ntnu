### Slå på en måling som allerede er i gang

En måler viser $t$ ved tiden $t$. Vi tar bare med målingene fra og med 1 til rett før 4. Med [enhetsspranget](laplace-01-transform.qmd#damping-delay) $u_d(t)=u(t-d)$ blir signalet

$$
f(t)=t(u_1-u_4)
=\begin{cases}t,&1\le t<4,\\0,&\text{ellers}.\end{cases}
$$

[**Når starter klokken?**]{#two-clocks} Den første klokken har gått siden tiden 0. Den andre starter når vi begynner å måle ved tiden $d$. Vi slutter å registrere ved tiden 4 og setter signalene lik null utenfor målevinduet. Fylte sirkler viser verdiene i skiftene. Sammenlign de to klokkene ved start og ved slutt. Hvilken passer til uttrykket over når $d=1$?

{{< include /_includes/laplace/g/02-rules/clock.html >}}

Ved $t=1$ viser måleren allerede 1. Hvis vi bare forskyver en rampe, starter den på 0. Trikset er å skrive $t=(t-d)+d$ ved hvert skifte. Med $r(t)=tu(t)$ får vi

$$
\begin{aligned}
f(t)={}&r(t-1)+u_1(t)\\
       &-r(t-4)-4u_4(t),\\
F(s)={}&e^{-s}\left(\frac1{s^2}+\frac1s\right)\\
       &-e^{-4s}\left(\frac1{s^2}+\frac4s\right).
\end{aligned}
$$

Du kan kontrollere resultatet ved å integrere $t e^{-st}$ fra 1 til 4. Ved $s=0$ gir integralet $15/2$.

### Sammenlign med trekanten

Vi kan også bruke tidsvinduer på [trekantpulsen](laplace-01-transform.qmd#triangle-pulse). Vi utelater argumentet $t$ i $u_d$ for å få bedre plass.

$$
\begin{aligned}
p(t)&=3t(u_0-u_1)+(4-t)(u_1-u_4)\\
&=3t u_0-4(t-1)u_1+(t-4)u_4.
\end{aligned}
$$

Her møtes linjene uten hopp. Derfor står det bare ramper igjen når vi samler leddene.

Den stiplede kurven er målingen $t(u_1-u_4)$ fra starten av fanen. Koden tegner den fra en liste med punkter. Lag den heller med funksjonen `u`, på samme måte som `p`. Blir kurven den samme?

```{.pyodide-python}
#| label: laplace-rules-time-window
import numpy as np
import matplotlib.pyplot as plt

t = np.linspace(0, 5, 501)
def u(d):
    return np.heaviside(t-d, 1.0)

p = 3*t*(u(0)-u(1)) + (4-t)*(u(1)-u(4))
fig, ax = plt.subplots()
ax.plot(t, p, label="Trekant")
ax.plot([0, 1, 1, 4, 4, 5], [0, 0, 1, 4, 0, 0], "--", label="Måling i tidsvindu")
ax.scatter([1, 4], [1, 0], color="tab:orange", zorder=3)
ax.scatter([1, 4], [0, 4], edgecolor="tab:orange", facecolor="white", zorder=3)
ax.set(xlabel="Tid (s)", ylabel="Signal")
ax.legend()
plt.show()
```

I den stiplede kurven markerer fylte sirkler verdiene i skiftet. De loddrette strekene viser størrelsen på hoppene.
