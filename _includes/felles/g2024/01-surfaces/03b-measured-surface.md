::: {.lesson-jumps}
[Fra råverdi til høyde](#raw-height) · [To profiler](#grid-profiles) · [Kart og flate](#terrain-map) · [Høyeste punkt](#measured-peak)
:::

### Hvor ligger den høyeste delen av tomta? {#raw-height}

Vi skal planlegge en gangsti over en tomt. Vi har ingen formel for terrenget. Vi har bare disse 20 avlesningene. De er simulerte, og vi skal regne dem om til høyder over havet.

| $y$ / $x$ | 0 | 3 | 6 | 9 | 12 |
|:---|---:|---:|---:|---:|---:|
| **0**  | 12 | 20 | 35 | 30 | 45 |
| **4**  | 10 | 26 | 46 | 36 | 55 |
| **8**  | 5  | 4  | 30 | 44 | 60 |
| **12** | 2  | 11 | 33 | 51 | 72 |

Les avstandene i meter fra det sørvestre hjørnet. $x$ øker mot øst, $y$ mot nord. Mellom to **kolonner** er det 3 m. Mellom to **rader** er det 4 m. Hvilken rad følger sørkanten?

Et merke 10 m over havet gir råverdien 0. Hver enhet på skalaen betyr 1 cm opp. Denne sammenhengen mellom råverdi $r$ og høyde $z$ kalles en **kalibrering**. I meter får vi

$$
z=10+\frac{r}{100}.
$$

Gå 6 m øst og 4 m nord. Vi går to kolonner bort og én rad ned i tabellen. Råverdien er 46, så $f(6,4)=10+46/100=10{,}46$ m. Slik får vi en funksjon på et **diskret rutenett**. Hvert målepunkt har én høyde. Mellom punktene står spørsmålet åpent.

I Python teller vi fra null. `z[i, j]` betyr **rad først**, så kolonne. Stedet er (`x[j]`, `y[i]`). Her blir det `z[1, 2]`. Finn også `z[2, 1]` på papir. Hvor havner du hvis du bytter om indeksene?

Kjør vinduene i denne fanen ovenfra og ned. Bytt `i, j = 1, 2` til `i, j = 2, 1` og sjekk begge stedene.

```{.pyodide-python}
#| label: felles-surfaces-calibrate-grid
import numpy as np

x = np.array([0, 3, 6, 9, 12])  # m øst
y = np.array([0, 4, 8, 12])     # m nord
raa = np.array([[12, 20, 35, 30, 45],
                [10, 26, 46, 36, 55],
                [ 5,  4, 30, 44, 60],
                [ 2, 11, 33, 51, 72]])
z = 10 + raa/100
i, j = 1, 2
print("Rader og kolonner", z.shape)
print("Øst og nord (m)", x[j], y[i])
print("Høyde (m)", z[i, j])
```

Hvorfor kan vi velge kolonne 4, men ikke rad 4? Prøv det nordøstre hjørnet.

### To profiler gjennom samme punkt {#grid-profiles}

Tegn et kryss gjennom $(6,4)$ på kartet. Den vannrette streken følger raden med $y=4$. Den loddrette følger kolonnen med $x=6$. I begge tilfeller ser vi et [loddrett snitt av terrenget](#vertical-sections) når vi tegner høyden fra siden.

Langs raden starter profilen på $10{,}10$ m og ender på $10{,}55$ m. Skriv ned de fire høydene langs kolonnen. I Python betyr `:` «ta med alle» på den plassen. Hvor mange prikker får hver kurve?

```{.pyodide-python}
#| label: felles-surfaces-grid-profiles
import matplotlib.pyplot as plt

rad, kolonne = 1, 2
print("Fra vest (m)", z[rad, :])
print("Fra sør (m)", z[:, kolonne])
plt.plot(x, z[rad, :], "o-", label="Fra vest")
plt.plot(y, z[:, kolonne], "s--", label="Fra sør")
plt.xlabel("Avstand fra kanten (m)")
plt.ylabel("Høyde (m)")
plt.legend()
plt.show()
```

Finn høyden $10{,}46$ m på begge kurvene. Hvorfor leser du av to forskjellige avstander? Bytt bare `rad` til `0`. Hvilken kurve ligger i ro?

### Hvor på kartet ligger rad 0? {#terrain-map}

På kartet skal nord være opp. Øverst i tabellen står den sørligste raden. Pek ut hvor råverdien 2 må havne på kartet før du kjører koden.

`pcolormesh` gir hvert målepunkt en farge. `contour` anslår hvor terrenget krysser de valgte høydene. Mellom 10,26 og 10,46 m ligger 10,36 m midt imellom. Hvis bakken er rett her, krysser denne nivåkurven raden ved $x=3+3/2=4{,}5$ m.

```{.pyodide-python}
#| label: felles-surfaces-terrain-map
import numpy as np
import matplotlib.pyplot as plt

fig, ax = plt.subplots(figsize=(5, 4))
kart = ax.pcolormesh(x, y, z, shading="nearest", cmap="viridis")
fig.colorbar(kart, label="Høyde (m)")
linjer = ax.contour(x, y, z, levels=[10.2, 10.36, 10.5], colors="white")
ax.clabel(linjer, fmt="%.2f")
X, Y = np.meshgrid(x, y)
ax.scatter(X, Y, color="black", s=12)
ax.set(xlabel="Øst (m)", ylabel="Nord (m)", aspect="equal",
       xticks=x, yticks=y, xlim=(0, 12), ylim=(0, 12))
plt.show()
```

De svarte prikkene viser hvor vi målte. Ett fargefelt viser verdien ved nærmeste prikk. Bytt `10.36` til `10.40`. Hvilken vei flytter linjen seg mellom de to prikkene?

Se nå de samme punktene fra siden. `meshgrid` lager ett koordinatpar for hver høyde. Hvor venter du å se et søkk?

```{.pyodide-python}
#| label: felles-surfaces-terrain-surface
import numpy as np
import matplotlib.pyplot as plt

X, Y = np.meshgrid(x, y)
ax = plt.axes(projection="3d")
ax.plot_surface(X, Y, z, cmap="viridis", alpha=0.65)
ax.scatter(X, Y, z, color="black", depthshade=False)
ax.set(xlabel="Øst (m)", ylabel="Nord (m)", zlabel="Høyde (m)")
plt.show()
```

Høyden er strukket i figuren. Sammenlign tallene på aksene før du vurderer hvor bratt det er. Prøv å sette `alpha=0.15` for å se målepunktene tydeligere.

### Har vi funnet toppen? {#measured-peak}

Finn største og minste råverdi i tabellen. Regn om begge til meter. `np.argmax` finner plassen til den største verdien når vi leser rad for rad. `np.unravel_index` gjør plassen om til rad og kolonne. Hvilke koordinater skal komme ut?

```{.pyodide-python}
#| label: felles-surfaces-measured-peak
import numpy as np

plass = np.argmax(z)
i, j = np.unravel_index(plass, z.shape)
print("Rad og kolonne", i, j)
print("Øst og nord (m)", x[j], y[i])
print("Høyde (m)", z[i, j])
```

Bytt `argmax` med `argmin`. Kontroller plasseringen mot fargekartet.

Tenk deg nå en liten jordhaug midt mellom fire prikker. Den kan stikke opp over **alle** målingene uten å endre ett tall i tabellen. Selv en glatt tegning bygger på antakelser om det som ligger mellom punktene. Flere tegnede linjer gir oss ingen nye målinger.

Hvor ville du målt på nytt for å undersøke en slik haug? I [ukesoppgaven](#bike-readings) kan et søkk mellom punktene få betydning for hvor mye vann vi må fjerne.
