### Legg sammen bidragene

Et støt ved tiden $\lambda$ har virket i $t-\lambda$ sekunder når vi leser av måleren. La $g$ beskrive responsen på en enhetsimpuls. For en lineær måler som reagerer likt uansett starttid, kan vi legge sammen bidrag fra hele inngangssignalet $f$. Dette gir **konvolusjonen**

$$
(f*g)(t)=\int_{-\infty}^\infty f(\lambda)g(t-\lambda)\,d\lambda.
$$

Her er $t$ avlesningstidspunktet. Vi integrerer over tidspunktene $\lambda$ da signalet virket. Ved å bytte variabel til $s=t-\lambda$ får vi også $(f*g)(t)=(g*f)(t)$.

Her er $g$ impulsresponsen og $h=f*g$ målerens utslag. I laplacekapitlet om overføringsfunksjoner i IMAG2012 kalles de samme størrelsene henholdsvis $h$ og $y$.

Hvis både $f$ og $g$ er null før tid null, må $\lambda\ge0$ og $t-\lambda\ge0$ for å få et bidrag. For $t\ge0$ holder det da å integrere fra 0 til $t$.

### Finn området der begge bidrar

Velg en puls med høyde 1 fra $-1$ til 1. La $g(t)=u(t)e^{-t}$, der $u$ er [enhetsspranget](fourier-03-spectrum.qmd#par). I integralet må både $-1\le\lambda\le1$ og $\lambda\le t$ være oppfylt. Når du tegner $g(t-\lambda)$ mot $\lambda$, er kurven speilet og flyttet.

I koden inneholder NumPy-tabellen `s` verdiene av $\lambda$. Funksjonen `np.where` velger i hvert punkt. Der `s <= t` er sann, får vi $e^{\lambda-t}$, ellers får vi 0.

```{pyodide-python}
#| label: fourier-overlapp
import numpy as np
import matplotlib.pyplot as plt

t = 0.4
s = np.linspace(-3, 3, 1201)
puls = (abs(s) <= 1)
svar = np.where(s <= t, np.exp(s-t), 0)

fig, ax = plt.subplots(figsize=(6, 3))
ax.plot(s, puls, label="Puls")
ax.plot(s, svar, label="Respons bakover i tid")
ax.fill_between(s, 0, puls*svar, alpha=0.3)
ax.set(xlabel="Tid for bidraget", ylabel="Verdi", ylim=(-0.1, 1.55))
ax.legend()
plt.show()
```

Prøv `t = -2`, `0` og `2`. Det fargede arealet er avlesningen. Ved hvilken av de tre tidene er arealet størst?

### Før, under og etter pulsen

Før $t=-1$ er arealet null. Under pulsen integrerer vi fra $-1$ til $t$. Etterpå blir øvre grense 1. En antiderivert med hensyn på $\lambda$ er $e^{\lambda-t}$. Sett $A=1-e^{-2}$. Da kan vi skrive responsen $h=f*g$ som

$$
h(t)=\begin{cases}
0 & t<-1,\\
1-e^{-(t+1)} & -1\le t\le1,\\
A e^{-(t-1)} & t>1.
\end{cases}
$$

Begge uttrykkene ved $t=1$ gir $1-e^{-2}$. Mens pulsen er på, vokser avlesningen. Etterpå avtar den mot null. For hvert sekund som går, beholder den en andel $e^{-1}$ av forrige verdi.

### Sammenlign arealet med formelen

Vi deler pulsen i korte intervaller og bruker verdien midt i hvert. Nå inneholder `s` midtpunktene. Faktoren `bredde` gjør summen av høyder til en sum av arealer. For hver tid `t` legger `anslag.append` ett nytt areal sist i listen.

```{pyodide-python}
#| label: fourier-respons
import numpy as np
import matplotlib.pyplot as plt

N = 40
bredde = 2/N
s = -1 + (np.arange(N)+0.5)*bredde
tid = np.linspace(-2, 5, 351)
anslag = []
for t in tid:
    bidrag = np.where(s <= t, np.exp(s-t), 0)
    anslag.append(sum(bidrag)*bredde)

under = 1-np.exp(-(tid+1))
etter = (1-np.exp(-2))*np.exp(-(tid-1))
h = np.where(tid < -1, 0, np.where(tid <= 1, under, etter))
fig, ax = plt.subplots(figsize=(6, 3))
ax.plot(tid, h, label="Formel")
ax.plot(tid, anslag, "--", label="Sum")
ax.set(xlabel="Tid", ylabel="Avlesning")
ax.legend()
plt.show()
```

Prøv med 10 og 200 intervaller. Mellom to midtpunkter avtar de gamle bidragene før neste kommer med. Det forklarer de små hakkene i den beregnede kurven.
