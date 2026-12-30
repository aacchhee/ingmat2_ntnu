### Fra å lese til å konvertere

Nå er tilstanden filens **format**. Hver pil viser en lovlig handling. Alle de fire formatene er tillatt. Målet er $D$.

$$
A \rightleftarrows B\qquad C\rightleftarrows D
$$

Alle tilstander har en utgående pil. Betyr det at vi kan komme fra $A$ til $D$? Før fingeren langs pilene. Fra $A$ kan vi bare gå til $B$, og derfra bare tilbake til $A$. Ingen pil går ut av $\{A,B\}$. Derfor når vi aldri $D$.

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

Fjern pilen fra $B$ til $A$. Forutsi hvilken rad som endres. Sett pilen tilbake og legg til $B\to C$. Endres utskriften nå? Tegn en vei til målet. I [kapittel 5](discrete-05-graphs.qmd#search) søker vi systematisk etter en vei til målet.

### Hva betyr symbolene i filtabellen?

Tre filer $A,B,C$ skal åpnes. Vi har to programmer $X,Y$. Predikatet $L(f,p)$ betyr «program $p$ kan lese fil $f$». Et **predikat** blir et utsagn når vi setter inn verdier for de frie variablene. Domenene er $F=\{A,B,C\}$ og $P=\{X,Y\}$. Relasjonen $L$ er mengden av par i $F\times P$ som gir sant.

$\forall$ er **allkvantoren** og $\exists$ er **eksistenskvantoren**. Et konkret valg som virker, er et **vitne**. For det første utsagnet kan vi vise til $X,X,Y$ i radrekkefølge. For å avvise det andre må vi utelukke begge programmer. Hvilken fil feller hvert av dem?

::: {.reading-step title="Gå i dybden · Ett valg per rad eller ett valg for alle?"}
To rom har tre mulige møtetider, klokka 9, 10 og 11. En ener betyr ledig. Radene er `[0, 1, 0]` og `[1, 0, 1]`.

- I første rad går `any` forbi 0 og stopper ved 1. I andre rad stopper den straks. `all` får to sanne svar. Vi kan velge klokka 10 for første rom og 9 for andre.
- For en felles tid må én kolonne ha to enere. Kolonnene er 01, 10 og 01. Hver tid har minst ett opptatt rom. Det avkrefter påstanden om en felles tid.

Frigjør andre rom klokka 10. Kolonnen blir 11, og samme tidspunkt virker i begge rom. Endret svaret på det første spørsmålet seg?
:::

### Hva må til for å avkrefte påstanden?

«Ikke alle» betyr «minst én som ikke». «Det finnes ingen» betyr «alle mangler». Hver gang negasjonen passerer en kvantor, bytter kvantoren type. Dermed er negasjonen av første påstand

$$
\exists f\in F\;\forall p\in P\;\neg L(f,p).
$$

Det krever en hel nullrad. Neger nå andre påstand. Bruk [De Morgans lover](discrete-02-logic.qmd#arguments) på én rad for å forklare kvantorbyttet.

::: {.reading-step title="Gå i dybden · Tomt domene"}
Fjern alle filene. En påstand om alle filer mangler nå moteksempel. En påstand om at det finnes en fil mangler vitne. Forutsi `all([])` og `any([])`. Hva blir de to utsagnene når både filene og programmene forsvinner?
:::
