### Fra en prøve til alle kombinasjoner

Vi kan merke en plate med farge fra $F=\{\text{blå},\text{gul}\}$ og legge den i rom fra $R=\{1,2,3\}$. Ett valg er et **ordnet par**, for eksempel $(\text{blå},2)$. Det kartesiske produktet $F\times R$ består av alle slike par. For hver farge har vi tre valg. Produktregelen gir $2\cdot3=6$. Hvis gul bare kan ligge i rom 1, summerer vi to grupper som ikke overlapper. Sumregelen gir $3+1=4$.

Skriv de fire parene. Hvilket par kommer sist i utskriften? Bytt rekkefølge på løkkene. Endrer det hvilke par vi får?

```{.pyodide-python}
#| label: discrete-sets-enumerate
for farge in ["blå", "gul"]:
    for rom in [1, 2, 3]:
        par = (farge, rom)
        if farge == "blå" or rom == 1:
            print(par)
```

### Tre biter beskriver én plate

En **bit** er 0 eller 1. La et ordnet trippel $(a,b,c)$ angi medlemskap i $A,B,C$ i den rekkefølgen. Plate 2 blir $(1,0,1)$. Hvilken kode får plate 4? Bytt én bit om gangen. Finn en kode som ingen plate har, og en kode som flere plater deler.

{{< include /_includes/discrete/g2024/01-sets/bits.html >}}

Alle mulige koder danner $\{0,1\}^3$. Vi har to valg tre ganger, altså åtte koder. Det kan finnes koder som ingen av de åtte platene har. En tuppel i Python beholder rekkefølgen. `True` og `False` kan brukes for 1 og 0.

Tell tillatte koder før du kjører. `product` gjør samme jobb som tre løkker. Bytt ut `or` med `and`. Hvilke koder mister du?

```{.pyodide-python}
#| label: discrete-sets-codes
from itertools import product

for a, b, c in product([0, 1], repeat=3):
    tillatt = (a or b) and not c
    print((a, b, c), bool(tillatt))
```

**Potensmengden** $\mathcal P(S)$ består av alle delmengder av $S$. For $S=\{A,B\}$ får vi $\{\varnothing,\{A\},\{B\},\{A,B\}\}$. Hver plass i en binær tuppel sier om et element er med. Hver delmengde gir én kode og omvendt. Dermed er $|\mathcal P(S)|=2^{|S|}$ for endelige $S$.

```{.math-exercise}
#| label: discrete-sets-empty
#| field-labels: Antall delmengder
Hvor mange delmengder har $\varnothing$? _[1]
```

I [neste kapittel](discrete-02-logic.qmd) skal vi bruke én rad per kode til å undersøke et krav.
