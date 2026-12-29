::: {.lesson-jumps}
[Fire naboer](#grid-neighbours) · [Et nytt punkt](#height-prediction) · [Stigning langs en sti](#path-slope) · [To ruter](#compare-routes)
:::

### Hvilken vei stiger bakken? {#grid-neighbours}

Vi skal legge en gangsti fra $P=(3,4)$ på [tomta fra kapittel 1](felles-01-surfaces.qmd#measured-surface). Vi måler $x$ mot øst og $y$ mot nord, begge i meter. Her ser du høyden i startpunktet og i de fire naboene vi trenger. Høydene er simulerte målinger i meter over havet.

| $y$ / $x$ | 0 | 3 | 6 |
|:---|---:|---:|---:|
| **0** | | 10,20 | |
| **4** | 10,10 | **10,26** | 10,46 |
| **8** | | 10,04 | |

Legg en finger på $P$. Finn naboene rett vest og øst. Det er 3 m til hver av dem. Fra vest til øst stiger bakken 36 cm på 6 m. Gjør så det samme fra sør til nord. Nå er det 4 m på hver side.

$$
\begin{aligned}
f_x(P)&\approx\frac{10{,}46-10{,}10}{2\cdot3}=0{,}06,\\
f_y(P)&\approx\frac{10{,}04-10{,}20}{2\cdot4}=-0{,}02.
\end{aligned}
$$

Begge tallene er i meter per meter. Vi anslår 6 % opp mot øst og 2 % ned mot nord. Husk at nord ligger **nedover i tabellen**.

Vi har brukt [sentraldifferansen](#slope-measurements) to ganger. Fra `z[i, j]` går vi én kolonne til hver side for å finne $f_x$ og én rad til hver side for å finne $f_y$. `dx` og `dy` er avstandene mellom nabopunkter.

Det første vinduet viser hele måletabellen. Kjør vinduene i rekkefølge. Hvilket fortegn får hver komponent når du flytter deg én kolonne østover til `j = 2`? Regn først, prøv så i koden.

```{.pyodide-python}
#| label: felles-partials-grid-gradient
import numpy as np

z = np.array([[10.12, 10.20, 10.35, 10.30, 10.45],
              [10.10, 10.26, 10.46, 10.36, 10.55],
              [10.05, 10.04, 10.30, 10.44, 10.60],
              [10.02, 10.11, 10.33, 10.51, 10.72]])
dx, dy = 3, 4
i, j = 1, 1
gx = (z[i, j+1] - z[i, j-1]) / (2*dx)
gy = (z[i+1, j] - z[i-1, j]) / (2*dy)
print("Øst og nord (m/m)", round(gx, 3), round(gy, 3))
```

Ved sørkanten mangler naboen i sør. Bruker du `i = 0`, henter `i-1` den **siste** raden i Python. Du får et tall, men avstanden og retningen blir feil. Her trenger vi et indre punkt med like langt til hver nabo langs samme akse.

Gå tilbake til `i, j = 1, 1` og kjør på nytt. Anslaget for gradienten peker mot sørøst. På et tangentplan stiger vi raskest langs denne pila fordi [skalarproduktet](#gradient-field) er størst når retningene er like. Men den største målte høyden ligger **nordøst** for oss. Bakken kan skifte helning på veien. Pila forteller bare om nærområdet.

### Kan vi forutsi en ny måling? {#height-prediction}

Vi går 30 cm øst og 40 cm nord fra $P$. Begge koordinatene endrer seg. Bruk [tangentplanet](#direction) med de to stigningene vi nettopp anslo.

$$
\begin{aligned}
f(x+h,y+k)&\approx f(x,y)+f_xh+f_yk,\\
\Delta z&\approx 0{,}06\cdot0{,}3-0{,}02\cdot0{,}4\\
&=0{,}010\ \text{m}.
\end{aligned}
$$

Vi venter altså en økning på 1 cm. Her er $h$ og $k$ **turen vi vil undersøke**. `dx` og `dy` i det første vinduet er fortsatt 3 og 4 m.

**Prøv selv.** Erstatt `pass` med én linje som starter med `return`. Funksjonen skal gi den nye høyden i meter, med starthøyden medregnet. Før du fyller inn linjen, skriver Python `None`. Hva bør du få med `h = 0`?

```{.pyodide-python}
#| label: felles-partials-predict-height
#| task: "Fullfør ny_hoyde slik at tangentplanet gir høyden i meter etter h meter øst og k meter nord. Bruk starthøyden og gradienten fra første vindu. Kontroller fortegn og enheter."
#| feedback-policy: measurement-study
def ny_hoyde(start, gx, gy, h, k):
    pass

h, k = 0.3, 0.4
print("Anslag (m)", ny_hoyde(z[1, 1], gx, gy, h, k))
```

Sett `h` tilbake til `0.3` og skriv ned anslaget før du går videre.

#### Kontroll på et nytt sted

Vi måler høyden i meter tre ganger i $(3{,}3,\,4{,}4)$. Punktet ligger mellom rutelinjene. Ingen av disse målingene inngikk i starthøyden eller i de fire naboene.

| Måling | 1 | 2 | 3 |
|:---|---:|---:|---:|
| m | 10,25 | 10,27 | 10,28 |

Sammenlign økningen du ventet med forskjellen mellom høyeste og laveste avlesning. Når avlesningene spriker mer enn den ventede endringen, er det vanskelig å bekrefte stigningen med én måling. I [kapittel 4](felles-04-taylor.qmd#prediction-errors) undersøker vi også et punkt lenger unna.

### Stigning langs en sti {#path-slope}

To forslag til sti går fra $P=(3,4)$ til $Q=(12,8)$. Alle svingene ligger i målepunkter. Tegn rutene på et ark. Hvilken har den bratteste motbakken?

| Sti | Sving 1 | Sving 2 |
|:---|:---|:---|
| A | $(6,8)$ | $(9,8)$ |
| B | $(6,4)$ | $(9,4)$ |

Første del av A har retningsvektor $(3,4)$. Den **vannrette** lengden er $\sqrt{3^2+4^2}=5$ m. Høydeforskjellen er bare $10{,}30-10{,}26=0{,}04$ m. Vi trenger to ulike regnestykker.

- **Ved start** bruker vi enhetsvektoren $(3/5,4/5)$. Den retningsderiverte anslås til $0{,}06\cdot3/5-0{,}02\cdot4/5=0{,}02$, altså 2 %.
- **Over hele første del** får vi i gjennomsnitt $0{,}04/5=0{,}008$, altså 0,8 %.

Hvorfor kan begge svarene være rimelige? Prøv også første del av B. Bytt bare `tur` til `(3, 0, 10.46)`.

```{.pyodide-python}
#| label: felles-partials-path-direction
from math import sqrt

tur = (3, 4, 10.30)  # øst, nord og slutthøyde i meter
a, b, slutt = tur
lengde = sqrt(a**2 + b**2)
nx, ny = a/lengde, b/lengde
lokal = gx*nx + gy*ny
snitt = (slutt - z[1, 1])/lengde
print("Ved start (%)", round(100*lokal, 2))
print("Hele første del (%)", round(100*snitt, 2))
```

### Hvilken sti har den bratteste kneika? {#compare-routes}

Begge stiene stiger til sammen 34 cm fra start til slutt og er $5+3+3=11$ m lange på kartet. Gjennomsnittet blir dermed omtrent 3,1 % for begge. En kort, bratt kneik kan likevel gjøre det tungt å skyve en vogn.

Finn de fire høydene for hver sti i `z` i det første vinduet. Koden bruker `np.diff` til å trekke hver høyde fra den neste. Sjekk den andre delen av B for hånd. Hvor i utskriften venter du et negativt tall?

```{.pyodide-python}
#| label: felles-partials-route-slopes
import numpy as np
import matplotlib.pyplot as plt

avstand_A = np.array([0, 5, 8, 11])  # meter fra start langs stien
avstand_B = np.array([0, 3, 6, 11])
profil_A = np.array([z[1, 1], z[2, 2], z[2, 3], z[2, 4]])
profil_B = np.array([z[1, 1], z[1, 2], z[1, 3], z[2, 4]])

def bakker(avstand, profil):
    return 100 * np.diff(profil) / np.diff(avstand)

for navn, s, profil in [("A", avstand_A, profil_A), ("B", avstand_B, profil_B)]:
    prosent = bakker(s, profil)
    print(navn, np.round(prosent, 2), "Brattest opp (%)", round(max(prosent), 2))
    plt.plot(s, profil, "o-", label=navn)

plt.xlabel("Vannrett avstand langs stien (m)")
plt.ylabel("Høyde (m)")
plt.legend()
plt.show()
```

Hvilken sti ville du valgt ut fra de tre delene? Prøv å heve første sving på B med 5 cm. Legg inn `profil_B[1] += 0.05` like etter linjen som lager `profil_B`. Hvilke to stigningstall endrer seg, og hva skjer med gjennomsnittet for hele turen?

Strekene mellom prikkene er rette fordi vi tegnet dem slik. Et parti på en halv meter kan være brattere enn alle tre delene. Hvor ville du lagt inn ett ekstra målepunkt før du ga et råd?
