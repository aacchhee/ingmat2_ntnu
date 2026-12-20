### Tid mellom prøvene

Vi tar $N$ målinger med fast avstand $T$ sekunder. En måling kalles også en **prøve**. **Samplingsfrekvensen** $f_s=1/T$, også kalt prøvingsraten, er antall prøver per sekund. Med start ved null får vi

$$
f[n]=f(nT),\quad 0\le n<N.
$$

Hvis $T=0{,}1$ s, tar vi 10 prøver per sekund. Med 16 prøver er siste tidspunkt $1{,}5$ s. Neste prøve ville kommet ved $1{,}6$ s. Når vi gjentar listen, blir perioden $NT=1{,}6$ s.

### Kan to toner gi de samme tallene?

Vi måler en cosinus med frekvens 2 Hz og en med frekvens 8 Hz, begge med ti prøver per sekund. `np.arange(rate)` gir heltallene fra 0 til `rate` minus 1. Delt på `rate` blir de prøvetidene $nT$. Se på prikkene før du følger kurvene mellom dem.

```{.pyodide-python}
#| label: fourier-fft-sampling-alias
import numpy as np
import matplotlib.pyplot as plt

rate = 10
t = np.linspace(0, 1, 1001)
prover = np.arange(rate)/rate
fig, ax = plt.subplots(figsize=(6, 3), layout="constrained")
for hz in [2, 8]:
    kurve, = ax.plot(t, np.cos(2*np.pi*hz*t), label=f"{hz} Hz")
    ax.plot(prover, np.cos(2*np.pi*hz*prover), "o", color=kurve.get_color())
ax.set(xlabel="Tid (s)", ylabel="Signal")
ax.legend(loc="lower center", bbox_to_anchor=(0.5, 1), ncols=2)
plt.show()
```

Ved $t=n/10$ er den andre vinkelen $2\pi n$ minus den første. Cosinusverdiene er like. Dette kalles **aliasing**. Prøv `rate = 20`. Hvilke prøver skiller de to tonene nå?

For et båndbegrenset signal med høyeste frekvens $f_{\max}$ unngår vi aliasing ved å velge $f_s>2f_{\max}$. Halve prøvingsraten kalles nyquistfrekvensen. Hvor godt vi kan skille to nærliggende toner i et opptak, avhenger også av hvor lenge vi måler og hvordan vi vekter prøvene i målevinduet.
