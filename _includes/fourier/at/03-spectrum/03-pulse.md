### Fra sum til integral

En puls har verdi 1 for $-1\le t\le1$ og 0 ellers. Gjenta den med periode $L>2$. Frekvensene i rekken ligger $\Delta\omega=2\pi/L$ fra hverandre. Når $L$ vokser, blir avstanden mindre.

Fjern faktoren $1/L$ fra koeffisientintegralet og la $\omega$ variere fritt. Da får vi **fouriertransformen** av den enkelte pulsen. Generelt bruker vi

$$
F(\omega)=\int_{-\infty}^{\infty} f(t)e^{-j\omega t}\,dt.
$$

Vi skriver også $F=\mathcal F\{f\}$. Velg én $\omega$ og integrer med hensyn på tiden. Gjenta for neste $\omega$. Til sammen har vi gjort om en funksjon av tid til en funksjon av vinkelfrekvens. Absolutt integrerbarhet, $\int_{-\infty}^\infty |f(t)|\,dt<\infty$, er tilstrekkelig for at integralet skal finnes.

For pulsen og $\omega\ne0$ får vi
$$
F(\omega)=\int_{-1}^1 e^{-j\omega t}\,dt
=\frac{2\sin\omega}{\omega}.
$$
Ved $\omega=0$ gir integralet arealet 2. Vi bruker denne verdien i stedet for å dele på null.

### Sett punkter på den sammenhengende kurven

For den gjentatte pulsen er $Lc_n=F(n\Delta\omega)$. Vi ganger med $L$ for å sammenligne høydene. Prøv `L = 4`, `8` og `20`. `np.arange(-40, 41)` gir heltallene fra $-40$ til $40$. Sluttverdien 41 er ikke med. NumPy bruker `np.sinc(x)` for $\sin(\pi x)/(\pi x)$ med verdi 1 i null.

```{.pyodide-python}
#| label: fourier-spectrum-pulse-train
import numpy as np
import matplotlib.pyplot as plt

L = 8
w = np.linspace(-10, 10, 801)
n = np.arange(-40, 41)
wn = 2*np.pi*n/L
c = 2*np.sinc(wn/np.pi)/L

fig, ax = plt.subplots(figsize=(6, 3))
ax.plot(w, 2*np.sinc(w/np.pi), label="Én puls")
ax.plot(wn, L*c, "o", ms=4, label="Gjentatt puls, skalert")
ax.set(xlim=(-10, 10), xlabel="Vinkelfrekvens", ylabel="Verdi")
ax.legend()
plt.show()
```

Hvert ledd i rekken har nå vekten $F(n\Delta\omega)\Delta\omega/(2\pi)$. Dette ser ut som bidragene i en integralsum. Det forklarer faktoren i neste fane.

For en puls som bare kommer én gang, er altså bidragene fordelt langs hele kurven, ikke samlet i punktene $n\Delta\omega$. Regner vi ut energien fra $|F(\omega)|^2$, ligger omtrent 90 % av den mellom de første nullpunktene $\omega=\pm\pi$ rad/s. Det svarer til frekvenser under 0,5 Hz.
