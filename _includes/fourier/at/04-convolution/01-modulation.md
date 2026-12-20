### Ett ledd om gangen

La $f(t)$ og $g(t)$ ha transformene $F(\omega)$ og $G(\omega)$. Integralene kan deles opp, og konstante faktorer kan flyttes ut. Denne egenskapen kalles **linearitet**.

$$
\mathcal F\{af+bg\}=aF+bG.
$$

Bruk [tabellen](fourier-03-spectrum.qmd#impulse-step). Konstanten 4 gir $8\pi\delta(\omega)$. For $5+3\operatorname{sgn}(t)$ får vi $10\pi\delta(\omega)+6/(j\omega)$.

### En puls over en tone

Et signal er $3+\cos(2t)$ mellom $-1$ og 1 og $\cos(2t)$ ellers. Det er en tone som varer hele tiden, pluss en rektangulær puls med høyde 3. Kall pulsen med høyde 1 på dette intervallet $p(t)$ og skriv $P(\omega)=2\sin(\omega)/\omega$, med $P(0)=2$. Da er transformen

$$
\begin{aligned}
F(\omega)&=3P(\omega)\\
&\quad+\pi[\delta(\omega-2)+\delta(\omega+2)].
\end{aligned}
$$

Pulsen fordeler bidraget sitt over mange frekvenser. Tonen bidrar bare ved to.

### En ekstra rotasjon

Gang signalet med $e^{jat}$. Inne i transformintegralet kan vi samle de to eksponentialfaktorene,
$$
e^{jat}e^{-j\omega t}=e^{-j(\omega-a)t}.
$$
Dermed får vi **første skiftteorem**
$$
e^{jat} f(t)\longleftrightarrow F(\omega-a).
$$

Hvis $a>0$, flyttes spekteret mot høyre. En topp som lå ved null, finnes nå ved $\omega=a$. Dermed gir $e^{2jt}$ en pil med vekt $2\pi$ ved 2. Signalet $4e^{-3jt}$ gir $8\pi\delta(\omega+3)$. Ganger vi den korte pulsen $p(t)$ med $e^{-3jt}$, får vi i stedet den forskjøvne kurven $P(\omega+3)$.

### Legg signalet på en bærebølge

I en sender kan vi gange signalet med en cosinus. Dette kalles **modulasjon**. Eulers formel deler cosinus i to rotasjoner med hver sin retning. For $g(t)=f(t)\cos(at)$ får vi to kopier av spekteret,
$$
G(\omega)=
\frac{F(\omega-a)+F(\omega+a)}2.
$$

Her er $f(t)=e^{-|t|}$. Prøv å redusere `a` fra 6 til 2. Hva skjer med avstanden mellom de to kopiene?

```{.pyodide-python}
#| label: fourier-convolution-carrier-modulation
import numpy as np
import matplotlib.pyplot as plt

a = 6
w = np.linspace(-12, 12, 1201)

def F(w):
    return 2/(1+w**2)

flyttet = (F(w-a) + F(w+a))/2
fig, ax = plt.subplots(figsize=(6, 3))
ax.plot(w, F(w), "--", label="Før")
ax.plot(w, flyttet, label="Etter")
ax.set(xlabel="Vinkelfrekvens", ylabel="Transformverdi")
ax.legend()
plt.show()
```

Ved mottak kan vi gange med samme cosinus på nytt. Siden $\cos^2(at)=(1+\cos(2at))/2$, får vi halvparten av det opprinnelige signalet pluss et ledd flyttet til høye frekvenser. Når frekvensområdene er godt adskilt, kan et [lavpassfilter](fourier-05-fft.qmd#filtering) fjerne den høye delen. Så ganger vi med to. Dette er et eksempel på demodulasjon.
