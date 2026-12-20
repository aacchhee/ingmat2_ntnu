### Et kort støt

Ved et pådrag $f(t)=\delta(t)$ er $F(s)=1$. Responsen blir derfor selve $h(t)$, kalt **impulsresponsen**. Vi får for $t\geq 0$

$$
\begin{aligned}
H(s)&=\frac{1}{(s+1)(s+2)}\\
&=\frac1{s+1}-\frac1{s+2},\\
h(t)&=e^{-t}-e^{-2t}.
\end{aligned}
$$

Rett før støtet er $h(0^-)=h'(0^-)=0$. Integrerer vi $h''+3h'+2h=\delta$ over et stadig kortere tidsrom rundt null, gir impulsen 1. Selve $h$ er kontinuerlig, så bare hoppet i $h'$ blir igjen på venstre side. Dermed er $h'(0^+)=1$, som også stemmer med formelen.

### En bryter som blir stående på

Ved et enhetssprang er $F(s)=1/s$. **Sprangresponsen** får vi fra delbrøkene

$$
\frac{H(s)}s=\frac{1}{2s}-\frac1{s+1}+\frac{1}{2(s+2)}.
$$

Vi kan også lese faktoren $1/s$ som integrasjon og få samme resultat direkte.

$$
\begin{aligned}
y_{\text{sprang}}(t)&=\int_0^t h(v)\,dv\\
&=\frac12-e^{-t}+\frac12e^{-2t}.
\end{aligned}
$$

Sprangresponsen nærmer seg $1/2$. Hva blir igjen av differensialligningen hvis vi setter begge de deriverte lik null og lar pådraget være 1?

### To valgfrie kontroller med SciPy

For en overføringsfunksjon $(a_1s+a_0)/(b_2s^2+b_1s+b_0)$ skriver vi `signal.lti([a1, a0], [b2, b1, b0])`. Ta med nuller for potenser som mangler mellom ledd eller på slutten av en liste. Kurvene viser de håndregnede svarene og punktene er beregnet med SciPy.

Kjør vinduet uten å endre noe. Løkken sammenligner først impulsresponsene og så sprangresponsene. `ax.plot` gir en liste med én linje, og `linje, =` henter den ut slik at punktene kan få samme farge. `[::15]` velger hvert femtende punkt, så du kan se kurven mellom punktene.

```{.pyodide-python}
#| label: laplace-response-impulse-and-step
import numpy as np
import matplotlib.pyplot as plt
from scipy import signal

modell = signal.lti([1], [1, 3, 2])
t = np.linspace(0, 7, 351)
h = np.exp(-t) - np.exp(-2*t)
sprang = 0.5 - np.exp(-t) + 0.5*np.exp(-2*t)
fig, ax = plt.subplots()
for metode, formel, navn in [(signal.impulse, h, "Impulsrespons"),
                              (signal.step, sprang, "Sprangrespons")]:
    tid, svar = metode(modell, T=t)
    linje, = ax.plot(t, formel, label=navn)
    ax.plot(tid[::15], svar[::15], "o", color=linje.get_color())
    print(navn, "største avvik:", np.max(np.abs(svar-formel)))
ax.set(xlabel="Tid (s)", ylabel="Respons")
ax.legend()
ax.grid()
plt.show()
```
