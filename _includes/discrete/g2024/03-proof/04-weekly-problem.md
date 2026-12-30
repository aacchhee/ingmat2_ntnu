**Valgfri øving etter prosjektarbeidet.** Bruk ukas metode på et nytt problem.

### Kan laboratoriet nøye seg med ett verktøy?

Et laboratorium har filtypene 1, 2, 3, 4 og verktøyene P, Q, R. P leser 1 og 2. Q leser 2 og 3. R leser 1, 3 og 4. Lesing endrer aldri filen.

1. Tegn tabellen. Skriv med kvantorer at hver filtype kan leses. Skriv deretter at ett verktøy leser alt. Neger det første utsagnet.
2. Pek ut én leser for hver filtype. Finn for hvert verktøy én filtype det ikke kan lese. Må det være samme filtype for alle tre?
3. Programmet nedenfor skulle sjekke om hver filtype kan leses. Forklar hva det faktisk sjekker. Rett rekkefølgen og kontroller mot tabellen.

```{.pyodide-python}
#| label: discrete-proof-tools
#| task: "Skill mellom en felles leser og en leser per filtype. Sammenlign kvantorene med løkkene og kontroller mot tabellen."
#| feedback-policy: discrete-investigation
typer = [1, 2, 3, 4]
stotte = {"P": {1, 2}, "Q": {2, 3}, "R": {1, 3, 4}}

def kan(t, v):
    return t in stotte[v]

print(any(all(kan(t, v) for t in typer) for v in stotte))
```

**Skriv alene.** Hvis ett program kan lese alt, hvorfor har da hver filtype en leser? Bruk tabellen til å forklare hvorfor den omvendte slutningen kan svikte.

::: {.reading-step title="Gå i dybden · Hvis et verktøy svikter"}
Hvor få verktøy kan laboratoriet beholde og fortsatt lese alle filtypene? Begrunn svaret. Behold så alle tre. Hvor få nye par må vi legge til for å tåle at ett vilkårlig verktøy faller ut?
:::
