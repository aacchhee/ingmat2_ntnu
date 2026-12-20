### Les av endringen i stigningstall

Nå kan vi beskrive spenningen fra starten av kapitlet. Fra $t=0$ til $t=1$ er stigningstallet 3. Ved $t=1$ skifter det fra 3 til $-1$, en endring på $-4$. Ved $t=4$ øker det med 1 og blir null.

![](/_includes/laplace/g/01-transform/triangle-pulse.svg){fig-alt="Pulsen går fra (0, 0) til (1, 3), ned til (4, 0) og fortsetter langs tidsaksen." width=510}

La $r(t)=t\,u(t)$ være en **rampe**, altså en rett linje som starter i null og øker med én per tidsenhet. Hver endring i stigningstall gir en ny rampe.

$$
\begin{aligned}
f(t)&=3r(t)-4r(t-1)+r(t-4),\\
F(s)&=\frac{3-4e^{-s}+e^{-4s}}{s^2}.
\end{aligned}
$$

Sjekk midtstykket selv. Når $1\leq t<4$ er bare de to første rampene i gang, og $3t-4(t-1)=4-t$. Etter $t=4$ summerer alle tre seg til null. Formelen for $F$ ser ubestemt ut ved $s=0$. Der gir integralet arealet av trekanten, $4\cdot 3/2=6$.

### Flytt sluttpunktet

Endre `slutt` fra 4 til 6 i koden. Hvor ender kurven nå? Hvilket stigningstall `m` må den fallende linjen ha for fortsatt å treffe null?

`np.maximum(x, 0)` velger det største av `x` og 0 i hvert punkt. Da er `rampekurve(t-1)` null før $t=1$.

```{.pyodide-python}
#| label: laplace-transform-triangle-pulse
import numpy as np
import matplotlib.pyplot as plt

t = np.linspace(-1, 8, 901)
slutt = 4  # Velg en verdi større enn 1
m = -1     # Stigningstallet etter toppen

def rampekurve(x):
    return np.maximum(x, 0)

f = 3*rampekurve(t) + (m-3)*rampekurve(t-1) - m*rampekurve(t-slutt)
fig, ax = plt.subplots()
ax.plot(t, f)
ax.set(xlabel="Tid (s)", ylabel="Spenning (V)")
ax.grid()
plt.show()
```

Vil du lese mer om bruken i elektriske kretser, finner du flere eksempler i *Engineering Circuit Analysis* av Irwin og Nelms, i kapitlene om laplacetransformasjon.
