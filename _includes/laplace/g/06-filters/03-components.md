### To like knekkfrekvenser

Tenk først på $H(s)=s^2/((s+a)(s+b))$ med $0<a<b$. Polene er $-a$ og $-b$. I en grov skisse bytter vi ut $|j\omega+a|=\sqrt{\omega^2+a^2}$ med den største av $\omega$ og $a$, og tilsvarende for $b$. Da endrer skissen retning ved **knekkfrekvensene** $a$ og $b$.

På en graf med logaritmisk frekvensakse og forsterkning i desibel stiger kurven først med omtrent 40 dB per tidobling av frekvensen, deretter med 20 dB og til slutt med 0 dB. Hver faktor i nevneren tar bort 20 dB per tidobling når frekvensen passerer knekken.

Vi vil ha begge knekkene ved $1000$ rad/s, altså ved $1000/(2\pi)\approx159$ Hz. Da må

$$
H(s)=\frac{s^2}{(s+1000)^2}
=\frac{s^2}{s^2+2000s+10^6}.
$$

Dette gir $\zeta=1$. Motstanden $R$ kan for eksempel være en liten høyttaler som vi vil beskytte mot dyp bass. Velg $R=4\,\Omega$. Da får vi

$$
C=\frac{1}{2000R}=125\,\mu\mathrm F,\qquad
L=\frac{1}{10^6 C}=8\,\mathrm{mH}.
$$

### Hvor langt unna er skissen?

Et ideelt høypassfilter ville stengt ute alt under en grense og sluppet gjennom alt over den. Det virkelige filteret har en jevn overgang. For $\omega>0$ er

$$
\begin{aligned}
K&=\left|\frac{(j\omega)^2}{(1000+j\omega)^2}\right|
=\frac{\omega^2}{1000^2+\omega^2},\\
K_{\mathrm{dB}}&=40\log_{10}\frac{\omega}{\sqrt{1000^2+\omega^2}}.
\end{aligned}
$$

En dyp basstone på 50 Hz har $\omega\approx314$ rad/s. Der er $K\approx0{,}09$, altså omtrent $-21$ dB. En tone på 1 kHz får $K\approx0{,}975$, eller omtrent $-0{,}2$ dB. Bassen dempes kraftig, mens lysere toner slipper nesten uendret gjennom.

Ved lave frekvenser er den rette linjen $40\log_{10}(\omega/1000)$, altså $40\log_{10}\omega-120$ når $\omega$ oppgis i rad/s. Den gir $-80$ dB ved 10 og $-40$ dB ved 100 rad/s. Ved høye frekvenser er tilnærmingen 0 dB.

Akkurat i knekken møtes de to rette linjene ved 0 dB. Den virkelige forsterkningen er $1/2$, altså omtrent $-6{,}02$ dB. Her er knekkfrekvensen derfor forskjellig fra frekvensen der forsterkningen er $1/\sqrt 2$. Denne siste verdien tilsvarer omtrent $-3{,}01$ dB og brukes ofte til å angi grensefrekvensen. Der er $K^2=1/2$, så motstanden får halvparten av effekten den ville fått med $K=1$. Setter vi $K=1/\sqrt2$ i formelen, får vi $\omega=1000\sqrt{1+\sqrt2}\approx1554$ rad/s.

I den nederste grafen ligger den prikkete linjen ved $-3$ dB. Endre `w0` til 500. Hvor krysser den beregnede kurven linjen nå?

`np.logspace(1, 5, 501)` gir 501 vinkelfrekvenser fra 10 til $10^5$ rad/s, jevnt fordelt på en logaritmisk skala. `semilogx` tegner med logaritmisk frekvensakse. Med `where="post"` holder `step` hver verdi fram til neste punkt, så det ideelle filteret hopper fra 0 til 1 ved 1000 rad/s.

```{.pyodide-python}
#| label: laplace-filters-high-pass-gain
import numpy as np
import matplotlib.pyplot as plt

w0 = 1000
w = np.logspace(1, 5, 501)
K = w**2 / (w0**2 + w**2)
skisse = np.minimum(40*np.log10(w/w0), 0)
fig, (ax_amp, ax_db) = plt.subplots(2, 1, sharex=True, layout="constrained")
ax_amp.semilogx(w, K, label="Virkelig filter")
ax_amp.step([w[0], w0, w[-1]], [0, 1, 1], where="post", label="Ideelt filter")
ax_amp.set_ylabel("Amplitude ut / inn")
ax_amp.legend()
ax_db.semilogx(w, 20*np.log10(K), label="Beregnet")
ax_db.semilogx(w, skisse, "--", label="Rette linjer")
ax_db.axhline(-3, color="gray", linestyle=":", label="-3 dB")
ax_db.set(xlabel="Vinkelfrekvens (rad/s)", ylabel="Forsterkning (dB)")
ax_db.legend()
for ax in (ax_amp, ax_db):
    ax.grid()
plt.show()
```
