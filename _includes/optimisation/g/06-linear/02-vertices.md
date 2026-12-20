### Hvilke planer er tillatt?

Se for deg at vi setter ett punkt på et kart for hver plan $(x,y)$. Punktet må ligge i første kvadrant, medregnet aksene. Begge ressurskravene gir en øvre grense for $y$.

$$
\begin{gathered}
y\le 120-x,\\
y\le \frac{1800-20x}{12}.
\end{gathered}
$$

Den laveste av de to grensene bestemmer hvor høyt vi kan gå. Hva begrenser produksjonen når $x=0$? Hva med $x=80$?

### Flytt inntektslinjen

Alle planer som gir samme inntekt $I$, ligger på linjen $y=(I-25x)/20$. Ved 2400 kr får vi to punkter uten å løse et ligningssystem. Setter vi $x=0$, blir $y=2400/20=120$. Setter vi $y=0$, blir $x=2400/25=96$. Tegn en rett linje mellom punktene. Hvilket av dem er tillatt?

![](/_includes/optimisation/g/06-linear/omrade.webp){width=430 fig-alt="Det tillatte området har fire hjørner. Inntektslinjen for 2400 kroner går gjennom området fra punktet (0, 120)."}

Når inntekten øker til 2700 kr, blir de nye skjæringspunktene $(0,135)$ og $(108,0)$. Linjen flytter seg parallelt. Hvor er siste sted den berører det fargede området? Endre bare `valgt_inntekt` fra 2400 til 2700. `np.minimum` velger den laveste grensen for hvert $x$. `ax.fill_between` farger området fra null til denne grensen der grensen er minst null.

```{.pyodide-python}
#| label: optimisation-linear-feasible-region
import numpy as np
import matplotlib.pyplot as plt

valgt_inntekt = 2400
x = np.linspace(0, 120, 241)
plass = 120 - x
plast = (1800 - 20*x) / 12
grense = np.minimum(plass, plast)

fig, ax = plt.subplots()
ax.fill_between(x, 0, grense, where=grense >= 0, alpha=0.2)
ax.plot(x, plass, label="Plass")
ax.plot(x, plast, label="Plast")
ax.plot(x, (valgt_inntekt - 25*x) / 20, "--", label="Samme inntekt")
ax.set(xlim=(0, 120), ylim=(0, 155),
       xlabel="Kasser med ølglass", ylabel="Kasser med champagneglass")
ax.legend()
plt.show()
```

Ved 2400 kr går linjen gjennom det tillatte området. Ved 2700 kr ligger hele området nedenfor linjen. Den siste kontakten skjer der grensene for plass og plast møtes.

### Regn ut skjæringspunktet

Når vi bruker opp begge ressursene, er $x+y=120$ og $20x+12y=1800$. Sett $y=120-x$ inn i den andre ligningen.

$$
\begin{aligned}
20x+12(120-x)&=1800,\\
8x&=360,\\
x&=45,\quad y=75.
\end{aligned}
$$

På et linjestykke varierer inntekten lineært mellom verdiene i endepunktene. På en lukket, avgrenset mangekant kan vi derfor finne en beste plan ved å sammenligne hjørnene. Hvis en hel kant gir høyest inntekt, er begge endepunktene best.

| Hjørne $(x,y)$ | Inntekt i kr |
|:---|---:|
| $(0,0)$ | 0 |
| $(90,0)$ | 2250 |
| $(45,75)$ | 2625 |
| $(0,120)$ | 2400 |

Prøv `valgt_inntekt = 2625` i figuren. Planen med 45 kasser ølglass og 75 kasser champagneglass svarer til 15 bytter fra planen med 60 av hver.
