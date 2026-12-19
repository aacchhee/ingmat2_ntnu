### Et krav som er lett å overse

Maksimer $-x-3y$ når $x+y=2$ og $y\ge 6$. Her kan $x$ være negativ. Ved å sette inn $x=2-y$ ser vi at målet blir $-2-2y$. Det avtar med $y$, så vi velger den minste tillatte verdien $y=6$. Da blir $x=-4$ og målverdien $-14$.

En likhet skrives med `A_eq` og `b_eq`. Hver variabel får nå sitt eget par med nedre og øvre grense. Kjør først koden slik den står. Bytt deretter det første paret til `(0, None)`. Hva sier løseren?

```{pyodide-python}
#| label: opti-g-linear-grenser
from scipy.optimize import linprog

grenser = [(None, None), (6, None)]
svar = linprog([1, 3], A_eq=[[1, 1]], b_eq=[2],
               bounds=grenser, method="highs-ipm")
if svar.success:
    print("Punkt", svar.x)
    print("Største verdi", -svar.fun)
else:
    print(svar.message)
```

Med $x\ge 0$ og $y\ge 6$ blir summen minst 6. Da er det umulig å oppfylle likheten. Standardgrensen i `linprog` er 0 nedentil for alle variabler. Vi må derfor skrive `(None, None)` for en variabel som er helt fri.
