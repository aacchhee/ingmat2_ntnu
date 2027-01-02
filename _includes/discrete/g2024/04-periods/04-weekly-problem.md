### Hvorfor mangler det målinger i loggen?

Et måleprogram lagrer målingene i minnet før det sender dem videre. Hvis det skriver i et felt som allerede er i bruk, mister vi den gamle målingen. Dessuten deler programmet en kanal med et annet program. Bare ett av dem kan sende om gangen. Vi undersøker lagring og sending hver for seg.

### Hvilke felt får vi brukt?

Minnet har 21 felt, nummerert fra 0 til 20. Første skriving skjer i felt 3. Mellom hver skriving flytter vi oss ni felt fram, og etter 20 kommer 0. Etter $k$ steg er vi i felt $(3+9k)\bmod 21$. Det betyr at vi deler $3+9k$ på 21 og bruker resten som feltnummer.

Skriv opp feltene fram til første retur. Hvor mange steg tar det før du er tilbake i felt 3? Dette antallet er perioden. Kommer vi til felt 6? Hva med felt 7? Begrunn svarene med største felles divisor, det største positive heltallet som deler både 9 og 21 uten rest.

### Når vil begge sende?

Det første programmet sender etter 2 minutter og så hvert tiende minutt. Det andre sender etter 7 minutter og så hvert femtende minutt. Tidene i minutter er altså $2+10i$ og $7+15j$, der $i$ og $j$ er heltall fra 0 og oppover.

Skriv opp alle startene i de første 30 minuttene. Når vil begge sende samtidig for første gang? Finn minste felles multiplum, det minste positive antallet minutter som er delelig med både 10 og 15. Hvordan kan du bruke det til å finne neste treff?

I koden gir `%` resten ved divisjon. `range(22)` gir steg 0 til 21, altså ett besøk mer enn det finnes felt. Løkkene sammenligner de to planlagte sendetidene `a` og `b` i de første 90 minuttene. Forutsi hvilke felt som går igjen i `besok` og hvilke tidspunkt som skrives ut av løkkene. Kjør koden. Flytt så den andre starten fra 7 til 8. Forsvinner de samtidige startene for godt?

```{.pyodide-python}
#| label: discrete-periods-logger
#| task: "Kontroller feltbesøk og samtidige starter. Sammenlign start ved 7 og 8 minutter og forklar hvorfor tidsplanen gjentar seg."
#| feedback-policy: discrete-investigation
besok = [(3 + 9*k) % 21 for k in range(22)]
print(besok)
andre = 7
for a in range(2, 91, 10):
    for b in range(andre, 91, 15):
        if a == b:
            print(a, b)
```

Prøv å begrunne begge svarene uten kode. For minnet kan du sammenligne ønsket felt med startfeltet. For kanalen kan du sammenligne de to starttidene. Hvilken differanse må være delelig med hvilket tall i hvert tilfelle?

::: {.reading-step title="Gå i dybden · To minutter på kanalen"}
Ved start 8 vil første program sende ved minutt 22 og andre ved 23. Hvis begge trenger to minutter, er kanalen opptatt fra 22 til 24 når det andre programmet vil begynne. Vi må se etter avstander på mindre enn to minutter. Bytt testen i løkken til `abs(a - b) < 2`.

Prøv nå start 9. I første periode har vi startene 2, 12 og 22 på den ene siden og 9 og 24 på den andre. De nærmeste er 22 og 24. Her blir kanalen ledig akkurat i tide. Neste start er 32, så det er også god plass over grensen til neste periode. Etter 30 minutter gjentar avstandene seg.
:::

Tegn de besøkte minnefeltene med piler mellom dem. I [neste kapittel](discrete-05-graphs.qmd#model) ser vi hva som skjer når vi har flere mulige veier videre fra samme sted.
