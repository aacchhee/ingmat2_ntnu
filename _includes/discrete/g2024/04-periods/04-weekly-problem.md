### Hvorfor mangler det målinger i loggen?

Du følger en måling fra den lagres i minnet til den sendes videre. Noen minnefelt er alltid tomme. I tillegg prøver to programmer av og til å sende data på samme kanal samtidig. Kan du finne ut når hvert av problemene oppstår?

### Hvilke felt får vi brukt?

Minnet har 21 felt, nummerert fra 0 til 20. Første skriving skjer i felt 3. Mellom hver skriving flytter vi oss ni felt fram, og etter 20 kommer 0. Etter $k$ steg er vi i felt $(3+9k)\bmod 21$.

Skriv opp feltene fram til første retur. Hvor lang er perioden? Kommer vi til felt 6? Hva med felt 7? Bruk største felles divisor av 9 og 21 til å begrunne svarene.

### Når vil begge sende?

Det første programmet sender etter 2 minutter og så hvert tiende minutt. Det andre sender etter 7 minutter og så hvert femtende minutt. Tidene i minutter er altså $2+10i$ og $7+15j$, der $i$ og $j$ er heltall fra 0 og oppover.

Skriv opp alle startene i de første 30 minuttene. Når vil begge sende samtidig for første gang? Bruk minste felles multiplum av 10 og 15 til å finne neste treff.

I koden gir `%` resten ved divisjon. Forutsi hvilke felt som går igjen i `besok` og hvilke tidspunkt som skrives ut av løkkene. Kjør koden. Flytt så den andre starten fra 7 til 8. Forsvinner de samtidige startene for godt?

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
