### Hvilken dal havner vi i?

Se på Himmelblaus funksjon

$$
\begin{aligned}
f(x,y)={}&(x^2+y-11)^2\\
         &+(x+y^2-7)^2.
\end{aligned}
$$

Prøv $(3,2)$ for hånd. Begge parentesene blir null. Siden en sum av kvadrater aldri er negativ, har vi funnet et globalt minimumspunkt. Kan det finnes flere?

Kartet viser nivåkurver. De innerste kurvene omgir områder med små funksjonsverdier. Finn én dal i hver av de fire delene av kartet.

![](/_includes/optimisation/g/01-search/kart.webp){width=410 fig-alt="Nivåkurvene danner fire grupper rundt lave verdier, én i hver kvadrant."}

Her lager `plt.subplots()` en figur (`fig`) med et tegneområde (`ax`). `ax.contour` tegner kurvene i dette området. Tallene i `levels` er høydene vi har valgt. Siden høydeforskjellene varierer, kan vi ikke lese av hvor bratt det er bare ved å se på avstanden mellom kurvene. Prøv å tegne bare de to laveste nivåene ved å sette `levels=[1, 10]` i `ax.contour` og `levels=[10]` i `ax.clabel`.

```{.pyodide-python}
#| label: optimisation-search-contour-map
import numpy as np
import matplotlib.pyplot as plt

akse = np.linspace(-6, 6, 241)
x, y = np.meshgrid(akse, akse)
hoyder = (x**2 + y - 11)**2 + (x + y**2 - 7)**2

fig, ax = plt.subplots()
kurver = ax.contour(x, y, hoyder, levels=[1, 10, 40, 100, 200, 400])
ax.clabel(kurver, levels=[10, 40, 100, 200])
ax.set(xlabel="x", ylabel="y", aspect="equal")
plt.show()
```

Vi bruker `minimize` fra SciPy til et **lokalt søk**. Vi gir den et startpunkt og en funksjon som tar imot koordinatene som et par. I `x, y = punkt` går første tall til `x` og andre tall til `y`. Hvis du kjører notatboken i Jupyter, trenger du SciPy i tillegg til NumPy og Matplotlib. Før du kjører koden, velg hvilken dal du tror søket finner fra $(4,4)$. Prøv så $(-4,4)$, $(-4,-4)$ og $(4,-4)$.

```{.pyodide-python}
#| label: optimisation-search-scipy-minimize
from scipy.optimize import minimize

def f(punkt):
    x, y = punkt
    return (x**2 + y - 11)**2 + (x + y**2 - 7)**2

start = [4, 4]
svar = minimize(f, start)
print("Lyktes søket?", svar.success)
print("Punkt", svar.x)
print("Verdi", svar.fun)
```

| Startpunkt | $x$ ved slutten av søket | $y$ ved slutten av søket |
|:--|--:|--:|
| $(4,4)$ | $3$ | $2$ |
| $(-4,4)$ | $-2{,}805$ | $3{,}131$ |
| $(-4,-4)$ | $-3{,}779$ | $-3{,}283$ |
| $(4,-4)$ | $3{,}584$ | $-1{,}848$ |

Tabellen viser avrundede koordinater. Funksjonsverdiene før vi runder av, er svært nær null. Vi har vist at minsteverdien er null ved å sette inn $(3,2)$ nøyaktig. De fire søkene tyder på at denne verdien oppnås i fire ulike punkter. De avrundede koordinatene alene gir ikke noe bevis.

Med `minimize` er `svar.x` punktet løseren foreslår, og `svar.fun` er ett tall, verdien av målfunksjonen i det punktet. `svar.success` forteller om løseren nådde sitt eget stoppmål. Det er summen av kvadrater som forklarer hvorfor ingen kan komme under null. Når vi ikke kjenner en slik grense, er det særlig nyttig å prøve flere startpunkt og sammenligne svarene.

### Følg søket på kartet {#search-paths}

De fire startpunktene er markert med firkanter. De små prikkene viser punktene som løseren valgte underveis. Følg én farge om gangen fra firkanten til stjernen.

![](/_includes/optimisation/g/01-search/baner.webp){width=530 fig-alt="Fire søk starter i hvert sitt hjørne av kartet og ender i fire forskjellige bunner."}

Hva skjer hvis det første søket starter i $(0,0)$? Velg en dal før du prøver. Kjør først det korte søket i forrige vindu med `start = [0, 0]`. I illustrasjonen under kan du gjøre samme forsøk ved å bytte ut bare det første punktet i `starter`. Resten av koden er klar til bruk. Den tegner kartet og legger én bane oppå kartet for hvert startpunkt.

```{.pyodide-python}
#| label: optimisation-search-valley-paths
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import minimize

starter = [(4, 4), (-4, 4), (-4, -4), (4, -4)]

def f(punkt):
    x, y = punkt
    return (x**2 + y - 11)**2 + (x + y**2 - 7)**2

# Tegn bakgrunnen med de samme nivåkurvene for alle søkene.
akse = np.linspace(-5.5, 5.5, 201)
X, Y = np.meshgrid(akse, akse)
fig, ax = plt.subplots(figsize=(6, 6))
ax.contour(X, Y, f((X, Y)), levels=[1, 5, 20, 50, 100, 150, 200, 300],
           colors="0.72", linewidths=0.9)

# Tegn én bane om gangen, med firkant ved start og stjerne ved slutt.
for start in starter:
    bane = [start]
    # SciPy legger hvert nytt punkt i listen.
    svar = minimize(f, start, callback=bane.append)
    # Del punktene i én rad med x-verdier og én med y-verdier.
    x, y = np.array(bane).T
    linje, = ax.plot(x, y, ".-", lw=2)
    ax.plot(x[0], y[0], "s", color=linje.get_color())
    ax.plot(x[-1], y[-1], "*", color=linje.get_color(), ms=15)
ax.set(xlabel="x", ylabel="y", aspect="equal",
       title="Fra startpunkt (■) til bunn (★)")
plt.show()
```

Hver stjerne viser hvor et søk sluttet. Et søk kan finne en god løsning uten å besøke de andre dalene. Det er en grunn til å se på kartet før vi velger startpunkt. I neste kapittel undersøker vi hvordan vi selv kan velge retning og avstand fra ett punkt til det neste.
