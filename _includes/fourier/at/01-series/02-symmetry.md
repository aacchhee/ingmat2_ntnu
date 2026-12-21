### Bytt fortegn på argumentet

Tegn grafen til høyre for null. Hvordan ser resten av grafen ut?

| Test | Navn | Eksempler |
|:---|:---|:---|
| $f(-x)=f(x)$ | jevn | $x^2$, $\cos x$ |
| $f(-x)=-f(x)$ | odde | $x^3$, $\sin x$ |

Eksponentialfunksjonen $e^x$ er ingen av delene. En sum av jevne funksjoner er jevn, også om vi ganger hver med en konstant. Tilsvarende gjelder for odde funksjoner.

Ved multiplikasjon teller vi fortegn. To jevne eller to odde faktorer gir et jevnt produkt. Én av hver gir et odde produkt. Dermed er $x\cos(2x)/6$ odde og $x\sin(4x)/5$ jevn. Prøv å bytte $x$ med $-x$ i $e^{x/2}\sin(4x)/10$. Hvorfor passer ingen av testene?

### Spar halve integralet

For en odde funksjon er integralet fra $-a$ til $a$ null. De to sidene opphever hverandre. For en jevn funksjon er bidragene like, så vi kan bruke
$$
\int_{-a}^a f(x)\,dx=2\int_0^a f(x)\,dx.
$$

For eksempel er $x\sin x$ jevn. Delvis integrasjon gir
$$
\begin{aligned}
\int_{-\pi}^{\pi}x\sin x\,dx
&=2\int_0^\pi x\sin x\,dx\\
&=2[-x\cos x+\sin x]_0^\pi\\
&=2\pi.
\end{aligned}
$$

Når du deriverer en sinus eller cosinus med vinkel $kx+\varphi$, må du gange med $k$. Ved integrasjon deler du på $k\ne0$. Den deriverte av $3\sin(4x-1)$ er altså $12\cos(4x-1)$. En antiderivert til $2\cos(3x+\pi)$ er $\tfrac23\sin(3x+\pi)$. Legg til en vilkårlig konstant $C$ for å få alle antideriverte. Sjekk ved å derivere. Husk minustegnet når du deriverer cosinus eller integrerer sinus.

### Hva skjer i skjøten?

Vi kjenner bare $f(x)=x^2$ for $0\le x<1$. Vi kan lage en **periodisk utvidelse** ved å gjenta dette stykket med periode 1. Da gir $1{,}5$ samme verdi som $0{,}5$, altså $0{,}25$. For $-0{,}2$ går vi én periode fram til $0{,}8$.

I Python gir `x % 1` den delen som ligger i intervallet $[0,1)$. Prøv også med et negativt tall.

Løkken gjentar de tre innrykkede linjene for hver verdi av `start`. Først tegner vi kurven og endepunktene fra $-1$ til 0, så fra 0 til 1 og til slutt fra 1 til 2.

```{.pyodide-python}
#| label: fourier-series-periodic-extension
import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0, 1, 201, endpoint=False)
fig, ax = plt.subplots(figsize=(6, 3))
for start in [-1, 0, 1]:
    ax.plot(start+x, x**2, color="C0")
    ax.plot(start, 0, "o", color="C0")
    ax.plot(start+1, 1, "o", color="C0", markerfacecolor="white")
ax.set(xlabel="x", ylabel="Verdi")
plt.show()
print("Ved -0.2:", (-0.2 % 1)**2)
```

Når vi nærmer oss 1 fra venstre, nærmer verdien seg 1. I selve skjøten har vi valgt 0, markert med en fylt prikk. Vi kan ikke beholde begge endeverdiene dersom de er ulike og skal representere samme punkt i perioden.

Et utsnitt kan like gjerne gå fra $-L/2$ til $L/2$. Har vi bare høyre halvdel, kan vi velge mellom å gjenta den med periode $L/2$ og å fylle inn venstre halvdel først. [Kapittel 2](fourier-02-modes.qmd#reflection) viser hvorfor valget har betydning.
