### Når er vi tilbake?

Tenk deg at du klipper ut et stykke av en lydkurve og legger kopiene etter hverandre. Hvis kurven fortsetter nøyaktig som før uansett hvor du begynte å klippe, er lengden $L$ av stykket en **periode**. For alle $x$ må vi ha

$$
f(x+L)=f(x),\qquad L>0.
$$

Da kan vi også gå flere perioder fram eller tilbake. For alle heltall $n$ er $f(x+nL)=f(x)$. Den minste positive perioden, når den finnes, kaller vi **grunnperioden**. Både $2\pi$ og $4\pi$ er perioder for $\sin x$, men grunnperioden er $2\pi$. Det samme gjelder $\cos x$.

At to målinger er like, er i seg selv for lite. Ved både $x=0$ og $x=\pi$ er sinus null. I det første punktet er kurven på vei opp og i det andre på vei ned.

### Fra sekunder til hertz

Når variabelen er tiden $t$ i sekunder, betyr en grunnperiode på $0{,}005$ s at det går $1/0{,}005=200$ svingninger på ett sekund. **Frekvensen** er $\nu=1/L$ hertz (Hz). Én runde er $2\pi$ radianer, så **vinkelfrekvensen** er $\omega=2\pi\nu$ radianer per sekund.

### Tre tall styrer kurven

Se på $A\sin(\omega x+\varphi)$. Vi leser vinklene i radianer.

- Amplituden $|A|$ er avstanden fra midtlinjen til toppen. Fra bunn til topp er det $2|A|$.
- For $A\ne0$ og $\omega\ne0$ er grunnperioden $2\pi/|\omega|$. Minustegnet i $-\sin(2x)$ påvirker ikke perioden $\pi$.
- Fasen $\varphi$ måler en vinkel. Siden $\omega x+\varphi=\omega(x+\varphi/\omega)$, er forskyvningen langs aksen $-\varphi/\omega$.

I $3\sin(3x+2)$ er amplituden 3 og perioden $2\pi/3$. Kurven er flyttet $2/3$ mot venstre sammenlignet med $3\sin(3x)$. For $\cos(3x+\pi)$ er perioden den samme.

### Se én endring om gangen

Start med `A = 1`, `w = 1` og `fase = 0`. Prøv så å endre ett av tallene til verdien i eksemplet over. Den grå kurven er til sammenligning.

`plt.subplots()` gir oss hele figuren `fig` og tegneområdet `ax`. Med `ax.plot` tegner vi en kurve i dette området.

```{.pyodide-python}
#| label: fourier-series-wave-parameters
import numpy as np
import matplotlib.pyplot as plt

A = 1
w = 1
fase = 0
x = np.linspace(-np.pi, np.pi, 601)
fig, ax = plt.subplots(figsize=(6, 3))
ax.plot(x, np.sin(x), "--", color="0.5", label="sin(x)")
ax.plot(x, A*np.sin(w*x + fase), label="Valgt kurve")
ax.set(xlabel="x", ylabel="Utslag", ylim=(-3.5, 3.5))
ax.legend()
plt.show()
```

### Flere bølger samtidig

Har to funksjoner samme periode $L$, har også enhver sum $af(x)+bg(x)$ med faste vekter denne perioden. Sett inn $x+L$ i begge leddene for å se hvorfor.

Uttrykket $2\sin x-3\cos x$ gjentar seg etter $2\pi$. For $\sin(2x)+4\cos(2x)$ holder det å gå $\pi$, og for $2\sin(4x)-3\cos(4x+\pi)$ holder det å gå $\pi/2$. En sum kan også bli konstant. Da er alle positive tall perioder.
