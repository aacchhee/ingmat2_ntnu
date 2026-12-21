### Et pådrag vi velger selv

`signal.lsim` beregner responsen fra verdier av et pådrag på et jevnt tidsnett som starter ved eller etter null. Mellom målepunktene bruker funksjonen som standard rette linjer. Vi tar med knekkene ved 1 og 4 sekunder i tidsnettet.

`np.interp` trekker rette linjer mellom verdiene 0, 3, 0 og 0 ved 0, 1, 4 og 7 sekunder og gir pådraget i hvert tidspunkt i `t`. I `tid, y, _` lagrer vi tidspunktene i `tid` og responsen i `y`. Understreken betyr at vi legger det tredje resultatet til side.

```{.pyodide-python}
#| label: laplace-response-lsim-pulse
import numpy as np
import matplotlib.pyplot as plt
from scipy import signal

t = np.linspace(0, 7, 701)
f = np.interp(t, [0, 1, 4, 7], [0, 3, 0, 0])
modell = signal.lti([1], [1, 3, 2])
tid, y, _ = signal.lsim(modell, U=f, T=t)
fig, ax = plt.subplots()
ax.plot(t, f, label="Pådrag")
ax.plot(tid, y, label="Respons")
ax.set(xlabel="Tid (s)", ylabel="Signal")
ax.legend()
ax.grid()
plt.show()
```

Sammenlign med [responsen på trekantpulsen](laplace-04-impulse.qmd#pulse-response). Bytt så ut linjen med `f = np.interp(...)` med `f = 20*np.sin(2*t)`. Hva ser du etter fem sekunder?

### Hva blir igjen etter lang tid?

For $f(t)=20\sin(2t)$ er $F(s)=40/(s^2+4)$. Vi beholder systemet fra forrige fane. Del opp produktet $HF$ med ett ledd per reell pol og en lineær teller over $s^2+4$.

$$
\begin{aligned}
Y(s)&=\frac{40}{(s+1)(s+2)(s^2+4)}\\
&=\frac8{s+1}-\frac5{s+2}-\frac{3s+2}{s^2+4}.
\end{aligned}
$$

Den fulle responsen er

$$
y(t)=8e^{-t}-5e^{-2t}-3\cos(2t)-\sin(2t).
$$

De to første leddene avtar. Vi kaller denne delen **transienten**. Et ledd $e^{-at}=e^{-t/\tau}$ med $a>0$ har **tidskonstant** $\tau=1/a$. Etter én tidskonstant står omtrent $37\,\%$ igjen. Her er tidskonstantene 1 og $1/2$ sekund.

Den **stasjonære responsen** er den delen som står igjen når transienten har dødd ut. Her svinger den fortsatt,

$$
y_{\mathrm{ss}}(t)=-3\cos(2t)-\sin(2t).
$$

Det er differansen $y-y_{\mathrm{ss}}$ som går mot null. Ved fem sekunder er den omtrent $0{,}054$. Hvor lenge vi bør vente, avhenger av hvor stort avvik vi godtar.
