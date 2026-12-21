### Hva forteller tallene i listen?

Vi bruker [DFT-en](#dft) med $N$ prøver og deler på $N$ i inversen. **FFT** står for *fast Fourier transform*. Det er en rask algoritme for å beregne DFT-en.

To egenskaper følger direkte av summen i definisjonen.

- **Linearitet** betyr at $af+bg$ gir $aF+bG$. Vi kan derfor analysere to toner hver for seg og legge sammen svarene.
- **Periodisitet** betyr at $F[k+N]=F[k]$. Den ekstra faktoren $e^{-2\pi jn}$ er 1. Også inversen gjentar seg etter $N$ plasser.

### Samme energi i to beskrivelser

Skriv $\overline z$ for det komplekskonjugerte tallet. Vi bytter fortegn på imaginærdelen. Da er $z\overline z=|z|^2$. For to lister med samme lengde gir **Parsevals identitet**

$$
\sum_{n=0}^{N-1} f[n]\overline{g[n]}
=\frac1N\sum_{k=0}^{N-1}F[k]\overline{G[k]}.
$$

Setter vi $g=f$, får vi energiformelen som også kalles **Rayleighs identitet**. Summen av $|f[n]|^2$ er lik summen av $|F[k]|^2$ delt på $N$.

```{.pyodide-python}
#| label: fourier-fft-rayleigh-energy
import numpy as np

f = np.array([-1, 4, 2])
F = np.fft.fft(f)
tid = sum(abs(f)**2)
frekvens = sum(abs(F)**2)/len(f)
print("Fra prøvene:", tid)
print("Fra frekvensene:", frekvens)
```

Vi får $1+16+4=21$. Fra frekvensene får vi $(25+19+19)/3=21$. Dette er energien i tallfølgen. For å anslå et tidsintegral må vi også gange med prøveavstanden. For å få gjennomsnittet av prøvenes kvadrater deler vi i stedet 21 på 3.

### To lister på en ring

Tenk deg at $g=[-3,1,2]$ gjentas. Ett steg bak plass 0 ligger den siste verdien, altså 2. I Python gir `(-1) % 3` plassen 2. Slik kan vi bruke [konvolusjon](fourier-04-convolution.qmd#convolution) også for periodiske lister.

For to lister med lengde $N$ er **syklisk konvolusjon**
$$
y[n]=\sum_{m=0}^{N-1} f[m]\,g[(n-m)\bmod N].
$$
Med $f=[2,-1,4]$ og $g$ som over får vi

$$
\begin{aligned}
y[0]&=2(-3)+(-1)2+4\cdot1\\
&=-6-2+4=-4.
\end{aligned}
$$

### To regnemåter

Konvolusjonsteoremet gir $Y[k]=F[k]G[k]$. Gang tall på samme plass og bruk invers DFT på produktet. Prøv begge metodene.

Følg første runde med `n = 0`. Den indre løkken henter `g` på plass 0, 2 og 1 etter tur. Etter de tre produktene legger `y.append(verdi)` tallet $-4$ i listen.

```{.pyodide-python}
#| label: fourier-fft-convolution-theorem
import numpy as np

f = [2, -1, 4]
g = [-3, 1, 2]
N = len(f)
y = []
for n in range(N):
    verdi = 0
    for m in range(N):
        verdi = verdi + f[m]*g[(n-m) % N]
    y.append(verdi)
produkt = np.fft.fft(f)*np.fft.fft(g)
svar = np.fft.ifft(produkt)
print("Fra summen:", y)
print("Med FFT:", np.round(svar, 6))
```

Begge gir $[-4,13,-9]$. Bytt bare ut listene med `f = [5, 4]` og `g = [-1, 3]`. Da blir transformene $[9,1]$ og $[2,-4]$. Produktet er $[18,-4]$ og inversen $[7,11]$.

Når vi bruker FFT på to like lange lister, regnes de som periodiske. Vil vi unngå at halen legges til i starten, kan vi fylle ut med nuller før vi transformerer. For to lister med lengder $M$ og $N$ trenger vi da minst $M+N-1$ plasser i hver.
