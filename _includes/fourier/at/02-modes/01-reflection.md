### Samme målinger, to kurver

Kall lengden av måleintervallet $a$. Vi vil lage en periode med lengde $L=2a$. Behold $f(x)$ for $0<x<a$. For $-a<x<0$ har vi to nyttige valg.

- Ved **jevn utvidelse** bruker vi $f(-x)$. Speil kurven i den loddrette aksen.
- Ved **odde utvidelse** bruker vi $-f(-x)$. Speil først i den loddrette aksen og deretter i den vannrette.

Så gjentar vi hele stykket. Prøv med $a=1$ og $f(x)=x^2$. Tenk gjennom hvilken av kurvene som skal ha negativ verdi ved $x=-0{,}5$.

I Python fordeler `tegn, navn = (1, "Jevn")` et par på to navn. Da blir `tegn` lik 1 og `navn` lik `"Jevn"`. Løkken under fordeler tre verdier på samme måte. Først tegner vi i øverste felt `akser[0]` med fortegn 1. Så tegner vi i nederste felt `akser[1]` med fortegn −1.

```{pyodide-python}
#| label: fourier-modes-even-odd-extension
import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0, 1, 201)
y = x**2
fig, akser = plt.subplots(2, 1, figsize=(6, 4), sharex=True)
for ax, tegn, navn in [(akser[0], 1, "Jevn"), (akser[1], -1, "Odde")]:
    ax.plot(x, y, color="black", label="Gitt")
    ax.plot(-x, tegn*y, color="C1", label="Speilet")
    ax.axhline(0, color="0.7", lw=0.8)
    ax.set(ylabel=navn, ylim=(-1.2, 1.2))
akser[0].legend()
akser[1].set_xlabel("x")
plt.show()
```

Den svarte delen er lik i begge figurene. Ved $x=1{,}5$ kan vi gå to enheter tilbake til $-0{,}5$. Den jevne utvidelsen gir $0{,}25$, den odde gir $-0{,}25$. For den odde viser endene av kurvene grenseverdiene. Vi setter verdien i selve skjøten til null slik at utvidelsen blir odde og periodisk.

### Sinusrekke

Når den utvidede funksjonen er odde, er også produktet med cosinus odde. [Integralene](fourier-01-series.qmd#koeffisienter) som gir $a_0$ og $a_n$ blir null. Produktet med sinus er jevnt. Vi dobler derfor integralet fra 0 til $a$.

Med $k_n=n\pi/a$ får vi for $n=1,2,\ldots$
$$
\begin{aligned}
b_n&=\frac2a\int_0^a f(x)\sin(k_n x)\,dx,\\
f(x)&\sim\sum_{n=1}^\infty b_n\sin(k_n x).
\end{aligned}
$$

Hvert ledd er null både ved $0$ og $a$. Det passer godt når vi skal beskrive en streng som er festet i begge ender.

### En kontroll med symmetri

Er integralet av $x^3\sin(2\pi x)$ fra $-1$ til 1 null? Begge faktorene er odde, så produktet er jevnt. Sett $k=2\pi$. Kall integralet $I$. Vi dobler integralet på høyre side og bruker delvis integrasjon.

$$
\begin{aligned}
I&=2\int_0^1 x^3\sin(kx)\,dx\\
&=-\frac2k+\frac6k\int_0^1 x^2\cos(kx)\,dx\\
&=-\frac2k+\frac{12}{k^3}\\
&=-\frac1\pi+\frac{3}{2\pi^3}.
\end{aligned}
$$

I tredje linje har vi brukt [integralet for parabelen](fourier-01-series.qmd#grense) med $n=1$.

### Cosinusrekke

Med jevn utvidelse blir alle $b_n$ null. Vi beregner cosinuskoeffisientene med samme formel også for $n=0$, siden $\cos(0)=1$.

$$
\begin{aligned}
a_n&=\frac2a\int_0^a f(x)\cos(k_n x)\,dx,\\
f(x)&\sim\frac{a_0}2+\sum_{n=1}^\infty a_n\cos(k_n x).
\end{aligned}
$$

Faktoren $2/a$ er det samme som $4/L$ når vi bruker lengden av hele perioden. Hvert cosinusledd har vannrett tangent ved begge ender.
