### Se på temperaturfallet

Her er et tenkt forsøk i et rom som holder 20 °C. Det er lite kaffe i den tynne koppen, så avkjølingen går raskt. En full kopp bruker flere ganger så lang tid på å kjøles ned.

| Tid i minutter | 0 | 5 | 10 | 15 | 20 |
|:---|---:|---:|---:|---:|---:|
| Temperatur i °C | 80 | 57 | 42 | 33 | 28 |

De første fem minuttene faller temperaturen 23 grader. De siste fem faller den 5 grader. Vi vil prøve en rett linje $T(t)=at+b$ og en parabel $T(t)=at^2+bt+c$. Bokstavene viser til egne koeffisienter i hver modell.

### Prøv to modeller

I [forrige kapittel](optimisation-03-fit.qmd#line-fit) brukte vi raden $[t,1]$ for en linje. For en parabel trenger vi $[t^2,t,1]$. Se for eksempel på målingen ved 5 minutter. Setter vi inn $t=5$ i $at^2+bt+c=57$, får vi $25a+5b+c=57$. Da blir raden $[25,5,1]$. Hva blir raden når $t=0$?

Se først på de fem målepunktene. Følg så kurvene videre til 35 minutter. I koden bruker vi `a_linje` og `b_linje` for å holde koeffisientene til linjen adskilt fra `a`, `b` og `c` i parabelen. Se etter de to linjene med `ax.plot`. Hva tror du skjer om du endrer siste måling fra 28 til 30 i `maalt`?

![](/_includes/optimisation/g/04-models/parabel.webp){width=430 fig-alt="Den rette linjen synker under romtemperaturen. Parabelen bøyer oppover etter måleperioden."}

```{.pyodide-python}
#| label: optimisation-models-line-or-parabola
import numpy as np
import matplotlib.pyplot as plt

t = np.array([0, 5, 10, 15, 20])
maalt = np.array([80, 57, 42, 33, 28])

# Én rad per måling: [t, 1] for linjen og [t**2, t, 1] for parabelen.
linjer = np.column_stack([t, np.ones(len(t))])
parabler = np.column_stack([t**2, t, np.ones(len(t))])

# Finn koeffisientene for hver modell.
a_linje, b_linje = np.linalg.lstsq(linjer, maalt, rcond=None)[0]
a, b, c = np.linalg.lstsq(parabler, maalt, rcond=None)[0]

tid = np.linspace(0, 35, 141)
fig, ax = plt.subplots()
ax.scatter(t, maalt, color="black", label="Målinger", zorder=3)
ax.plot(tid, a_linje*tid+b_linje, label="Linje")
ax.plot(tid, a*tid**2+b*tid+c, label="Parabel")
ax.axhline(20, color="grey", linestyle="--", label="Romtemperatur")
ax.set(xlabel="Tid (min)", ylabel="Temperatur (°C)")
ax.legend()
plt.show()
```

### Hva skjer utenfor måleperioden?

Linjen fortsetter nedover og går under romtemperaturen. Parabelen passer godt i måleperioden, men snur og begynner å stige. Ingen av delene passer med en kopp som står i ro i det samme rommet.

Begge beregningene er **lineære minste kvadraters problemer**. Selv om grafen til en parabel krummer, er $t^2$ kjent når vi har målt tiden. De ukjente $a,b,c$ står alle i første potens og ganges bare med kjente tall.
