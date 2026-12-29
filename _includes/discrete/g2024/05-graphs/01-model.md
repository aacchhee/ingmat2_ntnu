### Tegn veien før du søker

Vi slår om én bryter om gangen. 010 og 101 er forbudt. De seks lovlige innstillingene er **noder**. Tegn en **kant** mellom to koder som er ulike i nøyaktig én bit.

| Navn | A | B | C | D | E | F |
|:--|:--|:--|:--|:--|:--|:--|
| Kode | 000 | 001 | 011 | 111 | 110 | 100 |

Start i A. Velg naboer alfabetisk og tegn kanten til hver ny node.

- **Bredde-først-søk (BFS)** bruker kø. Besøk ett nivå om gangen. Når alle steg teller likt, gir første treff korteste vei.
- **Dybde-først-søk (DFS)** går så langt som mulig langs én gren før du går tilbake.

Tegn begge søketrærne. Kontroller med **Neste**. Bytt søk med knappen **BFS**. Hva skjer med veien til E når F stenges?

{{< include /_includes/discrete/g2024/05-graphs/figure.html >}}

Forutsi naboene til A. `zip` stiller bitene parvis og `sum` teller forskjellene.

```{.pyodide-python}
#| label: discrete-graphs-neighbors
koder = {"A": "000", "B": "001", "C": "011",
         "D": "111", "E": "110", "F": "100"}

for u in koder:
    naboer = []
    for v in koder:
        ulike = sum(x != y for x, y in zip(koder[u], koder[v]))
        if ulike == 1:
            naboer.append(v)
    print(u, naboer)
```

**Til prosjektet.** Tegn de lovlige overgangene. Velg en start og et mål. Bruk BFS til å begrunne korteste vei, og sammenlign med DFS. Endre én regel og prøv igjen.
