### Én leser per fil eller én for alle?

Tre filer $A,B,C$ skal åpnes. Vi har to programmer $X,Y$. Predikatet $L(f,p)$ betyr «program $p$ kan lese fil $f$». Et **predikat** blir et utsagn når vi setter inn verdier for de frie variablene. Domenene er $F=\{A,B,C\}$ og $P=\{X,Y\}$. Relasjonen $L$ er mengden av par i $F\times P$ som gir sant.

| Fil | $X$ | $Y$ |
|:--|:--:|:--:|
| $A$ | 1 | 0 |
| $B$ | 1 | 1 |
| $C$ | 0 | 1 |

Pek på én ener i hver rad. Kan du peke på én kolonne med bare enere?

- $\forall f\in F\;\exists p\in P\;L(f,p)$ betyr at hver fil har minst én leser. Vi kan velge program etter at vi ser filen.
- $\exists p\in P\;\forall f\in F\;L(f,p)$ krever at vi først velger ett program. Det må virke for hver fil.

$\forall$ er **allkvantoren** og $\exists$ er **eksistenskvantoren**. Et konkret valg som virker, er et **vitne**. For det første utsagnet kan vi vise til $X,X,Y$ i radrekkefølge. For å avvise det andre må vi utelukke begge programmer. Hvilken fil feller hvert av dem?

{{< include /_includes/discrete/g2024/03-proof/figure.html >}}

I Python svarer `any` til minst én sann verdi og `all` til bare sanne verdier. Les innenfra. Første indre løkke undersøker én rad. Den andre undersøker én kolonne. Forutsi begge svarene. Legg så til paret `("C", "X")`.

```{.pyodide-python}
#| label: discrete-proof-readers
filer = ["A", "B", "C"]
programmer = ["X", "Y"]
par = {("A", "X"), ("B", "X"), ("B", "Y"), ("C", "Y")}

def leser(f, p):
    return (f, p) in par

print(all(any(leser(f, p) for p in programmer) for f in filer))
print(any(all(leser(f, p) for f in filer) for p in programmer))
```

### Hva må til for å avkrefte påstanden?

«Ikke alle» betyr «minst én som ikke». «Det finnes ingen» betyr «alle mangler». Hver gang negasjonen passerer en kvantor, bytter kvantoren type. Dermed er negasjonen av første påstand

$$
\exists f\in F\;\forall p\in P\;\neg L(f,p).
$$

Det krever en hel nullrad. Neger nå andre påstand. Bruk [De Morgans lover](discrete-02-logic.qmd#arguments) på én rad for å forklare kvantorbyttet.

::: {.reading-step title="Gå i dybden · Tomt domene"}
Fjern alle filene. En påstand om alle filer mangler nå moteksempel. En påstand om at det finnes en fil mangler vitne. Forutsi `all([])` og `any([])`. Hva blir de to utsagnene når både filene og programmene forsvinner?
:::
