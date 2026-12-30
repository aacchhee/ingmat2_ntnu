### Fra krav til symboler

La $p$ og $q$ stå for hver sin godkjenning og $s$ for sperre.

| Symbol | Lesemåte | Når er uttrykket sant? |
|:--|:--|:--|
| $\neg p$ | negasjon | $p$ er usant |
| $p\land q$ | konjunksjon | begge er sanne |
| $p\lor q$ | disjunksjon | minst ett er sant |
| $p\to q$ | implikasjon | unntatt når $p=1,q=0$ |
| $p\leftrightarrow q$ | ekvivalens | verdiene er like |

La $r$ bety at rapporten publiseres. Kravet er

$$
r\leftrightarrow ((p\lor q)\land\neg s).
$$

I $r\to\neg s$ er publisering **tilstrekkelig** til å vite at sperren er av. Fravær av sperre er **nødvendig** for publisering. Hvorfor er det utilstrekkelig alene? For å avkrefte et løfte «hvis $r$, så $\neg s$» må du finne en publisert, sperret rapport. Upubliserte rapporter bryter aldri dette løftet.

Hver betingelse bestemmer en mengde av rader der den er sann. Fra [forrige kapittel](discrete-01-sets.qmd#sets) svarer $\land$ til snitt, $\lor$ til union og $\neg$ til komplement. Tegn godkjenningene som to sirkler. Utenfor begge finner du radene der ingen har godkjent.

Hvilken linje blir usann? Python bruker `not`, `or` og `and`. Implikasjonen $p\to q$ sier det samme som $\neg p\lor q$.

```{.pyodide-python}
#| label: discrete-logic-promise-table
for p in [False, True]:
    for q in [False, True]:
        print(p, q, (not p) or q)
```

Bytt uttrykket i siste kolonne med `p == q`. Finn en rad der de to kolonnene er forskjellige.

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

::: {.reading-step title="Gå i dybden · Kan vi snu pilen?"}
La $S$ bety at maskinen går, og $V$ at vernet er lukket. Maskinen står med lukket vern. Da er $S=0$ og $V=1$.

Kravet $S\Rightarrow V$ gir $\neg S\lor V=1\lor1=1$. Den omvendte påstanden $V\Rightarrow S$ gir $0\lor0=0$. Lukket vern alene starter ingen motor.

Åpne vernet mens maskinen står. Nå er begge forutsetningene usanne, så begge implikasjonene er sanne. Hvilken rad ville ha avslørt et brudd på det opprinnelige kravet?
:::
