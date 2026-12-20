### Nær nok til å stoppe

Hvis avstanden halveres ved hvert steg, kan vi komme svært nær bunnen før vi treffer den nøyaktig. Vanligvis kjenner vi heller ikke bunnpunktet på forhånd. Hva kan vi måle i punktet der vi står?

På skålen $f(x,y)=(x-2)^2+(y+1)^2+5$ blir bakken slakere mot bunnen. Vi måler lengden til gradienten med Pytagoras. Skriver vi gradienten som $(g_x,g_y)^T$, er lengden

$$
\|\nabla f\|=\sqrt{g_x^2+g_y^2}.
$$

I $(3,2)$ er lengden $\sqrt{2^2+6^2}=\sqrt{40}\approx6{,}32$. Vi vil stoppe når den er mindre enn $0{,}01$. Denne grensen kaller vi **toleransen**.

### Prøv en strengere toleranse

Vi sjekker lengden før hvert steg. `break` avslutter løkken. For å unngå at vi fortsetter i det uendelige, setter vi også en grense på 30 steg. Prøv først `tol = 0.001` og deretter `alfa = 1`.

```{.pyodide-python}
#| label: optimisation-descent-stopping-tolerance
from math import sqrt

x, y = 3, 2
alfa = 0.25
tol = 0.01
maks_steg = 30

for k in range(maks_steg + 1):
    gx, gy = 2*x - 4, 2*y + 2
    gradientlengde = sqrt(gx**2 + gy**2)
    if gradientlengde < tol:
        print("Liten gradient etter", k, "steg")
        break
    if k == maks_steg:
        print("Nådde grensen for antall steg")
        break
    x = x - alfa*gx
    y = y - alfa*gy

print("Punkt", x, y, "  Gradientlengde", gradientlengde)
```

### Hvor kommer de ti stegene fra?

Avstanden til bunnen halveres i hvert steg når $\alpha=1/4$. Det samme skjer med begge komponentene i gradienten. Etter $k$ steg er lengden derfor $\sqrt{40}/2^k$. La oss prøve de to siste stegene for hånd.

| Antall steg | Gradientlengde | Under 0,01? |
|:---|:---|:---|
| 9 | $\sqrt{40}/512\approx0{,}0124$ | Nei |
| 10 | $\sqrt{40}/1024\approx0{,}0062$ | Ja |

Med de opprinnelige tallene stopper vi etter 10 steg. Da er gradientlengden omtrent $0{,}0062$. Vi kontrollerer også startpunktet, så den første sjekken skjer når `k` er null. Med $\alpha=1$ når vi grensen på 30 steg uten å oppfylle toleransen.

En liten gradient forteller at terrenget er nesten flatt akkurat her. Det kan også skje på en topp eller i et sadelpunkt. Derfor må vi til slutt undersøke hva slags punkt vi har funnet.
