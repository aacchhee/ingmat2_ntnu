### Hvor bør varmeelementet ligge?

En plate på 4 cm × 4 cm holdes på 20 °C langs alle fire kantene. Vi ønsker en temperatur på minst 30 °C i midten. Et lite varmeelement kan plasseres i ett av de ni indre punktene. I gittermodellen gir det $q=30$ °C/cm² i det valgte punktet og null ellers. Avstanden er 1 cm.

| Rad | Venstre | Midten | Høyre |
|:---|:---:|:---:|:---:|
| Øvre rad | 0 | 1 | 2 |
| Midtre rad | 3 | 4 | 5 |
| Nedre rad | 6 | 7 | 8 |

1. Skriv opp ligningene for punkt 0 og punkt 4 med elementet i punkt 0. Tegn inn naboene. Finn de samme to radene i koden.
2. Koden løser først problemet uten varmeelement. Kontroller at du får 20 °C overalt. Legg så til kildebidraget på riktig sted i `side`.
3. Sammenlign plasseringene 0, 1 og 4. Hvilke oppfyller temperaturkravet? Hvorfor trenger du bare disse tre forsøkene for å vurdere alle ni plasseringer?
4. Finn en verdi av $q$ som gir akkurat 30 °C i midten når elementet står i punkt 1. Prøv deg fram eller undersøk hva som skjer med **økningen over 20 grader** når du dobler $q$. Sjekk til slutt ligningen for punkt 4 for hånd.

Listen `naboer` inneholder bare indre naboer. For hvert punkt er resten av de fire naboene på kanten. `len(rad)` teller hvor mange indre naboer punktet har. Når `i = 0`, er `rad = [1, 3]`. Den indre løkken setter da inn $-1$ i kolonne 1 og 3. Hvor stort bidrag gir de to naboene på kanten?

```{.pyodide-python}
#| label: pde-plate-source-position
#| task: "En plate på 4 cm × 4 cm har 20 °C på alle kanter, h=1 cm og ni indre punkter. Sammenlign en varmekilde med q=30 °C/cm² i punkt 0, 1 eller 4. Hvilke gir minst 30 grader i midten? Finn q for 30 grader med kilden i punkt 1."
#| feedback-policy: pde-investigation
import numpy as np

naboer = [[1, 3],    [0, 2, 4],    [1, 5],
          [0, 4, 6], [1, 3, 5, 7], [2, 4, 8],
          [3, 7],    [4, 6, 8],    [5, 7]]
A = np.zeros((9, 9))
side = np.zeros(9)
for i in range(9):
    rad = naboer[i]
    A[i, i] = 4
    for j in rad:
        A[i, j] = -1
    side[i] = 20*(4-len(rad))

plass = 0
q = 30
h = 1
# Legg til bidraget fra varmeelementet her
u = np.linalg.solve(A, side)
print(u.reshape(3, 3))
print("Temperatur i midten:", u[4])
```

Gittermodellen fordeler varmen fra elementet over en rute på $h\times h$ rundt punktet. Har elementet fast effekt, er bidraget $qh^2$ det samme for alle $h$. Halverer du $h$, må $q$ derfor bli fire ganger så stor. Et finere gitter på samme plate beskriver da et mindre element med samme effekt, og temperaturen rett ved elementet blir høyere.

Her har vi regnet på temperaturen etter lang ventetid. I [neste uke](pde-04-rod.qmd#euler) skal vi følge oppvarmingen og avkjølingen underveis.
