### Mengder og symboler

Universet $U=\{1,2,3,4,5,6,7,8\}$ er alle platene. Som i [første fane](#sets) er $A=\{1,2,3,4\}$ og $B=\{3,4,5,6\}$.

Vi skriver $3\in A$ og $5\notin A$. Et nummer er et **element**. Rekkefølge og gjentakelser spiller ingen rolle. To mengder er like når de har nøyaktig de samme elementene. Vi skriver $D\subseteq A$ når hvert element i $D$ er med i $A$. Dermed er $\{3\}\subseteq A$, mens $3$ er et nummer. Den tomme mengden $\varnothing$ er delmengde av alle mengder, også av seg selv.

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

::: {.reading-step #wave-trials title="Gå i dybden · Hvor mange forsøk kan vi bruke?"}
På strengen ser vi pulsen i forsøk $P=\{11,12,14\}$ og knutene i $K=\{12,13\}$. Skriv én bit for puls og én for knuter. Forsøk 11 får 10 og forsøk 12 får 11. Bare 12 kan brukes til å sammenligne de to fartene.

Vi har fire ulike forsøk i unionen, 11, 12, 13 og 14. Ved å telle listene får vi også $3+2-1=4$. Vi trekker fra 1 fordi vi har telt forsøk 12 to ganger.

Hva hvis knutene blir synlige også i forsøk 14? Koden endres fra 10 til 11. Snittet vokser til to forsøk, mens unionen fortsatt har $3+3-2=4$.
:::

### Når har et avslag forrang?

En sprekk skal alltid stoppe en plate. Minst én godkjent prøve er nok hvis platen er hel. Skadekontrollen gir $C=\{2,4,7\}$. Hvilke plater får både en godkjenning og et avslag? Tegn inn en tredje sirkel. Velg én plate som ligger i alle tre.

Kravet gir mengden $K=(A\cup B)\setminus C$. Systemet bruker derimot $F=A\cup(B\setminus C)$. Følg plate 2 gjennom begge uttrykkene. Den er med i $A$ og tas derfor med i $F$ uansett skade. Har alle avvik samme forklaring?

Før du kjører, lag to lister på papir. $F\setminus K$ viser feilaktige godkjenninger og $K\setminus F$ viser feilaktige avslag. `|` betyr union i Python.

```{.pyodide-python}
#| label: discrete-sets-compare
A = {1, 2, 3, 4}
B = {3, 4, 5, 6}
C = {2, 4, 7}
krav = (A | B) - C
faktisk = A | (B - C)
print("Slapp gjennom", sorted(faktisk - krav))
print("Stoppet", sorted(krav - faktisk))
print("Alle avvik", sorted(faktisk ^ krav))
```

Flytt én parentesgruppe i `faktisk`. Behold alle prøveresultatene. Forklar en medelev hvorfor avviksmengden nå er tom. Legg 6 til i $C$ og kontroller på nytt. Hvilken kontrolliste måtte et nytt skadet nummer stå på for å avsløre den opprinnelige feilen?

::: {.reading-step title="Gå i dybden · Like mange kan skjule en feil"}
Sett først `C` tilbake til `{2, 4, 7}`. Bytt ut `faktisk` med `{1, 2, 5, 6}`. Sammenlign antall, så innhold. Vis at to ulike endelige mengder med samme antall elementer alltid har minst to elementer i den symmetriske differansen.
:::

::: {.reading-step title="Gå i dybden · Bevis en mengdelikhet"}
Vis at $A\triangle B=(A\cup B)\setminus(A\cap B)$. Ta et vilkårlig element fra venstre side. Det er med i minst én mengde og mangler i én. Dermed ligger det i unionen og utenfor snittet. Gå motsatt vei selv. Hvorfor trenger vi begge inklusjonene?
:::
