### Én plate, to kontroller

Åtte plater har nummer 1 til 8. En plate kan gå videre etter godkjent målprøve eller godkjent belastningsprøve. Begge deler er også greit. Før vi ser etter skader, vil vi telle hvor mange som består minst én prøve.

Universet $U=\{1,2,3,4,5,6,7,8\}$ er alle platene vi ser på. Listene over godkjente plater er **mengder**.

$$
A=\{1,2,3,4\},\qquad B=\{3,4,5,6\}.
$$

Vi skriver $3\in A$ og $5\notin A$. Et nummer er et **element**. Rekkefølge og gjentakelser spiller ingen rolle. To mengder er like når de har nøyaktig de samme elementene. Vi skriver $D\subseteq A$ når hvert element i $D$ er med i $A$. Dermed er $\{3\}\subseteq A$, mens $3$ er et nummer. Den tomme mengden $\varnothing$ er delmengde av alle mengder, også av seg selv.

Tegn to sirkler som overlapper i et rektangel. Plasser 3 først og 8 til sist. Hvilke numre står i **begge** sirkler? Velg et område i Venn-diagrammet og sammenlign med tegningen din.

{{< include /_includes/discrete/g2024/01-sets/figure.html >}}

| Område | Uttrykk | Python |
|:--|:--|:--|
| Minst én prøve | $A\cup B$ (union) | `A.union(B)` |
| Begge | $A\cap B$ (snitt) | `A & B` |
| Bare målprøven | $A\setminus B$ (differanse) | `A - B` |
| Utenfor $A$ | $A^c=U\setminus A$ (komplement) | `U - A` |
| Nøyaktig én | $A\triangle B$ (symmetrisk differanse) | `A ^ B` |

**Kardinaliteten** $|A|$ er antall elementer. Her er begge mengdene endelige. Legger vi sammen $4+4$, teller vi 3 og 4 to ganger. Trekk derfor fra snittet én gang.

$$
|A\cup B|=|A|+|B|-|A\cap B|=6.
$$

Hva skriver `3 in A` ut? `len` teller elementer og `sorted` viser dem i stigende rekkefølge. Prøv å skrive 3 to ganger i `A`.

```{.pyodide-python}
#| label: discrete-sets-lists
A = {1, 2, 3, 4}
B = {3, 4, 5, 6}
print(3 in A, len(A))
print(sorted(A & B), sorted(A ^ B))
```

```{.math-exercise}
#| label: discrete-sets-overlap
#| field-labels: Antall med nøyaktig én godkjenning
Av 30 plater består 18 målprøven, 16 belastningsprøven og 7 begge. Hvor mange består nøyaktig én prøve? _[20]
```

::: {.reading-step title="Gå i dybden · Bevis en mengdelikhet"}
Vis at $A\triangle B=(A\cup B)\setminus(A\cap B)$. Ta et vilkårlig element fra venstre side. Det er med i minst én mengde og mangler i én. Dermed ligger det i unionen og utenfor snittet. Gå motsatt vei selv. Hvorfor trenger vi begge inklusjonene?
:::
