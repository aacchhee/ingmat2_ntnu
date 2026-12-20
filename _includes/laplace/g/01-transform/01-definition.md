### Én kurve, mange integraler

Tenk deg at vi måler et signal $f(t)$ fra tiden $t=0$. Velg først et positivt tall $s$. Vi ganger målingene med $e^{-st}$ og finner arealet med fortegn under den nye kurven. Jo større $s$ er, desto mindre teller målingene langt ute i tid.

Når vi lar $s$ variere, får vi en ny funksjon $F$. Den **ensidige laplacetransformen** er

$$
F(s)=\mathcal L\{f(t)\}=\int_0^\infty e^{-st}f(t)\,dt.
$$

Vi skriver også $f(t)\longleftrightarrow F(s)$. Vi kan lese et slikt **transformpar** begge veier. Å gå tilbake fra $F$ til $f$ kalles invers laplacetransformasjon.

I elektroteknikk lar vi gjerne $s=\sigma+j\omega$ være et komplekst tall. Her er $j^2=-1$, $\sigma$ er realdelen og $\omega$ er vinkelfrekvensen i radianer per sekund. Da er $e^{-st}=e^{-\sigma t}e^{-j\omega t}$. Det er realdelen som bestemmer hvor fort vekten avtar. Eksponenten $st$ må være uten enhet. Derfor måles $s$ i 1/s, altså per sekund. Er $f$ en spenning i volt, har $F(s)$ enheten V·s.

### En spenning som avtar

Sett $f(t)=e^{-at}$ med $a>0$. Da får vi

$$
\begin{aligned}
F(s)&=\int_0^\infty e^{-(s+a)t}\,dt\\
&=\left[-\frac{e^{-(s+a)t}}{s+a}\right]_0^\infty
=\frac{1}{s+a}.
\end{aligned}
$$

Øvre grense gir null når $\operatorname{Re}(s)>-a$. Det samme regnestykket virker for alle reelle og komplekse $a$ så lenge $\operatorname{Re}(s)>-\operatorname{Re}(a)$. Med $a=0$ får vi for eksempel $1\longleftrightarrow 1/s$ for $\operatorname{Re}(s)>0$.

Vi bruker funksjoner som er stykkevis kontinuerlige og som etter hvert vokser høyst som $M e^{ct}$ for noen konstanter $M>0$ og $c$. Da er integralet absolutt konvergent for $\sigma>c$. Regnereglene nedenfor gjelder der de aktuelle integralene konvergerer absolutt. Verdien i ett enkelt punkt påvirker ikke integralet.

### Prøv to vekter

Her er $a=1$. Arealet under hver fargede kurve er $F(s)$ for den valgte verdien av $s$. Prøv også $s=0$. Hva skjer med halen på kurven når $s$ nærmer seg $-1$ ovenfra?

`plt.subplots()` gir oss figuren `fig` og tegneområdet `ax`. Løkken gjentar de innrykkede linjene først med `s = 0.5` og så med `s = 2`. Med `if s > -1` viser vi $F(s)$ i tegnforklaringen bare når integralet konvergerer. `ax.plot` tegner kurven og `ax.fill_between` fargelegger området ned til tidsaksen. I tegnforklaringen skriver `:.3f` verdien av $F(s)$ med tre desimaler. `np.trapezoid` regner ut arealet tilnærmet med smale trapeser.

```{.pyodide-python}
#| label: laplace-transform-weighted-area
import numpy as np
import matplotlib.pyplot as plt

t = np.linspace(0, 6, 601)
fig, ax = plt.subplots()
for s in (0.5, 2):
    vektet = np.exp(-s*t) * np.exp(-t)
    if s > -1:
        tekst = f"F(s) = {1/(1+s):.3f}"
    else:
        tekst = "integralet divergerer"
    ax.plot(t, vektet, label=f"s = {s} per sekund, {tekst}")
    ax.fill_between(t, vektet, alpha=0.12)
    print(f"s = {s}: arealet i figuren er {np.trapezoid(vektet, t):.3f}")
ax.set(xlabel="Tid (s)", ylabel="Vektet signal")
ax.legend()
plt.show()
```

Figuren viser de første seks sekundene. Tallene i tegnforklaringen gjelder hele integralet. Utskriften viser arealet i figuren. Sammenlign det med $F(s)$ når $s$ nærmer seg $-1$.
