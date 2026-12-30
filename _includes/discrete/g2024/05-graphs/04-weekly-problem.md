**Valgfri øving etter prosjektarbeidet.** Bruk ukas metode på et nytt problem.

### Inspeksjon · Hva om en forbindelse stenges?

Et team kan gå begge veier mellom rom som deler dør. Dørene er AB, AC, BD, BE, CD, DF, EG og FG. Teamet starter i A og skal til G. Hver dør tar like lang tid.

1. Tegn grafen og skriv nabolistene i alfabetisk rekkefølge. Sjekk gradsummen. Finn en todeling eller en odde sykel.
2. Utfør BFS og DFS fra A med alfabetisk nabovalg. Tegn begge søketrærne med alle noder. Skriv køen etter hvert uttak og marker hvor DFS går tilbake. Les av en korteste vei til G. Begrunn at ingen kortere vei finnes.
3. Steng BE. Forutsi hvordan avstanden endrer seg. Velg én ekstra dør som nå vil gjøre G utilgjengelig fra A. Hvordan kan du vise det uten å liste alle vandringer?

Bruk nivåer som en uavhengig kontroll. `sett` inneholder alle oppdagede rom. Forutsi første utskrift etter nivå 0. Endre `stengt` til `{"BE"}`. Legg deretter til den ekstra døren med bokstavene i alfabetisk rekkefølge.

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

**Skriv en anbefaling.** Hvilken av dørene BE og DF bør holdes åpen hvis bare én av dem kan brukes? Skill mellom å nå alle rom og å nå G raskt. Bytt anbefaling med en medelev og etterprøv den med en tegning.

**Tilbakeblikk.** Beskriv med kvantorer at hvert rom har en nabo. Er det nok til å sikre sammenheng? Finn et moteksempel og forklar hvordan det henger sammen med tabellen i kapittel 3.
