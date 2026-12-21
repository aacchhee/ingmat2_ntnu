### Knekkene i trekanten

Trekanten er kontinuerlig. Den deriverte er stykkevis konstant med tre hopp. Skriv $u_d=u(t-d)$, og la signalet være null før start.

$$
\begin{aligned}
f'(t)&=3u_0-4u_1+u_4,\\
f''(t)&=3\delta(t)-4\delta(t-1)+\delta(t-4).
\end{aligned}
$$

Siden $f(0^-)=f'(0^-)=0$, får vi $s^2 F(s)=3-4e^{-s}+e^{-4s}$. Dermed har vi funnet igjen transformen fra kapittel 1 ved bare å lese av endringer i stigningstall.

### Når selve signalet hopper

For en stykkevis glatt funksjon med endelig mange hopp legger vi til én impuls for hvert hopp. Ved tiden $t_i$ er vekten $\Delta_i=f(t_i^+)-f(t_i^-)$, altså verdien rett etter minus verdien rett før.

$$
f'=f'_{\text{mellom hoppene}}+\sum_i \Delta_i\delta(t-t_i).
$$

Se på signalet

$$
f(t)=\begin{cases}
1,&0\leq t<2,\\
2t,&2\leq t<4,\\
0,&\text{ellers}.
\end{cases}
$$

Det hopper fra 0 til 1, fra 1 til 4 og fra 8 til 0. Mellom 2 og 4 er stigningstallet 2. Da får vi

$$
\begin{aligned}
f'(t)={}&2(u_2-u_4)+\delta(t)\\
&+3\delta(t-2)-8\delta(t-4).
\end{aligned}
$$

Transformer og del på $s$. Vi har $f(0^-)=0$, så resultatet blir

$$
\begin{aligned}
F(s)={}&\frac1s+\left(\frac3s+\frac{2}{s^2}\right)e^{-2s}\\
&-\left(\frac8s+\frac{2}{s^2}\right)e^{-4s}.
\end{aligned}
$$

Les av hoppene og arealene til pilene i hver sin figur. Den skrå linjen i den øverste figuren gir i tillegg det konstante bidraget 2 til den deriverte på intervallet $(2,4)$.

I den første løkken får `x` og `y` hver sin liste med koordinater. I den neste får `tid` og `pilvekt` ett tall hver. Det første paret `(0, 1)` gir en pil med vekt 1 ved tid 0. `ax_hopp.annotate` tegner en pil uten tekst fra det andre punktet `(tid, 0)` til det første `(tid, pilvekt)`, og `arrowprops` velger pilspiss og farge.

```{.pyodide-python}
#| label: laplace-impulse-jump-impulses
import numpy as np
import matplotlib.pyplot as plt

fig, (ax_signal, ax_hopp) = plt.subplots(2, 1, sharex=True, layout="constrained")
for x, y in [([-1, 0], [0, 0]), ([0, 2], [1, 1]),
             ([2, 4], [4, 8]), ([4, 5], [0, 0])]:
    ax_signal.plot(x, y, color="tab:blue")
ax_signal.scatter([0, 2, 4], [1, 4, 0], color="tab:blue", zorder=3)
ax_signal.scatter([0, 2, 4], [0, 1, 8], facecolor="white", edgecolor="tab:blue", zorder=3)
ax_signal.set_ylabel("Signal")
ax_hopp.axhline(0, color="grey")
for tid, pilvekt in [(0, 1), (2, 3), (4, -8)]:
    ax_hopp.annotate("", (tid, pilvekt), (tid, 0),
                     arrowprops=dict(arrowstyle="->", color="tab:red"))
    ax_hopp.text(tid+0.1, pilvekt, str(pilvekt))
ax_hopp.set(xlabel="Tid (s)", ylabel="Impulsvekt", ylim=(-10, 5))
plt.show()
```
