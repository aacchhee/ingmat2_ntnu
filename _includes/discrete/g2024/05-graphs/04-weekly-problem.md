### Hvilken dør bør vi holde åpen?

Du skal inspisere en annen bygning. På kartet ser du sju rom, A til G. Dørene er AB, AC, BD, BE, CD, DF, EG og FG. Navnet AB betyr at du kan gå mellom A og B i begge retninger. Det tar like lang tid å gå gjennom hver dør.

Du starter i A og skal først til G. Underveis får du vite at noen av dørene kan bli stengt. Hvor mye lenger blir veien da? Kan du risikere å miste den helt?

### Tegn før du kjører

1. Tegn ett punkt per rom og én kant per dør. Skriv naboene til hvert rom i alfabetisk rekkefølge. Antall dører i et rom er graden til noden. Legg sammen gradene og sjekk mot antall dører i bygningen. Kan du dele rommene i to grupper slik at alle dører går mellom gruppene? Hvis det er umulig, vis en sykel med et odde antall kanter, altså en runde med et odde antall steg der bare startrommet gjentas.
2. Gjør et [bredde-først-søk og et dybde-først-søk](#search) fra A. Velg naboer alfabetisk og tegn begge søketrærne helt ferdig. Skriv ned køen etter hvert uttak i breddesøket. Marker hvor du må gå tilbake i dybdesøket. Les av en korteste vei til G og begrunn at ingen kortere vei finnes.
3. Steng BE. Hvilken avstand til G venter du nå? Velg så én ekstra dør som du tror vil gjøre G utilgjengelig. Prøv å tegne en ring rundt alle rom du fortsatt kan nå fra A. Går det noen åpen dør ut av ringen?

### Sjekk ett nivå om gangen

Et nivå består av rommene som ligger like mange steg fra A langs en korteste vei. Koden begynner med A på nivå 0.

`lag` er rommene på nivået vi ser på nå, og `sett` inneholder alle rom vi allerede har registrert. `lag.intersection(dor)` finner hvilke av de to rommene ved en dør som er med i `lag`. Er minst ett av dem med og døren åpen, legger vi begge rommene i `neste`. Til slutt tar vi bort rommene vi allerede har sett.

Hva står på linjen etter nivå 0? Kjør koden med alle dører åpne. Endre så til `stengt = {"BE"}`. Legg til den ekstra døren du valgte, med bokstavene i alfabetisk rekkefølge. Hvordan kan du se i utskriften om G er tilgjengelig?

```{.pyodide-python}
#| label: discrete-graphs-rooms
#| task: "Kontroller nivåene fra A og sammenlign to søketrær. Undersøk om en ekstra stenging kan gjøre G utilgjengelig."
#| feedback-policy: discrete-investigation
dorer = ["AB", "AC", "BD", "BE", "CD", "DF", "EG", "FG"]
stengt = set()
lag = {"A"}
sett = set()
nivaa = 0
while lag:
    print(nivaa, sorted(lag))
    sett.update(lag)
    neste = set()
    for dor in dorer:
        if dor not in stengt and lag.intersection(dor):
            neste.update(dor)
    lag = neste - sett
    nivaa += 1
```

### Gi en anbefaling

Gå tilbake til kartet med alle dører åpne. Nå må du stenge enten BE eller DF. Sammenlign de to alternativene. Kommer du fram til alle rom i begge tilfeller? Hvilket valg gjør at du kommer raskest til G? Gi en medelev anbefalingen din og be om en kontroll på tegningen.

La $N(x,y)$ bety at det går en åpen dør mellom rom $x$ og rom $y$. Prøv å skrive «hvert rom har en nabo» med [kvantorer](discrete-03-proof.qmd#quantifiers). Er det nok til å sikre at vi kan komme fra hvert rom til alle andre? Tegn et moteksempel og forklar sammenhengen med [lovlige steg mellom filformater](discrete-03-proof.qmd#transitions).
