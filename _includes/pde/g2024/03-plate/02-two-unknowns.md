### Når naboen også er ukjent

Vi lager en litt bredere plate. Tallene på kanten er gitt i °C. Vi skal finne verdiene $a$ og $b$ i de to indre punktene. Avstanden mellom nabopunkter er 1 cm.

![](/_includes/pde/g2024/03-plate/plate-points.svg){fig-alt="To nabopunkter a og b i midten. Over begge står 80, under begge 20. Venstre og høyre side holder 20 grader." width=391}

Punktet $a$ har tre kjente naboer med sum $20+80+20=120$. Den fjerde naboen er $b$. Derfor er $4a=120+b$. Skriv opp samme regel for $b$ og flytt begge ukjente til venstre.

$$
\begin{aligned}
4a-b&=120,\\
-a+4b&=120.
\end{aligned}
$$

Før du regner videre, se på symmetrien i figuren. Kan den ene ukjente verdien være høyere enn den andre?

### Én rad per ligning

Dette er et **lineært ligningssystem**. I `A` setter vi tallene foran $a$ og $b$ i hver ligning. Raden `[4, -1]` betyr $4a-b$. Python finner tallene som oppfyller begge ligningene samtidig.

```{.pyodide-python}
#| label: pde-plate-two-unknowns
import numpy as np

A = [[4, -1],
     [-1, 4]]
a, b = np.linalg.solve(A, [120, 120])
print("Indre temperaturer:", a, b)
print("Kontroll av venstre side:", 4*a-b, -a+4*b)
```

Begge temperaturene blir 40 grader. For punktet $a$ kan vi sjekke direkte at $(20+80+20+40)/4=40$. Prøv å senke temperaturen over $b$ fra 80 til 50. Da endrer du det **andre** tallet i listen `[120, 120]` til 90. Hvorfor endres også $a$?
