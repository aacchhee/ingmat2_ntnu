### Kan laboratoriet nøye seg med ett verktøy?

Et laboratorium har filtypene 1, 2, 3, 4 og verktøyene P, Q, R. P leser 1 og 2. Q leser 2 og 3. R leser 1, 3 og 4. Lesing endrer aldri filen.

1. Tegn tabellen. Skriv med kvantorer at hver filtype kan leses. Skriv deretter at ett verktøy leser alt. Neger begge utsagn helt inn til predikatet.
2. Finn vitner eller moteksempler. Hvor få verktøy kan laboratoriet beholde? Begrunn både at valget virker og at færre er umulig.
3. Programmet nedenfor skulle sjekke om hver filtype kan leses. Forklar hva det faktisk sjekker. Rett rekkefølgen og kontroller mot tabellen.

```{.pyodide-python}
#| label: discrete-proof-tools
#| task: "Skille mellom en felles leser og en leser per filtype. Begrunn minste antall og prøv å miste ett verktøy."
#| feedback-policy: discrete-investigation
typer = [1, 2, 3, 4]
stotte = {"P": {1, 2}, "Q": {2, 3}, "R": {1, 3, 4}}

def kan(t, v):
    return t in stotte[v]

print(any(all(kan(t, v) for t in typer) for v in stotte))
```

**Endre kravet.** Hver filtype må kunne leses selv om ett vilkårlig verktøy er ute av drift. Finn færrest mulig nye par i støtterelasjonen som sikrer dette. Bytt begrunnelse med en annen gruppe. Forsøk å motbevise deres forslag ved å velge hvilket verktøy som faller ut.

**Skriv alene.** Bevis at hvis ett program leser alt, så har hver filtype en leser. Vis med en så liten tabell som mulig at det motsatte kan svikte når begge domener er ikke-tomme.
