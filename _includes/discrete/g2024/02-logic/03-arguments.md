### Hva kan vi slutte fra en publisering?

Et argument er **gyldig** hvis konklusjonen er sann i hver rad der alle premissene er sanne. Med premissene $r\to\neg s$ og $r$ kan vi slutte $\neg s$. Fra $\neg s$ alene kan vi ikke gå motsatt vei. Raden $r=0,s=0$ gjør begge premissene $r\to\neg s$ og $\neg s$ sanne, men konklusjonen $r$ usann. Det er et **moteksempel**.

| Slutningsregel | Premisser | Konklusjon |
|:--|:--|:--|
| Modus ponens | $p\to q$, $p$ | $q$ |
| Modus tollens | $p\to q$, $\neg q$ | $\neg p$ |
| Kjedeslutning | $p\to q$, $q\to r$ | $p\to r$ |
| Disjunktiv syllogisme | $p\lor q$, $\neg p$ | $q$ |

En **tautologi** er sann på alle rader, for eksempel $p\lor\neg p$. En **kontradiksjon** er usann på alle, som $p\land\neg p$. Et argument med premisser $A,B$ og konklusjon $C$ er gyldig akkurat når $(A\land B)\to C$ er en tautologi.

### Å nekte for en godkjenning

To uttrykk er **logisk ekvivalente** ($\equiv$) når kolonnene er like på alle rader. De Morgans lover flytter negasjonen innover.

$$
\begin{aligned}
\neg(p\lor q)&\equiv\neg p\land\neg q,\\
\neg(p\land q)&\equiv\neg p\lor\neg q.
\end{aligned}
$$

Sammenlign «ingen godkjente» og «ikke begge godkjente». Hvilke rader skiller dem? Kontroller den første loven, og endre så begge sider for å kontrollere den andre.

```{.pyodide-python}
#| label: discrete-logic-demorgan
from itertools import product

for p, q in product([False, True], repeat=2):
    venstre = not (p or q)
    hoyre = (not p) and (not q)
    print(p, q, venstre == hoyre)
```

I [kapittel 3](discrete-03-proof.qmd) spør vi hva som skjer når «alle» og «minst én» bytter plass.
