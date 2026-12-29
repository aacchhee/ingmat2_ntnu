### Fra å lese til å konvertere

Nå er tilstanden filens **format**. Hver pil viser en lovlig handling. Alle de fire formatene er tillatt. Målet er $D$.

$$
A \rightleftarrows B\qquad C\rightleftarrows D
$$

Alle tilstander har en utgående pil. Betyr det at vi kan komme fra $A$ til $D$? Før fingeren langs pilene. Etter hvert steg fra $A$ befinner vi oss fortsatt i $\{A,B\}$. Denne egenskapen kalles en **invariant**. Den utelukker $D$ uansett hvor lenge vi fortsetter.

En tabell med alle lovlige handlinger gir et endelig bevis for at hver rad har et valg, dersom tabellen gjengir reglene riktig og dekker hele domenet. Hvilken av disse forutsetningene kan koden selv kontrollere?

```{.pyodide-python}
#| label: discrete-proof-actions
formater = ["A", "B", "C", "D"]
piler = {("A", "B"), ("B", "A"), ("C", "D"), ("D", "C")}

def lovlig(fra, til):
    return (fra, til) in piler

for f in formater:
    print(f, any(lovlig(f, g) for g in formater))
```

Fjern pilen fra $B$ til $A$. Forutsi hvilken rad som endres. Sett pilen tilbake og legg til $B\to C$. Endres utskriften nå? Tegn en vei til målet. I [kapittel 5](discrete-05-graphs.qmd#search) undersøker vi alle veiene systematisk.

```{.math-exercise}
#| label: discrete-proof-arrows
#| field-labels: Antall startformater
De eneste pilene er $A\to B$, $B\to A$, $C\to D$ og $D\to C$. Fra hvor mange startformater kan vi nå $D$ med høyst to steg, medregnet null steg? _[2]
```
