### Behold arealet

En rektangulær puls med bredde $h$ og høyde $1/h$ har alltid areal 1. Legg midten ved $d$. Hva måler vi hvis vi ganger pulsen med en kontinuerlig funksjon $g$ og integrerer? Vi får gjennomsnittet av $g$ i et lite intervall rundt $d$.

```{.pyodide-python}
#| label: fourier-spectrum-shrinking-pulse
import numpy as np

d = np.pi
for h in [2, 1, 0.1, 0.01]:
    t = np.linspace(d-h/2, d+h/2, 1001)
    snitt = np.mean(np.cos(t))
    print("Bredde", h, "  Anslag", snitt)
print("I midten:", np.cos(d))
```

I grensen får vi $g(d)$. Denne virkningen definerer **diracimpulsen** $\delta(t-d)$,
$$
\int_{-\infty}^\infty \delta(t-d)g(t)\,dt=g(d).
$$
For $d=\pi$ og $g(t)=\cos t$ blir svaret $-1$. Impulsen er en distribusjon. Vi beskriver den gjennom hva den gjør i et integral. Pilen vi tegner, viser vekten 1. Det gir ingen mening å lese av en vanlig funksjonsverdi i toppen.

### Hva er transformen?

Sett $g(t)=e^{-j\omega t}$. Da får vi $\delta(t-d)\longleftrightarrow e^{-j\omega d}$. For $d=0$ blir transformen 1 ved alle frekvenser. [Dualitet](#inverse) gir den motsatte sammenhengen $1\longleftrightarrow 2\pi\delta(\omega)$. En konstant på 5 gir altså $10\pi\delta(\omega)$.

### En annen tolkning av integralet

En ren sinustone og et enhetssprang har uendelig integral av absoluttverdien over hele tidsaksen. Vi kan likevel regne med dem ved å tillate distribusjoner også i frekvens. Da beskriver en pil ved én frekvens en tone som varer hele tiden.

Fortegnsfunksjonen $\operatorname{sgn}(t)$ er $-1$ før null, 0 i null og 1 etter null. Bortsett fra verdien i ett punkt er den $2u(t)-1$. I betydningen distribusjoner gjelder $u'(t)=\delta(t)$. Et sprang med høyde 2 gir tilsvarende en impuls med vekt 2.

Vi forkorter $\delta_-=\delta(\omega-a)$ og $\delta_+=\delta(\omega+a)$. Legg merke til at $\delta_-$ ligger ved **positiv** frekvens når $a>0$.

| Signal | Fouriertransform |
|:---|:---|
| $\delta(t-d)$ | $e^{-j\omega d}$ |
| $1$ | $2\pi\delta(\omega)$ |
| $u(t)$ | $\pi\delta(\omega)+1/(j\omega)$ |
| $\operatorname{sgn}(t)$ | $2/(j\omega)$ |
| $e^{jat}$ | $2\pi\delta_-$ |
| $\cos(at)$ | $\pi(\delta_-+\delta_+)$ |
| $\sin(at)$ | $\dfrac{\pi}{j}(\delta_--\delta_+)$ |

De to siste radene følger av [Eulers formel](#euler). Uttrykk som $1/(j\omega)$ i denne tabellen tolkes som **hovedverdi**. I et integral utelater vi et like stort stykke på begge sider av null og lar bredden gå mot null. Vi setter aldri inn $\omega=0$ i brøken.

Som kontroll kan du gange raden for $u(t)$ med 2 og trekke fra raden for 1. Hvilke piler forsvinner?
