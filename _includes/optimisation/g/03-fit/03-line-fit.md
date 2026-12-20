### Fra tider til ligninger

For temperaturene gir hver måling én ligning $at_i+b=T_i$. Her betyr $t_i$ tiden for måling nummer $i$ og $T_i$ den målte temperaturen. Raden med tallene foran $a$ og $b$ blir derfor $[t_i,1]$. For fem målinger minimerer vi

$$
S(a,b)=\sum_{i=1}^{5}(at_i+b-T_i)^2.
$$

Når vi deriverer med hensyn på $a$, får hvert avvik en faktor $2t_i$. For $b$ får vi bare faktoren 2. Vi setter begge de deriverte lik null og deler på 2. I den første ligningen får vi ett ledd $t_i(at_i+b-T_i)$ per måling. For eksempel gir målingen ved tre minutter $3(3a+b-3)=9a+3b-9$.

### Hvor kommer tallene fra?

Vi samler tallene foran $a$ og $b$ og flytter måleverdiene over på høyre side. For å slippe å holde alle summene i hodet lager vi en tabell.

| $t_i$ | $T_i$ | $t_i^2$ | $t_i T_i$ |
|---:|---:|---:|---:|
| 1 | 1 | 1 | 1 |
| 2 | 1 | 4 | 2 |
| 3 | 3 | 9 | 9 |
| 4 | 2 | 16 | 8 |
| 5 | 3 | 25 | 15 |
| **15** | **10** | **55** | **35** |

Nederste rad er summene. Første ligning bruker summene av $t_i^2$, $t_i$ og $t_iT_i$. I den andre tar vi hvert avvik én gang. Da får $b$ koeffisienten 5 fordi vi har fem målinger.

$$
\begin{aligned}
55a+15b&=35,\\
15a+5b&=10.
\end{aligned}
$$

Tre ganger den andre ligningen gir $45a+15b=30$. Trekk dette fra den første. Da forsvinner $b$ og vi står igjen med $10a=5$, altså $a=0{,}5$. Sett inn i den andre ligningen. Vi får $7{,}5+5b=10$, så $b=0{,}5$.

Her har $A$ radene $[t_i,1]$, så den ene kolonnen er tidene og den andre bare enere. Kolonnene er lineært uavhengige så lenge ikke alle tidene er like. Fra fane 3.2 vet vi da at $a=b=0{,}5$ gir den minste kvadratsummen, og at ingen andre verdier gir like liten sum.

### Hva om den siste målingen var 4?

Hvilke to summer i tabellen endrer seg? Prøv å forutsi hvilken vei linjen vil vippe, og endre så det siste tallet i `maalt` fra 3 til 4.

```{.pyodide-python}
#| label: optimisation-fit-normal-equations
import numpy as np

maalt = [1, 1, 3, 2, 3]
A = [[1, 1], [2, 1], [3, 1], [4, 1], [5, 1]]
a, b = np.linalg.lstsq(A, maalt, rcond=None)[0]
print("a og b:", round(a, 2), round(b, 2))
print("Etter seks minutter:", round(6*a+b, 2))
```

Vi tegner målingene som punkter og den tilpassede linjen som en strek. I koden lager `np.column_stack` matrisen `A` av to kolonner: tidene i `t` og like mange enere fra `np.ones(len(t))`. Da får `A` de riktige radene $[t_i,1]$ også når du endrer tidene. Kjør først med den opprinnelige måleserien. Endre så siste måling fra 3 til 4. Hvilken del av linjen flytter seg mest?

```{.pyodide-python}
#| label: optimisation-fit-fitted-line
import numpy as np
import matplotlib.pyplot as plt

t = np.array([1, 2, 3, 4, 5])
maalt = np.array([1, 1, 3, 2, 3])
A = np.column_stack([t, np.ones(len(t))])
a, b = np.linalg.lstsq(A, maalt, rcond=None)[0]

tid = np.linspace(0, 6, 61)
plt.plot(t, maalt, "o")
plt.plot(tid, a*tid+b)
plt.xlabel("Tid (min)")
plt.ylabel("Temperatur (°C)")
plt.show()
```

### Måling eller anslag?

Den første linjen er $T(t)=0{,}5t+0{,}5$, med kvadratsum $1{,}5$. Ved fire minutter gir modellen $2{,}5$ grader, selv om målingen var 2. Når den siste målingen øker med én grad, endres linjen til $T(t)=0{,}7t+0{,}1$. Anslaget ved seks minutter flytter seg fra $3{,}5$ til $4{,}3$ grader.

Begge anslagene ved seks minutter ligger utenfor tidsrommet vi målte i. Dette kalles **ekstrapolasjon**. En god tilpasning til de fem punktene sier lite om hvor lenge oppvarmingen fortsetter i samme tempo.
