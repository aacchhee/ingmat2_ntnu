I oppgave 1–3 skriver du selv det som skal stå i stedet for `pass`. Bruk `return` for å gi tilbake et tall. I oppgave 4 og 5 endrer du koden som står der. Hver oppgave kjøres for seg. I [oppgave 6](#debugging) skal du finne og rette en feil i et program.

#### 1. Første tall i transformen

I fane 5.2 ser vi at alle vektene er 1 når $k=0$. Derfor er det første tallet i transformen, $F[0]$, summen av alle prøvene. Fullfør `forste(prover)` slik at den returnerer $F[0]$ som et tall. Her er `prover` en liste med reelle målinger. Bruk `sum` for å legge sammen alle tallene i listen. For eksempel skal `forste([-1, 4, 2])` gi $-1+4+2=5$.

```{.py-exercise}
#| label: fourier-fft-first-coefficient
#| caption: Første tall i transformen
#| task: "I fane 5.2 ser vi at alle vektene er 1 når $k=0$. Derfor er det første tallet i transformen, $F[0]$, summen av alle prøvene. Fullfør forste(prover) slik at den returnerer $F[0]$ som et tall. Her er prover en liste med reelle målinger. Bruk sum for å legge sammen alle tallene i listen. For eksempel skal forste([-1, 4, 2]) gi $-1+4+2=5$."
def forste(prover):
    # Legg sammen alle prøvene og returner summen.
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__('numbers').Number) and not isinstance(v, bool) and abs(v - (5)) < 1e-8)(forste([-1, 4, 2])), "Når k = 0, er alle vektene 1. Da er F[0] summen av alle prøvene. `forste([-1, 4, 2])` skal gi 5."
assert (lambda v: isinstance(v, __import__('numbers').Number) and not isinstance(v, bool) and abs(v - (-0.75)) < 1e-8)(forste([-1, 0.25])), "Summen kan være negativ og ha desimaler. `forste([-1, 0.25])` skal gi −0,75."
assert all((lambda v: isinstance(v, __import__('numbers').Number) and not isinstance(v, bool) and abs(v - y) < 1e-8)(forste(p)) for p, y in (([2, -2], 0), ([3], 3), ([1, 2, 3, 4], 10))), "Legg sammen alle tallene i listen. `forste([2, -2])` skal gi 0, `forste([3])` skal gi 3 og `forste([1, 2, 3, 4])` skal gi 10."
assert (lambda v: isinstance(v, __import__('numbers').Number) and not isinstance(v, bool) and abs(v - (-0.40785)) < 1e-8)(forste([0.1234, -0.5, -0.03125])), "Ikke rund av svaret. `forste([0.1234, -0.5, -0.03125])` skal gi −0,40785."

## RIGHT ##
def forste(prover):
    return sum(prover)

## WRONG ##
def forste(prover):
    return prover[0]
```
#### 2. Ett tall i transformen

DFT-en lager ett nytt tall for hver plass $k$, som i fane 5.2. Fullfør `dft_verdi(f, k)` slik at den returnerer tallet
$$F[k]=\sum_{n=0}^{N-1} f[n]\,e^{-2\pi jnk/N}.$$
Her er `f` en liste med $N$ prøver, og `k` er et helt tall fra 0 til $N-1$. Finn $N$ med `len(f)`. Svaret er et komplekst tall. Start med summen 0. Gå gjennom $n=0,1,\dots,N-1$ med en `for`-løkke, og legg til `f[n]` ganget med vekten $e^{-2\pi jnk/N}$, slik den indre løkken i fane 5.2 gjør. Bruk `np.exp`, og skriv $2\pi j$ som `2j*np.pi`. For eksempel er vektene 1 og $-1$ når $N=2$ og $k=1$. Da skal `dft_verdi([-1, 2], 1)` gi $-1\cdot1+2\cdot(-1)=-3$.

```{.py-exercise}
#| label: fourier-fft-dft-value
#| caption: Ett tall i transformen
#| task: "DFT-en lager ett nytt tall for hver plass $k$, som i fane 5.2. Fullfør dft_verdi(f, k) slik at den returnerer tallet $F[k]=\\sum_{n=0}^{N-1} f[n]\\,e^{-2\\pi jnk/N}.$ Her er f en liste med $N$ prøver, og k er et helt tall fra 0 til $N-1$. Finn $N$ med len(f). Svaret er et komplekst tall. Start med summen 0. Gå gjennom $n=0,1,\\dots,N-1$ med en for-løkke, og legg til f[n] ganget med vekten $e^{-2\\pi jnk/N}$, slik den indre løkken i fane 5.2 gjør. Bruk np.exp, og skriv $2\\pi j$ som 2j*np.pi. For eksempel er vektene 1 og $-1$ når $N=2$ og $k=1$. Da skal dft_verdi([-1, 2], 1) gi $-1\\cdot1+2\\cdot(-1)=-3$."
import numpy as np

def dft_verdi(f, k):
    # Finn N og start med summen 0.
    # Gå gjennom n = 0, ..., N-1 og legg til f[n] ganget med vekten.
    # Returner summen.
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__('numbers').Number) and not isinstance(v, bool) and abs(v - (-3)) < 1e-8)(dft_verdi([-1, 2], 1)), "Gang hver prøve med vekten sin og legg sammen alle produktene. Med N = 2 og k = 1 er vektene 1 og −1, så `dft_verdi([-1, 2], 1)` skal gi −3."
assert all((lambda v: isinstance(v, __import__('numbers').Number) and not isinstance(v, bool) and abs(v - y) < 1e-8)(dft_verdi(f, 0)) for f, y in (([-1, 4, 2], 5), ([3], 3), ([0.5, -1.25, 2, 1], 2.25))), "Når k = 0, er alle vektene 1, og svaret er summen av prøvene. `dft_verdi([-1, 4, 2], 0)` skal gi 5."
assert (lambda v: isinstance(v, __import__('numbers').Number) and not isinstance(v, bool) and abs(v - (-4-1.7320508075688772j)) < 1e-8)(dft_verdi([-1, 4, 2], 1)), "Husk minustegnet i eksponenten. `dft_verdi([-1, 4, 2], 1)` skal gi −4 − j√3 ≈ −4 − 1,7321j, som i fane 5.2."
assert (lambda v: isinstance(v, __import__('numbers').Number) and not isinstance(v, bool) and abs(v - (-4+1.7320508075688772j)) < 1e-8)(dft_verdi([-1, 4, 2], 2)) and (lambda v: isinstance(v, __import__('numbers').Number) and not isinstance(v, bool) and abs(v - (3+1.7320508075688772j)) < 1e-8)(dft_verdi([3, -1, 1], 1)), "`dft_verdi([-1, 4, 2], 2)` skal gi −4 + j√3, og `dft_verdi([3, -1, 1], 1)` skal gi 3 + j√3, som i fane 5.2."
assert (lambda v: isinstance(v, __import__('numbers').Number) and not isinstance(v, bool) and abs(v - (-1j)) < 1e-8)(dft_verdi([0, 1, 0, 0], 1)) and (lambda v: isinstance(v, __import__('numbers').Number) and not isinstance(v, bool) and abs(v - (1j)) < 1e-8)(dft_verdi([0, 1, 0, 0], 3)), "Med f = [0, 1, 0, 0] er svaret vekten til n = 1. `dft_verdi([0, 1, 0, 0], 1)` skal gi −j, altså `-1j`, og `dft_verdi([0, 1, 0, 0], 3)` skal gi j."
assert (lambda v: isinstance(v, __import__('numbers').Number) and not isinstance(v, bool) and abs(v - (__import__('numpy').fft.fft([0.3, -1.2, 0.7, 2.5, -0.4])[2])) < 1e-8)(dft_verdi([0.3, -1.2, 0.7, 2.5, -0.4], 2)), "Bruk lengden av listen som N. `dft_verdi([0.3, -1.2, 0.7, 2.5, -0.4], 2)` skal gi det samme som `np.fft.fft([0.3, -1.2, 0.7, 2.5, -0.4])[2]`, omtrent 2,5833 − 1,2417j."

## RIGHT ##
import numpy as np

def dft_verdi(f, k):
    N = len(f)
    verdi = 0
    for n in range(N):
        verdi = verdi + f[n]*np.exp(-2j*np.pi*n*k/N)
    return verdi

## WRONG ##
import numpy as np

def dft_verdi(f, k):
    N = len(f)
    verdi = 0
    for n in range(N):
        verdi = verdi + f[n]*np.exp(2j*np.pi*n*k/N)
    return verdi
```
#### 3. Energi fra spekteret

Rayleighs identitet i fane 5.4 sier at vi kan finne energien i prøvene direkte fra transformen. Fullfør `energi_spekter(F)` slik at den returnerer energien
$$\frac1N\sum_{k=0}^{N-1}|F[k]|^2$$
som et tall. Her er `F` en liste eller en NumPy-array med de $N$ komplekse tallene $F[0],\dots,F[N-1]$ fra en DFT. Start med summen 0. Gå gjennom tallene i `F` med en `for`-løkke, og legg til kvadratet av absoluttverdien til hvert tall. Bruk `abs`. Merk at $|z|^2$ ikke er det samme som $z^2$ når $z$ er kompleks. Del til slutt på antallet $N$, som du får med `len(F)`. For eksempel er $|-j|^2=1$ og $|j|^2=1$. Da skal `energi_spekter([1, -1j, -1, 1j])` gi $(1+1+1+1)/4=1$.

```{.py-exercise}
#| label: fourier-fft-spectrum-energy
#| caption: Energi fra spekteret
#| task: "Rayleighs identitet i fane 5.4 sier at vi kan finne energien i prøvene direkte fra transformen. Fullfør energi_spekter(F) slik at den returnerer energien $\\frac1N\\sum_{k=0}^{N-1}|F[k]|^2$ som et tall. Her er F en liste eller en NumPy-array med de $N$ komplekse tallene $F[0],\\dots,F[N-1]$ fra en DFT. Start med summen 0. Gå gjennom tallene i F med en for-løkke, og legg til kvadratet av absoluttverdien til hvert tall. Bruk abs. Merk at $|z|^2$ ikke er det samme som $z^2$ når $z$ er kompleks. Del til slutt på antallet $N$, som du får med len(F). For eksempel er $|-j|^2=1$ og $|j|^2=1$. Da skal energi_spekter([1, -1j, -1, 1j]) gi $(1+1+1+1)/4=1$."
def energi_spekter(F):
    # Start med summen 0.
    # Gå gjennom tallene i F og legg til kvadratet av absoluttverdien.
    # Del på antallet tall i F og returner svaret.
    pass

## TESTS ##
assert (lambda v: isinstance(v, __import__('numbers').Number) and not isinstance(v, bool) and abs(v - (1)) < 1e-8)(energi_spekter([1, -1j, -1, 1j])), "Bruk kvadratet av absoluttverdien, |z|², ikke z². For eksempel er |−j|² = 1, mens (−j)² = −1. `energi_spekter([1, -1j, -1, 1j])` skal gi 1."
assert (lambda v: isinstance(v, __import__('numbers').Number) and not isinstance(v, bool) and abs(v - (21)) < 1e-8)(energi_spekter(__import__('numpy').fft.fft([-1, 4, 2]))), "Fra fane 5.4: |F[k]|² er 25, 19 og 19, og (25 + 19 + 19)/3 = 21. `energi_spekter(np.fft.fft([-1, 4, 2]))` skal gi 21."
assert all((lambda v: isinstance(v, __import__('numbers').Number) and not isinstance(v, bool) and abs(v - y) < 1e-8)(energi_spekter(F)) for F, y in (([9, 1], 41), ([2], 4), ([3, 3], 9))), "Husk å dele på antallet tall i F. `energi_spekter([9, 1])` skal gi (81 + 1)/2 = 41, og `energi_spekter([2])` skal gi 4."
assert (lambda v: isinstance(v, __import__('numbers').Number) and not isinstance(v, bool) and abs(v - (5)) < 1e-8)(energi_spekter([3+4j, 0, 0, 0, 0])), "|3 + 4j| = 5, så |3 + 4j|² = 25. `energi_spekter([3+4j, 0, 0, 0, 0])` skal gi 25/5 = 5."
assert (lambda v: isinstance(v, __import__('numbers').Number) and not isinstance(v, bool) and abs(v - (1.945129)) < 1e-8)(energi_spekter(__import__('numpy').fft.fft([0.123, -1.2, 0.7]))), "Svaret skal være summen av kvadratene av prøvene, som i fane 5.4. `energi_spekter(np.fft.fft([0.123, -1.2, 0.7]))` skal gi 0,123² + (−1,2)² + 0,7² = 1,945129. Ikke rund av svaret."

## RIGHT ##
def energi_spekter(F):
    total = 0
    for z in F:
        total = total + abs(z)**2
    return total/len(F)

## WRONG ##
def energi_spekter(F):
    total = 0
    for z in F:
        total = total + z**2
    return total/len(F)
```
#### 4. Syklisk konvolusjon

Syklisk konvolusjon fra fane 5.4 behandler listene som om de ligger på en ring. For to lister `f` og `g` med samme lengde $N$ er
$$h[n]=\sum_{m=0}^{N-1} f[m]\,g[(n-m)\bmod N],\quad n=0,1,\dots,N-1.$$
I Python skriver vi $(n-m)\bmod N$ som `(n-m) % N`. Funksjonen `syklisk(f, g)` skal returnere listen `h` med $N$ tall. Nå gir `syklisk([2, -1, 4], [-3, 1, 2])` listen `[-6, 5, -9]`. Den skal gi `[-4, 13, -9]`, som i fane 5.4. Koden glemmer leddene som går rundt ringen. I $h[0]$ mangler for eksempel $f[1]\,g[2]$ og $f[2]\,g[1]$. Se på hvilke verdier av `m` den indre løkken går gjennom, og sammenlign med summen i formelen.

```{.py-exercise}
#| label: fourier-fft-cyclic-convolution
#| caption: Syklisk konvolusjon
#| task: "Syklisk konvolusjon fra fane 5.4 behandler listene som om de ligger på en ring. For to lister f og g med samme lengde $N$ er $h[n]=\\sum_{m=0}^{N-1} f[m]\\,g[(n-m)\\bmod N],\\quad n=0,1,\\dots,N-1.$ I Python skriver vi $(n-m)\\bmod N$ som (n-m) % N. Funksjonen syklisk(f, g) skal returnere listen h med $N$ tall. Nå gir syklisk([2, -1, 4], [-3, 1, 2]) listen [-6, 5, -9]. Den skal gi [-4, 13, -9], som i fane 5.4. Koden glemmer leddene som går rundt ringen. I $h[0]$ mangler for eksempel $f[1]\\,g[2]$ og $f[2]\\,g[1]$. Se på hvilke verdier av m den indre løkken går gjennom, og sammenlign med summen i formelen."
def syklisk(f, g):
    N = len(f)
    h = []
    for n in range(N):
        verdi = 0
        for m in range(n+1):
            verdi = verdi + f[m]*g[(n-m) % N]
        h.append(verdi)
    return h

## TESTS ##
assert (lambda r: (isinstance(r, (list, tuple)) or getattr(r, 'ndim', None) == 1) and len(r) == 3 and all(isinstance(v, __import__('numbers').Number) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in zip(r, (-4, 13, -9))))(syklisk([2, -1, 4], [-3, 1, 2])), "Summen skal gå over alle m = 0, ..., N−1, også leddene som går rundt ringen. `syklisk([2, -1, 4], [-3, 1, 2])` skal gi [-4, 13, -9], som i fane 5.4."
assert (lambda r: (isinstance(r, (list, tuple)) or getattr(r, 'ndim', None) == 1) and len(r) == 4)(syklisk([1, 2, 3, 4], [1, 1, 1, 1])) and (lambda r: (isinstance(r, (list, tuple)) or getattr(r, 'ndim', None) == 1) and len(r) == 1 and all(isinstance(v, __import__('numbers').Number) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in zip(r, (6,))))(syklisk([2], [3])) and (lambda r: (isinstance(r, (list, tuple)) or getattr(r, 'ndim', None) == 1) and len(r) == 3 and all(isinstance(v, __import__('numbers').Number) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in zip(r, (-3, 1, 2))))(syklisk([1, 0, 0], [-3, 1, 2])), "Listen skal ha N tall. `syklisk([2], [3])` skal gi [6], og `syklisk([1, 0, 0], [-3, 1, 2])` skal gi [-3, 1, 2]."
assert (lambda r: (isinstance(r, (list, tuple)) or getattr(r, 'ndim', None) == 1) and len(r) == 2 and all(isinstance(v, __import__('numbers').Number) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in zip(r, (7, 11))))(syklisk([5, 4], [-1, 3])), "`syklisk([5, 4], [-1, 3])` skal gi [7, 11], som i fane 5.4. Her er h[0] = 5·(−1) + 4·3 = 7."
assert (lambda r: (isinstance(r, (list, tuple)) or getattr(r, 'ndim', None) == 1) and len(r) == 4 and all(isinstance(v, __import__('numbers').Number) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in zip(r, (4, 1, 2, 3))))(syklisk([0, 1, 0, 0], [1, 2, 3, 4])), "Med f = [0, 1, 0, 0] flyttes g ett steg rundt ringen, og det siste tallet kommer først. `syklisk([0, 1, 0, 0], [1, 2, 3, 4])` skal gi [4, 1, 2, 3]."
assert (lambda r: (isinstance(r, (list, tuple)) or getattr(r, 'ndim', None) == 1) and len(r) == 3 and all(isinstance(v, __import__('numbers').Number) and not isinstance(v, bool) and abs(v - w) < 1e-8 for v, w in zip(r, (0.6666666666666666, 0.3333333333333333, 1.0416666666666667))))(syklisk([0.5, 0.25, 0.125], [1/3, 0, 2])), "Ikke rund av. `syklisk([0.5, 0.25, 0.125], [1/3, 0, 2])` skal gi omtrent [0.666667, 0.333333, 1.041667]."

## RIGHT ##
def syklisk(f, g):
    N = len(f)
    h = []
    for n in range(N):
        verdi = 0
        for m in range(N):
            verdi = verdi + f[m]*g[(n-m) % N]
        h.append(verdi)
    return h

## WRONG ##
def syklisk(f, g):
    N = len(f)
    h = []
    for n in range(N):
        verdi = 0
        for m in range(N-1):
            verdi = verdi + f[m]*g[(n-m) % N]
        h.append(verdi)
    return h
```
#### 5. Lavpassfilter med FFT

I fane 5.6 fjerner vi de høye tonene i et opptak. Funksjonen `filtrer(lyd, rate, grense)` får prøvene `lyd`, prøvingsraten `rate` i prøver per sekund og avskjæringsfrekvensen `grense` i Hz. Alle bidrag der frekvensen i absoluttverdi er større enn `grense`, skal settes til null. Funksjonen skal returnere den filtrerte lyden som en NumPy-array med like mange tall som `lyd`. Hver tone gir to topper i spekteret, én ved positiv og én ved negativ frekvens. Nå fjerner koden bare toppen ved den positive frekvensen. Da blir en høy tone bare halvert i stedet for å forsvinne. Rett linjen som velger hvilke bidrag som settes til null.

For eksempel gir `t = np.arange(8)/8` og `lyd = np.cos(2*np.pi*t) + np.cos(2*np.pi*3*t)` to toner på 1 Hz og 3 Hz med `rate = 8`. Da skal `filtrer(lyd, 8, 2)` gi bare tonen på 1 Hz, altså `np.cos(2*np.pi*t)`. Nå gir koden `np.cos(2*np.pi*t) + 0.5*np.cos(2*np.pi*3*t)`.

```{.py-exercise}
#| label: fourier-fft-cutoff-filter
#| caption: Lavpassfilter med FFT
#| task: "I fane 5.6 fjerner vi de høye tonene i et opptak. Funksjonen filtrer(lyd, rate, grense) får prøvene lyd, prøvingsraten rate i prøver per sekund og avskjæringsfrekvensen grense i Hz. Alle bidrag der frekvensen i absoluttverdi er større enn grense, skal settes til null. Funksjonen skal returnere den filtrerte lyden som en NumPy-array med like mange tall som lyd. Hver tone gir to topper i spekteret, én ved positiv og én ved negativ frekvens. Nå fjerner koden bare toppen ved den positive frekvensen. Da blir en høy tone bare halvert i stedet for å forsvinne. Rett linjen som velger hvilke bidrag som settes til null. For eksempel gir t = np.arange(8)/8 og lyd = np.cos(2*np.pi*t) + np.cos(2*np.pi*3*t) to toner på 1 Hz og 3 Hz med rate = 8. Da skal filtrer(lyd, 8, 2) gi bare tonen på 1 Hz, altså np.cos(2*np.pi*t). Nå gir koden np.cos(2*np.pi*t) + 0.5*np.cos(2*np.pi*3*t)."
import numpy as np

def filtrer(lyd, rate, grense):
    F = np.fft.fft(lyd)
    hz = np.fft.fftfreq(len(lyd), d=1/rate)
    F[hz > grense] = 0
    return np.fft.ifft(F).real

## TESTS ##
assert (lambda np: (lambda t: (lambda r: np.shape(r) == (8,) and np.max(np.abs(np.asarray(r) - (np.cos(2*np.pi*t)))) < 1e-8)(filtrer(np.cos(2*np.pi*t) + np.cos(2*np.pi*3*t), 8, 2)))(np.arange(8)/8))(__import__('numpy')), "Hver tone gir to topper, ved +3 Hz og −3 Hz. Begge må settes til null, ellers blir tonen bare halvert. Med tonene på 1 Hz og 3 Hz skal `filtrer(lyd, 8, 2)` gi bare tonen på 1 Hz, `np.cos(2*np.pi*t)`."
assert (lambda np: (lambda t: all(np.shape(r) == np.shape(y) and np.max(np.abs(np.asarray(r) - y)) < 1e-8 for r, y in ((filtrer(np.array([1, 2, 3, 4]), 4, 2), np.array([1, 2, 3, 4])), (filtrer(np.sin(2*np.pi*t), 8, 3), np.sin(2*np.pi*t)))))(np.arange(8)/8))(__import__('numpy')), "Svaret skal ha like mange tall som `lyd`, og lyd uten frekvenser over grensen skal komme uendret tilbake. `filtrer(np.array([1, 2, 3, 4]), 4, 2)` skal gi [1, 2, 3, 4]."
assert (lambda np: (lambda t: (lambda r: np.shape(r) == (80,) and np.max(np.abs(np.asarray(r) - (np.sin(2*np.pi*4*t)))) < 1e-8)(filtrer(np.sin(2*np.pi*4*t) + 0.5*np.sin(2*np.pi*30*t), 80, 20)))(np.arange(80)/80))(__import__('numpy')), "Som i fane 5.6 skal den høye tonen forsvinne helt. Med `t = np.arange(80)/80` og `lyd = np.sin(2*np.pi*4*t) + 0.5*np.sin(2*np.pi*30*t)` skal `filtrer(lyd, 80, 20)` gi `np.sin(2*np.pi*4*t)`."
assert (lambda np: (lambda t: (lambda r: np.shape(r) == (8,) and np.max(np.abs(np.asarray(r) - (3))) < 1e-8)(filtrer(3 + 2*np.cos(2*np.pi*t) + np.sin(2*np.pi*2*t), 8, 0)))(np.arange(8)/8))(__import__('numpy')), "Med `grense = 0` blir bare gjennomsnittet igjen. For `lyd = 3 + 2*np.cos(2*np.pi*t) + np.sin(2*np.pi*2*t)` med `t = np.arange(8)/8` skal `filtrer(lyd, 8, 0)` gi 3 i alle punktene."
assert (lambda np: (lambda t: (lambda r: np.shape(r) == (8,) and np.max(np.abs(np.asarray(r) - (np.cos(2*np.pi*2*t)))) < 1e-8)(filtrer(np.cos(2*np.pi*2*t) + np.cos(2*np.pi*3*t), 8, 2)))(np.arange(8)/8))(__import__('numpy')), "Bare frekvenser over grensen skal fjernes, så en tone akkurat på grensen blir igjen. Med tonene på 2 Hz og 3 Hz skal `filtrer(lyd, 8, 2)` gi bare tonen på 2 Hz, `np.cos(2*np.pi*2*t)`."

## RIGHT ##
import numpy as np

def filtrer(lyd, rate, grense):
    F = np.fft.fft(lyd)
    hz = np.fft.fftfreq(len(lyd), d=1/rate)
    F[abs(hz) > grense] = 0
    return np.fft.ifft(F).real

## WRONG ##
import numpy as np

def filtrer(lyd, rate, grense):
    F = np.fft.fft(lyd)
    hz = np.fft.fftfreq(len(lyd), d=1/rate)
    F[hz < -grense] = 0
    return np.fft.ifft(F).real
```
### 6. Feilsøking – Toner som flytter seg {#debugging}

**Startkoden har én feil.** Bruk **Kjør** for å prøve programmet. Denne oppgaven gir ikke poeng.

Vi bruker lyden fra fane 5.5, men tar bare opp et halvt sekund. Det gir 4000 prøver. Programmet skriver ut toppene i spekteret. De skal ligge ved pluss og minus 440 Hz med høyde 0,5 og ved pluss og minus 1200 Hz med høyde 0,25. Høydene stemmer, men frekvensene gjør det ikke. Finn feilen. Kjør også med `N = 16000`, altså to sekunder. Tonene skal ha de samme frekvensene uansett hvor lenge vi måler.

```{.pyodide-python}
#| label: fourier-fft-debug
#| task: "Vi bruker lyden fra fane 5.5, men tar bare opp et halvt sekund. Det gir 4000 prøver. Programmet skriver ut toppene i spekteret. De skal ligge ved pluss og minus 440 Hz med høyde 0,5 og ved pluss og minus 1200 Hz med høyde 0,25. Høydene stemmer, men frekvensene gjør det ikke. Finn feilen. Kjør også med N = 16000, altså to sekunder. Tonene skal ha de samme frekvensene uansett hvor lenge vi måler. Hjelp studenten med å undersøke feilen uten å gi den rettede koden."
#| feedback-policy: basic-python
# Feilsøking. Startkoden har én feil.
import numpy as np

rate = 8000
N = 4000
t = np.arange(N)/rate
lyd = np.sin(2*np.pi*440*t) + 0.5*np.sin(2*np.pi*1200*t)
F = np.fft.fft(lyd)
hz = np.fft.fftfreq(N, d=1/N)
print("Måletid:", N/rate, "s")
for k in range(N):
    if abs(F[k])/N > 0.1:
        print("Topp ved", round(hz[k]), "Hz med høyde", round(abs(F[k])/N, 2))
```
