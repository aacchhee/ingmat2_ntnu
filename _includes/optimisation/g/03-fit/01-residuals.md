### Se på målingene

Vi måler temperaturen $T$ i grader celsius hvert minutt. Tiden $t$ er antall minutter siden vi startet.

| $t$ | 1 | 2 | 3 | 4 | 5 |
|:---|---:|---:|---:|---:|---:|
| Målt temperatur | 1 | 1 | 3 | 2 | 3 |

Vi prøver en modell $T(t)=at+b$. Vi velger **stigningstallet** $a$ i grader per minutt og **starttemperaturen** $b$ i grader. Med $a=0{,}5$ og $b=0$ gir modellen $T(3)=1{,}5$. Målingen var 3. Forskjellen mellom beregnet og målt verdi er $1{,}5-3=-1{,}5$. Denne forskjellen kaller vi et **avvik** eller en **residual**.

Ved Taylor-tilnærming skrev vi restleddet som eksakt verdi minus tilnærming. Her bruker vi fortegnskonvensjonen **modell minus måling**. Et negativt avvik betyr at modellen ligger for lavt. Fortegnet forsvinner når vi kvadrerer.

### Regn gjennom alle fem målingene

Vi beholder $a=0{,}5$ og $b=0$. I hver rad trekker vi målingen fra det modellen gir. Til slutt kvadrerer vi forskjellen.

| Minutt | Målt | Modell | Avvik | Kvadrat |
|---:|---:|---:|---:|---:|
| 1 | 1 | 0,5 | −0,5 | 0,25 |
| 2 | 1 | 1 | 0 | 0 |
| 3 | 3 | 1,5 | −1,5 | 2,25 |
| 4 | 2 | 2 | 0 | 0 |
| 5 | 3 | 2,5 | −0,5 | 0,25 |

Summen i siste kolonne er $0{,}25+2{,}25+0{,}25=2{,}75$. Målingen etter tre minutter står alene for det meste av summen.

![](/_includes/optimisation/g/03-fit/avvik.webp){width=405 fig-alt="Tre av fem målinger ligger over linjen. Det største avviket er 1,5 grader etter tre minutter."}

### Flytt linjen opp en halv grad

Når vi øker $b$ med en halv grad, øker alle de fem avvikene med en halv grad. De blir nå $0$, $0{,}5$, $-1$, $0{,}5$ og $0$. Kvadratsummen faller til $0{,}25+1+0{,}25=1{,}5$. Hva skjer hvis vi flytter linjen like langt én gang til?

Her starter vi med `b = 0.5`. `np.array` samler målingene i en talltabell, slik at `modell - maalt` trekker fra én måling om gangen. Prøv `b = 1`.

```{.pyodide-python}
#| label: optimisation-fit-squared-residuals
import numpy as np

t = np.array([1, 2, 3, 4, 5])
maalt = np.array([1, 1, 3, 2, 3])
b = 0.5
modell = 0.5*t + b
avvikene = modell - maalt
print("Avvik:", avvikene)
print("Kvadratsum:", sum(avvikene**2))
```

Tegnekoden starter med `b = 0` for å gjenskape figuren ved tabellen. `ax.vlines` tegner en loddrett strek fra hver måling til linjen. Endre `b` til `0.5` som i regneeksemplet over. Hvilke streker forsvinner?

```{.pyodide-python}
#| label: optimisation-fit-residual-plot
import numpy as np
import matplotlib.pyplot as plt

t = np.array([1, 2, 3, 4, 5])
maalt = np.array([1, 1, 3, 2, 3])
a = 0.5
b = 0
modell = a*t + b
avvikene = modell - maalt
print("Avvik:", avvikene)
print("Sum av kvadrerte avvik:", sum(avvikene**2))

fig, ax = plt.subplots()
ax.plot(t, modell, label="Modell")
ax.vlines(t, maalt, modell, color="tab:red", label="Avvik")
ax.scatter(t, maalt, color="black", label="Målinger", zorder=3)
ax.set(xlabel="Tid (min)", ylabel="Temperatur (°C)")
ax.legend()
plt.show()
```

### Hvorfor kvadrerer vi?

Med $b=0{,}5$ blir summen av avvikene null, selv om tre punkter ligger utenfor linjen. Positive og negative avvik kan oppheve hverandre. Kvadrerer vi hvert avvik først, teller begge fortegn med. Et dobbelt så stort avvik bidrar fire ganger så mye.

**Minste kvadraters metode** velger $a$ og $b$ slik at summen av de kvadrerte avvikene er minst mulig. Det er denne summen koden skriver ut. Vi må undersøke begge tallene, også stigningstallet, før vi vet hvilken linje som er best.
