### Hvorfor kan vi stoppe etter to steg?

Bruk kantene AB, BC, CD, DE, EF og FA. Vi skal fra A til E. En **vandring** kan gjenta noder og kanter. En **sti** har ingen gjentatte noder. Lengden er antall kanter. En **sykel** går tilbake til første node uten ellers å gjenta noder eller kanter. Her er A–B–A en vandring og A–B–C en sti.

**Bredde-først-søk (BFS)** bruker en kø. Marker A med en gang og legg den i køen. Ta ut den første noden. Legg uoppdagede naboer bakerst i alfabetisk rekkefølge. Marker hver nabo straks den legges inn og tegn kanten fra den som fant den. Gjenta til køen er tom.

| Behandlet | Kø etterpå | Nye kanter i treet |
|:--|:--|:--|
| Start | A | ingen |
| A | B, F | AB, AF |
| B | F, C | BC |
| F | C, E | FE |

Fullfør på papir. Tegn nivåene med start på nivå 0. Hvorfor kan ingen sti til E ha lengde 1?

Køen behandler hele nivå $k$ før nivå $k+1$. En ny nabo ligger høyst ett steg lenger unna. Hadde en kortere vei eksistert, ville en node på et tidligere nivå allerede ha oppdaget naboen. Derfor gir første oppdagelse korteste avstand når alle kanter teller likt. Følg foreldrene fra målet tilbake til start.

### Hva gjør DFS annerledes?

**Dybde-først-søk (DFS)** går fra gjeldende node til første uoppdagede nabo alfabetisk. Tegn kanten og fortsett fra den nye noden. Når du står fast, går du tilbake langs den siste kanten i søketreet til en node med et uprøvd valg. Bruk en stabel der siste node legges øverst og tas av først. Marker ved første besøk. Fra A følger vi først B og så C. Fortsett uten å hoppe tilbake til A for tidlig.

Tegn begge trærne ferdig før du velger **Neste**. Tallene viser oppdagelsesrekkefølge. Trykk på navnet på søket for å bytte metode. Steng så F og start på nytt. Er veien til E gjennom DFS-treet alltid kortest?

[Kontroller trærne i figuren.](#model)

**Endre én regel til.** Steng både C og F på tegningen din. Del nodene i to grupper slik at ingen kant krysser mellom dem. Bruk dette til å bevise at målet er uoppnåelig, slik vi gjorde med [filformatene](discrete-03-proof.qmd#transitions).

### Sjekk avstanden

Les koden som en ferdig kø. `pop(0)` tar ut den fremste. Ordboken `avstand` er også en oversikt over oppdagede noder. Hvilket nivå får D? Prøv uten F. Du skal kunne utføre søkene for hånd.

```{.pyodide-python}
#| label: discrete-graphs-levels
nabo = {"A": "BF", "B": "AC", "C": "BD",
        "D": "CE", "E": "DF", "F": "AE"}
stengt = set()
ko = ["A"]
avstand = {"A": 0}
while ko:
    u = ko.pop(0)
    for v in nabo[u]:
        if v not in stengt and v not in avstand:
            avstand[v] = avstand[u] + 1
            ko.append(v)
print(avstand)
```

::: {.reading-step title="Gå i dybden · Når koster to steg mer enn fire?"}
La AF ta 8 sekunder og hver annen kant ett sekund. Sammenlign tid og antall steg for begge stiene fra A til E. Hvilken del av begrunnelsen for BFS gjelder fortsatt?
:::

::: {.reading-step title="Gå i dybden · Samme mål med kø og stabel"}
Tegn de urettede kantene PQ, PR, QS, ST og RT. Begynn i P og velg naboer alfabetisk.

- **Kø.** Etter P står Q og R i kø. Q legger til S, så køen blir R, S. R legger til T. Første vei til T er P–R–T med to kanter.
- **Stabel.** Fra P går vi til Q, så S og T. Stabelen er nå P, Q, S, T med T øverst. Denne veien har tre kanter.

Fjern RT. Etter R står bare S igjen i køen. S oppdager T på nivå $2+1=3$. Den korteste veien er blitt ett steg lengre selv om den første veien i dybdesøket er uendret.
:::
