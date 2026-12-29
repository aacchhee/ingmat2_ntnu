**Valgfri øving etter prosjektarbeidet.** Bruk ukas metode på et nytt problem.

### Datainnsamling · To årsaker til hull i loggen

Et måleprogram skriver først i felt 3 i et lager med 21 felt, nummerert fra 0 til 20. Det flytter seg ni felt fram mellom hver skriving. To andre prosesser vil bruke den samme datakanalen ved minuttene $2+10i$ og $7+15j$ for ikke-negative heltall $i,j$.

1. Skriv opp feltene fram til første retur. Hvor lang er perioden? Treffer vi felt 6 og felt 7? Forklar med største felles divisor.
2. Skriv opp starttidene de første 30 minuttene. Når starter prosessene samtidig for første gang? Bruk minste felles multiplum til å finne neste treff.

Forutsi hva koden skriver ut. Flytt den andre starten fra 7 til 8. Forsvinner de samtidige startene? Forklar med tallene i tidsplanen.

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

::: {.reading-step title="Gå i dybden · To minutter på kanalen"}
Begge prosessene trenger kanalen i to minutter. Er det nok å unngå samtidige starter? Endre testen i løkken slik at den oppdager overlapp. Finn en starttid som fungerer. Kontroller også overgangen til neste periode.
:::

**Forklar uten kode.** Hvilken differanse må være delelig med hvilken divisor i hvert problem? Hvorfor bruker vi minste felles multiplum i tidsplanen? Tegn de besøkte feltene med piler mellom dem. I [neste kapittel](discrete-05-graphs.qmd) kan vi følge flere mulige piler fra samme sted.
