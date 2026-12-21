### Ta med romtemperaturen

Ved start er kaffen 60 grader varmere enn rommet. Jo større forskjellen er, desto raskere avgir kaffen varme. Vi antar at temperaturen synker med en fart som er proporsjonal med forskjellen, $T'(t)=-k\,(T(t)-20)$. Dette kalles **Newtons avkjølingslov**. Da minker forskjellen med samme prosent i hvert like langt tidsrom, og vi får modellen

$$
T(t)=20+60e^{-kt},\qquad k>0.
$$

Tiden $t$ måles i minutter, og **avkjølingsraten** $k$ måles i inverse minutter. En større $k$ betyr raskere avkjøling. Ved $t=0$ får vi 80 uansett hvilken verdi vi velger for $k$. Når tiden blir stor, nærmer temperaturen seg 20.

### Et første anslag med kalkulator

Ved ti minutter er målingen 42 °C. Hva måtte $k$ ha vært for at kurven skulle gå akkurat gjennom det punktet?

$$
\begin{aligned}
42 &= 20+60e^{-10k},\\
22/60 &= e^{-10k},\\
\ln(22/60)&=-10k.
\end{aligned}
$$

Vi får $k=-\ln(22/60)/10\approx0{,}1003$. Ved fem minutter ville det samme regnestykket gitt $-\ln(37/60)/5\approx0{,}0967$. Målingene gir litt forskjellige svar.

La oss prøve $k=0{,}10$ på målingen etter fem minutter. Modellen gir $20+60e^{-0{,}5}\approx56{,}39$. Avviket er omtrent $-0{,}61$ grader. Bidraget til kvadratsummen er dermed omtrent $0{,}61^2\approx0{,}37$. Gjør det samme ved ti minutter. Hva bidrar den første målingen med, uansett hvilken rate du velger?

### Finn en kurve som passer

Prøv $k=0{,}05$, så $0{,}10$ og $0{,}15$. Hvilken rate gir minst kvadratsum når alle målingene teller med?

```{.pyodide-python}
#| label: optimisation-models-cooling-rate
import numpy as np

t = np.array([0, 5, 10, 15, 20])
maalt = np.array([80, 57, 42, 33, 28])
k = 0.05
avvikene = 20 + 60*np.exp(-k*t) - maalt
print("Avvik:", avvikene.round(2))
print("Kvadratsum:", round(sum(avvikene**2), 2))
```

Figuren viser det første forsøket, med $k=0{,}05$. Hvorfor ligger kurven for høyt? Prøv `k = 0.10` i tegnekoden under figuren. `ax.axhline` markerer romtemperaturen med en vannrett linje.

![](/_includes/optimisation/g/04-models/kopp.webp){width=400 fig-alt="Med k lik 0,05 ligger modellens temperatur over alle målingene etter start."}

```{.pyodide-python}
#| label: optimisation-models-coffee-curve
import numpy as np
import matplotlib.pyplot as plt

t = np.array([0, 5, 10, 15, 20])
maalt = np.array([80, 57, 42, 33, 28])
k = 0.05

def temperatur(t, k):
    return 20 + 60*np.exp(-k*t)

avvikene = temperatur(t, k) - maalt
print("Sum av kvadrerte avvik:", round(sum(avvikene**2), 2))
tid = np.linspace(0, 35, 141)
fig, ax = plt.subplots()
ax.scatter(t, maalt, color="black", label="Målinger", zorder=3)
ax.plot(tid, temperatur(tid, k), label="Modell")
ax.axhline(20, color="grey", linestyle="--", label="Romtemperatur")
ax.set(xlabel="Tid (min)", ylabel="Temperatur (°C)")
ax.legend()
plt.show()
```

### Hva er det som er ikke-lineært?

Her står det ukjente tallet $k$ **i eksponenten**. Vi kan ikke lage en kolonne med kjente tall som vi bare ganger med $k$ for å få modellens bidrag. Dette er et eksempel på **ikke-lineær minste kvadraters metode**. Vi må fremdeles finne den minste kvadratsummen. Det er måten vi leter på som endrer seg.
