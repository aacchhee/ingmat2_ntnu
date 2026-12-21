### Finn ett tall vi kan velge fritt

Sett hytta i origo og la veien følge linjen $x+y=2$. Vi måler begge koordinatene i kilometer. Et punkt på veien har avstand $\sqrt{x^2+y^2}$ til hytta. Vi kan like gjerne minimere **kvadratet** av avstanden. Når avstanden øker, øker også kvadratet.

- Målfunksjonen er $f(x,y)=x^2+y^2$.
- Kravet $x+y=2$ er en **bibetingelse**. Bare punkter som oppfyller kravet er tillatt.

[**Følg veien i to bilder.**]{#along-road} På kartet ser du veien og en sirkel med sentrum ved hytta. I romfiguren er høyden lik kvadratet av avstanden. Flytt punktet langs veien. Hvor er du lavest på den markerte kurven? Hvor mange steder treffer sirkelen veien da?

{{< include /_includes/optimisation/g/05-constraints/road.html >}}

Vi kan velge $x$ fritt. Da er $y=2-x$ bestemt. Sett inn og fullfør kvadratet,

$$
\begin{aligned}
f(x,2-x)&=x^2+(2-x)^2\\
&=2(x-1)^2+2.
\end{aligned}
$$

Det minste mulige kvadratet av avstanden er 2. Punktet er $(1,1)$ og avstanden er $\sqrt 2$ km.

### Sammenlign tre plasseringer

Flytter vi oss fra $x=1$ til $x=1{,}5$, må vi samtidig gå fra $y=1$ til $y=0{,}5$. Avstanden i andre blir $1{,}5^2+0{,}5^2=2{,}5$. I figuren over må du ta kvadratroten for å komme fra høyden i skålen til avstanden på kartet.

| Punkt på veien | Kvadrert avstand (km²) | Avstand (km) |
|:---|---:|---:|
| $(0,2)$ | 4 | 2,00 |
| $(1,1)$ | 2 | 1,41 |
| $x=1{,}5$, $y=0{,}5$ | 2,5 | 1,58 |

Velg `x = 1.5` og sjekk radiusen mot tabellen. De tre linjene med `ax.plot` tegner veien, sirkelen og linjestykket fra hytta til veien. `aspect="equal"` gir samme målestokk på begge aksene.

```{.pyodide-python}
#| label: optimisation-constraints-road-distance
import numpy as np
import matplotlib.pyplot as plt

x = 0
y = 2-x
avstand = np.sqrt(x**2 + y**2)
print("Avstand i km:", avstand)

v = np.linspace(0, 2*np.pi, 301)
fig, ax = plt.subplots()
ax.plot([-1, 3], [3, -1], label="Vei")
ax.plot(avstand*np.cos(v), avstand*np.sin(v), "--", label="Samme avstand")
ax.plot([0, x], [0, y], "ko-", label="Fra hytta til veien")
ax.set(xlabel="x (km)", ylabel="y (km)", aspect="equal")
ax.legend()
plt.show()
```

### Hva skjer i det beste punktet?

Når radius er for stor, treffer sirkelen veien i to punkter. Ved den minste mulige radiusen tangerer sirkelen veien. For en enda mindre radius kommer sirkelen aldri fram til veien. Denne observasjonen gir oss en metode som også virker når det er vanskelig å løse kravet for $y$.
