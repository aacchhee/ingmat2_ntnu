### To typer skruer og tre maskiner

En skruefabrikk får 400 kr per parti av type 1 og 200 kr per parti av type 2. Hvert parti må gjennom tre maskiner. Tabellen viser tidsbruken i minutter. Vi kaller antall partier $x$ og $y$.

| Maskin | Type 1 | Type 2 | Tid tilgjengelig |
|:---|---:|---:|---:|
| A | 10 | 10 | 30 |
| B | 30 | 10 | 60 |
| C | 50 | 30 | 150 |

Vi vil maksimere $400x+200y$ under kravene

$$
\begin{aligned}
10x+10y&\le30,\\
30x+10y&\le60,\\
50x+30y&\le150.
\end{aligned}
$$

I tillegg skal $x$ og $y$ være ikke-negative **heltall**. Dette er et eksempel på **heltallsprogrammering**.

### Hva kan vi få til hvis vi deler partiene?

Legger vi heltallskravet til side, får vi flere planer å velge mellom. Dette kalles en **relaksasjon**. Den beste inntekten i relaksasjonen gir en øvre grense for heltallsproblemet.

For å finne en grense kan vi prise ett minutt på A og B til 10 kr og ett minutt på C til 0 kr. Da er tiden for et parti av type 1 verdt $10\cdot 10+10\cdot 30=400$ kr. For type 2 får vi $10\cdot 10+10\cdot 10=200$ kr. Prisene dekker begge produktene, så inntekten kan høyst bli

$$
300+600+0=900\text{ kr}.
$$

Planen med $x=1{,}5$ og $y=1{,}5$ bruker 30, 60 og 120 minutter og gir 900 kr. Den er best når partiene kan deles. Runder vi begge tall opp, krever $(2,2)$ for mye tid på alle tre maskinene. Planen bruker 40, 80 og 160 minutter. Runder vi begge ned, gir $(1,1)$ bare 600 kr. Kan vi gjøre det bedre?

### Fra seksten forsøk til tre regnestykker

Maskin B bruker 30 minutter per parti av type 1 og har bare 60 minutter. Da må $x$ være 0, 1 eller 2. Når $x$ er valgt, lønner det seg å ta så mange partier av type 2 som vi har tid til.

La oss ta $x=1$. Etter dette partiet er det igjen 20 minutter på A, 30 på B og 100 på C. Det gir plass til henholdsvis $20/10=2$, $30/10=3$ og $100/30\approx3{,}33$ partier av type 2. Alle tre maskinene må rekke jobben. Vi kan derfor lage høyst to hele partier til.

| $x$ | Største hele $y$ | Inntekt i kr |
|---:|---:|---:|
| 0 | 3 | 600 |
| 1 | 2 | 800 |
| 2 | 0 | 800 |

Sjekk siste rad. Hvilken maskin hindrer oss i å lage et parti av type 2 når $x=2$?

### Prøv alle hele partier

Maskin A har tid til høyst tre partier totalt. Det holder derfor å prøve tallene 0, 1, 2 og 3 for hver variabel. I Python gir `range(4)` akkurat disse fire tallene. For hvert valg av `x` prøver den indre løkken alle fire verdiene av `y`.

```{.pyodide-python}
#| label: optimisation-dual-integer-plans
print("x  y  inntekt i kr")
for x in range(4):
    for y in range(4):
        a = 10*x + 10*y
        b = 30*x + 10*y
        c = 50*x + 30*y
        if a <= 30 and b <= 60 and c <= 150:
            print(x, y, 400*x + 200*y)
```

**To planer er best.** Både $(1,2)$ og $(2,0)$ gir 800 kr. De bruker ulik maskintid, så det kan ha betydning hvilken vi velger hvis en ny ordre kommer inn. Hvilken plan lar oss bruke flest minutter på A til en ny ordre?

Vi kan også bevise at 800 kr er best uten å lese alle radene. For hele partier er inntekten $200(2x+y)$ et multiplum av 200. Det største slike tallet som ikke overstiger 900, er 800. Her er altså den beste heltallsverdien lavere enn den beste verdien for den lineære relaksasjonen.

### Sjekk svaret med linprog

`linprog` kan også kreve hele tall. Med `integrality=[1, 1]` må både $x$ og $y$ være heltall. Kjør koden. Hvilken av de to beste planene får du?

```{.pyodide-python}
#| label: optimisation-dual-integer-linprog
from scipy.optimize import linprog

svar = linprog([-400, -200],
               A_ub=[[10, 10], [30, 10], [50, 30]],
               b_ub=[30, 60, 150],
               bounds=(0, None), integrality=[1, 1])

x, y = svar.x
print("Partier av type 1 og type 2", x, y)
print("Største inntekt i kr", -svar.fun)
```

`linprog` finner 800 kr, men viser bare én av de to beste planene. Endre så `[1, 1]` til `[0, 0]`. Da kan partiene deles, og vi får relaksasjonen med 1,5 partier av hver type og 900 kr.
