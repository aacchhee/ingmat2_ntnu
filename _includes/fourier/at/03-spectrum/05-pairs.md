### En bryter i en formel

**Enhetsspranget** $u(t)$ er 0 før $t=0$ og 1 fra og med $t=0$. Dermed er $t\,u(t)$ en rampe som starter i null. Bytter vi ut $t$ i spranget med $t-d$, slår bryteren inn ved $d$. Differansen $u(t-2)-u(t-4)$ er 1 fra 2 fram til 4 og ellers 0.

La signalet starte i 1 og avta med rate $\alpha>0$. Siden $u(t)e^{-\alpha t}$ er null for negativ tid, trenger vi bare å integrere fra null.

$$
\begin{aligned}
F(\omega)&=\int_0^\infty e^{-(\alpha+j\omega)t}\,dt\\
&=\frac{1}{\alpha+j\omega}
=\frac{\alpha-j\omega}{\alpha^2+\omega^2}.
\end{aligned}
$$

Med $\alpha=1$ er realdelen $1/(1+\omega^2)$ og imaginærdelen $-\omega/(1+\omega^2)$. Størrelsen $|F(\omega)|=1/\sqrt{1+\omega^2}$ heter **amplitudespekteret**. Et spektrogram viser hvordan frekvensinnholdet endrer seg over tid ved å analysere korte utsnitt etter hverandre.

### Kort i tid, bred i frekvens

Prøv to ulike verdier av `a`. Legg merke til både høyden ved null og hvor langt ut vi må gå før høyden er halvert.

```{.pyodide-python}
#| label: fourier-spectrum-decay-transform
import numpy as np
import matplotlib.pyplot as plt

t = np.linspace(0, 5, 501)
w = np.linspace(-10, 10, 501)
fig, (tid, frekvens) = plt.subplots(2, 1, figsize=(6, 5))
for a in [1, 3]:
    F = 1/(a + 1j*w)
    tid.plot(t, np.exp(-a*t), label=f"a = {a}")
    frekvens.plot(w, abs(F))
tid.set(xlabel="Tid", ylabel="Signal")
tid.legend()
frekvens.set(xlabel="Vinkelfrekvens", ylabel="Amplitude")
fig.tight_layout()
plt.show()
```

Når $\alpha$ øker, blir arealet $1/\alpha$ mindre. Det er akkurat verdien $F(0)$. Samtidig må vi lenger ut på frekvensaksen før amplituden er halvparten av sin egen toppverdi.

### Speil den avtakende kurven

For $e^{-\alpha|t|}$ bidrar også den negative tidsaksen. Ved å bytte variabel fra $t$ til $-t$ i denne delen får vi
$$
\begin{aligned}
F(\omega)&=\frac1{\alpha-j\omega}+\frac1{\alpha+j\omega}\\
&=\frac{2\alpha}{\alpha^2+\omega^2}.
\end{aligned}
$$
De imaginære delene forsvinner. Det skjer for alle reelle, jevne, absolutt integrerbare signaler. Sinusdelen av integralet er odde.

### Fire transformpar

I tabellen er $a>0$. Den første raden er [pulsen fra fane 3.3](#pulse) med bredde $2a$. Den siste kalles en gausspuls. Den gir en ny gausskurve i frekvens.

| Signal $f(t)$ | Transform $F(\omega)$ |
|:---|:---|
| 1 for $\lvert t\rvert\le a$, ellers 0 | $\dfrac{2\sin(a\omega)}{\omega}$ |
| $u(t)e^{-at}$ | $\dfrac1{a+j\omega}$ |
| $e^{-a\lvert t\rvert}$ | $\dfrac{2a}{a^2+\omega^2}$ |
| $e^{-at^2}$ | $\sqrt{\dfrac{\pi}{a}}\,e^{-\omega^2/(4a)}$ |

For første rad bruker vi $2a$ ved null. Dobler vi høyden på pulsen fra fane 3.3, får vi $4\sin(\omega)/\omega$ med verdi 4 ved null. Med bredde $2a$ ligger det første nullpunktet ved $\omega=\pi/a$. En puls som er 1000 ganger kortere, sprer seg derfor over et 1000 ganger bredere frekvensbånd.

Prøv å finne raden og tallet $a$ før du leser hvert svar.

- $3e^{-3|t|}$ gir $18/(9+\omega^2)$.
- $4e^{-2t^2}$ gir $\sqrt{8\pi}\,e^{-\omega^2/8}$.
- $e^{-5|t|}$ gir $10/(25+\omega^2)$, mens $e^{-5t^2}$ gir $\sqrt{\pi/5}\,e^{-\omega^2/20}$.
