### Et krav som er lett å overse

Antall kasser kan ikke være negativt, så nedre grense 0 passer for $x$ og $y$. Andre størrelser kan være negative. La $z$ være antall kg plast som fabrikken selger. Når fabrikken kjøper plast, er $z$ negativ.

Anta at fabrikken kan kjøpe og selge plast for 0,50 kr per kg. Plasten som går til glass, og plasten som selges, er til sammen lageret på 1800 kg. Det gir likheten $20x+12y+z=1800$. Inntekten blir $25x+20y+0{,}50z$.

Start i planen $(45,75)$ fra fane 6.3, der $z=0$. Hvert bytte fra én kasse champagneglass til én kasse ølglass krever 8 kg mer plast og gir 5 kr mer. Den ekstra plasten koster $8\cdot 0{,}50=4$ kr, så fabrikken tjener 1 kr på hvert bytte. Etter 75 bytter lager den 120 kasser ølglass. Da bruker den 2400 kg plast og må kjøpe 600 kg, så $z=-600$. Inntekten blir $2625+75=2700$ kr.

En likhet skrives med `A_eq` og `b_eq`. Med tre variabler får hver rad tre tall, så plasskravet blir `[1, 1, 0]`. Hver variabel får nå sitt eget par med nedre og øvre grense. Kjør først koden slik den står. Bytt deretter det siste paret til `(0, None)`. Hva skjer med inntekten?

```{.pyodide-python}
#| label: optimisation-linear-free-variable
from scipy.optimize import linprog

grenser = [(0, None), (0, None), (None, None)]
svar = linprog([-25, -20, -0.50],
               A_ub=[[1, 1, 0]], b_ub=[120],
               A_eq=[[20, 12, 1]], b_eq=[1800],
               bounds=grenser, method="highs-ipm")
if svar.success:
    print("x, y og z", svar.x)
    print("Største inntekt i kr", -svar.fun)
else:
    print(svar.message)
```

Med $z\ge 0$ kan fabrikken bare selge plast. Løseren finner da planen $(45,75)$ med 2625 kr. Den sier ikke fra om at et kjøp ville gitt mer. Standardgrensen i `linprog` er 0 nedentil for alle variabler. Vi må derfor skrive `(None, None)` for en variabel som kan ha begge fortegn.
