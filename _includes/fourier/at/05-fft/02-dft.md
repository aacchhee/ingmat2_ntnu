### Hva måler en plass i den nye listen?

Den **diskrete fouriertransformen**, forkortet DFT, lager $N$ nye tall av de $N$ prøvene. For hver plass $k$ fra 0 til $N-1$ bruker vi **alle** prøvene.

$$
F[k]=\sum_{n=0}^{N-1} f[n]\,e^{-2\pi jnk/N}.
$$

Ved $k=0$ er alle vektene 1, så $F[0]$ er summen av prøvene. For $k=1$ går vektene én runde rundt enhetssirkelen på $N$ steg. For $k=2$ går de to runder.

La $f=[-1,4,2]$. Her er $N=3$. Vi setter $W=e^{-2\pi j/3}$. Da får vi

$$
\begin{aligned}
W&=-1/2-j\sqrt3/2,\\
W^2&=-1/2+j\sqrt3/2,\\
W^3&=1.
\end{aligned}
$$

Regn ut én rad om gangen.
$$
\begin{aligned}
F[0]&=-1+4+2=5,\\
F[1]&=-1+4W+2W^2\\
&=-4-j\sqrt3,\\
F[2]&=-1+4W^2+2W\\
&=-4+j\sqrt3.
\end{aligned}
$$

### Gjør det samme i Python

Den ytre løkken beregner ett tall per runde. Ved `k = 0` løper `n` gjennom 0, 1 og 2 i den indre løkken. Da går `verdi` fra 0 via $-1$ og 3 til 5. `F.append(verdi)` legger 5 i listen. Ved `k = 1` starter summen på 0 igjen.

```{.pyodide-python}
#| label: fourier-fft-dft-loop
import numpy as np

f = [-1, 4, 2]
N = len(f)
F = []
for k in range(N):
    verdi = 0
    for n in range(N):
        verdi = verdi + f[n]*np.exp(-2j*np.pi*n*k/N)
    F.append(verdi)
print("Fra summen:", np.round(F, 4))
print("Med NumPy:", np.round(np.fft.fft(f), 4))
```

`2j` betyr $2$ ganger den imaginære enheten. `np.fft.fft` er en rask måte å beregne akkurat den samme summen på. Endre bare målingene til `f = [-1, 2]` og kjør igjen. Da er vektene i andre rad 1 og $-1$, så svarene blir 1 og $-3$.

### Bytt fortegn og del på antallet

Den inverse DFT-en er
$$
f[n]=\frac1N\sum_{k=0}^{N-1} F[k]\,e^{2\pi jkn/N}.
$$

For første prøve fra eksemplet over får vi $(5-4-4)/3=-1$. Bruk `ifft` for å kontrollere de to andre.

```{.pyodide-python}
#| label: fourier-fft-inverse-dft
import numpy as np

F = [5, -4-1j*np.sqrt(3), -4+1j*np.sqrt(3)]
tilbake = np.fft.ifft(F)
print("Prøvene:", np.round(tilbake, 6))
```

### Samle vektene i en tabell

Vi trenger de samme vektene hver gang vi har tre prøver. Skriv dem i en tabell, også kalt en matrise. For hver rad ganger vi tallene med prøvene på samme plass og legger sammen.

$$
\small
\begin{pmatrix}F[0]\\F[1]\\F[2]\end{pmatrix}
=
\begin{pmatrix}
1&1&1\\
1&W&W^2\\
1&W^2&W
\end{pmatrix}
\begin{pmatrix}f[0]\\f[1]\\f[2]\end{pmatrix}.
$$

For listen $[3,-1,1]$ får vi $3$, $3+j\sqrt3$ og $3-j\sqrt3$. Prøv å få fram den andre verdien fra raden $[1,W,W^2]$.

For $N$ prøver er $W=e^{-2\pi j/N}$ og vekten i rad $k$, kolonne $n$ er $W^{kn}$ når vi teller fra null. I inversen bruker vi de komplekskonjugerte vektene og deler på $N$. Da opphever de ulike svingningene hverandre, akkurat som i [integralene for fourierrekker](fourier-01-series.qmd#coefficients).
