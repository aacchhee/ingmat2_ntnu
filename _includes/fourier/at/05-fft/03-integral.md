### Hvilken frekvens hører til hvilket tall?

La signalet være null før start og lik $e^{-2t}$ fra tiden null. Vi kjenner den kontinuerlige transformen $F(\omega)=1/(2+j\omega)$. Ved å dele integralet i intervaller med bredde $T$ får vi et anslag. Bruker vi venstre endepunkt i hvert intervall og stopper etter $N$ prøver, får vi

$$
\begin{aligned}
\omega_k&=\frac{2\pi k}{NT},\\
F(\omega_k)&\approx T\sum_{n=0}^{N-1} f[n]e^{-j\omega_k nT}\\
&=T\,F[k].
\end{aligned}
$$

Runde parenteser viser det kontinuerlige svaret. Klammer viser et element i listen. Faktoren $T$ er nødvendig fordi vi tilnærmer et integral. DFT-en av selve målelisten er en eksakt endelig sum.

Del avstanden mellom to naboverdier av $\omega_k$ på $2\pi$. Da får vi frekvensavstanden $\Delta f=1/(NT)$ i hertz. Måletiden $NT$ er altså avgjørende. Ett sekund gir 1 Hz mellom punktene, to sekunder gir $0{,}5$ Hz.

### Seksten prøver

```{pyodide-python}
#| label: fourier-fft-transform-estimate
import numpy as np
import matplotlib.pyplot as plt

N = 16
T = 0.1
t = T*np.arange(N)
f = np.exp(-2*t)
F = np.fft.fft(f)
w = 2*np.pi*np.fft.fftfreq(N, d=T)
anslag = T*F
for k in range(3):
    print(k, "Anslag", np.round(anslag[k], 4), "Eksakt", np.round(1/(2+1j*w[k]), 4))

akse = np.linspace(-np.pi/T, np.pi/T, 601)
fig, ax = plt.subplots(figsize=(6, 3))
ax.plot(akse, abs(1/(2+1j*akse)), label="Integral")
ax.plot(w, abs(anslag), "o", label="Fra målingene")
ax.set(xlabel="Vinkelfrekvens (rad/s)", ylabel="Amplitude")
ax.legend()
plt.show()
```

Ved null gir summen omtrent $0{,}5292$ mot eksakt $0{,}5$. Vi har både erstattet integraler med rektangler og utelatt halen etter måletiden. Den største feilen kommer av spranget fra 0 til 1 ved $t=0$. Summen bruker $f[0]=1$ der, ikke middelverdien $1/2$ som [en fourierrekke gir ved et sprang](fourier-01-series.qmd#grense). Det gir et tillegg på omtrent $T/2=0{,}05$ ved alle frekvenser. Halen trekker omtrent $0{,}02$ fra ved null, så de to feilene opphever hverandre delvis. Ytterst i figuren er $|F(\omega)|$ liten, og punktene ligger godt over kurven. Anslaget $T\,F[k]$ er derfor bare godt når $|\omega_k|$ er mye mindre enn $\pi/T$.

Prøv `N = 32` med samme $T$. Nå er halen nesten borte, og anslaget ved null blir dårligere, omtrent $0{,}5507$. Prøv så `N = 64` og `T = 0.05`. I siste forsøk beholder vi lengden på målevinduet fra det andre forsøket og halverer avstanden mellom prøvene. Da blir tillegget halvparten så stort. Sett til slutt `f[0] = 0.5` på en ny linje etter `f = np.exp(-2*t)`. Nå er feilen ved null mindre enn $0{,}001$.

`fftfreq` gir frekvenser i Hz. Vi ganger med $2\pi$ for å få radianer per sekund. De siste plassene i listen tolkes som negative frekvenser. For $N=16$ svarer for eksempel $k=15$ til $k=-1$ fordi de to vektene er like ved alle prøvetidene. Derfor tegner vi punkter på begge sider av null.
